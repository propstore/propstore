from __future__ import annotations

import importlib.util

import provenance_record


def test_provenance_has_one_spelling_in_the_package() -> None:
    """Provenance lives in the ``provenance-record`` package (moved 2026-12-03).

    propstore imports it directly: there is no ``propstore.provenance`` mirror, and
    the import records that were once a second spelling of ``Provenance``
    (2026-07-14) are not reintroduced in the package either.
    """

    assert importlib.util.find_spec("propstore.provenance") is None
    for name in (
        "ImportRunProvenanceRecord",
        "SourceVersionProvenanceRecord",
        "LicenseProvenanceRecord",
        "ExternalStatementProvenanceRecord",
        "ExternalInferenceProvenanceRecord",
        "ExternalStatementAttitude",
    ):
        assert not hasattr(provenance_record, name), f"{name} must not be reintroduced"
