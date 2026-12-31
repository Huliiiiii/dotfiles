# React and TypeScript

Read this file when the diff touches `.ts` or `.tsx` files. The repo's own `AGENTS.md` or `CLAUDE.md` comes first.

## TypeScript Boundaries (Axis 1 & 2)

- **Unsafe runtime casts**: Flag API responses, `JSON.parse`, storage, URL params, `postMessage`, or webhook payloads cast via `as SomeType` or leaking `any` instead of `unknown` + runtime validation/narrowing.
- **State & union modeling**: Flag mutually exclusive state modeled as optional-property blobs (`loading?: boolean; data?: T; error?: Error`) where a discriminated union prevents illegal states.
- **Idiomatic strictness**: Prefer `satisfies` over `as` to preserve inference; `as const` derived unions over `enum` for simple string sets; omit redundant type annotations on obvious locals; avoid `export *` barrel dumps that expose module internals.

## React State, Effects & Hydration (Axis 1 & 2)

- **`useEffect` misuse**: Flag effects used for derived render values, event-handler logic, initial state setup, prop-change resets (use `key` or restructure ownership), or data fetching owned by router/query layers.
- **State ownership**:
  - Transient item feedback (`copied`, `confirming`, `pending`) should sink into the owning item/behavior component, not lift into parent maps (`copiedById`) unless siblings truly coordinate.
  - Never mirror server/query data into local or global client stores.
  - Shareable filters, tabs, sort, and pagination belong in URL/search params, not hidden component state.
- **Hydration safety**: Flag SSR/CSR mismatches that swap an active input element after hydration, flip `key`, switch controlled/uncontrolled, or reset form focus/value/selection on mount.
- **Memoization consistency (Axis 2 vs Axis 3)**:
  - Flag unstable inline objects/arrays/callbacks in **Axis 2** only when passed to a memoized child, hot list row, or effect dependency.
  - Flag `useMemo`/`useCallback`/`memo` in **Axis 3** when there is no measured calculation cost and no concrete downstream identity consumer.

## Data Flow, Boundaries & Rendering (Axis 2)

- **TanStack Query**: Flag query keys missing query-function variables, normal and infinite queries sharing keys, overly broad `invalidateQueries()` calls, global `queryKeys.ts` instead of module-local `queryOptions` factories, or optimistic updates lacking explicit rollback/error reconciliation.
- **Module boundaries**: Shared pure UI (`components/ui`) must not import business modules, call queries/mutations, or hardcode product copy; flag deep imports into another module's internal files (`mapper`/`store`).
- **Rendering performance**: Flag unvirtualized large or streaming surfaces (long tables, feeds, logs, chat transcripts), whole-list rerenders per streaming chunk, main-thread blocking parsing/diffing, or animating layout properties (`width`/`height`/`top`/`left`) in dense UI.
