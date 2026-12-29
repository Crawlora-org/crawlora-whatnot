import { WhatnotClient } from "../src/index.js";

const client = new WhatnotClient({ apiKey: "test-key" });
void client.browse({"category": "sample"});
void client.request("whatnot-browse", {"category": "sample"});
const streamResponse: Promise<Response> = client.request("whatnot-browse", {"category": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("whatnot-browse", {"category": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.browse({"category": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("whatnot-browse", {"category": "sample", "country": "US", "limit": 1, "cursor": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("whatnot-browse", {"category": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("whatnot-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.browse();
