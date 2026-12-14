# The binary inference exercise

Rows of the Julia likelihood matrix index states, and columns index readings.
The notebook selects the first column by multiplying by a one-hot observation.
Write $w_x=p(x)p(y=1\mid x)$ and $Z=\sum_x w_x$. The two rows are
$(3/4,1/4)$ and $(1/4,3/4)$. With a fair prior the selected weights are
$(3/8,1/8)$, so the evidence is $1/2$ and the posterior
$r=w/Z$ is $(3/4,1/4)$ [@repository].

## A variational objective with fixed data

Let $Q=(q,1-q)$ denote a candidate belief. Substituting $w_x=Zr_x$ for
positive evidence separates the data term from the cost of approximation.

$$
F(Q,y)=\sum_x Q_x(\log Q_x-\log w_x)
      = D_{\mathrm{KL}}(Q\Vert r)-\log Z .
$$ {#eq:binary-observed-vfe}

For positive weights and interior $q$, differentiating gives
$F'(q)=\log(q/(1-q))-\log(w_1/w_2)$ and
$F''(q)=1/[q(1-q)]>0$. The unique minimum is at $q=3/4$ and equals
$\log 2$. Keeping the fair prior incurs an excess
$\tfrac12\log(4/3)$ nats. The plotted grid illustrates the analytic result.

## A check on support

A zero-mass summand contributes zero even when its weight is zero.
Positive candidate mass on a state with zero weight gives infinite cost.
When both weights vanish the conditional posterior is undefined. The Julia
function returns `nothing` for that posterior.

Small positive weights require a separate numerical check. With $q=1$ and
$w_1=10^{-320}$ represented in binary64, the reciprocal overflows. The
shared model computes the difference of logs before multiplication. This
protects a representable input. If a product already rounded to zero when
constructing the joint weights, the original support cannot be recovered
from those weights alone.
