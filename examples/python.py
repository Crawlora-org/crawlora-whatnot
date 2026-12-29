import os

from crawlora_whatnot import WhatnotClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WhatnotClient(api_key=api_key) as client:
    categories = client.categories()
    print('categories', categories)
    browse = client.browse(category='trading_card_games')
    print('browse', browse)
