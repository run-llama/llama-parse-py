# File manually added for polling utilities. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
import time
import asyncio
import threading
from typing import Any, Literal, TypeVar, Callable, Optional, Awaitable
from logging import getLogger
from typing_extensions import ParamSpec

from ._types import Body, Query, Headers, RequestOptions
from ._base_client import make_request_options

P = ParamSpec("P")
T = TypeVar("T")
logger = getLogger(__name__)

DEFAULT_TIMEOUT = 60.0 * 60.0 * 2.0  # 2 hours
BackoffStrategy = Literal["constant", "linear", "exponential"]

LONG_POLL_HOLD_SECONDS = 25.0  # longest hold of one long-poll request
LONG_POLL_WINDOW_SECONDS = 60.0  # long-poll for 1 minute, then poll
LONG_POLL_TIMEOUT_MARGIN_SECONDS = 15.0  # HTTP timeout above the hold
# Held requests per process, shared by every client. Each holds a pooled connection
# (100 per client by default) for the server's hold; a wait over the cap polls that
# round instead, so past 16 concurrent waits the later ones mostly poll.
LONG_POLL_MAX_HELD = 16


class PollingTimeoutError(Exception):
    """Raised when polling times out before completion.

    `job_state` holds the last job state read, so the caller can keep waiting on or
    cancel a job that `run()` or `parse()` created. It is the product's get
    response: the job itself for Extract, Classify and Split (`job_state.id`), and a
    `ParsingGetResponse` for Parse (`job_state.job.id`).
    """

    def __init__(self, *args: object, job_state: Any = None) -> None:
        super().__init__(*args)
        self.job_state: Any = job_state


class PollingError(Exception):
    """Raised when a job fails or is cancelled during polling.

    `job_state` holds the job state that ended the wait, shaped as on
    `PollingTimeoutError`.
    """

    def __init__(self, *args: object, job_state: Any = None) -> None:
        super().__init__(*args)
        self.job_state: Any = job_state


def _calculate_next_interval(
    current_interval: float,
    backoff: BackoffStrategy,
    max_interval: float,
) -> float:
    """Calculate the next polling interval based on backoff strategy."""
    if backoff == "constant":
        return current_interval
    elif backoff == "linear":
        return min(current_interval + 1.0, max_interval)
    elif backoff == "exponential":
        return min(current_interval * 2.0, max_interval)
    else:
        raise ValueError(f"Invalid backoff strategy: {backoff}")


class _HeldSlots:
    """Counts long-poll requests held across the process, shared by sync and async waits."""

    def __init__(self, size: int) -> None:
        self._lock = threading.Lock()
        self._free = size

    def take(self) -> bool:
        with self._lock:
            if self._free <= 0:
                return False
            self._free -= 1
            return True

    def give_back(self) -> None:
        with self._lock:
            self._free += 1


_held_slots = _HeldSlots(LONG_POLL_MAX_HELD)


def _reset_held_slots_in_child() -> None:
    # A forked child has none of the parent's held requests, and may have copied the lock held
    global _held_slots
    _held_slots = _HeldSlots(LONG_POLL_MAX_HELD)


if hasattr(os, "register_at_fork"):
    os.register_at_fork(after_in_child=_reset_held_slots_in_child)


def long_poll_request_options(
    hold: float,
    *,
    query: Query | None,
    extra_headers: Headers | None = None,
    extra_query: Query | None = None,
    extra_body: Body | None = None,
) -> RequestOptions:
    """Request options for one long-poll request, sent without retries."""
    options = make_request_options(
        query={**(query or {}), "timeout_seconds": hold},
        extra_headers=extra_headers,
        extra_query=extra_query,
        extra_body=extra_body,
        timeout=hold + LONG_POLL_TIMEOUT_MARGIN_SECONDS,
    )
    options["max_retries"] = 0
    return options


