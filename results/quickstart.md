# First release: normalized torus, closed geodesic, modular invariance

Overall: PASS

## Mathematical specification

- object: area-one flat torus T_tau = C / Lambda_tau
- metric: flat Euclidean metric on the parallelogram, identified by Lambda_tau
- coordinates: tau = x + i y in the upper half-plane; lattice coords (alpha, beta)
- identifications: z ~ z + m omega1 + n omega2
- admissible_parameters: y > 0; winding (m, n) in Z^2 minus {(0, 0)}
- length_formula: ell_{m,n}(tau) = |m + n tau| / sqrt(y)

## Experiment specification

- tau: 4j
- winding: (1, 1)
- start: (0.15+0.22j)
- basis_change: T: tau |-> tau+1 with (m, n) |-> (m-n, n)
- samples: 256
- declaration: {'schema': 'flat-torus-declaration-v1', 'title': 'First release: normalized torus, closed geodesic, modular invariance', 'tau': '4j', 'winding': (1, 1), 'start': '(0.15+0.22j)', 'representation': {'kind': 'T', 'letters': [('T', 1)], 'reason': 'Change of lattice labels only: tau -> tau+1 and (m, n) -> (m-n, n).'}, 'object_reason': 'Elongated area-one torus from the project brief. Same area as tau = i, different shape.', 'notes': 'Lengths are exact algebraic evaluations. The metric is flat.'}

## Result

- omega1: (0.5+0j)
- omega2: 2j
- generator_lengths: (0.5, 2.0)
- area: 1.0
- loop_length: 2.0615528128088303
- crossings: 2
- closed: True
- tau_after_T: (1+4j)
- winding_after_T: (0, 1)
- loop_length_after_T: 2.0615528128088303
- T_matrix: [[1, 1], [0, 1]]

## Verification

- [PASS] unit area: area=1.0000000000000000 (expected 1) (tol=1e-12)
- [PASS] unit area: area=1.0000000000000000 (expected 1) (tol=1e-12)
- [PASS] reference generators tau=1j: got 1.0000000000000000, 1.0000000000000000; expected 1.0, 1.0 (tol=1e-12)
- [PASS] unit area: area=1.0000000000000000 (expected 1) (tol=1e-12)
- [PASS] reference generators tau=4j: got 0.5000000000000000, 2.0000000000000000; expected 0.5, 2.0 (tol=1e-12)
- [PASS] cover length of (1, 1): analytic=2.0615528128088303, cover span=2.0615528128088303 (tol=1e-12)
- [PASS] closure of (1, 1) on tau=4j: closed=True, wrap gap=1.963e-16, crossings=2, expected crossings >= 1 (tol=1e-10)
- [PASS] T: ell_{m-n,n}(tau+1) = ell_{m,n}(tau): ell_(1, 1)(4j) = 2.0615528128088303, ell_(0, 1)((1+4j)) = 2.0615528128088303 (tol=1e-12)
- [PASS] S: ell_{n,-m}(-1/tau) = ell_{m,n}(tau): ell_(1, 1)(4j) = 2.0615528128088303, ell_(1, -1)(0.25j) = 2.0615528128088303 (tol=1e-12)
- [PASS] T: ell_{m-n,n}(tau+1) = ell_{m,n}(tau): ell_(2, 1)(4j) = 2.2360679774997898, ell_(1, 1)((1+4j)) = 2.2360679774997898 (tol=1e-12)
- [PASS] S: ell_{n,-m}(-1/tau) = ell_{m,n}(tau): ell_(2, 1)(4j) = 2.2360679774997898, ell_(1, -2)(0.25j) = 2.2360679774997898 (tol=1e-12)

## Limitations

- Lengths are exact algebraic evaluations, not integrator outputs.
- A doughnut rendering is topological illustration only; the metric is flat.
- Modular invariance is checked for T and S, not a full fundamental-domain fold.
- Motion through moduli space (hyperbolic geodesics in tau) is not in this release.
