"""Request payload builders, shared by the sync and async clients.

The method signatures are duplicated between the two clients on purpose
- that is the public surface, and editors need it spelled out - but the
payload each one sends is built here exactly once, so the two can never
drift apart.

Every client-argument to wire-parameter rename lives in this module and
nowhere else:

* ``account`` -> ``handles``
"""
from __future__ import annotations

from typing import Any, Dict, Optional, Sequence, Union

from ._http import normalize_inputs as _inputs
from .errors import ScrapierError

__all__ = ["require", "build", "bulk_build"]


def require(value: Any, cursor: Optional[str], method_name: str) -> None:
    """Fail early when the input is missing and there is no cursor.

    Raising beats sending a request that is certain to come back 400: a
    rejected request still costs a round trip and reads like a server
    fault.
    """
    if not value and not cursor:
        raise ScrapierError(
            f"{method_name}() needs account (or a cursor)."
        )


def build(
    account: Any = None,
    filter: Optional[str] = None,
    include_pins: Optional[bool] = None,
    compute_metrics: Optional[bool] = None,
    video_duration: Optional[bool] = None,
    cursor: Optional[str] = None,
    use_proxy: Optional[bool] = None,
    raw_data: Optional[bool] = None,
) -> Dict[str, Any]:
    """The payload for one page."""
    return {
        "handles": account,
        "filter": filter,
        "include_pins": include_pins,
        "compute_metrics": compute_metrics,
        "video_duration": video_duration,
        "cursor": cursor,
        "use_proxy": use_proxy,
        "raw_data": raw_data,
    }


def bulk_build(
    handles: Union[Any, Sequence[Any]],
    filter: Optional[str] = None,
    include_pins: Optional[bool] = None,
    compute_metrics: Optional[bool] = None,
    video_duration: Optional[bool] = None,
    max_items: Optional[int] = None,
    use_proxy: Optional[bool] = None,
) -> Dict[str, Any]:
    """The payload for one v1 job submission."""
    return {
        "handles": _inputs(handles),
        "filter": filter,
        "include_pins": include_pins,
        "compute_metrics": compute_metrics,
        "video_duration": video_duration,
        "max_items": max_items,
        "use_proxy": use_proxy,
    }
