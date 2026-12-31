---
name: rust-conventions
description: Read this skill in full before writing, editing, or reviewing Rust code, including tests, short snippets, and suggested fixes in replies.
metadata:
  short-description: Personal Rust conventions
---

- Match the project's existing module file layout when adding or changing
  modules, following its established convention for `foo.rs` with a `foo/`
  directory or `foo/mod.rs`.
- Group declarations for modules defined in separate files (`mod name;`)
  at the start of the enclosing module, after its inner attributes and
  module documentation and before imports. Keep each declaration's
  documentation and attributes with it.
  Place inline modules (`mod name { ... }`) according to their contents.
- Within a module, keep each type definition adjacent to its directly related
  `impl` blocks. When several types share a file, organize them as repeated
  `type -> corresponding impls` groups.
- When constructing a collection by independently transforming each input,
  prefer `map` and `collect`, including for fallible conversions.
  Use `for` to perform an action for each item.
  Use `while` when a condition controls repetition and `while let` when each
  iteration depends on matching the next value.
  Use `loop` when the natural exit is inside the body or the loop runs indefinitely.
  Prefer `for x in xs` / `for x in &xs` / `for x in &mut xs`; only call
  `into_iter()` / `iter()` / `iter_mut()` when you need to pass or compose an
  iterator value.
- Use `if` for conditional actions. When constructing an `Option`, use
  `bool::then` or `bool::then_some` only if a positive condition directly states
  when the value is present. If expressing that condition requires negation,
  use `if ... else` with the original condition and put `None` first.
  Choose `then` when the value must be evaluated only if the condition is true.
  `then_some` evaluates its argument regardless of the condition.
- Use `match` to distinguish cases by pattern. When the arms' patterns match
  the same set of values and only their guards decide which action to take,
  combine them into one arm, regardless of which values the patterns bind or ignore.
  Inside the arm, use `if` for a conditional action and `if ... else` for
  alternatives. Keep a guard when its failure must let `match` try a different
  case.
- Handle cases that skip an item or leave a function with `continue` or
  `return` before the main work. Use `let ... else` when that work needs the
  matched value. When choosing between two final results, prefer `if ... else`.
- When mutation is needed only to construct a value, confine it to a
  block expression and bind the result immutably with `let x = { ... };`.
  Keep construction-only temporary bindings inside the block.
  When a guard must be released early, use an inner scope or `drop(guard)`.
- Use shadowing for successive transformations of the same value or to make a
  binding immutable; use distinct names when both values are needed. Shadowing
  creates a new binding; the old value's drop timing follows ownership and drop
  scopes.
- Use `std::io::Error` only for actual I/O errors; model application and domain
  errors according to their domain semantics. Use opaque errors with context
  when production callers only propagate or display the cause. Provide specific
  types or fields when callers need distinct handling or structured diagnostics.
- In a rustdoc `# Errors` section, use `Returns an error if ...` for a single
  condition. For multiple independent conditions, use `Returns an error if:`
  followed by a bulleted list with one condition per item.
- In `Option::expect` and `Result::expect` messages, state the condition or
  invariant that should hold at the call site and explain why it implies `Some`
  or `Ok`.
- When callers would otherwise need to maintain a value's validity or track
  which operations its current state permits, prefer encoding those
  constraints in types.
- Prefer borrowing when the callee can use a reference. Choose `as_str()`,
  `as_ref()`, or `as_deref()` to obtain the reference type required by the
  callee.
- For closures and `async` blocks, rely on capture inference, including inferred
  by-value capture; add `move` only when forcing by-value capture is necessary
  to satisfy ownership or lifetime requirements.
