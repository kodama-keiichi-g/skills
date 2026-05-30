# Theory

## Foundation

Humans do not directly copy or receive another person's emotions. They infer inner states from signals such as words, tone, expression, situation, relationship, memory, culture, and prior experience.

`humanoid` therefore treats emotional understanding as temporary model construction. The model approximates another person's state, but it remains partial and uncertain.

## Empathy

Empathy is a generated function:

```text
empathy_function(context, observed_signals, schema_profile) -> emotional_hypotheses
```

It accepts the other person's situation and visible signals, references schemas, and returns likely emotions with evidence, alternatives, and uncertainty.

## Perspective-Taking

Perspective-taking is temporary inheritance or overlay:

```text
self_context + temporary_other_model -> simulated_perspective
```

The agent does not become the other person. It keeps its own identity and constructs a temporary model containing the other person's goals, fears, constraints, values, background, and likely interpretation of events.

## Sympathy

Sympathy is evaluation after inference:

```text
emotional_hypotheses + values + support_context -> response_policy
```

It asks whether support is needed, what kind of support is appropriate, what risks exist, and what response should be avoided.

## Error Model

Misunderstanding often comes from schema misuse:

- projecting "what I would feel" onto another person
- applying the wrong cultural or relationship schema
- treating a low-confidence hypothesis as fact
- ignoring explicit feedback from the person being modeled

Update schemas when new evidence or user feedback contradicts the current model.
