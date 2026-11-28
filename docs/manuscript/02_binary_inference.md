# The binary inference exercise

The Julia model accepts a prior vector $p(x)$ and a likelihood vector $p(y\mid x)$
for the observed outcome. It forms $w_x = p(x)p(y\mid x)$ and computes the evidence
$Z = \sum_x w_x$. When $Z > 0$, the posterior is $w_x / Z$. For a candidate
belief $q$, the implementation evaluates

$$F(q,y) = \sum_x q_x\log q_x - \sum_x q_x\log w_x.$$

On supported observations this equals the Kullback--Leibler divergence from $q$
to the exact posterior minus $\log Z$. The minimum is attained by the exact
posterior. For instance, a fair prior and likelihoods $3/4$ and $1/4$ give evidence
$1/2$ and posterior $(3/4,1/4)$, with minimum $\log 2$. This is an analytic example
of the model arithmetic. At zero evidence the implementation returns no posterior
and records infinite free energy. Positive candidate mass outside joint support
also has infinite contribution. Zero-mass terms use their limiting value.

The Pluto notebook and the headless Julia tests share `Chapters/vfe_model.jl`.
The tests check posterior normalization, the variational minimum, a decrease from
the prior on a supported case, finite interior values and the boundaries. The
separate standard-library Jupyter notebook studies Markov blankets in a Bayesian
network and does not serve as a wrapper for the headless Julia test.
