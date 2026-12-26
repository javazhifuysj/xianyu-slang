#!/usr/bin/env python3
"""校验 data/slang.json 并生成 README.md。

用法:
    python3 scripts/build.py          # 校验并重新生成 README.md
    python3 scripts/build.py --check  # 仅校验，且确认 README.md 已是最新
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "slang.json"
README = ROOT / "README.md"
RISK_BADGE = {"high": "🔴 高", "medium": "🟡 中", "low": "🟢 低"}
REQUIRED = ("term", "category", "meaning")


def load():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    cats, terms = data["categories"], data["terms"]
    errors, seen = [], set()
    for i, t in enumerate(terms):
        for k in REQUIRED:
            if not t.get(k):
                errors.append(f"#{i} 缺少字段 {k}: {t}")
        if t.get("category") not in cats:
            errors.append(f"#{i} 未知分类 {t.get('category')}: {t.get('term')}")
        if t.get("risk") and t["risk"] not in RISK_BADGE:
            errors.append(f"#{i} risk 只能是 {list(RISK_BADGE)}: {t.get('term')}")
        if t.get("term") in seen:
            errors.append(f"#{i} 词条重复: {t.get('term')}")
        seen.add(t.get("term"))
    if errors:
        sys.exit("数据校验失败:\n" + "\n".join(errors))
    return cats, terms


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def render(cats, terms):
    out = [
        "# 闲鱼黑话词典 · xianyu-slang",
        "",
        "> 收集整理闲鱼（及二手交易圈）常见黑话、行话与诈骗话术，帮助买家/卖家看懂文案、避开陷阱。",
        "",
        f"当前收录 **{len(terms)}** 条，共 **{len(cats)}** 个分类。数据源：[`data/slang.json`](data/slang.json)（README 由脚本自动生成，请勿手改）。",
        "",
        "## 目录",
        "",
    ]
    for key, name in cats.items():
        n = sum(1 for t in terms if t["category"] == key)
        out.append(f"- [{name}](#{key})（{n}）")
    out.append("")
    for key, name in cats.items():
        items = [t for t in terms if t["category"] == key]
        if not items:
            continue
        out += [f'<a id="{key}"></a>', f"## {name}", "",
                "| 黑话 | 别称 | 含义 | 例句 | 风险 |",
                "| --- | --- | --- | --- | --- |"]
        for t in items:
            out.append("| **{}** | {} | {} | {} | {} |".format(
                esc(t["term"]), esc("、".join(t.get("aliases", []))),
                esc(t["meaning"]), esc(t.get("example", "")),
                RISK_BADGE.get(t.get("risk", ""), "")))
        out.append("")
    out += [
        "## 防骗口诀",
        "",
        "1. **不走**：不离开闲鱼 App 去微信/QQ 沟通或付款。",
        "2. **不点**：不点站外链接、不扫陌生二维码。",
        "3. **不信**：「卡单」「冻结」「交保证金」一律是骗局。",
        "4. **留痕**：高价物品发货、收货、退货全程录像，拍清序列号。",
        "",
        "## 贡献",
        "",
        "欢迎补充新词条！见 [CONTRIBUTING.md](CONTRIBUTING.md)。",
        "",
        "## 许可",
        "",
        "内容采用 [CC BY-SA 4.0](LICENSE) 许可。",
        "",
    ]
    return "\n".join(out)


def main():
    cats, terms = load()
    content = render(cats, terms)
    if "--check" in sys.argv:
        if not README.exists() or README.read_text(encoding="utf-8") != content:
            sys.exit("README.md 不是最新，请运行 python3 scripts/build.py")
        print(f"OK: {len(terms)} 条词条")
        return
    README.write_text(content, encoding="utf-8")
    print(f"已生成 README.md：{len(terms)} 条词条")


if __name__ == "__main__":
    main()
