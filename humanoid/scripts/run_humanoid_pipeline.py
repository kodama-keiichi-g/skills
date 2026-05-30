#!/usr/bin/env python3
"""Run the full humanoid emotional inference pipeline."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from emotion_utils import build_parser, read_input, text_from_payload, write_json


SCRIPT_DIR = Path(__file__).resolve().parent


def run_script(name: str, payload: Any) -> dict[str, Any]:
    raw = json.dumps(payload, ensure_ascii=False)
    completed = subprocess.run(
        [sys.executable, "-B", str(SCRIPT_DIR / name)],
        input=raw,
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(completed.stdout)


def merge(*items: dict[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for item in items:
        result.update(item)
    return result


def main() -> None:
    parser = build_parser("Run the full humanoid emotional inference pipeline.")
    args = parser.parse_args()
    payload = read_input(args)
    text = text_from_payload(payload)

    signals = run_script("extract_context_signals.py", text)
    schemas = run_script("build_schema_profile.py", signals)
    empathy_function = run_script("build_empathy_function.py", merge(signals, schemas))
    emotions = run_script("infer_emotional_state.py", merge(signals, schemas))
    perspective = run_script("simulate_perspective.py", merge(signals, schemas, emotions))
    support = run_script("evaluate_sympathy_response.py", merge(signals, emotions, perspective))
    policy = run_script("generate_response_policy.py", merge(signals, support))
    validation = run_script(
        "validate_emotional_inference.py",
        merge(signals, schemas, emotions, perspective, support, policy),
    )

    result = {
        "observed": signals,
        "schema_profile": schemas,
        "empathy_function": empathy_function,
        "emotional_inference": emotions,
        "perspective": perspective,
        "support_evaluation": support,
        "response_policy": policy,
        "validation": validation,
    }
    write_json(result, args.indent)


if __name__ == "__main__":
    main()
