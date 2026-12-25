# Model roles

Skills name roles. This file gives the model for each role in each runtime.
Change this file to change the models. Do not put model names in a skill.

| Role | Work | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| coordinator | Architecture, planning, coordination, review gates | `fable` | Astra | `inherit` |
| complex | Complex technical work | `opus` | Terra | `pro` |
| standard | Standard work | `sonnet` | Sol | `flash` |
| simple | Simple, bounded work | `haiku` | Luna | `flash_lite` |

The model names are defaults. Runtime capabilities control selection.
If the runtime does not have the model for a role, report that fact and its effect.
Use the nearest available model of the same tier only after that report.
An independent reviewer can use the standard role. For a second opinion, use a model that did not do the work.
Record the selected role and model in each work order.
