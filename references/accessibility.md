# Accessibility Audit

Audit against WCAG 2.2 AA where applicable. Accessibility is a launch gate for public-facing interfaces, not a polish item.

## Keyboard and focus

- Every interactive element is reachable and operable by keyboard, in a logical order.
- Visible focus indicator on all focusable elements; no focus traps except modals, which trap and restore correctly.
- Skip links or landmarks let keyboard/screen-reader users bypass repeated navigation.

## Screen readers and semantics

- Semantic HTML first (headings in order, landmarks, lists, buttons vs divs).
- All icon-only controls have accessible names; all form inputs have associated labels and described errors.
- Dynamic changes (toasts, validation, async results) are announced via appropriate live regions.
- Images carry meaningful alt text or are marked decorative.

## Visual

- Text contrast meets AA ratios (4.5:1 normal text, 3:1 large text/UI components) in every theme.
- Information is never conveyed by colour alone; status uses icons/text as well.
- Text resizes to 200% without loss of content or horizontal scrolling at 320px width.
- Motion respects `prefers-reduced-motion`; no content flashes more than three times per second.

## Forms and errors

- Errors are in text, associated with fields, and announced; required fields are indicated in text, not colour alone.
- Instructions, hints and format requirements appear before the field where needed.
- Autocomplete attributes for personal data fields where applicable.

## Verification

- Run automated checks (for example axe-core via the registry) and record results — automated tools catch only part of WCAG, so also do manual keyboard and screen-reader passes on critical journeys (signup, checkout, core task completion).
- Report untested assistive-technology combinations honestly.
