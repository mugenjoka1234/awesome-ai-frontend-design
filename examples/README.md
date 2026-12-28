# Examples

One use case, built several ways, so the comparison is about the approach rather than the content.

**The brief:** "Plan a 3-day Lisbon trip under €900 — flights, hotel, day plan — and let me approve the booking." It exercises comparison, forms, a budget, a map/chart moment and an approval surface, which is most of what generative UI has to handle.

| # | Approach | What it proves | Status |
|---|---|---|---|
| 1 | Fixed UI + chat sidebar | The quality ceiling, and what it costs to build by hand | Planned |
| 2 | A2UI, small custom catalog, message inspector | Brand, trust and portability; same payload, two themes | Planned (builds on an earlier dashboard A2UI prototype) |
| 3 | CopilotKit / AG-UI controlled components | Shared state (budget slider updates the agent) and approval pauses | Planned |
| 4 | MCP Apps widget in a mock host | Bespoke freedom vs host chrome and accessibility cost | Planned |
| 5 | Model-generated code, undirected vs `DESIGN.md`-directed | Convergence, and what direction actually changes | Planned |
| 6 | json-render | Framework vs protocol, against the A2UI version | Planned |

Rules for every example: same data, same tasks, scored with the [rubric](../docs/rubric.md), prompts/catalogs/payloads published. The inspector view — what the agent actually sent — is part of the exhibit, not a debug extra.
