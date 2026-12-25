import { expect, mock, test } from 'claude-code/testing'

const PANE = {
  plugin: 'my-plan',
  component: 'Pane',
  requestId: 'my-plan',
  props: {
    title: 'My Plan',
    isFocused: false,
    bodyColumns: 40,
    placement: 'dock',
    scroll: { offset: 0, bodyRows: 20 },
    view: {},
  },
} as const

const PLAN = `# Ship the new signup flow

- [x] Find where people drop off
- [x] Interview five new users
- [x] Sketch the new flow
- [~] Build the prototype
  - [x] Email step
  - [~] Team invite step
  - [ ] Error messages
- [ ] Test it with five users
- [ ] Add analytics
- [ ] Release to 10% of signups
`

// Stands in for the engine. `file` is what PLAN.md holds; undefined means no file.
const setup = (on: any, file: () => string | undefined) => {
  const clock = mock.clock(on)
  const seen = { status: undefined as string | undefined, clock }
  on('command.register', () => ({ value: { command: 'my-plan' } }))
  on('session.start', (_: any, e: any) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/home/me/signup' }))
  on('fs.read', () => {
    const text = file()
    if (text === undefined) throw new Error('no such file')
    return { value: text }
  })
  on('ui.status', (_: any, e: any) => {
    seen.status = e.text
    return { value: undefined }
  })
  return seen
}
const start = { cwd: '/home/me/signup', surface: 'desktop', isInteractive: true } as const

test('the pane shows the steps in PLAN.md', async ($, on) => {
  setup(on, () => PLAN)
  await $.session.start(start)

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /signup flow/ }))?.text).toBe('Ship the new signup flow')
    expect((await ui.find({ type: 'Text', text: /of 10 done/ }))?.text).toBe('4 of 10 done')
    expect((await ui.find({ type: 'Text', text: /Build the prototype/ }))?.text).toBe('⏳ Build the prototype')
    expect((await ui.find({ type: 'Text', text: /Error messages/ }))?.text).toBe('  ⬜ Error messages')
    await ui.unmount()
  }
})

test('a folder with no PLAN.md says so', async ($, on) => {
  setup(on, () => undefined)
  await $.session.start(start)
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  expect((await ui.find({ type: 'Text', text: /No PLAN\.md/ }))?.text).toBe('No PLAN.md in the signup folder yet.')
  await ui.unmount()
})

test('a PLAN.md with no checklist says so', async ($, on) => {
  setup(on, () => '# Ideas\n\nJust notes.\n')
  await $.session.start(start)
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  expect((await ui.find({ type: 'Text', text: /No checklist/ }))?.text).toBe('No checklist items in PLAN.md yet.')
  await ui.unmount()
})

test('the pane and status line update when the file changes', async ($, on) => {
  let text: string | undefined = PLAN
  const seen = setup(on, () => text)
  await $.session.start(start)
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  expect(seen.status).toBe('Plan 4/10 · now: Build the prototype')

  text = PLAN.replace('[~] Team', '[x] Team').replace('[ ] Error', '[~] Error')
  await seen.clock.advance(2000)
  expect((await ui.find({ type: 'Text', text: /of 10 done/ }))?.text).toBe('5 of 10 done')
  expect(seen.status).toBe('Plan 5/10 · now: Build the prototype')

  text = undefined
  await seen.clock.advance(2000)
  expect(seen.status).toBe(undefined)
  await ui.unmount()
})

test('/my-plan prints the plan where there is no pane', async ($, on) => {
  setup(on, () => PLAN)
  on('ui.open', () => ({ value: { isPlaced: false, reason: 'no-surface' } }))
  await $.session.start(start)
  const out: any = await $.command.run({ command: 'my-plan', args: '' } as any)
  expect(out.text.includes('⏳ Build the prototype')).toBe(true)
})
