import json
import tomllib
from pathlib import Path
from typing import Any
from typing import Dict
from typing import List

from jacko_py_template.types import UNSET


def load_config(p: Path):
    with p.open("rb") as f:
        return tomllib.load(f)


def load_json_file(file: str | Path):

    with open(file, "r") as f:
        return json.load(f)


def write_json_file(
        file: str | Path,
        data: dict | list,
        indent: int = 4
):

    with open(file, "w") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def keywords_in_text(
        keywords: List[str],
        text: str
):
    for kw in keywords:
        if kw in text:
            return True
    
    return False


def get_fields_setted(payload: Dict[str, Any]):
    """
    Get the fields that have been set in the payload.
    获取已设置的字段

    Returns:
        A dictionary containing only the fields that have been set.
        仅包含已设置字段的字典
    """
    
    return {
        k: v
        for k, v in payload.items()
        if v is not UNSET
    }