def poll_until_complete(
    get_status_fn: Callable[[], T],
    is_complete_fn: Callable[[T], bool],
    is_error_fn: Callable[[T], bool],
    get_error_message_fn: Callable[[T], str],
    *,
    polling_interval: float = 1.0,
    max_interval: float = 5.0,
    timeout: float = DEFAULT_TIMEOUT,
    backoff: BackoffStrategy = "linear",
    verbose: bool = False,
    long_poll_fn: Optional[Callable[[float], T]] = None,
) -> T:
    """
    Synchronous polling utility that polls until a job completes.

    Args:
        get_status_fn: Function to get the current status
        is_complete_fn: Function to check if the status indicates completion
        is_error_fn: Function to check if the status indicates an error
        get_error_message_fn: Function to extract error message from status
        polling_interval: Initial polling interval in seconds
        max_interval: Maximum polling interval for backoff
        timeout: Maximum time to wait in seconds
        backoff: Backoff strategy - "constant", "linear", or "exponential"
        verbose: Print progress indicators every 10 polls
        long_poll_fn: Optional function that long-polls the status for up to the given seconds

    Returns:
        The final status object when complete

    Raises:
        PollingTimeoutError: If polling times out
        PollingError: If the job fails
    """
    start_time = time.time()
    tries = 0
    current_interval = polling_interval

    while True:
        pause = 0.0
        status: Optional[T] = None
        if long_poll_fn is not None and time.time() - start_time >= LONG_POLL_WINDOW_SECONDS:
            long_poll_fn = None
        if long_poll_fn is not None:
            asked_at = time.time()
            waited = asked_at - start_time
            hold = min(LONG_POLL_HOLD_SECONDS, LONG_POLL_WINDOW_SECONDS - waited, max(0.0, timeout - waited))
            if _held_slots.take():
                try:
                    status = long_poll_fn(hold)
                except Exception:
                    # Fall back to polling
                    logger.debug("Long-poll request failed; polling instead", exc_info=True)
                    long_poll_fn = None
                else:
                    # Answered early: wait out the rest of the interval
                    pause = max(0.0, current_interval - (time.time() - asked_at))
                finally:
                    _held_slots.give_back()
        if status is None:
            time.sleep(current_interval)
            status = get_status_fn()
        tries += 1

        # Check if complete
        if is_complete_fn(status):
            if verbose and tries > 1:
                logger.info(f"\nCompleted after {tries} checks")
            return status

        # Check if error
        if is_error_fn(status):
            error_msg = get_error_message_fn(status)
            raise PollingError(error_msg, job_state=status)

        # Check timeout
        elapsed = time.time() - start_time
        if elapsed > timeout:
            raise PollingTimeoutError(f"Polling timed out after {elapsed:.1f}s (timeout: {timeout}s)", job_state=status)

        # Print progress
        if verbose and tries % 10 == 0:
            logger.info(".")

        if pause > 0:
            time.sleep(pause)

        # Calculate next interval
        current_interval = _calculate_next_interval(current_interval, backoff, max_interval)


async def poll_until_complete_async(
    get_status_fn: Callable[[], Awaitable[T]],
    is_complete_fn: Callable[[T], bool],
    is_error_fn: Callable[[T], bool],
    get_error_message_fn: Callable[[T], str],
    *,
    polling_interval: float = 1.0,
    max_interval: float = 5.0,
    timeout: float = DEFAULT_TIMEOUT,
    backoff: BackoffStrategy = "linear",
    verbose: bool = False,
    long_poll_fn: Optional[Callable[[float], Awaitable[T]]] = None,
) -> T:
    """
    Asynchronous polling utility that polls until a job completes.

    Args:
        get_status_fn: Async function to get the current status
        is_complete_fn: Function to check if the status indicates completion
        is_error_fn: Function to check if the status indicates an error
        get_error_message_fn: Function to extract error message from status
        polling_interval: Initial polling interval in seconds
        max_interval: Maximum polling interval for backoff
        timeout: Maximum time to wait in seconds
        backoff: Backoff strategy - "constant", "linear", or "exponential"
        verbose: Print progress indicators every 10 polls
        long_poll_fn: Optional function that long-polls the status for up to the given seconds

    Returns:
        The final status object when complete

    Raises:
        PollingTimeoutError: If polling times out
        PollingError: If the job fails
    """
    start_time = time.time()
    tries = 0
    current_interval = polling_interval

    while True:
        pause = 0.0
        status: Optional[T] = None
        if long_poll_fn is not None and time.time() - start_time >= LONG_POLL_WINDOW_SECONDS:
            long_poll_fn = None
        if long_poll_fn is not None:
            asked_at = time.time()
            waited = asked_at - start_time
            hold = min(LONG_POLL_HOLD_SECONDS, LONG_POLL_WINDOW_SECONDS - waited, max(0.0, timeout - waited))
            if _held_slots.take():
                try:
                    status = await long_poll_fn(hold)
                except Exception:
                    # Fall back to polling
                    logger.debug("Long-poll request failed; polling instead", exc_info=True)
                    long_poll_fn = None
                else:
                    # Answered early: wait out the rest of the interval
                    pause = max(0.0, current_interval - (time.time() - asked_at))
                finally:
                    _held_slots.give_back()
        if status is None:
            await asyncio.sleep(current_interval)
            status = await get_status_fn()
        tries += 1

        # Check if complete
        if is_complete_fn(status):
            if verbose and tries > 1:
                logger.info(f"\nCompleted after {tries} checks")
            return status

        # Check if error
        if is_error_fn(status):
            error_msg = get_error_message_fn(status)
            raise PollingError(error_msg, job_state=status)

        # Check timeout
        elapsed = time.time() - start_time
        if elapsed > timeout:
            raise PollingTimeoutError(f"Polling timed out after {elapsed:.1f}s (timeout: {timeout}s)", job_state=status)

        # Print progress
        if verbose and tries % 10 == 0:
            logger.info(".")

        if pause > 0:
            await asyncio.sleep(pause)

        # Calculate next interval
        current_interval = _calculate_next_interval(current_interval, backoff, max_interval)
