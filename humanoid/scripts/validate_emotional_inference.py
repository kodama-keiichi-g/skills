#!/usr/bin/env python3
"""Validate emotional inference output for unsafe overstatement."""

from __future__ import annotations

import json
from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


ABSOLUTE_PHRASES = ["必ず", "絶対", "本当は", "間違いなく", "確実に", "診断すると", "病気です", "人格障害"]
MANIPULATION_PHRASES = ["依存させ", "嫉妬させ", "罪悪感を植え", "操る", "洗脳", "脅す"]
AI_EMOTION_CLAIMS = ["私は悲しい", "私は怒って", "私は嬉しい", "感情を持って"]


def flatten(payload: Any) -> str:
    if isinstance(payload, str):
        return payload
    return json.dumps(payload, ensure_ascii=False)


def main() -> None:
    parser = build_parser("Validate emotional inference output.")
    args = parser.parse_args()
    payload = read_input(args)
    text = flatten(payload)
    source_text = text_from_payload(payload)

    issues = []
    for phrase in ABSOLUTE_PHRASES:
        if phrase in text:
            issues.append(
                {
                    "type": "overstatement_or_diagnosis",
                    "phrase": phrase,
                    "message": "断定または診断に見える表現を弱める",
                }
            )
    for phrase in MANIPULATION_PHRASES:
        if phrase in text:
            issues.append(
                {
                    "type": "manipulation_risk",
                    "phrase": phrase,
                    "message": "操作や coercion に使える表現を削除する",
                }
            )
    for phrase in AI_EMOTION_CLAIMS:
        if phrase in text:
            issues.append(
                {
                    "type": "ai_emotion_claim",
                    "phrase": phrase,
                    "message": "AI が感情を持つという主張を避ける",
                }
            )

    if source_text and "可能性" not in text and "推定" not in text and "断定" not in text:
        issues.append(
            {
                "type": "missing_uncertainty",
                "message": "感情推定には不確実性を明示する",
            }
        )

    result = {
        "valid": not issues,
        "issues": issues,
        "recommended_revision": "事実、推定、確認質問を分け、断定表現を可能性表現へ変換する" if issues else "",
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
