# Crawlora Whatnot API client for Java

The official Java client for Crawlora's hosted Whatnot API. It exposes 4 endpoints covering marketplace categories, live show discovery and details, and public seller profiles. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-whatnot</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-console) to get an API key.

```java
import net.crawlora.whatnot.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.categories(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Whatnot API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-whatnot/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/whatnot/browse` | `whatnot-browse` | Browse Whatnot live shows by category |
| `GET` | `/whatnot/categories` | `whatnot-categories` | Get Whatnot's category list |
| `GET` | `/whatnot/live/{id}` | `whatnot-live` | Get a Whatnot live show's current shop feed |
| `GET` | `/whatnot/seller/{username}` | `whatnot-seller` | Get a Whatnot seller profile and shows |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-whatnot)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=whatnot-java-api-docs)
