# Whatnot API endpoint reference and client usage

This reference lists all 4 public Whatnot API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/whatnot`, `crawlora-whatnot`, and `crawlora-whatnot` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Whatnot locally; Crawlora is independent from and not endorsed by Whatnot or its owners.

The package tracks the public API contract revision `sha256:b480700c705d04d71e861cd304cb00cd01ca6d76919d78d555bf9cb3da4cfa31` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `whatnot`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `whatnot.browse` | `GET /whatnot/browse` | `category` (query, required), `country` (query, optional; values: `US`, `GB`, `CA`, `AU`, `DE`, `FR`, `NL`, `AT`, `JP`, `BE`), `limit` (query, optional), `cursor` (query, optional) | Browse Whatnot live shows by category |
| `categories` | `categories` | `whatnot.categories` | `GET /whatnot/categories` | — | Get Whatnot's category list |
| `live` | `live` | `whatnot.live` | `GET /whatnot/live/{id}` | `id` (path, required), `cursor` (query, optional) | Get a Whatnot live show's current shop feed |
| `seller` | `seller` | `whatnot.seller` | `GET /whatnot/seller/{username}` | `username` (path, required), `cursor` (query, optional) | Get a Whatnot seller profile and shows |

## Client forms

- JavaScript: import `WhatnotClient` (also exported as `Client`) from `@crawlora-org/whatnot`; use `new WhatnotClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `WhatnotClient` (also exported as `Client`) from `crawlora_whatnot`; use `with WhatnotClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncWhatnotClient`, used with `async with` and `await`.
- Rust: add `crawlora-whatnot` with Cargo; import `Client` and the generated operation parameter struct, then call `client.whatnot.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
