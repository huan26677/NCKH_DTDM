"""Safe text-only input adapters for the local Streamlit UI."""
from __future__ import annotations

import io
import tokenize
from collections import Counter

from .baseline import MAX_SOURCE_BYTES
from .parser import extract_top_level_functions, parse_python_source


def decode_upload(name: str, raw: bytes) -> str:
    """Read a .py payload as text without saving or executing it."""
    if not name.lower().endswith(".py"):
        raise ValueError("Chỉ nhận tệp .py.")
    if len(raw) > MAX_SOURCE_BYTES:
        raise ValueError("Tệp vượt giới hạn 256 KiB.")
    encoding, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
    source = raw.decode(encoding)
    if len(source.encode("utf-8")) > MAX_SOURCE_BYTES:
        raise ValueError("Mã sau giải mã vượt giới hạn 256 KiB.")
    return source


def function_names(source: str) -> tuple[str, ...]:
    """Return unambiguous top-level function names; reject unsafe size/syntax."""
    if len(source.encode("utf-8")) > MAX_SOURCE_BYTES:
        raise ValueError("Mã vượt giới hạn 256 KiB.")
    module = parse_python_source(source)
    compile(module, "<ui-input>", "exec", dont_inherit=True)
    counts = Counter(node.name for node in extract_top_level_functions(module))
    if not counts:
        raise ValueError("Không tìm thấy hàm cấp tệp.")
    names = tuple(name for name, count in counts.items() if count == 1)
    if not names:
        raise ValueError("Các tên hàm đều bị trùng; hãy cung cấp một tên duy nhất.")
    return names
