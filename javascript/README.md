# @crawlora-org/whatnot — Whatnot API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Whatnot API.
It exposes 4 API endpoints for marketplace categories, live show discovery and details, and public seller profiles through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-homepage). It does not run a browser or scrape Whatnot locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Whatnot or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-pricing)

## Install

```sh
npm install @crawlora-org/whatnot
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { WhatnotClient } from "@crawlora-org/whatnot";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WhatnotClient({ apiKey });
const result1 = await client.categories({});
console.log(result1);
const result2 = await client.browse({ category: "trading_card_games" });
console.log(result2);
```

The client also exports `Client` as an alias for `WhatnotClient`. Operation
methods are available directly in camelCase and through the `whatnot`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Whatnot API endpoints

This package exposes each route below as a direct method and through the `whatnot` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/whatnot/browse` | `whatnot-browse` | Browse Whatnot live shows by category |
| `GET` | `/whatnot/categories` | `whatnot-categories` | Get Whatnot's category list |
| `GET` | `/whatnot/live/{id}` | `whatnot-live` | Get a Whatnot live show's current shop feed |
| `GET` | `/whatnot/seller/{username}` | `whatnot-seller` | Get a Whatnot seller profile and shows |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
