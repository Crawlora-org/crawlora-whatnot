from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelWhatnotSellerResponseDoc = TypedDict('ModelWhatnotSellerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWhatnotSellerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWhatnotSellerResponse = TypedDict('ModelWhatnotSellerResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'profile': NotRequired[ModelWhatnotSellerProfile],
    'shows': NotRequired[list[ModelWhatnotLiveShow]],
    'total_count': NotRequired[int],
}, total=False)

ModelWhatnotLiveShow = TypedDict('ModelWhatnotLiveShow', {
    'categories': NotRequired[list[str]],
    'country': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'seller_username': NotRequired[str],
    'start_time_ms': NotRequired[int],
    'status': NotRequired[Literal['PLAYING', 'CREATED']],
    'tags': NotRequired[list[str]],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'viewer_count': NotRequired[int],
}, total=False)

ModelWhatnotSellerProfile = TypedDict('ModelWhatnotSellerProfile', {
    'average_ship_days': NotRequired[int],
    'bio': NotRequired[str],
    'display_name': NotRequired[str],
    'follower_count': NotRequired[int],
    'following_count': NotRequired[int],
    'is_live': NotRequired[bool],
    'is_premier_shop': NotRequired[bool],
    'is_verified_seller': NotRequired[bool],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'sold_count': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelWhatnotLiveResponseDoc = TypedDict('ModelWhatnotLiveResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWhatnotLiveResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWhatnotLiveResponse = TypedDict('ModelWhatnotLiveResponse', {
    'breaks': NotRequired[list[ModelWhatnotLiveBreak]],
    'breaks_total': NotRequired[int],
    'country': NotRequired[str],
    'currency': NotRequired[str],
    'has_more': NotRequired[bool],
    'id': NotRequired[str],
    'next_cursor': NotRequired[str],
    'products': NotRequired[list[ModelWhatnotLiveProduct]],
    'seller_username': NotRequired[str],
    'start_time_ms': NotRequired[int],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'viewer_count': NotRequired[int],
}, total=False)

ModelWhatnotLiveProduct = TypedDict('ModelWhatnotLiveProduct', {
    'currency': NotRequired[str],
    'current_bid_cents': NotRequired[int],
    'current_bid_count': NotRequired[int],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'price_cents': NotRequired[int],
    'quantity': NotRequired[int],
    'seller': NotRequired[ModelWhatnotLiveSeller],
    'status': NotRequired[Literal['active', 'created', 'running']],
    'title': NotRequired[str],
    'transaction_type': NotRequired[Literal['AUCTION', 'GIVEAWAY', 'BUY_IT_NOW']],
}, total=False)

ModelWhatnotLiveSeller = TypedDict('ModelWhatnotLiveSeller', {
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelWhatnotLiveBreak = TypedDict('ModelWhatnotLiveBreak', {
    'currency': NotRequired[str],
    'format': NotRequired[str],
    'id': NotRequired[str],
    'listing_id': NotRequired[str],
    'price_cents': NotRequired[int],
    'sold_spots': NotRequired[int],
    'spot_type': NotRequired[str],
    'spots': NotRequired[list[ModelWhatnotBreakSpot]],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'total_spots': NotRequired[int],
    'transaction_type': NotRequired[str],
}, total=False)

ModelWhatnotBreakSpot = TypedDict('ModelWhatnotBreakSpot', {
    'currency': NotRequired[str],
    'id': NotRequired[str],
    'listing_id': NotRequired[str],
    'listing_status': NotRequired[str],
    'price_cents': NotRequired[int],
    'status': NotRequired[Literal['ACTIVE', 'SOLD']],
    'title': NotRequired[str],
    'transaction_type': NotRequired[Literal['AUCTION', 'BUY_IT_NOW']],
}, total=False)

ModelWhatnotCategoriesResponseDoc = TypedDict('ModelWhatnotCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWhatnotCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWhatnotCategoriesResponse = TypedDict('ModelWhatnotCategoriesResponse', {
    'categories': NotRequired[list[ModelWhatnotCategory]],
}, total=False)

ModelWhatnotCategory = TypedDict('ModelWhatnotCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelWhatnotBrowseResponseDoc = TypedDict('ModelWhatnotBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWhatnotBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWhatnotBrowseResponse = TypedDict('ModelWhatnotBrowseResponse', {
    'category': NotRequired[str],
    'country': NotRequired[str],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'shows': NotRequired[list[ModelWhatnotLiveShow]],
}, total=False)

WhatnotBrowseResponse = ModelWhatnotBrowseResponseDoc
WhatnotBrowseParams = TypedDict('WhatnotBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'country': NotRequired[Literal['US', 'GB', 'CA', 'AU', 'DE', 'FR', 'NL', 'AT', 'JP', 'BE']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

WhatnotCategoriesResponse = ModelWhatnotCategoriesResponseDoc
WhatnotCategoriesParams = TypedDict('WhatnotCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WhatnotLiveResponse = ModelWhatnotLiveResponseDoc
WhatnotLiveParams = TypedDict('WhatnotLiveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotSellerResponse = ModelWhatnotSellerResponseDoc
WhatnotSellerParams = TypedDict('WhatnotSellerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

class WhatnotGroup:
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseDefaultParams]) -> WhatnotBrowseResponse: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesDefaultParams]) -> WhatnotCategoriesResponse: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveStreamParams]) -> BinaryIO: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveTextResponseParams]) -> str: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveDefaultParams]) -> WhatnotLiveResponse: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerDefaultParams]) -> WhatnotSellerResponse: ...

