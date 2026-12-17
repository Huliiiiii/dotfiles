---
name: web-design-reference
description:
  Reference rules for frontend and web design tasks that avoid generic,
  overbuilt layouts.
---

# Web Design

Before designing for an existing project, inspect representative pages and similar components.
Match the project's structure, typography, colors, spacing, visual hierarchy, and interaction states.
Prefer existing design tokens, components, and layout patterns. Follow the same conventions in new styles unless the user requests a change, and limit that change to the agreed scope.

- Use a card only when users need the framing to understand or interact with
  an item. Group related content with spacing, typography, or dividers when
  those cues are enough. Remove nested borders and decorative tabs that mark
  no distinction. Keep cards out of hero sections.
- One job per section: Each section should have one purpose and one headline.
- Real visual anchor: Use imagery showing the product, place, atmosphere, or
  context as the main visual anchor.
- Choose typography, colors, and imagery to suit the subject and audience.
  Avoid defaulting to indigo with blurred gradient backgrounds or to cream
  with editorial serif type and muted earth tones. Use a solid fill when it
  establishes the intended hierarchy as clearly as a gradient. Define colors
  with CSS variables.
- Let layout and hierarchy explain relationships. Remove supporting elements
  whose absence leaves meaning and interaction intact. Check pill clusters,
  stat strips, icon rows, boxed promos, schedule snippets, and competing text
  blocks. Remove labels above headings that repeat the heading or add decorative
  numbering. Keep section labels and identifiers users need to navigate or refer
  to an item.
- Density: Use dense, organized layouts with readable content and usable
  controls.
- Explicitness: Make available actions, current state, and consequences
  explicit.
- Show a badge when users need to distinguish a state, such as an interrupted
  sync or a verified identity. Remove badges that repeat an obvious default or
  imply activity the product does not track. Use a pulsing badge only for an
  ongoing process users need to notice.
- Use motion to show a change, maintain orientation, or direct attention to
  the next action. Remove parallax, background glow, and animated borders when
  they serve no purpose in the screen's task or visual hierarchy.
- Use icons from the project's icon set when they help users recognize an action,
  destination, or status. Remove emoji and icons added only to decorate control
  labels or headings.
- Performance: Treat loading time, interaction latency, and layout stability as
  design requirements.
  Let containers or shared controls define common edges, spacing, baselines,
  and sizes for their children. Where changing numbers could shift nearby
  elements, reserve enough space for the expected range of formatted values
  to keep alignment and spacing stable.
- Use direct, respectful language. Name the action the control performs and
  explain prerequisites separately when users need help proceeding. Remove
  slogans, generic praise, and help text that repeats the label. Mention
  implementation details only when they affect a user's decision or action,
  such as whether a sensitive file leaves the device.
- Responsiveness: Verify that the page loads and its content and controls remain
  visible and usable on desktop and mobile.
