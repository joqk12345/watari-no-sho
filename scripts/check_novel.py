#!/usr/bin/env python3
"""Basic structural checks for the novel repository.

This script does not judge literary quality. It catches missing files,
chapter-number gaps, duplicate chapter headings, obvious placeholders,
and a small set of style risks that deserve human review.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "drafts"
BRIEFS = ROOT / "chapter-briefs"
PROJECT = ROOT / "project"

REQUIRED = [
    ROOT / "AGENTS.md",
    ROOT / "STATUS.md",
    PROJECT / "00-project-context.md",
    PROJECT / "01-core-thesis.md",
    PROJECT / "02-story-bible.md",
    PROJECT / "03-time-travel-rules.md",
    PROJECT / "04-character-bible.md",
    PROJECT / "05-structure.md",
    PROJECT / "06-style-guide.md",
    PROJECT / "07-history-boundaries.md",
    PROJECT / "08-continuity-ledger.md",
]

RISK_PATTERNS = {
    "系统式穿越": re.compile(r"(系统提示|任务完成|获得积分|属性面板)"),
    "民族本质化": re.compile(r"(日本人天生|中国人天生|日本民族骨子里|中国民族骨子里)"),
    "明显占位": re.compile(r"(TODO|TBD|待补正文|本章讲述|这里以后补写)", re.I),
    "伪学术总结口吻": re.compile(r"(由此可见|综上所述|这充分说明了)"),
}

CHAPTER_RE = re.compile(r"^chapter-(\d{2})-[a-z0-9-]+\.md$")


def cjk_count(text: str) -> int:
    return len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff]", text))


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for path in REQUIRED:
        if not path.exists():
            errors.append(f"缺少必需文件: {path.relative_to(ROOT)}")

    chapter_files = []
    if DRAFTS.exists():
        for path in sorted(DRAFTS.glob("chapter-*.md")):
            match = CHAPTER_RE.match(path.name)
            if not match:
                warnings.append(f"章节文件名不符合规范: {path.name}")
                continue
            chapter_files.append((int(match.group(1)), path))

    if chapter_files:
        numbers = [n for n, _ in chapter_files]
        expected = list(range(min(numbers), max(numbers) + 1))
        if numbers != expected:
            errors.append(f"章节编号不连续: 实际 {numbers}，期望 {expected}")

        headings: dict[str, str] = {}
        for number, path in chapter_files:
            text = path.read_text(encoding="utf-8")
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            heading = next((line for line in lines if line.startswith("# ")), "")
            if not heading:
                errors.append(f"{path.name} 缺少一级标题")
            elif heading in headings:
                warnings.append(
                    f"重复章节标题: {heading}，出现在 {headings[heading]} 和 {path.name}"
                )
            else:
                headings[heading] = path.name

            count = cjk_count(text)
            if count < 1800:
                warnings.append(f"{path.name} 汉字数偏少: {count}")
            if count > 6500:
                warnings.append(f"{path.name} 汉字数偏多: {count}")

            brief_candidates = list(BRIEFS.glob(f"chapter-{number:02d}-*.md"))
            if not brief_candidates:
                errors.append(f"{path.name} 没有对应章节卡")

            for label, pattern in RISK_PATTERNS.items():
                hits = pattern.findall(text)
                if hits:
                    warnings.append(
                        f"{path.name} 触发“{label}”检查: {', '.join(sorted(set(hits)))}"
                    )

    else:
        warnings.append("尚无正式章节，跳过章节连续性检查")

    outline = PROJECT / "10-detailed-outline.md"
    if chapter_files and not outline.exists():
        errors.append("已有正文但缺少 project/10-detailed-outline.md")

    print("=== 《渡海之书》项目检查 ===")
    print(f"正式章节数: {len(chapter_files)}")
    if chapter_files:
        total = sum(cjk_count(p.read_text(encoding='utf-8')) for _, p in chapter_files)
        print(f"正文汉字数（近似）: {total}")

    if warnings:
        print("\n警告:")
        for item in warnings:
            print(f"- {item}")

    if errors:
        print("\n错误:")
        for item in errors:
            print(f"- {item}")
        return 1

    print("\n检查通过。警告项仍需人工审读。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
