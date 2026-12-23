"""Merge-argument DATA for coreference between description claims.

Coreference between description claims is NOT a stored fact. It is a defeasible
*merge argument* (:class:`CoreferenceMergeArgument`) that says "these claims may
denote the same thing". Whether two claims actually corefer is decided at RENDER
time by running Dung argumentation over the merge arguments — see
:mod:`propstore.core.lemon.coreference`. This module holds only the argument DATA
and the merge *protocol* (arguments + their attacks); it deliberately imports NO
argumentation engine (architecture boundary — enforced by
``tests/test_lemon_boundaries.py``). The render-time consumer crosses that
boundary by calling the ``argumentation`` package directly.
"""

from __future__ import annotations

import msgspec
from provenance_record import Provenance


class CoreferenceMergeArgument(msgspec.Struct, frozen=True, forbid_unknown_fields=True):
    """A defeasible argument that some description claims corefer.

    ``supports`` are the claim ids this argument would merge if accepted. This is
    plain argument DATA; acceptance is decided by the render-time Dung query.
    """

    argument_id: str
    description_claim_ids: tuple[str, ...]
    supports: tuple[str, ...]
    provenance: Provenance
    attacks: tuple[str, ...] = ()


class DescriptionKindMergeProtocol(
    msgspec.Struct, frozen=True, forbid_unknown_fields=True
):
    """A set of coreference merge arguments and the attacks among them."""

    merge_arguments: tuple[CoreferenceMergeArgument, ...]
    attacks: tuple[tuple[str, str], ...] = ()

    @property
    def argument_ids(self) -> frozenset[str]:
        return frozenset(argument.argument_id for argument in self.merge_arguments)

    def __post_init__(self) -> None:
        unknown = {
            argument_id
            for attack in self.attacks
            for argument_id in attack
            if argument_id not in self.argument_ids
        }
        if unknown:
            raise ValueError(
                f"coreference attacks reference unknown arguments: {sorted(unknown)!r}"
            )
