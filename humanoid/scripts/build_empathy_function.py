#!/usr/bin/env python3
"""Describe an empathy function from signals and schemas."""

from __future__ import annotations

from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


def main() -> None:
    parser = build_parser("Build an empathy function scaffold.")
    args = parser.parse_args()
    payload = read_input(args)

    schemas: list[Any] = []
    facts: list[Any] = []
    if isinstance(payload, dict):
        facts = payload.get("observed_facts", [])
        schemas = payload.get("schema_candidates", [])

    result = {
        "inputs": {
            "context": text_from_payload(payload),
            "observed_facts": facts,
            "schema_profile": schemas,
        },
        "hypothesis_generation_rules": [
            "観測事実に直接根拠を持つ感情候補を優先する",
            "スキーマ由来の推定は低めの確信度から開始する",
            "相反する感情候補を同時に保持する",
            "本人の明示発言がある場合は推定より優先する",
        ],
        "possible_outputs": [
            "emotional_hypotheses",
            "alternative_hypotheses",
            "questions_to_confirm",
            "uncertainty_notes",
        ],
        "pseudocode": [
            "signals = extract(context)",
            "schemas = select_schema_candidates(signals)",
            "hypotheses = infer_emotions(signals, schemas)",
            "return hypotheses_with_evidence_and_uncertainty",
        ],
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
