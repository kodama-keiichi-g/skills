#!/usr/bin/env python3
"""Extract observable context signals from text."""

from __future__ import annotations

from emotion_utils import (
    NEED_PATTERNS,
    RELATION_PATTERNS,
    SITUATION_PATTERNS,
    build_parser,
    find_patterns,
    read_input,
    score_emotions,
    split_sentences,
    text_from_payload,
    write_json,
)


def main() -> None:
    parser = build_parser("Extract context signals for humanoid emotional inference.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)
    emotion_scores = score_emotions(text)

    result = {
        "raw_text": text,
        "observed_facts": split_sentences(text),
        "emotional_words": sorted(
            {match for item in emotion_scores.values() for match in item["matches"]}
        ),
        "relationship_context": find_patterns(text, RELATION_PATTERNS),
        "situational_context": find_patterns(text, SITUATION_PATTERNS),
        "explicit_needs": find_patterns(text, NEED_PATTERNS),
        "emotion_signal_scores": emotion_scores,
        "uncertain_points": [
            "発話者と対象人物の関係が十分でない場合は確認が必要",
            "出来事の時系列が不足している場合は確認が必要",
        ],
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
