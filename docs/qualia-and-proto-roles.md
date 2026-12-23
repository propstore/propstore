# Qualia And Proto-Roles

WS-A Phase 3 adds the first executable layer above the lemon concept container.
The implementation follows the workstream's non-Davidsonian decision: there is
no `Event` type and no primitive event identity. Description-kinds are concepts;
particular descriptions are claims; coreference is represented by an argument
for merging descriptions at render time.

## Pustejovsky Qualia

`propstore.core.lemon.qualia` implements the four qualia roles from
Pustejovsky 1991:

- `formal`
- `constitutive`
- `telic`
- `agentive`

Each `QualiaReference` points at an `OntologyReference`, may carry a
`TypeConstraint`, and must carry `Provenance`. `coerce_via_qualia` returns an
explicit `CoercedReference` with a role path and composed provenance, so type
coercion is inspectable rather than an implicit rewrite. `purposive_chain`
recovers TELIC chains such as X affords Y and Y affords Z.

## Dowty Proto-Roles And Description-Kinds

`DescriptionKind`, `ParticipantSlot`, `ProtoRoleBundle`, `GradedEntailment` and
`OntologyReference` come from the
[description-kinds](https://github.com/propstore/description-kinds) package.
A slot's proto-role entailments are bounded to `[0, 1]`, and missing provenance
is a construction error. Project initialization builds the shipped kinds from
`_resources/concepts/phase3_seed.yaml`, and `Concept` stores them on a sense.

Propstore does not bind claims to a kind's slots. The package's `Description`
does that for other users; in propstore a claim stays the only semantic claim.

## Coreference

`propstore.core.lemon.merge_arguments` holds merge hypotheses and
`propstore.core.lemon.coreference` resolves them.
Coreference is represented as merge hypotheses inside `CoreferenceQuery`, not
as a stored identity fact. The query exposes a `dung.ArgumentationFramework`;
cluster results are computed under a requested Dung semantics, `grounded` or
`preferred`, so grounded semantics can withhold a cluster while preferred
semantics surfaces rival clusters without changing the stored merge hypotheses.

## Temporal Anchoring

`propstore.core.lemon.temporal` defines `DescriptionTemporalAnchor`,
`AllenRelation`, and `description_temporal_relation`. The module intentionally
reuses `KindType.TIMEPOINT` and `ConditionSolver`: Allen relations between
description-claim intervals are checked conditions over `left_from`,
`left_until`, `right_from`, and `right_until`, so the existing TIMEPOINT
ordering guarantees still apply and no event-specific temporal solver exists.

## Worldline Review

`propstore/worldline/trace.py`, `revision_capture.py`, and
`argumentation.py` were reviewed for this slice. They currently capture
resolution steps, revision state, and argumentation state over existing active
claims. They are not changed in this slice because description-claims do not yet
have a persisted claim-document shape for worldline to consume. The intended
adoption point is the later Phase 3 claim/seed slice: once description-claims
are concrete claim records, worldline should treat them as an agent's
description trajectory rather than introducing a parallel event trajectory.

## Lexical Senses

`LexicalSense` now carries optional Phase 3 semantic structure:

- `qualia: QualiaStructure | None`
- `description_kind: DescriptionKind | None`
- `role_bundles: Mapping[str, ProtoRoleBundle] | None`

This keeps Phase 3 semantics at the sense level, where the workstream places
Pustejovsky qualia, description-kind structure, and Dowty role entailments.

## Tests

`tests/test_lemon_semantics.py` covers qualia coercion, TELIC chain recovery,
Dung-backed coreference and Allen/TIMEPOINT description-temporal reduction,
including Hypothesis properties. `tests/test_proto_role_grades.py` covers slot
grades through the stored `Concept`. Slot, grade and description rules are
tested in the description-kinds package.
