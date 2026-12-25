# The upload branch of parsing.create builds its multipart configuration from every create field.

from __future__ import annotations

import os
import re
import json
import inspect
from typing import Any

import httpx
import pytest
from respx import MockRouter

from llama_cloud import LlamaCloud, AsyncLlamaCloud
from llama_cloud.resources.parsing import _UPLOAD_CONFIGURATION_FIELDS, ParsingResource, AsyncParsingResource

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")
api_key = "My API Key"
JOB = {"id": "pjb-1", "project_id": "prj-1", "status": "PENDING"}
FIELDS: dict[str, Any] = {
    "configuration_id": "cfg-1",
    "user_metadata": {"batch": "q3"},
    "webhook_configuration_ids": ["wh-1"],
}


def configuration_of(request: httpx.Request) -> Any:
    """The JSON in a multipart request's `configuration` part."""
    match = re.search(rb'name="configuration"\r\n\r\n(.*?)\r\n--', request.content, re.S)
    assert match is not None
    return json.loads(match.group(1))


@pytest.mark.respx(base_url=base_url)
def test_an_upload_sends_every_given_create_field(respx_mock: MockRouter) -> None:
    route = respx_mock.post("/api/v2/parse/upload").mock(return_value=httpx.Response(200, json=JOB))
    client = LlamaCloud(base_url=base_url, api_key=api_key)

    client.parsing.create(tier="fast", version="latest", upload_file=("doc.pdf", b"%PDF-1.4"), **FIELDS)

    assert configuration_of(route.calls.last.request) == {"tier": "fast", "version": "latest", **FIELDS}


@pytest.mark.respx(base_url=base_url)
async def test_an_async_upload_sends_every_given_create_field(respx_mock: MockRouter) -> None:
    route = respx_mock.post("/api/v2/parse/upload").mock(return_value=httpx.Response(200, json=JOB))
    client = AsyncLlamaCloud(base_url=base_url, api_key=api_key)

    await client.parsing.create(tier="fast", version="latest", upload_file=("doc.pdf", b"%PDF-1.4"), **FIELDS)

    assert configuration_of(route.calls.last.request) == {"tier": "fast", "version": "latest", **FIELDS}


def test_parse_passes_the_saved_configuration_tags_and_webhooks_to_create(monkeypatch: pytest.MonkeyPatch) -> None:
    client = LlamaCloud(base_url=base_url, api_key=api_key)
    forwarded: dict[str, Any] = {}

    def create(**kwargs: Any) -> Any:
        forwarded.update(kwargs)
        raise RuntimeError("stop after create")

    monkeypatch.setattr(client.parsing, "create", create)

    with pytest.raises(RuntimeError, match="stop after create"):
        client.parsing.parse(tier="fast", version="latest", file_id="file-1", expand=["text"], **FIELDS)

    assert {key: forwarded[key] for key in FIELDS} == FIELDS


@pytest.mark.parametrize("resource", [ParsingResource, AsyncParsingResource])
def test_create_takes_every_field_the_upload_configuration_reads(
    resource: type[ParsingResource] | type[AsyncParsingResource],
) -> None:
    """A field the generated params gain must also be a create() argument, or uploads can't send it."""
    assert _UPLOAD_CONFIGURATION_FIELDS <= set(inspect.signature(resource.create).parameters)
