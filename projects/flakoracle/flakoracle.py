"""flakoracle — do not patch code when the failure looks like a flake."""
from __future__ import annotations


def label(history: list[dict], test_name: str) -> str:
    rows = [row for row in history if row["test"] == test_name]
    if not rows:
        return "real"
    results = {row["result"] for row in rows}
    if results <= {"pass", "fail"} and "pass" in results and "fail" in results:
        return "flake"
    if results <= {"pass", "fail"}:
        return "real"
    raise ValueError("result must be pass or fail")


def allow_edit(kind: str) -> None:
    if kind == "flake":
        raise RuntimeError("flake: do not edit")
    if kind != "real":
        raise ValueError("unknown label")
