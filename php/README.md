# Crawlora Whatnot API client for PHP (`crawlora/whatnot`)

This PHP package calls Crawlora's hosted Whatnot API at `https://api.crawlora.net/api/v1`. It exposes 4 endpoints covering marketplace categories, live show discovery and details, and public seller profiles. It does not call or scrape Whatnot directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-pricing)

## Install

```sh
composer require crawlora/whatnot
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Whatnot\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("whatnot-categories", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 4 API operations.

## Supported Whatnot API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/whatnot/browse` | `whatnot-browse` | Browse Whatnot live shows by category |
| `GET` | `/whatnot/categories` | `whatnot-categories` | Get Whatnot's category list |
| `GET` | `/whatnot/live/{id}` | `whatnot-live` | Get a Whatnot live show's current shop feed |
| `GET` | `/whatnot/seller/{username}` | `whatnot-seller` | Get a Whatnot seller profile and shows |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-whatnot). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/docs/usage.md).
