# Crawlora Whatnot JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `4`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| whatnot | `whatnot.browse` | `whatnot-browse` | `GET /whatnot/browse` | `category` (query string required)<br>`country` (query "US" \| "GB" \| "CA" \| "AU" \| "DE" \| "FR" \| "NL" \| "AT" \| "JP" \| "BE")<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `WhatnotBrowseResponse` |  |
| whatnot | `whatnot.categories` | `whatnot-categories` | `GET /whatnot/categories` | none | `ApiKeyAuth` | `WhatnotCategoriesResponse` |  |
| whatnot | `whatnot.live` | `whatnot-live` | `GET /whatnot/live/{id}` | `id` (path string required)<br>`cursor` (query string) | `ApiKeyAuth` | `WhatnotLiveResponse` |  |
| whatnot | `whatnot.seller` | `whatnot-seller` | `GET /whatnot/seller/{username}` | `username` (path string required)<br>`cursor` (query string) | `ApiKeyAuth` | `WhatnotSellerResponse` |  |
