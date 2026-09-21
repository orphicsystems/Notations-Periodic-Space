# Flat Torus Geodesic Reference in the instrumentation stack

Notation Systems develops computational instrumentation and evidence infrastructure for industrial and cyber-physical systems.
This component owns **exact flat-geometry reference and representation invariants**. The [stack map](https://github.com/giasonpooni/Computational-Instrumentation-Workbench/blob/main/docs/STACK.md) locates all public components and distinguishes implemented paths from specifications and scaffolds.

## Current boundary

| Property | Scope |
| --- | --- |
| Implementation | Executable mathematical reference |
| Workbench connection | Standalone; versioned companion artifact |
| Inputs | An area-normalized lattice, integer winding labels and trajectory declarations. |
| Outputs | Closed-loop lengths, wrapped trajectories, modular-coordinate checks and a flat-geodesic reference artifact. |

A flat quotient torus is distinct from an embedded curved torus. The reference supplies geometry, not Jacobi sensitivity or physical measurements.

## Flat reference artifact boundary

```mermaid
flowchart TD
TAU["Shape and area normalization"] --> L["Declared lattice"]
  L --> V["Lifted cover vector"]
  W["Integer winding and reduced start"] --> V
  V --> A["Loop length, unit tangent and arclength"]
  V --> C["Quotient closure check"]
  A --> R["Versioned reference with geometry digest"]
  C --> R
  L --> R
  K["Flat metric with K equal to zero"] --> R
  R -. "companion reference boundary" .-> S["Curved-surface sensitivity runtime"]
  R -. "report digest boundary" .-> H["External experiment harness"]
```

Solid arrows show local artifact construction; dotted arrows mark documented cross-repository boundaries. The companion may consume curvature and arclength as a numerical reference, but closure follows from the quotient and winding data, not from zero curvature alone. This artifact carries flat geometry, not a measured covariance, Jacobi solution or physical validation claim.

[Instrumentation diagram atlas](https://github.com/giasonpooni/Computational-Instrumentation-Workbench/blob/main/docs/DIAGRAMS.md).

## Interoperability

Integrations use the component's documented contract and an explicit adapter. They preserve source observations, ordered quantities, units, coordinate/frame meaning, time semantics, missingness and declared uncertainty where applicable. An unimplemented field or conversion must be reported as unsupported rather than silently inferred.

Evidence identity names the source record; operation identity names the versioned computation; execution identity names an invocation; result identity names its output; verification identity names a scoped check. These are integration requirements, not a claim that every standalone repository already implements all five record types.

Display names and repository locations do not rename packages, schemas, operation IDs, retained corpus keys or historical runtime pins. CIW integrations use the exact source revisions named in its runtime manifests and operating guides; a provider's current default branch is not a substitute for that binding. Published numerical records retain their original run scope.

## Technical references

- [Overview and runnable instructions](../README.md)
- [docs/COMPANION-INTERFACE.md](COMPANION-INTERFACE.md)
- [docs/METHODS.md](METHODS.md)
- [docs/SCOPE.md](SCOPE.md)

Private customer state, deployment configuration and calibration knowledge are outside this public component description. Applicable repository licenses and source-data rights remain controlling; a shared stack identity is not a license grant or a change of repository visibility.
