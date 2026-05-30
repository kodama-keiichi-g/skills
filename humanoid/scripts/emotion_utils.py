#!/usr/bin/env python3
"""Shared helpers for humanoid emotional inference scripts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


EMOTION_LEXICON = {
    "anxiety": {
        "labels": ["不安", "心配", "緊張", "怖い", "恐怖", "焦り", "落ち着かない"],
        "patterns": ["不安", "心配", "怖", "恐", "焦", "どうしよう", "落ち着か"],
    },
    "sadness": {
        "labels": ["悲しみ", "寂しさ", "失望", "落ち込み"],
        "patterns": ["悲", "寂", "さみ", "つら", "辛", "泣", "落ち込", "失望"],
    },
    "anger": {
        "labels": ["怒り", "苛立ち", "不満", "憤り"],
        "patterns": ["怒", "腹が立", "むかつ", "イラ", "許せ", "不満", "納得でき"],
    },
    "shame": {
        "labels": ["恥", "罪悪感", "後悔", "自己否定"],
        "patterns": ["恥", "申し訳", "罪悪", "後悔", "自分が悪", "情けな"],
    },
    "confusion": {
        "labels": ["混乱", "迷い", "困惑"],
        "patterns": ["分から", "わから", "迷", "困惑", "混乱", "どうすれば"],
    },
    "hope": {
        "labels": ["期待", "希望", "安心したい気持ち"],
        "patterns": ["期待", "希望", "うまく", "安心", "助か", "願"],
    },
    "joy": {
        "labels": ["喜び", "安心", "満足"],
        "patterns": ["嬉", "うれ", "楽しい", "安心", "よかった", "満足"],
    },
}

RELATION_PATTERNS = [
    "友人",
    "恋人",
    "家族",
    "親",
    "子",
    "上司",
    "部下",
    "同僚",
    "顧客",
    "先生",
    "生徒",
    "夫",
    "妻",
    "彼氏",
    "彼女",
]

SITUATION_PATTERNS = [
    "仕事",
    "学校",
    "家庭",
    "会議",
    "面接",
    "締切",
    "失敗",
    "別れ",
    "喧嘩",
    "返信",
    "既読",
    "謝罪",
    "相談",
]

NEED_PATTERNS = [
    "してほしい",
    "助けて",
    "聞いて",
    "教えて",
    "知りたい",
    "分かって",
    "認めて",
    "謝って",
    "会いたい",
    "距離を置きたい",
]


def build_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--text", help="Input text.")
    parser.add_argument("--input", help="Input file. JSON or plain text.")
    parser.add_argument("--indent", type=int, default=2, help="JSON indentation.")
    return parser


def read_input(args: argparse.Namespace) -> Any:
    if getattr(args, "text", None):
        return args.text
    if getattr(args, "input", None):
        content = Path(args.input).read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()
    content = content.strip()
    if not content:
        return ""
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return content


def write_json(data: Any, indent: int = 2) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=indent))


def text_from_payload(payload: Any) -> str:
    if isinstance(payload, str):
        return payload
    if isinstance(payload, dict):
        for key in ("raw_text", "text", "input_text"):
            value = payload.get(key)
            if isinstance(value, str):
                return value
        parts = []
        for value in payload.values():
            if isinstance(value, str):
                parts.append(value)
            elif isinstance(value, list):
                parts.extend(str(item) for item in value if isinstance(item, str))
        return "\n".join(parts)
    return str(payload)


def split_sentences(text: str) -> list[str]:
    chunks = re.split(r"(?<=[。！？!?])\s+|\n+", text.strip())
    return [chunk.strip() for chunk in chunks if chunk.strip()]


def find_patterns(text: str, patterns: list[str]) -> list[str]:
    return [pattern for pattern in patterns if pattern in text]


def confidence_from_score(score: int) -> str:
    if score >= 4:
        return "high"
    if score >= 2:
        return "medium"
    if score == 1:
        return "low"
    return "none"


def score_emotions(text: str) -> dict[str, dict[str, Any]]:
    scores: dict[str, dict[str, Any]] = {}
    for emotion, entry in EMOTION_LEXICON.items():
        matches = find_patterns(text, entry["patterns"])
        if matches:
            scores[emotion] = {
                "labels": entry["labels"],
                "matches": matches,
                "score": len(matches),
                "confidence": confidence_from_score(len(matches)),
            }
    return scores


def as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]
