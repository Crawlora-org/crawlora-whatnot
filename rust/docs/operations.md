# Crawlora Whatnot Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `4`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| whatnot | `whatnot.browse` | `whatnot-browse` | `GET /whatnot/browse` | `category` (query String required)<br>`country` (query String enum{US, GB, CA, AU, DE, FR, NL, AT, JP, BE})<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `WhatnotBrowseResponse` |  |
| whatnot | `whatnot.categories` | `whatnot-categories` | `GET /whatnot/categories` | none | `ApiKeyAuth` | `WhatnotCategoriesResponse` |  |
| whatnot | `whatnot.live` | `whatnot-live` | `GET /whatnot/live/{id}` | `id` (path String required)<br>`cursor` (query String) | `ApiKeyAuth` | `WhatnotLiveResponse` |  |
| whatnot | `whatnot.seller` | `whatnot-seller` | `GET /whatnot/seller/{username}` | `username` (path String required)<br>`cursor` (query String) | `ApiKeyAuth` | `WhatnotSellerResponse` |  |
