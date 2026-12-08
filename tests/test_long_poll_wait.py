from __future__ import annotations

import os
from typing import Any, Dict, List, cast

import httpx
import pytest
from respx import MockRouter

import llama_cloud._polling as polling
from llama_cloud import LlamaCloud, AsyncLlamaCloud
from llama_cloud._polling import PollingError, PollingTimeoutError

BASE_URL = "http://test.invalid"
JOB_ID = "pjb-test"
COMPLETION = f"/api/v2/parse/{JOB_ID}/completion"
JOB = f"/api/v2/parse/{JOB_ID}"


def _body(status: str, **extra: Any) -> Dict[str, Any]:
    job = {"id": JOB_ID, "project_id": "prj-test", "status": status, "error_message": extra.pop("error", None)}
    return {"job": job, **extra}


def _answers(*bodies: Dict[str, Any]) -> List[httpx.Response]:
    return [httpx.Response(200, json=body) for body in bodies]


def _params(route: Any, index: int = 0) -> httpx.QueryParams:
    """Query parameters of one request a mocked route received."""
    return cast(httpx.Request, route.calls[index].request).url.params


def _client() -> LlamaCloud:
    return LlamaCloud(api_key="test", base_url=BASE_URL)


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_job_end_is_read_from_the_held_request(respx_mock: MockRouter) -> None:
    held = respx_mock.get(COMPLETION).mock(side_effect=_answers(_body("RUNNING"), _body("COMPLETED")))
    plain = respx_mock.get(JOB).mock(side_effect=AssertionError("plain polling was not expected"))

    job = _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.0)

    assert job.status == "COMPLETED"
    assert held.call_count == 2
    assert plain.call_count == 0
    assert float(_params(held)["timeout_seconds"]) > 0


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
@pytest.mark.parametrize("failure", [httpx.Response(404, json={"detail": "Not Found"}), httpx.ConnectError("down")])
def test_server_without_the_route_is_polled_as_before(respx_mock: MockRouter, failure: Any) -> None:
    held = respx_mock.get(COMPLETION).mock(side_effect=[failure])
    plain = respx_mock.get(JOB).mock(side_effect=_answers(_body("RUNNING"), _body("COMPLETED")))

    job = _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.0, max_interval=0.0)

    assert job.status == "COMPLETED"
    # One attempt on the route, then only plain polling.
    assert held.call_count == 1
    assert plain.call_count == 2


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_failed_job_raises_from_the_held_request(respx_mock: MockRouter) -> None:
    respx_mock.get(COMPLETION).mock(side_effect=_answers(_body("FAILED", error="boom")))

    with pytest.raises(PollingError, match="boom"):
        _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.0)


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_wait_budget_bounds_the_hold_and_ends_the_wait(respx_mock: MockRouter) -> None:
    held = respx_mock.get(COMPLETION).mock(return_value=httpx.Response(200, json=_body("RUNNING")))

    with pytest.raises(PollingTimeoutError):
        _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.01, max_interval=0.01, timeout=0.05)

    holds = [float(_params(held, i)["timeout_seconds"]) for i in range(held.call_count)]
    assert max(holds) <= 0.05


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_parse_returns_the_result_of_the_held_request(respx_mock: MockRouter) -> None:
    respx_mock.post("/api/v2/parse").mock(return_value=httpx.Response(200, json=_body("PENDING")["job"]))
    held = respx_mock.get(COMPLETION).mock(side_effect=_answers(_body("COMPLETED", text={"pages": []})))
    plain = respx_mock.get(JOB).mock(side_effect=AssertionError("the result was already read"))

    result = _client().parsing.parse(
        tier="fast", version="latest", source_url="https://example.com/a.pdf", expand=["text"], polling_interval=0.0
    )

    assert result.job.status == "COMPLETED"
    assert result.text is not None
    assert _params(held).get_list("expand") == ["text"]
    assert plain.call_count == 0


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_parse_reads_the_result_itself_after_plain_polling(respx_mock: MockRouter) -> None:
    respx_mock.post("/api/v2/parse").mock(return_value=httpx.Response(200, json=_body("PENDING")["job"]))
    respx_mock.get(COMPLETION).mock(return_value=httpx.Response(500, json={"detail": "no"}))
    plain = respx_mock.get(JOB).mock(side_effect=_answers(_body("COMPLETED"), _body("COMPLETED", text={"pages": []})))

    result = _client().parsing.parse(
        tier="fast", version="latest", source_url="https://example.com/a.pdf", expand=["text"], polling_interval=0.0
    )

    assert result.text is not None
    assert plain.call_count == 2
    assert _params(plain, 1).get_list("expand") == ["text"]


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
async def test_async_wait_reads_the_held_request_then_falls_back(respx_mock: MockRouter) -> None:
    held = respx_mock.get(COMPLETION).mock(
        side_effect=[httpx.Response(200, json=_body("RUNNING")), httpx.ReadTimeout("slow")]
    )
    plain = respx_mock.get(JOB).mock(side_effect=_answers(_body("COMPLETED")))

    client = AsyncLlamaCloud(api_key="test", base_url=BASE_URL)
    job = await client.parsing.wait_for_completion(JOB_ID, polling_interval=0.0, max_interval=0.0)

    assert job.status == "COMPLETED"
    assert held.call_count == 2
    assert plain.call_count == 1


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
@pytest.mark.parametrize("product", ["classify", "extract"])
def test_classify_and_extract_wait_on_their_own_route(respx_mock: MockRouter, product: str) -> None:
    held = respx_mock.get(f"/api/v2/{product}/job-1/completion").mock(
        return_value=httpx.Response(200, json={"id": "job-1", "status": "COMPLETED"})
    )

    job = getattr(_client(), product).wait_for_completion("job-1", polling_interval=0.0)

    assert job.status == "COMPLETED"
    assert held.call_count == 1


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_job_still_running_after_the_window_is_polled(respx_mock: MockRouter, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(polling, "LONG_POLL_WINDOW_SECONDS", 0.05)
    held = respx_mock.get(COMPLETION).mock(return_value=httpx.Response(200, json=_body("RUNNING")))
    plain = respx_mock.get(JOB).mock(side_effect=_answers(_body("RUNNING"), _body("COMPLETED")))

    job = _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.02, max_interval=0.02)

    assert job.status == "COMPLETED"
    assert held.call_count >= 1
    assert max(float(_params(held, i)["timeout_seconds"]) for i in range(held.call_count)) <= 0.05
    # The job ended on plain polling: the held requests stopped at the window.
    assert plain.call_count == 2


