"""Exact flat-geodesic handoff for the curved-surface sensitivity companion.

This module exports facts owned by the flat torus: the lifted cover vector,
exact loop length, unit tangent, quotient closure, and zero Gaussian
curvature. It does not propagate a Jacobi field.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json

from .lattice import NormalizedLattice, normalized_lattice
from .lengths import Winding
from .reports import canonical_digest
from .trajectories import trace_closed_geodesic

REFERENCE_SCHEMA = "flat-geodesic-reference-v1"
REFERENCE_CLAIM_SCOPE = "exact-flat-geodesic-reference"


def _complex_pair(value: complex) -> dict[str, float]:
    return {"re": float(value.real), "im": float(value.imag)}


@dataclass(frozen=True)
class FlatGeodesicReference:
    """Exact local and global facts for one closed flat-torus geodesic."""

    lattice: NormalizedLattice
    winding: Winding
    start: complex
    cover_vector: complex
    length: float
    unit_tangent: complex
    closed: bool

    @property
    def gaussian_curvature(self) -> float:
        return 0.0

    def geometry_payload(self) -> dict[str, object]:
        return {
            "tau": _complex_pair(self.lattice.shape.tau),
            "omega1": _complex_pair(self.lattice.omega1),
            "omega2": _complex_pair(self.lattice.omega2),
            "area": float(self.lattice.area()),
            "winding": [int(self.winding.m), int(self.winding.n)],
            "start": _complex_pair(self.start),
            "cover_vector": _complex_pair(self.cover_vector),
            "length": float(self.length),
            "unit_tangent": _complex_pair(self.unit_tangent),
            "closed": bool(self.closed),
            "gaussian_curvature": self.gaussian_curvature,
            "arclength_interval": [0.0, self.length],
        }

    def as_dict(self) -> dict[str, object]:
        geometry = self.geometry_payload()
        return {
            "schema": REFERENCE_SCHEMA,
            "claim_scope": REFERENCE_CLAIM_SCOPE,
            "source_repository": "giasonpooni/Flat-Torus-Geodesic-Reference",
            "consumer_repository": "giasonpooni/Curved-Surface-Geodesic-Sensitivity-Runtime",
            "geometry": geometry,
            "geometry_digest": canonical_digest(geometry),
            "handoff": {
                "quantity": "declared-curvature-profile",
                "curvature_model": "constant",
                "gaussian_curvature": 0.0,
                "arclength_interval": [0.0, self.length],
            },
            "limitations": [
                "Zero local curvature does not encode quotient edge identifications.",
                "This reference does not propagate Jacobi fields or manufacturing tolerances.",
                "The exact closed-loop claim applies to the declared integer winding.",
            ],
        }


def flat_geodesic_reference(
    tau: complex | float | NormalizedLattice,
    m: int,
    n: int,
    *,
    start: complex = 0j,
) -> FlatGeodesicReference:
    """Construct an exact flat-geodesic reference without duplicating sensitivity logic."""
    lattice = tau if isinstance(tau, NormalizedLattice) else normalized_lattice(tau)
    trajectory = trace_closed_geodesic(lattice, m, n, start=start, samples=2)
    vector = lattice.lattice_vector(m, n)
    return FlatGeodesicReference(
        lattice=lattice,
        winding=Winding(m, n),
        start=trajectory.start,
        cover_vector=vector,
        length=float(trajectory.length),
        unit_tangent=vector / trajectory.length,
        closed=bool(trajectory.closed),
    )


def format_companion_reference(reference: FlatGeodesicReference) -> str:
    payload = reference.as_dict()
    geometry = payload["geometry"]
    return "\n".join(
        [
            "# Flat-geodesic companion reference",
            "",
            f"Schema: `{payload['schema']}`.",
            "",
            f"Claim scope: **{payload['claim_scope']}**.",
            "",
            f"- Winding: `{geometry['winding']}`.",
            f"- Exact loop length: `{geometry['length']:.12g}`.",
            f"- Gaussian curvature: `{geometry['gaussian_curvature']:.1f}`.",
            f"- Closed in the quotient: `{geometry['closed']}`.",
            f"- Geometry digest: `{payload['geometry_digest']}`.",
            "",
            "This artifact hands exact flat geometry to the curved-surface",
            "sensitivity companion. It does not contain a Jacobi result.",
        ]
    )


def write_companion_reference(
    output_directory: Path,
    reference: FlatGeodesicReference,
) -> tuple[Path, Path]:
    output_directory.mkdir(parents=True, exist_ok=True)
    json_path = output_directory / "flat-geodesic-reference.json"
    markdown_path = output_directory / "flat-geodesic-reference.md"
    json_path.write_text(json.dumps(reference.as_dict(), indent=2) + "\n", encoding="utf-8")
    markdown_path.write_text(format_companion_reference(reference) + "\n", encoding="utf-8")
    return json_path, markdown_path
