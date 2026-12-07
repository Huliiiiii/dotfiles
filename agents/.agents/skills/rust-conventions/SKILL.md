---
name: rust-conventions
description:
  Apply personal Rust conventions when writing or reviewing Rust code.
metadata:
  short-description: Personal Rust conventions
---

- Match the project's existing module file layout when adding or changing
  modules, following its established convention for `foo.rs` with a `foo/`
  directory or `foo/mod.rs`.
- Within a module, keep each type definition adjacent to its directly related
  `impl` blocks. When several types share a file, organize them as repeated
  `type -> corresponding impls` groups.
- Use `for` to traverse an iterable, `while` when a condition controls repetition,
  and `while let` when each iteration depends on matching the next value. Use
  `loop` when the natural exit is inside the body or the loop runs indefinitely.
  Prefer `for x in xs` / `for x in &xs` / `for x in &mut xs`; only call
  `into_iter()` / `iter()` / `iter_mut()` when you need to pass or compose an
  iterator value.
- Use `if` for conditional actions. Reserve `bool::then` and `bool::then_some`
  for cases where the caller needs an optional value. For a negated condition
  such as `(!confirmed).then(...)`, always use an explicit `if`/`else` that
  shows which branch returns `Some` and which returns `None`.
  `then_some(value)` evaluates its argument even when the condition is false;
  use `then(|| compute())` for lazy evaluation.
- Handle cases that skip an item or leave a function with `continue` or
  `return` before the main work. Use `let ... else` when that work needs the
  matched value. When choosing between two final results, prefer `if ... else`.
- Use `let x = { ... };` to scope construction-only temporary bindings. When a
  guard must be released early, use an inner scope or `drop(guard)`.
- Use shadowing for successive transformations of the same value or to make a
  binding immutable; use distinct names when both values are needed. Shadowing
  creates a new binding; the old value's drop timing follows ownership and drop
  scopes.
- Use `std::io::Error` only for actual I/O errors; model application and domain
  errors according to their domain semantics. Use opaque errors with context
  when production callers only propagate or display the cause. Provide specific
  types or fields when callers need distinct handling or structured diagnostics.
- In `Option::expect` and `Result::expect`, state the condition or invariant
  that should hold at the call site and explains why the value should be `Some`
  or `Ok`, for example, `.expect("each registered route should have a handler")`.
- When appropriate, encode domain invariants and execution semantics into types
  (e.g., via newtypes or typestate).
- Prefer borrowing when the callee can use a reference. Choose `as_str()`,
  `as_ref()`, or `as_deref()` to obtain the reference type required by the
  callee.
- Prefer destructuring function and closure parameters when the body uses their
  components and does not need the value as a whole.
- For closures and `async` blocks, rely on capture inference, including inferred
  by-value capture; add `move` only when forcing by-value capture is necessary
  to satisfy ownership or lifetime requirements.
