from __future__ import annotations

import json
from typing import Any


def extract_json(text: str) -> dict[str, Any]:
    s = str(text or "").strip()
    try:
        obj = json.loads(s)
        if isinstance(obj, dict):
            return obj
        raise ValueError("top-level JSON is not an object")
    except Exception:
        pass
    start = s.find("{")
    if start < 0:
        raise ValueError("no JSON object found")
    depth = 0
    in_str = False
    esc = False
    for i in range(start, len(s)):
        c = s[i]
        if esc:
            esc = False
            continue
        if c == "\\":
            esc = True
            continue
        if c == '"':
            in_str = not in_str
            continue
        if in_str:
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                obj = json.loads(s[start:i + 1])
                if isinstance(obj, dict):
                    return obj
                raise ValueError("top-level JSON is not an object")
    raise ValueError("unbalanced JSON")