SPLIT_JOB = "/api/v1/split/jobs/spl-test"
SPLIT_COMPLETION = f"{SPLIT_JOB}/completion"


def _split_job(status: str, error: str | None = None) -> Dict[str, Any]:
    return {"id": "spl-test", "project_id": "prj-test", "status": status, "error_message": error}


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_split_job_end_is_read_from_the_held_request(respx_mock: MockRouter) -> None:
    held = respx_mock.get(SPLIT_COMPLETION).mock(
        side_effect=_answers(_split_job("processing"), _split_job("completed"))
    )
    plain = respx_mock.get(SPLIT_JOB).mock(side_effect=AssertionError("plain polling was not expected"))

    job = _client().split.wait_for_completion("spl-test", polling_interval=0.0)

    assert job.status == "completed"
    assert held.call_count == 2
    assert plain.call_count == 0


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
@pytest.mark.parametrize("status", ["failed", "cancelled"])
def test_split_job_that_does_not_complete_raises(respx_mock: MockRouter, status: str) -> None:
    respx_mock.get(SPLIT_COMPLETION).mock(return_value=httpx.Response(200, json=_split_job(status, error="boom")))

    with pytest.raises(PollingError, match=status):
        _client().split.wait_for_completion("spl-test", polling_interval=0.0, timeout=1.0)


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
async def test_async_split_run_waits_on_the_created_job(respx_mock: MockRouter) -> None:
    created = respx_mock.post("/api/v1/split/jobs").mock(return_value=httpx.Response(201, json=_split_job("pending")))
    held = respx_mock.get(SPLIT_COMPLETION).mock(side_effect=_answers(_split_job("completed")))

    client = AsyncLlamaCloud(api_key="test", base_url=BASE_URL)
    job = await client.split.run(
        file_input="dfl-test", configuration_id="cfg-test", project_id="prj-test", polling_interval=0.0
    )

    assert job.status == "completed"
    assert created.call_count == 1
    # The wait is scoped to the project the job was created in.
    assert _params(held)["project_id"] == "prj-test"


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_cancelled_classify_job_raises(respx_mock: MockRouter) -> None:
    respx_mock.get("/api/v2/classify/clj-1/completion").mock(
        return_value=httpx.Response(200, json={"id": "clj-1", "status": "CANCELLED"})
    )

    with pytest.raises(PollingError, match="CANCELLED"):
        _client().classify.wait_for_completion("clj-1", polling_interval=0.0, timeout=1.0)


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_cancelled_beta_split_job_raises(respx_mock: MockRouter) -> None:
    respx_mock.get("/api/v1/beta/split/jobs/spl-1").mock(
        return_value=httpx.Response(200, json={"id": "spl-1", "status": "cancelled"})
    )

    with pytest.raises(PollingError, match="cancelled"):
        _client().beta.split.wait_for_completion("spl-1", polling_interval=0.0, max_interval=0.0, timeout=1.0)


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_wait_over_the_held_request_cap_polls_instead(respx_mock: MockRouter, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(polling, "_held_slots", polling._HeldSlots(0))
    held = respx_mock.get(COMPLETION).mock(side_effect=AssertionError("no slot was free"))
    plain = respx_mock.get(JOB).mock(side_effect=_answers(_body("COMPLETED")))

    job = _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.0)

    assert job.status == "COMPLETED"
    assert held.call_count == 0
    assert plain.call_count == 1


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
async def test_held_request_slot_is_given_back_after_each_wait(
    respx_mock: MockRouter, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(polling, "_held_slots", polling._HeldSlots(1))
    held = respx_mock.get(COMPLETION).mock(
        side_effect=[httpx.Response(200, json=_body("COMPLETED")), httpx.ConnectError("down")]
    )
    respx_mock.get(JOB).mock(return_value=httpx.Response(200, json=_body("COMPLETED")))
    client = AsyncLlamaCloud(api_key="test", base_url=BASE_URL)

    # One slot: the second and third waits long-poll only if each earlier one gave it back,
    # including the one whose held request failed.
    await client.parsing.wait_for_completion(JOB_ID, polling_interval=0.0)
    await client.parsing.wait_for_completion(JOB_ID, polling_interval=0.0, max_interval=0.0)
    held.side_effect = None
    held.return_value = httpx.Response(200, json=_body("COMPLETED"))
    await client.parsing.wait_for_completion(JOB_ID, polling_interval=0.0)

    assert held.call_count == 3


@pytest.mark.skipif(not hasattr(os, "fork"), reason="needs os.fork")
def test_forked_child_starts_with_every_held_request_slot_free(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(polling, "_held_slots", polling._HeldSlots(polling.LONG_POLL_MAX_HELD))
    for _ in range(polling.LONG_POLL_MAX_HELD):
        assert polling._held_slots.take()

    read_end, write_end = os.pipe()
    pid = os.fork()
    if pid == 0:
        # Child: report whether a slot is free, then exit without running pytest's teardown.
        os.write(write_end, b"1" if polling._held_slots.take() else b"0")
        os._exit(0)
    os.close(write_end)
    child_saw = os.read(read_end, 1)
    os.waitpid(pid, 0)

    assert child_saw == b"1"
    assert not polling._held_slots.take()


@pytest.mark.respx(base_url=BASE_URL, assert_all_called=False)
def test_wait_that_fails_before_its_request_keeps_the_slot_free(
    respx_mock: MockRouter, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(polling, "_held_slots", polling._HeldSlots(1))
    respx_mock.get(COMPLETION).mock(return_value=httpx.Response(200, json=_body("COMPLETED")))

    # A timeout of the wrong type fails while the hold is worked out, before any request.
    with pytest.raises(TypeError):
        _client().parsing.wait_for_completion(JOB_ID, polling_interval=0.0, timeout=None)  # type: ignore[arg-type]

    assert polling._held_slots.take()
