#!/usr/bin/env python3
"""Evaluate support need and response stance."""

from __future__ import annotations

from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


URGENT_TERMS = ["死にたい", "消えたい", "自殺", "殺す", "暴力", "危険", "脅"]
HIGH_DISTRESS_TERMS = ["つらい", "辛い", "限界", "怖い", "助けて", "泣", "眠れない"]


def emotions_from_payload(payload: Any) -> list[str]:
    if not isinstance(payload, dict):
        return []
    items = payload.get("emotional_hypotheses", [])
    if not isinstance(items, list):
        return []
    return [str(item.get("emotion")) for item in items if isinstance(item, dict) and item.get("emotion")]


def main() -> None:
    parser = build_parser("Evaluate sympathy and support response.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)
    emotions = emotions_from_payload(payload)

    support_need = "low"
    if any(term in text for term in URGENT_TERMS):
        support_need = "urgent"
    elif any(term in text for term in HIGH_DISTRESS_TERMS) or any(e in emotions for e in ["不安", "悲しみ", "怒り"]):
        support_need = "medium"

    result = {
        "support_need": support_need,
        "recommended_stance": "共感を示しつつ、本人が求める支援の種類を確認する",
        "avoid": [
            "相手の感情を断定する",
            "すぐに解決策を押し付ける",
            "罪悪感や恐怖を利用して行動させる",
            "心理診断のようなラベルを貼る",
        ],
        "questions_to_confirm": [
            "今は話を聞いてほしいのか、具体的な提案がほしいのか",
            "安全面で今すぐ対応が必要なことはあるか",
        ],
        "escalation": "urgent の場合は、地域の緊急窓口、信頼できる人、専門家への連絡を優先する",
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