OperationId = Literal[
    'whatnot-browse',
    'whatnot-categories',
    'whatnot-live',
    'whatnot-seller',
]

class CrawloraClient:
    whatnot: WhatnotGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['whatnot-browse'],
        params: WhatnotBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['whatnot-categories'],
        params: WhatnotCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['whatnot-live'],
        params: WhatnotLiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotLiveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['whatnot-seller'],
        params: WhatnotSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotSellerResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['whatnot-browse'],
        params: WhatnotBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['whatnot-categories'],
        params: WhatnotCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['whatnot-live'],
        params: WhatnotLiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotLiveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['whatnot-seller'],
        params: WhatnotSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WhatnotSellerResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class WhatnotClient(CrawloraClient):
    def __enter__(self) -> WhatnotClient: ...
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[WhatnotBrowseDefaultParams]) -> WhatnotBrowseResponse: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[WhatnotCategoriesDefaultParams]) -> WhatnotCategoriesResponse: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveStreamParams]) -> BinaryIO: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveTextResponseParams]) -> str: ...
    @overload
    def live(self, **params: Unpack[WhatnotLiveDefaultParams]) -> WhatnotLiveResponse: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[WhatnotSellerDefaultParams]) -> WhatnotSellerResponse: ...

class AsyncWhatnotClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncWhatnotClient: ...
    whatnot: _AsyncWhatnotGroup
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseDefaultParams]) -> WhatnotBrowseResponse: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesDefaultParams]) -> WhatnotCategoriesResponse: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveStreamParams]) -> BinaryIO: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveTextResponseParams]) -> str: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveDefaultParams]) -> WhatnotLiveResponse: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerDefaultParams]) -> WhatnotSellerResponse: ...

class _AsyncWhatnotGroup:
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[WhatnotBrowseDefaultParams]) -> WhatnotBrowseResponse: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[WhatnotCategoriesDefaultParams]) -> WhatnotCategoriesResponse: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveStreamParams]) -> BinaryIO: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveTextResponseParams]) -> str: ...
    @overload
    async def live(self, **params: Unpack[WhatnotLiveDefaultParams]) -> WhatnotLiveResponse: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[WhatnotSellerDefaultParams]) -> WhatnotSellerResponse: ...

WhatnotBrowseDefaultParams = TypedDict('WhatnotBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'country': NotRequired[Literal['US', 'GB', 'CA', 'AU', 'DE', 'FR', 'NL', 'AT', 'JP', 'BE']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

WhatnotBrowseTextResponseParams = TypedDict('WhatnotBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'country': NotRequired[Literal['US', 'GB', 'CA', 'AU', 'DE', 'FR', 'NL', 'AT', 'JP', 'BE']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

WhatnotBrowseStreamParams = TypedDict('WhatnotBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'country': NotRequired[Literal['US', 'GB', 'CA', 'AU', 'DE', 'FR', 'NL', 'AT', 'JP', 'BE']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

WhatnotCategoriesDefaultParams = TypedDict('WhatnotCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WhatnotCategoriesTextResponseParams = TypedDict('WhatnotCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WhatnotCategoriesStreamParams = TypedDict('WhatnotCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WhatnotLiveDefaultParams = TypedDict('WhatnotLiveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotLiveTextResponseParams = TypedDict('WhatnotLiveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotLiveStreamParams = TypedDict('WhatnotLiveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotSellerDefaultParams = TypedDict('WhatnotSellerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotSellerTextResponseParams = TypedDict('WhatnotSellerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

WhatnotSellerStreamParams = TypedDict('WhatnotSellerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)
