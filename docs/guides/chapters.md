# Chapters — computational notes

`Chapters/` holds the reading group's computational notes for the textbook. They
are authored (unlike the generated plaintext) and are meant to be opened and run
interactively.

## Contents

| File | What it is | How to run |
| --- | --- | --- |
| [`VFE.jl`](../../Chapters/VFE.jl) | [Pluto.jl](https://plutojl.org) notebook: a Variational Free Energy Simulator over one binary hidden state and one binary observation, with sliders for the prior and likelihood. Dependencies are pinned in the notebook's embedded manifest (Julia 1.7.3). | [Set up the Pluto launcher](#open-the-pluto-notebook), then load `Chapters/VFE.jl`. |
| [`vfe_model.jl`](../../Chapters/vfe_model.jl) | Shared `VFEModel`: `infer_observation`, `xlogy` and `vfe`, used by notebook and regression suite. | Loaded by both callers; no independent formula copy. |
| [`test_vfe.jl`](../../Chapters/test_vfe.jl) | Dependency-free Julia regression suite for the simulator's mathematics: the exact posterior is normalized, the variational free energy is minimised at the exact posterior, inference lowers free energy below the prior, and F is finite on the interior. | `julia Chapters/test_vfe.jl` |
| [`03_blanket.ipynb`](../../Chapters/03_blanket.ipynb) | Standard Jupyter notebook (Python 3 kernel, standard library only) with study notes for Chapter 3, *The High Road to Active Inference*: Markov blankets in a Bayesian network, surprise minimisation, and the variational free energy. | `jupyter notebook Chapters/03_blanket.ipynb` |

## Open the Pluto notebook

Install [Pluto.jl](https://plutojl.org) in the Julia project used to launch the
browser interface. The notebook's embedded environment is loaded after opening
`Chapters/VFE.jl` and supplies its lesson dependencies. From the repository
root, create a temporary launcher project if you do not already have one. The
first install requires network access.

```bash
pluto_project="$(mktemp -d)"
julia --startup-file=no --project="$pluto_project" -e 'using Pkg; Pkg.add("Pluto")'
julia --startup-file=no --project="$pluto_project" -e 'using Pluto; Pluto.run()'
```

Open `Chapters/VFE.jl` in the Pluto browser interface.

## The model the simulator demonstrates

`VFE.jl` implements static perception: one binary hidden state, one binary
observation, a likelihood, and a posterior over the hidden state. The notebook
defines `F[Q, y] = D_KL[Q(x) || P(x|y)] - ln P(y)`. Both callers use
`vfe_model.jl`. Supported observations retain normalized posteriors and valid
boundary behavior. Impossible observations `(s,l)=(0,1)` and `(1,0)` have no
posterior and infinite free energy; the notebook does not plot a fabricated
posterior or smooth the case with epsilon. Run the headless model with `./run.sh vfe`.

The bounded Julia suite passed, but Pluto is absent from the prepared runtime.
Actual notebook rendering and slider behavior remain unaccepted; headless
mathematics is not visual evidence. Generated measurements remain historical.

## Work the binary inference example

The [Chapter 3 notes](../../Chapters/03_blanket.ipynb) begin with a graph where
`A` and `C` are parents of `B`, and `D` is its only child. Predict the blanket
of `B` before running the first notebook cell. Then use the two remaining
cells to compare surprise at different evidence probabilities and find the
minimum of the KL term for a posterior mass of `0.7`.

For the binary simulator, start with a prior of `(0.3, 0.7)` and likelihoods
of `(0.9, 0.1)` for the observed outcome. Compute the joint masses, their sum
and the normalized posterior. Then try a prior and likelihood for which the
observation is impossible. Run both cases through the same Julia module used
by the Pluto notebook, from the repository root:

```bash
julia --startup-file=no -e '
include("Chapters/vfe_model.jl")
using .VFEModel
supported = infer_observation([0.3, 0.7], [0.9 0.1; 0.1 0.9])
@assert supported.posterior ≈ [27 / 34, 7 / 34]
@assert vfe(supported.posterior[1], supported.joint_probability) ≈ -log(0.34)
println(supported)
impossible = infer_observation([0.0, 1.0], [1.0 0.0; 0.0 1.0])
@assert impossible.posterior === nothing
@assert vfe(0.5, impossible.joint_probability) == Inf
println(impossible)
'
./run.sh vfe
```

The positive-evidence case has posterior mass about `0.794` on the first
state. In the impossible case the evidence is zero, so there is no posterior
to normalize. These commands exercise the shared model and its regression
suite without starting Pluto.

The [education bundle](../../specs/education/parr-2022.json) records this
repository's authored learning units. The
[education gate](../development/validation.md#actual-education-consumer)
checks that bundle with the explicitly selected courses producer.

## Notes for contributors

- Change the shared `vfe_model.jl` contract and its real boundary tests together;
  do not reintroduce a separate formula copy in either caller.
- The Pluto notebook is interactive and is deliberately not executed in CI, and
  it is deliberately not converted to a Generalized Notation Notation (GNN)
  document — see [`../REVIEW_LOG_2026-11-01.md`](../../REVIEW_LOG_2026-11-01.md)
  and [`../TODO.md`](../../TODO.md) J1. Do not make either change without a request
  that asks for exactly that.
- The notebook's three code cells are executed by hand; their assertions should
  pass.
