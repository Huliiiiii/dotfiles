---
name: typescript-forbidden-patterns
description:
  Enforce repository-specific forbidden patterns and required replacements when
  writing or changing TypeScript/TSX code, or when performing a TypeScript/TSX
  code review.
---

# TypeScript Forbidden Patterns

- [Unknown Boundary Values](patterns/unknown-boundary-values.md): Applies when
  code receives `unknown` from an external or dynamic boundary.
- [Unknown-Valued Records](patterns/unknown-valued-records.md): Applies to
  unknown-valued records and equivalent index signatures in any type position.
- **Redundant Function Closures**: Pass an existing function directly when a
  wrapper only calls it and removing the wrapper preserves its `this` binding
  and reactive behavior.
