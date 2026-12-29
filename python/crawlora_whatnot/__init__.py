"""Typed Whatnot client for the Crawlora hosted API."""

from .platform import WhatnotClient, AsyncWhatnotClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = WhatnotClient
AsyncClient = AsyncWhatnotClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Whatnot'
PLATFORM = 'whatnot'
CONTRACT_REVISION = 'sha256:b480700c705d04d71e861cd304cb00cd01ca6d76919d78d555bf9cb3da4cfa31'

__all__ = [
    "WhatnotClient", "AsyncWhatnotClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
