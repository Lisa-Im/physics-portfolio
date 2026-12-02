---
title: "Gauge-Invariant Off-Shell Mass (English)"
tags: [research, gauge-invariance, pinch-technique]
publish: true
---

[한국어](off-shell-mass-ko)

K.-S. Choi and H. Im, *Gauge-Invariant Off-Shell Mass*, [arXiv:2607.08426](https://arxiv.org/abs/2607.08426) [hep-th] (2026).

> We extend the pinch technique to fermion lines of arbitrary length, show that the $R_\xi$ gauge dependence cancels across the full set of diagrams, and use this to define a fermion mass function that is gauge-invariant off shell.

## Problem

In quantum field theory the mass of a fermion is usually defined by the pole of its propagator. The pole mass is independent of the gauge parameter (Nielsen identity) and is interpreted as the physical mass. In scattering processes, however, fermions mostly appear as internal lines, i.e. off shell, and the information about their mass is carried by the self-energy $\Sigma(q)$.

In $R_\xi$ gauge the gauge-boson propagator splits into a Feynman-gauge part and a longitudinal part,

$$
\Delta^{ab}_{\mu\nu}(\ell)=\delta^{ab}\left[\frac{-i\,g_{\mu\nu}}{\ell^2}
+ i(1-\xi)\frac{\ell_\mu\ell_\nu}{\ell^4}\right].
$$

Because of the longitudinal part, the one-loop self-energy contains a gauge-dependent piece $\Sigma_P(q)=(1-\xi)(\slashed{q}-m)\,\Omega(q)$, which vanishes on shell ($\slashed{q}=m$) but survives off shell.

The full scattering amplitude is gauge-independent, so the $\xi$ dependence of the self-energy cancels only when it is combined with that of the vertex and box diagrams. Extracting from the amplitude a self-energy that is independent of $\xi$ is therefore very difficult. This work addresses the problem with the pinch technique.

## Calculation: fermion lines of arbitrary length

Consider a quark line with $n+1$ external photons attached, and hence $n$ internal propagators:

$$
\mathcal{M}_n=\bar{u}(p')\,\gamma^{\mu_1}S(q_1)\gamma^{\mu_2}\cdots
\gamma^{\mu_n}S(q_n)\gamma^{\mu_{n+1}}\,u(p).
$$

We consider all one-loop diagrams obtained by attaching a single virtual gluon. The two gluon vertices $-ig\,t^a\gamma^\mu$ and $-ig\,t^b\gamma^\nu$, together with the $\delta^{ab}$ of the propagator, give the color factor $t^at^a=C_F$. Since all external bosons are photons, no non-Abelian vertex appears; QED corresponds to $C_F\to1$, $g\to e$.

The diagrams are classified by the number $k$ of external photon vertices lying between the two ends of the virtual gluon. $k=0$ is a self-energy insertion on an internal propagator ($n$ diagrams), and for $k\ge1$ there are $n-k+2$ diagrams. $k=n+1$ is the single diagram in which the gluon connects the two ends of the fermion line.

![](images/off-shell-mass-k-topology.png)
*Figure 1. One-loop diagram with a single virtual gluon attached to a quark line carrying $n+1$ external photons. Diagrams are classified by the number $k$ of external photon vertices between the two ends of the gluon.*

The $\xi$-dependent part of each diagram comes from the longitudinal term. When $\ell_\mu$ produces $\slashed{\ell}$ on the fermion line, the Ward–Takahashi identity

$$
\slashed{\ell}=i\left[S^{-1}(q+\ell)-S^{-1}(q)\right]
$$

removes a neighboring propagator (pinch), leaving a sum of terms with one propagator fewer. Terms of the form $(\slashed{p}-m)u(p)$ that arise on the external fermion legs vanish by the on-shell condition.

![](images/off-shell-mass-paper-fig2.png)
*Figure 2. The case $n=1$ (Compton). For each of the four topologies — self-energy ($\mathcal{S}$), vertex ($\mathcal{R}$, $\mathcal{L}$) and box ($\mathcal{B}$) — the two ends of the longitudinal term are pinched to the left (L) or right (R). The dotted line is the longitudinal gauge boson that remains after pinching. (Figure 2 of the paper)*

Listing all of the resulting terms, each term from class $k$ pairs with a term of opposite sign from class $k-1$ or $k+1$ and cancels. The cancellation is complete only when all classes from $k=0$ to $k=n+1$ are summed; no single class is free of $\xi$ dependence on its own. As a result, for arbitrary $n$ the $\xi$-dependent part cancels entirely, and what remains is the Feynman-gauge ($\xi=1$) part.

## Result: gauge-invariant off-shell mass

This cancellation defines a generalized self-energy $\hat\Sigma(q)$ that is independent of the gauge parameter and equals the Feynman-gauge self-energy,

$$
\hat\Sigma(q)=\Sigma_\xi(q)\big|_{\xi=1}.
$$

Renormalizing on shell,

$$
\hat\Sigma_{\rm ren}(q)=\hat\Sigma(q)-\hat\Sigma(m)-(\slashed{q}-m)\,\hat\Sigma'(m),
$$

we define the mass function

$$
m(q)=m+\hat\Sigma_{\rm ren}(q),
$$

where $m$ is the physical mass, i.e. the observed value. By the on-shell conditions, $m(q)$ satisfies $m(m)=m$ at the pole, and since $\hat\Sigma$ does not depend on $\xi$, it is gauge-invariant at every $q$ ($\partial m/\partial\xi=0$). The fermion mass can thus be treated not as a single number but as a function of momentum defined off shell.

The paper also decomposes the same self-energy as $\hat\Sigma(q)=\hat A(q^2)\,\slashed{q}+\hat B(q^2)$ and defines an infrared-finite scalar mass function

$$
\hat M(q^2)=\frac{m_B+\hat B(q^2)}{1-\hat A(q^2)},
$$

presented as a gauge-invariant quantity that can be compared with the mass functions obtained from Schwinger–Dyson equations and lattice calculations.

## Contribution

I carried out the calculations in this paper. Applying the pinch technique to the full set of one-loop diagrams in which a single virtual gauge boson is attached to a fermion line of arbitrary length ($n$ internal propagators) with external photons, I showed that all $R_\xi$ gauge-dependent parts cancel.

## Open questions

- **External gluons.** When the external bosons are gluons, the longitudinal part of the three-gluon vertex induces additional pinches, and ghosts enter as well. The next goal is to see how the cancellation structure found for external photons extends to this case.
- **Multiple loops.** A general statement that the same cancellation holds for any number of loops is needed. As a first step, it remains to check explicitly at two loops that the cancellation takes place across the full set of diagrams.

## Timeline

- 2026-03-04 — Talk at the Sogang journal club, "Renormalization and Gauge dependency"
- 2026-04-01 — Talk at the Sogang journal club, review of the pinch technique of Binosi and Papavassiliou
- 2026-04 — Talk at the Ewha Graduate Alumni Scholarship Symposium, "Gauge-invariant off-shell mass"
- 2026-07-09 — arXiv release (arXiv:2607.08426)
