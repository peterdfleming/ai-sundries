export type PlanStep = { text: string; status: 'done' | 'doing' | 'todo'; depth: number }
export type Plan = { title: string; steps: PlanStep[]; isMissing: boolean; folder?: string }

declare module 'claude-code' {
  interface PluginState {
    'my-plan': { plan: Plan }
  }
}
