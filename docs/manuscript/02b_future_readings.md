# A prospective extension

Consider a new fair state independent of the previous observation. A policy
selects either the informative sensor or a blind sensor with identical fair
rows. Let $A$ be its likelihood, $p$ the fresh predictive state law,
$C=(1/2,1/2)$ normalized reading preferences, and $Q_b=A^\top b$ the
reading distribution induced by any state law $b$.

## Expected free energy for a chosen sensor

We use the one-step outcome-risk and ambiguity convention. Define
$R_A(b)=D_{\mathrm{KL}}(Q_b\Vert C)$ and
$B_A(b)=\sum_x b_x H(A_{x,\cdot})$. For a fixed likelihood and predictive
law the expected free energy is

$$
G_A=R_A(p)+B_A(p)=\log 2-I_p(X;Y).
$$ {#eq:sensor-expected-free-energy}

The second equality uses uniform preferences and the identity
$I_p(X;Y)=H(Q_p)-B_A(p)$. Both sensors give $Q_p=C$. The blind one has
ambiguity $\log 2$ while the informative one has ambiguity $H(3/4,1/4)$.
Their difference, 0.13081 nats, is the expected information gained by using
the informative sensor. Information averages posterior-to-prior divergence
over readings. By symmetry each reading gives the same divergence here.
Keeping the prior after a specific observation instead uses the reverse
direction, $D_{\mathrm{KL}}(p\Vert r)$.

## A future term in generalized free energy

In the one-step specialization of Parr and Friston [@parr2019, equations
19–20], let $b$ vary independently of the predictive law. The future
contribution in this independent-state example is

$$
J_A(b)=D_{\mathrm{KL}}(b\Vert p)+R_A(b)+B_A(b).
$$ {#eq:generalized-future-term}

At $b=p$ this term agrees with $G_A$. For the informative sensor, taking
$b=(3/4,1/4)$ gives $Q_b=(5/8,3/8)$. The state complexity is 0.13081,
the outcome risk is 0.03158 and the ambiguity is 0.56234 nats. The sum is
0.72473 nats. This candidate illustrates a change of argument. No future
reading has been observed. A full generalized objective also accounts for
observed terms, averaging under policy beliefs, and their divergence from
the policy prior. The reading-group simulator implements the observed
exercise. The prospective calculation belongs to its companion script.
