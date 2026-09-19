# Curved-surface sensitivity companion interface

This repository owns the exact flat-torus geometry. The curved-surface
sensitivity repository owns Jacobi propagation and industrial path-tolerance
interpretation.

The `flat-geodesic-reference-v1` artifact contains:

- the area-one lattice and shape parameter;
- integer winding and reduced starting point;
- exact lifted cover vector and loop length;
- unit tangent and quotient closure;
- the exact local Gaussian-curvature declaration `K = 0`;
- an arclength interval and canonical geometry digest.

The companion may use `K = 0` and the arclength interval as a numerical
reference. It must not infer quotient closure from curvature alone. Conversely,
this repository does not import or reproduce the companion's Jacobi,
manufacturing-gap, or inspection-coverage calculations.

Regenerate the committed example with:

```bash
uv run --python 3.13 python examples/write_companion_reference.py
```
