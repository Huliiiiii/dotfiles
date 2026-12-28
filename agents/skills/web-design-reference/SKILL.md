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
- Give each section one purpose and one headline. Use imagery that conveys the
  subject or its context as the main visual anchor.
- Choose typography, colors, and imagery to suit the subject and audience.
  Avoid defaulting to indigo with blurred gradient backgrounds or to cream
  with editorial serif type and muted earth tones. Use a solid fill when it
  establishes the intended hierarchy as clearly as a gradient. Define colors
  with CSS variables.
- Let layout and hierarchy explain how information relates. Group related
  elements through proximity, alignment, and typography. Use spacing or
  separate rows for fields that users scan independently. Label values
  whose meaning would otherwise be unclear.
- Do not use dots as separators between independent pieces of information,
  whether typed, generated, or drawn. Apply this rule to new and revised
  content even when other screens use dot separators. Use layout to show
  how the items relate instead of substituting another decorative character.
- Remove supporting elements whose absence leaves meaning and interaction
  intact. Keep labels and identifiers users need to navigate or refer to
  an item. Remove those that repeat a heading or add only decoration.
- Use dense, organized layouts while keeping content readable and controls
  usable. Make available actions, current state, and consequences explicit.
- Show badges when users need them to distinguish a state the product
  actually tracks. Remove badges that repeat an obvious default or imply a
  state the product does not track. Use a pulsing badge only for an ongoing
  process users need to notice.
- Use motion to show a change, maintain orientation, or direct attention to
  the next action. Remove visual effects that serve no purpose in the screen's
  task or visual hierarchy.
- Use icons from the project's icon set when they help users recognize an action,
  destination, or status. Remove emoji and icons added only to decorate control
  labels or headings.
- Design for loading time, interaction latency, and layout stability.
  Let containers or shared controls define common edges, spacing, baselines,
  and sizes for their children. Where changing numbers could shift nearby
  elements, reserve enough space for the expected range of formatted values
  to keep alignment and spacing stable.
- Use direct, respectful language. Name the action the control performs and
  explain prerequisites separately when users need help proceeding. Remove
  slogans, generic praise, and help text that repeats the label. Mention
  implementation details only when they affect a user's decision or action.
- Verify that the page loads and its content and controls remain visible
  and usable on desktop and mobile. Check that grouping, reading order,
  and the meaning of each field remain clear when text wraps or available
  space changes. Inspect the rendered interface for decorative separators
  that substitute for layout.
