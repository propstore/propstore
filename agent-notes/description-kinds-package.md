# description-kinds-package

## Goal
Q, 2026-12-22, chose "Build all of it" for the description-kinds spec: the public package, and one PR each in econtop and
propstore. This is the propstore PR. The spec is agent-notes/description-kinds.md in econtop.

Plan: "Build all of it", the propstore part
- [x] Package published: `gh run list --repo propstore/description-kinds`. Done when its CI is green. | Evidence: run 51210925955 success.
- [x] Move onto the package: `uv run --frozen pytest tests/test_lemon_semantics.py`. Done when the affected tests, pyright and lint-imports pass and stored concepts keep their bytes. | Evidence: 104 passed, 0 errors, 3 contracts kept, 24 shipped concepts render identically before and after.
- [x] Fix struct writes on Python 3.11 and 3.12: `uv run --frozen --python 3.12 pytest tests/test_struct_setattr.py`. Done when the tests of the changed types pass on 3.12 and 3.13. | Evidence: 418 passed on 3.12 over the 50 or so files that use them; the scan test failed before the fix. 3.13 is the full suite in CI.
- [x] Open the PR: `gh pr create --repo propstore/propstore`. Done when `gh pr checks` is green. | Evidence: propstore#390, Python 3.13 check passed in 3m21s.

## Decisions and why
- `CoreferenceMergeArgument` and `DescriptionKindMergeProtocol` stay, in lemon/merge_arguments.py: propstore is their only user.
- `DescriptionClaim`, `SlotBinding`, `validate_slot_bindings`, `coreference_argument` (#165), the causal types (#166) and
  `predicted_subject_role` with its weights (part of #162) are deleted: only tests used them.
- `LexicalSense.role_bundles` stays; it is a stored field and belongs to #162.
- same-as moves to 0.2.0 because the package pins it and uv takes one commit of each.

## Surprises
- `object.__setattr__` on a frozen msgspec struct raises TypeError on Python 3.11 and 3.12 and works on 3.13, with msgspec
  0.21.1 and 0.23.0 alike. `requires-python` is `>=3.11`; CI runs only 3.13. 30 classes had 68 such writes; 3 left with the moved types.

## Next step
Q's word to merge propstore#390. The econtop part is on branch `world-lesson` (notes: agent-notes/description-kinds.md there):
`described.py`, passages in things.json and the store record are written; wiring, tests, the live run and its PR follow.
