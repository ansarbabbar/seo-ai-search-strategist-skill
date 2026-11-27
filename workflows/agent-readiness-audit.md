# Agent-Ready UX Audit Workflow

1. Choose real user journeys and define safe staging/test-account preconditions.
2. Inspect initial HTML/DOM, rendered page, accessibility tree, responsive layout, and console/network errors.
3. Review semantic links/buttons, labels, roles, accessible names, control states, focus order, modal behavior, and keyboard activation.
4. Test journey-specific state: search, filters, product/variant, price, stock, cart, fees, checkout, booking, forms, confirmation, and recovery from errors.
5. Check that visual controls remain stable and are not hidden behind overlays, popups, sticky banners, or layout shifts.
6. Execute the journey in a controlled browser/agent environment and record each interaction and result.
7. Repeat across representative desktop/mobile and keyboard-only conditions. Record sample size and tool/runtime limitations.
8. Fix semantic/accessibility/UX problems before introducing experimental agent protocols.
9. Treat WebMCP or commerce-agent protocols as optional experiments, requiring compatibility and security review.
10. Report success by journey, failure points, evidence, business impact, and recommended fixes. Do not translate agent task success into ranking or citation claims.
