# Whatnot clients for Crawlora

Official Crawlora client packages for the hosted Whatnot API. Access 4 API endpoints covering marketplace categories, live show discovery and details, and public seller profiles from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Whatnot locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Whatnot or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/whatnot`](javascript/README.md)
- Python: [`crawlora-whatnot`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-whatnot`](go.mod)
- Ruby: [`crawlora-whatnot`](ruby/README.md)
- Java: [`net.crawlora:crawlora-whatnot:0.1.0`](java/README.md)
- PHP: [`crawlora/whatnot`](php/README.md)
- Rust: [`crawlora-whatnot`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 4 selected public Whatnot API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/whatnot/browse` | `whatnot-browse` | Browse Whatnot live shows by category |
| `GET` | `/whatnot/categories` | `whatnot-categories` | Get Whatnot's category list |
| `GET` | `/whatnot/live/{id}` | `whatnot-live` | Get a Whatnot live show's current shop feed |
| `GET` | `/whatnot/seller/{username}` | `whatnot-seller` | Get a Whatnot seller profile and shows |

## License

MIT. See [LICENSE](LICENSE).
