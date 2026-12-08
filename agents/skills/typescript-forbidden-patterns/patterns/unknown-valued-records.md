# Unknown-Valued Records

Prohibit `Record<string, unknown>`, `Record<PropertyKey, unknown>`, and
equivalent unknown-valued index signatures in every type position.

- Model an object with known properties as a concrete type and parse external
  input into that type.
- Model a genuinely open-ended dictionary with a concrete value type. Parse its
  keys and values with the project's schema parser.
- Use the project's recursive JSON value type when the contract is arbitrary
  JSON.
