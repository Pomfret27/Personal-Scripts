"""正则替换规则的加载与应用。

规则文件位于本模块同级的 regex/ 目录，每个 .toml 一个规则。
一个规则 = 一串有序替换步骤，按 [[steps]] 在文件里出现的顺序依次执行。
"""
from __future__ import annotations

import re
import tomllib
from pathlib import Path

PKG_DIR = Path(__file__).resolve().parent
RULES_DIR = PKG_DIR / "rules"

FLAG_MAP = {
    "IGNORECASE": re.IGNORECASE,
    "MULTILINE": re.MULTILINE,
    "DOTALL": re.DOTALL,
    "VERBOSE": re.VERBOSE,
    "ASCII": re.ASCII,
}


def load_rules(rules_dir: Path = RULES_DIR) -> list[dict]:
    """遍历规则目录，加载所有 .toml 规则，按文件名排序。"""
    rules = []
    for path in sorted(rules_dir.glob("*.toml")):
        with path.open("rb") as f:
            data = tomllib.load(f)

        flags = 0
        for name in data.get("flags", []):
            flags |= FLAG_MAP[name]

        rules.append({
            "name": data["name"],
            "description": data["description"],
            "flags": flags,
            "steps": [
                {"pattern": s["pattern"], "replace": s["replace"]}
                for s in data["steps"]
            ],
        })
    return rules


def apply_rule(text: str, rule: dict) -> str:
    """按顺序应用规则里的每一步替换。"""
    result = text
    for step in rule["steps"]:
        result = re.sub(step["pattern"], step["replace"], result, flags=rule["flags"])
    return result


if __name__ == "__main__":
    rules = load_rules()
    print(f"成功加载 {len(rules)} 条规则")
    for r in rules:
        print(f"  - {r['name']}")