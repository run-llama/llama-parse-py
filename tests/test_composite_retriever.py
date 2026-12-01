from __future__ import annotations

import json
from typing import Any, Dict, List

import httpx
import pytest

# `lib/index` imports llama-index-core, which fails to import on Python 3.9
# with a TypeError rather than an ImportError.
try:
    from llama_index.core.schema import QueryBundle
except Exception as err:  # pragma: no cover - depends on the interpreter version
    pytest.skip(f"llama-index-core unavailable: {err}", allow_module_level=True)

from llama_cloud.types import ReRankConfigParam  # noqa: E402
from llama_cloud.lib.index.composite_retriever import LlamaCloudCompositeRetriever  # noqa: E402


def _make_transport(captured: List[Dict[str, Any]]) -> httpx.MockTransport:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/v1/projects/proj-1":
            return httpx.Response(200, json={"id": "proj-1", "name": "demo", "organization_id": "org-1"})
        if request.url.path == "/api/v1/retrievers/ret-1":
            return httpx.Response(
                200,
                json={"id": "ret-1", "project_id": "proj-1", "name": "my-ret", "pipelines": []},
            )
        if request.url.path == "/api/v1/retrievers/ret-1/retrieve":
            captured.append(json.loads(request.content))
            return httpx.Response(200, json={"nodes": [], "image_nodes": []})
        raise AssertionError(f"Unexpected request: {request.method} {request.url}")

    return httpx.MockTransport(handler)


def _make_retriever(
    captured: List[Dict[str, Any]],
    *,
    rerank_top_n: int | None = None,
    rerank_config: ReRankConfigParam | None = None,
) -> LlamaCloudCompositeRetriever:
    sync_http = httpx.Client(transport=_make_transport(captured))
    async_http = httpx.AsyncClient(transport=_make_transport(captured))
    return LlamaCloudCompositeRetriever(
        retriever_id="ret-1",
        project_id="proj-1",
        api_key="test-key",
        httpx_client=sync_http,
        async_httpx_client=async_http,
        rerank_top_n=rerank_top_n,
        rerank_config=rerank_config,
    )


def test_retrieve_without_rerank_options_omits_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured)

    nodes = retriever.retrieve("hello")

    assert nodes == []
    assert captured == [{"query": "hello"}]


async def test_aretrieve_without_rerank_options_omits_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured)

    nodes = await retriever.aretrieve("hello")

    assert nodes == []
    assert captured == [{"query": "hello"}]


def test_retrieve_with_rerank_top_n_only_builds_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured, rerank_top_n=3)

    retriever.retrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 3}}]


async def test_aretrieve_with_rerank_top_n_only_builds_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured, rerank_top_n=3)

    await retriever.aretrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 3}}]


def test_retrieve_with_rerank_config_only_preserves_top_n() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured, rerank_config=ReRankConfigParam(top_n=5, type="score"))

    retriever.retrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 5, "type": "score"}}]


async def test_aretrieve_with_rerank_config_only_preserves_top_n() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured, rerank_config=ReRankConfigParam(top_n=5, type="score"))

    await retriever.aretrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 5, "type": "score"}}]


def test_retrieve_with_both_rerank_top_n_and_config_overrides_top_n() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(
        captured,
        rerank_top_n=2,
        rerank_config=ReRankConfigParam(top_n=10, type="score"),
    )

    retriever.retrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 2, "type": "score"}}]


async def test_aretrieve_with_both_rerank_top_n_and_config_overrides_top_n() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(
        captured,
        rerank_top_n=2,
        rerank_config=ReRankConfigParam(top_n=10, type="score"),
    )

    await retriever.aretrieve("hello")

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 2, "type": "score"}}]


def test_per_call_rerank_top_n_without_init_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured)

    retriever._retrieve(QueryBundle("hello"), rerank_top_n=4)

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 4}}]


async def test_async_per_call_rerank_top_n_without_init_rerank_config() -> None:
    captured: List[Dict[str, Any]] = []
    retriever = _make_retriever(captured)

    await retriever._aretrieve(QueryBundle("hello"), rerank_top_n=4)

    assert captured == [{"query": "hello", "rerank_config": {"top_n": 4}}]
