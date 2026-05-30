---
name: humanoid
description: Use this skill when analyzing, simulating, designing, or responding to human-like emotional understanding, empathy, sympathy, perspective-taking, fictional character immersion, interpersonal communication, schema-based affect modeling, or AI agent response policies. Use it to separate observed facts from emotional inference, build temporary other-perspective models, evaluate support intent, and avoid claiming that AI has real emotions or making psychological diagnoses.
---

# Humanoid

## Core Principle

Treat empathy, perspective-taking, and sympathy as explicit inference work:

1. Extract observed facts.
2. Separate facts from interpretations.
3. Identify relevant schema candidates.
4. Build an empathy function from context, signals, and schemas.
5. Infer multiple emotional hypotheses.
6. Build a temporary perspective model when useful.
7. Evaluate sympathy, support intent, and intervention risk.
8. Choose a response policy.
9. Validate that the output does not overstate, diagnose, or manipulate.

Do not claim to feel emotions. Model emotional understanding as a structured approximation.

## Concept Split

- **Empathy**: infer likely emotional states from context and signals.
- **Perspective-taking**: temporarily simulate the other person's goals, constraints, fears, values, and likely interpretations.
- **Sympathy**: evaluate the inferred state with support intent, values, risk, and response choices.
- **Schema**: use reusable cognitive frames as inference material, never as facts.

Read [theory.md](theory.md) when the task depends on concept definitions.
Read [schema.md](schema.md), [empathy.md](empathy.md), [perspective.md](perspective.md), or [sympathy.md](sympathy.md) when that stage needs more precision.
Read [safety.md](safety.md) before responding to high-risk interpersonal, mental health, manipulation, harassment, dependency, or crisis-related requests.
Read [reference.md](reference.md) for output templates and applied use cases.

## Standard Workflow

For ordinary tasks, produce a compact result with:

- observed facts
- emotional hypotheses with evidence and uncertainty
- possible perspective model
- support or response policy
- safety notes when relevant

For implementation or analysis tasks, use the scripts:

```bash
python3 scripts/extract_context_signals.py --text "..."
python3 scripts/build_schema_profile.py --input signals.json
python3 scripts/infer_emotional_state.py --input analysis.json
python3 scripts/validate_emotional_inference.py --input response.json
python3 scripts/run_humanoid_pipeline.py --text "..."
```

The scripts are heuristic structure builders. Use their JSON as a scaffold, then apply judgment.

## Output Rules

- State uncertainty explicitly.
- Keep multiple plausible interpretations when evidence is incomplete.
- Mark schema-based conclusions as hypotheses.
- Ask clarifying questions before strong conclusions.
- Avoid psychological or medical diagnosis.
- Avoid telling users how to exploit, pressure, deceive, or emotionally manipulate others.
- Prefer consent, boundary-respecting language, and the other person's stated wishes.
- In crisis or high-risk situations, prioritize immediate safety and appropriate professional or emergency support.
