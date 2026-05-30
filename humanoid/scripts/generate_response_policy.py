#!/usr/bin/env python3
"""Generate a response policy from emotional inference artifacts."""

from __future__ import annotations

from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


def support_need(payload: Any) -> str:
    if isinstance(payload, dict):
        value = payload.get("support_need")
        if isinstance(value, str):
            return value
        support = payload.get("support_evaluation")
        if isinstance(support, dict) and isinstance(support.get("support_need"), str):
            return support["support_need"]
    return "unknown"


def main() -> None:
    parser = build_parser("Generate a safe response policy.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)
    need = support_need(payload)

    if need == "urgent":
        goal = "安全確保を最優先し、即時支援につなげる"
        tone = "落ち着いた明確な支援"
    elif "?" in text or "？" in text or "どう" in text:
        goal = "不確実性を明示し、確認質問で理解を深める"
        tone = "穏やかで探索的"
    else:
        goal = "感情推定を控えめに示し、相手の希望に合わせて次の行動を選ぶ"
        tone = "丁寧で境界を尊重する"

    result = {
        "response_goal": goal,
        "tone": tone,
        "must_include": [
            "観測事実と推定の分離",
            "断定を避ける表現",
            "必要に応じた確認質問",
        ],
        "must_avoid": [
            "心理診断",
            "相手の内面の断定",
            "操作的な説得",
            "過剰な介入",
        ],
        "draft_response": "",
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
