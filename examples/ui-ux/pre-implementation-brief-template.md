# Pre-Implementation UI/UX Brief Template (Mandatory Approval Gate)

> **Rule:** Complete and get **explicit user approval** on this brief *before* writing any production frontend code.  
> **Inspired by:** `thanhaq/interface-compass-skills` (`brief-to-interface`) & `scanadi/design-skill` (`.claude/design-context.md`).

## 1. Project Intent
- **Product name:** `<Name>`
- **Core problem solved:** `<1-2 sentences>`
- **Primary business / user goal:** `<Measurable outcome>`

## 2. Target Users & Top Jobs-to-be-Done
| Persona | Primary Device | Key Job-to-be-Done | Success Signal |
| --- | --- | --- | --- |
| `<Primary User>` | Desktop / Mobile | `<Action>` | `<Fast, error-free completion>` |

## 3. Scope & Non-Functional Requirements
- **Must-have v1 features:** `<List>`
- **Out of scope (v1):** `<List>`
- **Accessibility target:** WCAG 2.2 AA (contrast ≥ 4.5:1, keyboard, `prefers-reduced-motion`)
- **Breakpoints:** 375px · 768px · 1024px · 1440px

## 4. Information Architecture (IA)
```text
/ (Landing or Overview)
├── /primary-workflow
├── /items/[id]
└── /settings
```

## 5. User Flows & Edge States
- **Happy path:** `<Step 1 -> Step 2 -> Step 3 -> Confirmation>`
- **Empty state:** `<Actionable message + primary CTA>`
- **Loading state:** `<Skeleton matching layout shape>`
- **Error state:** `<Clear cause + non-destructive retry action>`

## 6. Design Tokens Draft
- **Surfaces:** `bg`, `surface`, `surface-elevated`
- **Text:** `text-primary` (≥ 4.5:1), `text-secondary`, `text-muted`
- **Accent:** 1 intentional primary accent (60/30/10 visual weight balance)
- **Typography:** Display font + Body font + `tabular-nums` for metrics
- **Spacing scale:** 4px / 8px base grid
- **Motion mood:** Crisp & restrained (`120-240ms` micro, `220-380ms` panels)

## 7. Rejects (Anti-Slop Contract)
- No unrequested purple/neon gradients
- No Lorem Ipsum or invented stats
- No repeated identical 3-card icon grids without narrative need
- No missing `:focus-visible`, loading, empty, or error states

## 8. Approval Gate (Sign Off Before Implementation)
- [ ] User reviewed IA, flows, tokens, and wireframe/mockup
- [ ] **Open questions (`## Unresolved`) resolved:** `<List or None>`
- [ ] **Approved to start implementation:** `Pending / Approved (Date)`
