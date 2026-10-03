# Periodic Space

**Trace wraparound paths and compare equivalent representations of flat periodic spaces.**

## Organization

**Notation Systems Inc** is the parent organization: a scientific computing and systems engineering company developing computational instruments, software and interactive environments for understanding and building physical and virtual systems.

The company's development direction connects measurement, state estimation and sensor fusion, scientific modelling, simulation and execution, from materials and machines to interactive worlds.

| Division | Focus |
| --- | --- |
| **Notations Gaming** | Games, graphics, world building, interactive environments and gameplay simulation. |
| **Notations Manufacturing** | Design, machinery integration, process development, fabrication and production systems. |
| **Notations Laboratories** | Research and experimental validation in scientific computing, measurement, physics and chemistry modelling, materials and simulation. |

**Repository role:** Periodic Space contributes flat two dimensional torus geometry, representation comparisons and geodesic reference checks to **Notations Laboratories**. These bounded mathematical tools can inform scientific and interactive simulation development. Interactive applications retain their own state; geometry computations alone do not validate a physical model.

## Instrument role

**Notation Systems develops evidence-backed industrial intelligence and computational instrumentation, connecting domain expertise and observations to bounded, inspectable work.** Its domains remain **PAYLOAD** (physical operations, facilities, materials and logistics, including Caravan), **LANDSHARK** (land/site and spatial constraints), and **TRADEWIND** (contracts, prices and exposure). PayloadOS/ESM govern industrial evidence/state; Dossier Services packages scoped service outputs.

