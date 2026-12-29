import { WhatnotClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WhatnotClient({ apiKey });

  const categories = await client.categories({  });
  console.log("categories", categories);
  const browse = await client.browse({ category: "trading_card_games" });
  console.log("browse", browse);
