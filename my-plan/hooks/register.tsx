import { atom, read, update } from 'claude-code'
import type { Register } from 'claude-code'

import type { Plan, PlanStep } from '../types'

// The plan lives in PLAN.md in the session's folder:
//   # Title
//   - [x] done   - [~] in progress   - [ ] pending
const PANE = 'my-plan'
const FILE = 'PLAN.md'
const EMPTY: Plan = { title: 'My Plan', steps: [], isMissing: true }
const plan = atom({ plugin: 'my-plan', key: 'plan' } as const, EMPTY)

const parse = (text: string): Plan => {
  const title = text.match(/^#\s+(.+)$/m)?.[1]?.trim() ?? 'My Plan'
  const steps: PlanStep[] = []
  for (const line of text.split('\n')) {
    const m = line.match(/^(\s*)[-*]\s+\[( |x|X|~|>)\]\s+(.+)$/)
    if (!m) continue
    const mark = m[2]
    const status = mark === ' ' ? 'todo' : mark === '~' || mark === '>' ? 'doing' : 'done'
    steps.push({ text: (m[3] ?? '').trim(), status, depth: Math.floor((m[1] ?? '').length / 2) })
  }

  return { title, steps, isMissing: false }
}

// The folder's own name, e.g. "my-project"
const folderOf = (cwd: string) => ({ folder: cwd.split('/').filter(Boolean).pop() ?? cwd })
const missingLine = (p: Plan) => `No ${FILE} in ${p.folder ? `the ${p.folder} folder` : 'this folder'} yet.`

const ICON = { done: '✅', doing: '⏳', todo: '⬜' } as const

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'my-plan', description: 'Open the My Plan pane' })

    // The pane never opens on its own: only /my-plan opens it.
    // This just keeps the plan fresh for when it's open.
    const refresh = async () => {
      let fresh: Plan
      try {
        fresh = parse(await $.fs.read(FILE))
      } catch {
        fresh = EMPTY
      }
      fresh = { ...fresh, ...folderOf(await $.session.cwd()) }
      const old = await read($, plan)
      if (JSON.stringify(old) !== JSON.stringify(fresh)) await update($, plan, () => fresh)
      // Status line fallback, for surfaces that don't place panes
      const done = fresh.steps.filter(s => s.status === 'done').length
      const now = fresh.steps.find(s => s.status === 'doing')
      $.ui.status(fresh.steps.length === 0 ? undefined : `Plan ${done}/${fresh.steps.length}${now ? ` · now: ${now.text}` : ''}`)
    }
    await refresh()
    $.clock.every(2000, refresh)

    return next(e)
  })

  on('command.run', { command: 'my-plan' }, async $ => {
    const opened = await $.ui.open({ id: PANE, title: 'My Plan' })
    if (opened.isPlaced) return { text: 'My Plan pane opened.' }
    // Not an error: the pane stays open and is drawn once a surface that
    // places panes attaches. Until then, show the plan inline.
    const p = await read($, plan)
    const lines = p.isMissing
      ? [missingLine(p)]
      : p.steps.map(s => `${'  '.repeat(s.depth)}${ICON[s.status]} ${s.text}`)
    const why = opened.reason.startsWith('no-surface')
      ? 'The pane will appear once the app attaches to this session.'
      : `The pane is waiting to be placed: ${opened.reason}`

    return { text: `${p.title}\n${lines.join('\n')}\n\n${why}` }
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text } = $.ui.resolve(e)
    const p = await read($, plan)
    const done = p.steps.filter(s => s.status === 'done').length

    return (
      <Box flexDirection="column">
        <Text bold>{p.title}</Text>
        {p.isMissing && (p.folder
          ? <Text dimColor>No {FILE} in the <Text dimColor underline>{p.folder}</Text> folder yet.</Text>
          : <Text dimColor>{missingLine(p)}</Text>)}
        {p.steps.length > 0 && <Text dimColor>{done} of {p.steps.length} done</Text>}
        {!p.isMissing && p.steps.length === 0 && <Text dimColor>No checklist items in {FILE} yet.</Text>}
        {p.steps.map(s => (
          <Text dimColor={s.status === 'done'} bold={s.status === 'doing'}>
            {'  '.repeat(s.depth)}{ICON[s.status]} {s.text}
          </Text>
        ))}
      </Box>
    )
  })
}