This independently usable reference supplies **flat periodic geometry and representation-invariance checks**. [Notations Systems Terminal (NET)](https://github.com/atomtrapping/Notations-Systems-Terminal) coordinates typed investigations without absorbing the mathematics or altering `flat_torus` identities. Typed composition must respect the declared metric, shape, winding labels and representation; an interface match does not establish mathematical or physical equivalence.

The intended expertise-amplification path is **expert input → reviewed specification → bounded execution → observations and checks → authorized integration/release**. Manufacturing, robotics, materials, GIS/remote sensing, DSP and analytics are workload families, not completed integrations. Notations Gaming is the firm's games/graphics/physics/simulation label; 1792 is a reference production workload, not a reason to treat arbitrary game worlds as flat tori. Evidence, operation, execution and verification remain separate. General capture/rebuild/agent-container work remains a target; logical containers are not OS security sandboxes. Existing formulas, numerical limits, APIs and MIT terms are unchanged. Evaluate accepted useful work alongside human effort, cost, rework and domain-specific validation.

| NET micro-tool | Identity and scope |
| --- | --- |
| User-facing name | **Periodic Space** |
| Proposed NET operation family | `geometry.periodic` |
| Implementation repository | `Flat-Torus-Geodesic-Reference` |
| Existing provider and import | Flat-Torus Geodesic Reference; `flat_torus` |
| Current boundary | Area-one flat two-dimensional tori, lattice representations, integer windings and geodesic reference checks |

`geometry.periodic` is the agreed NET-facing discovery name, not a newly
implemented command. Use the existing library and examples below. The name does
not imply support for arbitrary periodic worlds, higher-dimensional lattices or
curved doughnut geometry. **Surface Path** and **Mesh Path** retain their separate
curved-surface and mesh-geodesic responsibilities.

NET owns session composition and dispatch; this provider owns its reference
geometry. Evidence, operation specifications, execution attempts and verification
records remain distinct. Repository URLs, imports, contracts, retained artifacts
and licence terms are unchanged.

Part of **Notation Systems' computational instrumentation and evidence infrastructure** for industrial and cyber-physical systems.

[Notations Engineering Terminal (CIW)](https://github.com/atomtrapping/Notations-Systems-Terminal) · [Stack map](https://github.com/atomtrapping/Notations-Systems-Terminal/blob/main/docs/STACK.md) · [Component role and interfaces](docs/STACK_ROLE.md)

An exact computational reference for area-one flat tori, geodesic trajectories,
closed-loop lengths, and invariance under changes of lattice representation.

The reusable library import remains `flat_torus`.

This component supplies exact flat-geometry references and representation-invariance
checks for the instrumentation stack. Curved-surface sensitivity remains in its
separate numerical runtime.

The organizing question is:

> What belongs to the underlying mathematical object, what belongs to its
> representation, and what changes when the object itself changes?

## Object and representation

```mermaid
flowchart TD
TAU["Shape parameter tau"] --> L["Area-one lattice"]
  W["Integer winding and start"] --> G["Lifted straight trajectory"]
  L --> G
  G --> E["Exact loop-length formula"]
  G --> P["Wrapped path and edge crossings"]
  TAU --> M["Modular representation change"]
  W --> M
  M --> EW["Transformed shape and winding"]
  EW --> C["Intrinsic-length comparison"]
  E --> C
  P --> R["Reference experiment report"]
  C --> R
```

Solid arrows show implemented algebra, trajectory construction and reference checks. A lattice-basis change moves winding labels with the representation. The metric belongs to the identified flat parallelogram; a curved doughnut rendering is not the underlying geometry. Exact formulas are evaluated numerically with the documented checks.

[Instrumentation diagram atlas](https://github.com/atomtrapping/Notations-Systems-Terminal/blob/main/docs/DIAGRAMS.md).

## What is delivered

| Responsibility | What the testbed demonstrates |
| --- | --- |
| Normalized lattice | Area-one generators `omega1 = y^{-1/2}`, `omega2 = tau * y^{-1/2}`. |
| Closed-loop lengths | Exact formula `ell_{m,n}(tau) = |m + n tau| / sqrt(y)`. |
| Periodic trajectories | Straight lines in the cover, wrapped through the parallelogram, with recorded edge crossings. |
| Equivalent descriptions | `tau -> tau+1` with matching labels `(m, n) -> (m-n, n)` leaves the length unchanged. |
| Fundamental-domain fold | A general SL(2, Z) word in T and S reduces tau to `|Re tau| <= 1/2`, `|tau| >= 1`, with labels moving with the word. |
| Linked explorer | A figure drawn from the same objects the tests use. |
| Companion artifact | Versioned exact flat-geodesic artifact declaring `K = 0`, arclength, unit tangent, closure, and geometry digest. |

The first-release claim remains:

> Construct one normalized torus, trace one closed trajectory, change its
> representation, and demonstrate that the corresponding intrinsic result
> survives.

The fold increment adds: the same claim for an arbitrary SL(2, Z) word,
not only the generators T and S.

## The mathematical object

```text
tau = x + i y,    y > 0
Lambda_tau = y^{-1/2} (Z + tau Z)
T_tau = C / Lambda_tau
ell_{m,n}(tau) = |m + n tau| / sqrt(y)
```

`tau` determines lattice *shape*. The factor `y^{-1/2}` removes area as a
variable. The torus is the quotient obtained by identifying points that
differ by a lattice vector.

Reference cases from the project brief, same area, different shape:

| Shape parameter | First generating length | Second generating length | Fundamental area |
| --- | --- | --- | --- |
| `tau = i` | `1` | `1` | `1` |
| `tau = 4i` | `1/2` | `2` | `1` |

The second torus has a shorter non-contractible loop despite having the
same area.

A basis change is not a shape change. After `tau' = tau + 1` the winding
labels must move with the basis,

```text
(m', n') = (m - n, n)
ell_{m-n, n}(tau + 1) = ell_{m, n}(tau)
```

For a general matrix `g = [[a, b], [c, d]]` with `tau' = g . tau`,

```text
m' = a m - b n,    n' = -c m + d n
```

Comparing the same integer labels before and after a basis change does
not necessarily compare the same trajectory. Using `g^{-1}` on the labels
is correct for a single generator and wrong for a composed word.

## Install and run

Python 3.12 or 3.13 and NumPy are required. [uv](https://docs.astral.sh/uv/)
is the supported runner; a plain virtual environment also works.

```bash
git clone https://github.com/atomtrapping/Flat-Torus-Geodesic-Reference.git
cd Flat-Torus-Geodesic-Reference
uv run --python 3.13 python examples/quickstart.py
uv run --python 3.13 python examples/fold.py
uv run --python 3.13 python examples/write_validation.py
uv run --python 3.13 python examples/write_companion_reference.py
uv run --python 3.13 --with pytest pytest -q
```

Without uv:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e . pytest
PYTHONPATH=src python examples/quickstart.py
PYTHONPATH=src python examples/fold.py
PYTHONPATH=src python examples/write_validation.py
PYTHONPATH=src pytest -q
```

The quickstart writes `results/quickstart.md`. The fold example writes
`results/fold.md`. `write_validation.py` writes JSON commitments under
`validation/` for the CSE experiment harness. The companion example writes
`results/flat-geodesic-reference.{json,md}` for the curved-surface sensitivity
runtime.

To draw views (optional matplotlib extra):

```bash
uv run --python 3.13 --with matplotlib python examples/explorer.py
uv run --python 3.13 --with matplotlib python examples/fold.py
```

The explorer writes `results/explorer.png` from the same `ClosedTrajectory`
the tests close against. The fold figure is a discrete T/S word against
the standard domain, not a hyperbolic geodesic in moduli space.

## Bind a report in the CSE harness

This repo does not import GAT and does not prove. After
`examples/write_validation.py` you can hand the commitment file to CSE:

```bash
python -m gat.demo.experiment_harness \
  --disposition validation/beam-b1-disposition-v1.json \
  --commit path/to/torus-first-release-commitment-v1.json \
  -o out/harness-bundle.json
```

The harness records the digest. It does not change the torus object and
it does not put this algebra in an SP1 guest. Lengths are already
replayable by re-running the experiment.

## Library layout

```text
Normalized lattice and loop lengths
        +
Wrapped trajectories and edge crossings
        +
Modular changes of representation
        +
SL(2, Z) words and fundamental-domain fold
        +
Experiment contract and reports
```

```text
from flat_torus import (
    normalized_lattice,
    loop_length,
    trace_closed_geodesic,
    translate_tau,
    translate_winding,
    fold_to_fundamental_domain,
    word_from_matrix,
    run_first_release,
    run_fold_experiment,
)
```

## Scope and limits

Delivered: one family of area-one flat tori, exact loop lengths, integer
windings, the generators T and S, general SL(2, Z) words, a fundamental-
domain fold, and a parallelogram renderer that does not own the metric.

Outside the implemented scope:

- Continuous paths through moduli space, or the hyperbolic metric on the upper half-plane.
- Translation surfaces beyond the square torus.
- Jacobi fields and nearby-geodesic sensitivity (companion testbed).
- Covariance-manifold interpolation, or intrinsic geodesics on triangle meshes.

The authoritative geometry remains the identified flat parallelogram.

See [docs/SCOPE.md](docs/SCOPE.md) and [docs/METHODS.md](docs/METHODS.md).
The exact cross-project boundary is documented in
[docs/COMPANION-INTERFACE.md](docs/COMPANION-INTERFACE.md).

## Portfolio

| Project | Role |
| --- | --- |
| Periodic Space / Flat-Torus Geodesic Reference | Exact flat geometry, equivalence, and spaces of shapes. |
| [Surface Path / Curved Surface Runtime](https://github.com/atomtrapping/Notations-Surface-RunTime) | Numerical companion: sensitivity of nearby geodesics and path-tolerance applications. |
| [State Estimator](https://github.com/atomtrapping/Notations-Estimator-for-BIM) | Consumer of report digests via the existing CSE experiment harness. |

Contributor invariants are in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
