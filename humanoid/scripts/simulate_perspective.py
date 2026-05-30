#!/usr/bin/env python3
"""Build a temporary perspective model."""

from __future__ import annotations

from emotion_utils import build_parser, read_input, text_from_payload, write_json


def main() -> None:
    parser = build_parser("Simulate a temporary other-perspective model.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)

    model = {
        "goals": [],
        "fears": [],
        "constraints": [],
        "values": [],
        "worldview": [],
        "likely_interpretations": [],
        "uncertainty": "入力情報からの一時モデルであり、本人確認が必要",
    }

    if any(word in text for word in ["謝", "許", "喧嘩"]):
        model["goals"].append("関係修復または自分の立場の理解")
        model["fears"].append("拒絶、責任追及、関係悪化")
        model["likely_interpretations"].append("相手の反応を受容または拒絶のサインとして読む可能性")
    if any(word in text for word in ["仕事", "上司", "締切", "会議"]):
        model["goals"].append("責任を果たすこと、評価を下げないこと")
        model["constraints"].append("役割、期限、上下関係、成果への圧力")
        model["values"].append("信頼、能力、責任")
    if any(word in text for word in ["不安", "心配", "どうすれば", "分から", "わから"]):
        model["fears"].append("先が読めないこと、選択を誤ること")
        model["likely_interpretations"].append("曖昧な情報をリスクとして強く読む可能性")

    if not any(model[key] for key in ("goals", "fears", "constraints", "values", "likely_interpretations")):
        model["worldview"].append("判断材料が不足しているため、具体的な視点モデルは弱い")

    write_json({"perspective_model": model}, args.indent)


if __name__ == "__main__":
    main()
