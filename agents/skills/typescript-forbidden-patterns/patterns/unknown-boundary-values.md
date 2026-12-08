# Unknown Boundary Values

Parse every `unknown` boundary value with the project's existing schema parser
before reading its properties, then carry the parser's returned data or output
through the typed code path.

Do not prove a domain type with a hand-written type predicate over `unknown`. If
the project has no schema parser, preserve `unknown` and request authorization
before adding one.
