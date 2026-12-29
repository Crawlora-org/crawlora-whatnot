import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class WhatnotClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-whatnot-js/0.1.0" });
    this["browse"] = (...args) => this.request("whatnot-browse", ...args);
    this["categories"] = (...args) => this.request("whatnot-categories", ...args);
    this["live"] = (...args) => this.request("whatnot-live", ...args);
    this["seller"] = (...args) => this.request("whatnot-seller", ...args);
  }
}

export { WhatnotClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default WhatnotClient;
