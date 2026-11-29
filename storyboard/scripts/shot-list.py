#!/usr/bin/env python3
"""从 JSON 场景清单生成 Markdown 分镜表。

用法：
    python shot-list.py scenes.json -o shots.md
    python shot-list.py scenes.json            # 输出到标准输出

输入 JSON 格式：
    {
      "title": "第 1 集分镜表",
      "scenes": [
        {
          "shot": 1,
          "type": "特写",
          "camera": "固定",
          "duration": "3s",
          "content": "电梯里一张纸条，字迹特写",
          "dialogue": "",
          "sfx": "电梯运行声",
          "note": "开场钩子"
        }
      ]
    }

必填字段：shot、type、camera、duration、content。
可选字段：dialogue、sfx、note（缺省为空）。
"""

import argparse
import json
import sys

REQUIRED_FIELDS = ("shot", "type", "camera", "duration", "content")
OPTIONAL_FIELDS = ("dialogue", "sfx", "note")
HEADER = (
    "| 镜号 | 景别 | 机位与运动 | 时长 | 画面内容 | 台词 | 音效 | 备注 |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |"
)


def escape_cell(value):
    """转义 Markdown 表格单元格里的竖线和换行。"""
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def validate_scene(scene, index):
    missing = [f for f in REQUIRED_FIELDS if f not in scene or scene[f] in ("", None)]
    if missing:
        raise ValueError(f"第 {index + 1} 个场景缺少必填字段：{', '.join(missing)}")


def render(data):
    title = data.get("title", "分镜表")
    scenes = data.get("scenes", [])
    if not isinstance(scenes, list):
        raise ValueError("scenes 必须是一个列表")
    lines = [f"# {title}", "", HEADER]
    for i, scene in enumerate(scenes):
        validate_scene(scene, i)
        cells = [escape_cell(scene.get(f, "")) for f in REQUIRED_FIELDS + OPTIONAL_FIELDS]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")
    lines.append(f"共 {len(scenes)} 个镜头。")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="从 JSON 场景清单生成 Markdown 分镜表。")
    parser.add_argument("input", help="输入的 JSON 文件路径")
    parser.add_argument("-o", "--output", default=None, help="输出的 Markdown 文件路径（缺省输出到标准输出）")
    args = parser.parse_args(argv)

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    try:
        markdown = render(data)
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(markdown + "\n")
    else:
        print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
