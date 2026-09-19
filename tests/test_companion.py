from __future__ import annotations

import json

import pytest

from flat_torus import flat_geodesic_reference, write_companion_reference
from flat_torus.companion import REFERENCE_CLAIM_SCOPE, REFERENCE_SCHEMA


def test_flat_reference_owns_exact_geometry_not_jacobi_propagation() -> None:
    reference = flat_geodesic_reference(0.25 + 1.25j, 2, 1, start=0.1 + 0.2j)
    payload = reference.as_dict()
    assert payload["schema"] == REFERENCE_SCHEMA
    assert payload["claim_scope"] == REFERENCE_CLAIM_SCOPE
    assert payload["consumer_repository"].endswith("-Sensitivity-Runtime")
    assert reference.gaussian_curvature == 0.0
    assert abs(reference.unit_tangent) == pytest.approx(1.0)
    assert reference.length == pytest.approx(abs(reference.cover_vector))
    assert reference.closed
    assert payload["handoff"]["quantity"] == "declared-curvature-profile"
    assert "jacobi" not in json.dumps(payload["geometry"]).lower()


def test_geometry_digest_is_stable() -> None:
    first = flat_geodesic_reference(1j, 1, 1).as_dict()
    second = flat_geodesic_reference(1j, 1, 1).as_dict()
    assert first["geometry_digest"] == second["geometry_digest"]
    assert len(first["geometry_digest"]) == 64


def test_companion_reference_round_trips(tmp_path) -> None:
    reference = flat_geodesic_reference(4j, 1, 0)
    json_path, markdown_path = write_companion_reference(tmp_path, reference)
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload["geometry"]["length"] == pytest.approx(0.5)
    assert "does not contain a Jacobi result" in markdown_path.read_text(encoding="utf-8")
