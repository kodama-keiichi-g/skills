#!/usr/bin/env python3
"""Infer multiple emotional hypotheses from text or extracted signals."""

from __future__ import annotations

from typing import Any

from emotion_utils import build_parser, read_input, score_emotions, text_from_payload, write_json


FALLBACK_BY_SCHEMA = {
    "relationship_conflict": ("傷つき", "関係性への不安や期待のずれがある可能性"),
    "workplace_pressure": ("緊張", "評価、責任、期限などの圧力がある可能性"),
    "rejection_sensitivity": ("拒絶への不安", "返信や距離の手がかりを拒絶として読んでいる可能性"),
    "uncertainty_stress": ("不安", "情報不足や先行きの不透明さが示されている可能性"),
    "loss_or_disappointment": ("失望", "喪失や期待外れの文脈がある可能性"),
    "care_and_support": ("支援を求める気持ち", "理解や支援を必要としている可能性"),
}


def schema_candidates(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, dict):
        value = payload.get("schema_candidates", [])
        if isinstance(value, list):
            return [item for item in value if isinstance(item, dict)]
    return []


def main() -> None:
    parser = build_parser("Infer emotional hypotheses.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)
    scores = score_emotions(text)

    hypotheses = []
    for emotion, data in scores.items():
        hypotheses.append(
            {
                "emotion": data["labels"][0],
                "reason": f"次の感情手がかりが含まれるため: {', '.join(data['matches'])}",
                "confidence": data["confidence"],
                "source": "lexical_signal",
                "emotion_key": emotion,
            }
        )

    for schema in schema_candidates(payload):
        fallback = FALLBACK_BY_SCHEMA.get(str(schema.get("name")))
        if fallback:
            hypotheses.append(
                {
                    "emotion": fallback[0],
                    "reason": fallback[1],
                    "confidence": "low",
                    "source": "schema_hypothesis",
                    "schema": schema.get("name"),
                }
            )

    if not hypotheses:
        hypotheses.append(
            {
                "emotion": "不明",
                "reason": "明確な感情手がかりが不足しているため",
                "confidence": "low",
                "source": "insufficient_evidence",
            }
        )

    result = {
        "emotional_hypotheses": hypotheses,
        "alternative_hypotheses": [
            "同じ言葉でも文脈によって冗談、事実説明、防衛反応の可能性がある",
            "相手本人の確認がない限り、内面状態は断定できない",
        ],
        "questions_to_confirm": [
            "本人はどの感情を明示していますか",
            "出来事の直前と直後に何がありましたか",
            "相手は助言、共感、距離、行動のどれを求めていますか",
        ],
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
