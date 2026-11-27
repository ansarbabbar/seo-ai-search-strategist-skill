# Agent-Ready UX and Machine-Readable Task Flows

## Purpose

Agent readiness concerns whether a browser-based agent can understand and complete a real user task on the website. It is separate from indexing, search rankings, and AI citations. Use the same quality principles that help people: accessible semantics, clear state, reliable feedback, and predictable flows.

## How browser agents may inspect a site

Depending on the tool and runtime, an agent may use rendered screenshots, raw HTML/DOM, and the browser accessibility tree. These representations can disagree. Test more than one representation for critical journeys.

## Audit checklist

### Structure and semantics
- Use real `<a>` elements for navigation and `<button>` elements for actions.
- Give controls accessible names and correct roles/states; connect `<label for>` with form inputs.
- Avoid clickable `<div>`/`span` elements unless their role, keyboard interaction, focus behavior, and state are implemented correctly.
- Keep product, variant, price, stock, shipping, and CTA relationships within a clear DOM structure.
- Prefer stable IDs and predictable form field names where appropriate.

### Visual and interaction stability
- Keep important controls in consistent positions across relevant templates.
- Avoid invisible overlays, deceptive click targets, or content that intercepts clicks.
- Make essential actions visibly available and provide clear hover, focus, disabled, loading, success, and error states.
- Avoid layout shifts or animations that obscure essential control locations during a task.
- Ensure critical controls are visible and have usable hit areas across desktop and mobile.

### Forms and transactions
- Provide explicit labels, required/optional states, validation messages, and field-level error associations.
- Preserve entered data after recoverable validation errors.
- Provide clear cart/booking/submission confirmation and a stable next action.
- Make totals, fees, delivery, availability, and policy terms visible before confirmation.
- Do not auto-submit a transaction or make a destructive action without a clear user confirmation.

### Accessibility and keyboard behavior
- Inspect the accessibility tree for correct names, roles, values, expanded/selected/disabled states.
- Verify tab order, visible focus, keyboard activation, dialog focus trap/return, and escape behavior.
- Avoid using color alone to indicate state.
- Ensure error messages and dynamic updates are announced appropriately.

## Test protocol

For each important journey (search, product selection, filter, add-to-cart, checkout, booking, contact, account sign-in where in scope):
1. Define goal, start URL, preconditions, expected result, and prohibited side effects.
2. Capture the initial rendered page, DOM structure, and accessibility tree.
3. Execute the journey with a browser/agent test in staging or a safe test account.
4. Record each action, observed element role/name/state, state transition, validation error, and final outcome.
5. Repeat with keyboard-only interaction and a mobile viewport.
6. Check for blocked requests, timing races, inconsistent product context, hidden controls, and misleading confirmations.
7. Record success/failure by journey and test condition. Do not generalize from a single test run.

## Emerging protocols

WebMCP and commerce-agent protocols are evolving. Treat experimental APIs and origin trials as optional experiments, not baseline SEO requirements. Only implement them when there is a clear user journey, compatibility plan, security review, and measurable business case.
