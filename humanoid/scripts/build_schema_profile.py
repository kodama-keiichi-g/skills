#!/usr/bin/env python3
"""Build schema candidates from context signals."""

from __future__ import annotations

from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


SCHEMA_RULES = [
    {
        "name": "relationship_conflict",
        "triggers": ["喧嘩", "謝罪", "返信", "既読", "恋人", "友人", "家族"],
        "reason": "関係性の摩擦や期待のずれが感情解釈に影響している可能性がある",
    },
    {
        "name": "workplace_pressure",
        "triggers": ["仕事", "上司", "部下", "同僚", "会議", "締切", "顧客"],
        "reason": "役割責任、評価、期限、上下関係が感情に影響している可能性がある",
    },
    {
        "name": "rejection_sensitivity",
        "triggers": ["既読", "返信", "無視", "拒絶", "距離"],
        "reason": "相手の反応を拒絶や距離として受け取っている可能性がある",
    },
    {
        "name": "uncertainty_stress",
        "triggers": ["分から", "わから", "どうすれば", "不安", "心配", "迷"],
        "reason": "情報不足や先行きの不透明さがストレス源になっている可能性がある",
    },
    {
        "name": "loss_or_disappointment",
        "triggers": ["失望", "別れ", "失敗", "つら", "辛", "悲"],
        "reason": "喪失、期待外れ、自己評価の低下が関係している可能性がある",
    },
    {
        "name": "care_and_support",
        "triggers": ["助けて", "相談", "聞いて", "支え", "分かって"],
        "reason": "解決策よりも理解、受容、支援の確認が求められている可能性がある",
    },
]


def collect_text(payload: Any) -> str:
    if isinstance(payload, dict):
        parts = [text_from_payload(payload)]
        for key in ("observed_facts", "relationship_context", "situational_context", "explicit_needs"):
            value = payload.get(key)
            if isinstance(value, list):
                parts.extend(str(item) for item in value)
        return "\n".join(parts)
    return text_from_payload(payload)


def main() -> None:
    parser = build_parser("Build schema candidates for humanoid emotional inference.")
    args = parser.parse_args()
    payload = read_input(args)
    text = collect_text(payload)

    candidates = []
    for rule in SCHEMA_RULES:
        matches = [trigger for trigger in rule["triggers"] if trigger in text]
        if matches:
            candidates.append(
                {
                    "name": rule["name"],
                    "reason": rule["reason"],
                    "evidence": matches,
                    "confidence": "medium" if len(matches) >= 2 else "low",
                }
            )

    result = {
        "schema_candidates": candidates,
        "schemas_to_avoid": [
            {
                "name": "single-cause mind reading",
                "reason": "単一の手がかりだけで相手の内面を断定してはいけない",
            },
            {
                "name": "diagnostic labeling",
                "reason": "心理診断や医療診断に見えるラベル付けを避ける",
            },
        ],
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
