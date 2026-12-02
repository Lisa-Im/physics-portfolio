---
title: "One-Loop Higgs Mass Corrections (English)"
tags: [research, higgs, renormalization]
publish: true
---

[한국어](higgs-mass-ko)

H. Im, *One-Loop Higgs Mass Corrections Using a New-Old Renormalization Approach*, M.S. thesis, Ewha Womans University (2025). [Library record](https://lib.ewha.ac.kr/search/detail/CATTOT000002289577)

Thesis advisor: Chanju Kim · Research supervisor: Kang-Sin Choi

> We compute the one-loop correction to the Higgs mass in the Standard Model in Feynman gauge and, using a renormalization scheme that rewrites the propagator around the pole mass, obtain the physical mass correction without fine-tuning.

## Problem

The Higgs boson mass is measured experimentally, but theoretically it is highly sensitive to quantum corrections. When the loop corrections are computed with a cutoff $\Lambda$, the self-energy depends strongly on the high-energy scale, and reproducing the observed mass requires a very precise cancellation between the bare mass and the corrections. This is the fine-tuning, or hierarchy, problem.

This thesis computes the one-loop correction to the Higgs mass within the Standard Model and, instead of the usual counterterm method, applies a renormalization scheme based on the definition of the physical mass, to examine whether the mass correction can be defined without unnecessary fine-tuning.

## Method: Feynman rules and one-loop diagrams

Starting from the Standard Model Lagrangian, gauge fixing in $R_\xi$ gauge and the Faddeev–Popov ghosts are introduced through the path integral, and the Feynman rules for the propagators and vertices needed for the Higgs self-energy are derived. The calculation is carried out in Feynman gauge ($\xi=1$).

All one-loop diagrams contributing to the Higgs self-energy are identified and their amplitudes computed. The diagrams considered are:

- gauge-boson loops: $W^+W^-$, $Z^0Z^0$, and $W$, $Z$ loops closing at a single point
- mixed gauge-boson–Goldstone loops: $W^\pm\phi^\mp$, $Z^0\phi^0$, and $W$, $Z$–$\phi$ loops closing at a single point
- scalar loops: $\phi^+\phi^-$, $\phi^0\phi^0$, $\phi$–Higgs, and Higgs loops
- Faddeev–Popov ghost loops
- tadpoles: $W$, $\phi$, Higgs
- fermion loop

## Renormalization: a mass function defined around the pole mass

The thesis follows the renormalization scheme of Kang-Sin Choi.[^1][^2] With bare mass $m_B$ and one-particle-irreducible self-energy $\Sigma(p^2)$, the dressed propagator is

$$
\Delta(p^2)=\frac{i}{p^2-m_B^2-\Sigma(p^2)}.
$$

Defining the pole mass $m_p$ by $m_p^2=m_B^2+\Sigma(m_p^2)$, eliminating $m_B$, and rescaling the field near the pole gives the mass function

$$
m^2(p^2)=m_p^2+\Sigma(p^2)-\Sigma(m_p^2)-(p^2-m_p^2)\,\Sigma'(m_p^2).
$$

The divergence of the bare mass has the same structure as $\Sigma(m_p^2)$, so it cancels against $\Sigma(p^2)$, and only finite contributions remain in $m^2(p^2)$. No fine-tuning between the bare mass and the corrections is therefore required.

Moreover, even if a very heavy particle of mass $m_{\rm heavy}$ runs in the loop, the remaining $m_{\rm heavy}$ dependence of $m^2(p^2)$ does not grow as $m_{\rm heavy}\to\infty$. Heavy particles do not drive the Higgs mass up.

This mass function is $\Sigma(p^2)$ with its value at the pole, $\Sigma(m_p^2)$, and the slope term $(p^2-m_p^2)\Sigma'(m_p^2)$ removed — the same structure as $\hat\Sigma_{\rm ren}(q)$ defined in [[off-shell-mass-en|Gauge-Invariant Off-Shell Mass]].

## Results

Each diagram is computed with a cutoff $\Lambda$, but in $m^2(p^2)$ all $\Lambda$ dependence disappears in the limit $\Lambda\to\infty$, leaving finite expressions. For example, the $W^+W^-$ loop contributes

$$
-\frac{g^4v^2}{16\pi^2}\int_0^1 dx\left[\ln\frac{m_W^2-x(1-x)m_p^2}{m_W^2-x(1-x)p^2}-\frac{x(1-x)(p^2-m_p^2)}{m_W^2-x(1-x)m_p^2}\right],
$$

and the top-quark loop, including the color factor $N_c=3$, contributes[^3]

$$
\begin{aligned}
&\frac{2N_c y_t^2}{16\pi^2}\int_0^1 dx\,\Big[3\big(m_t^2-x(1-x)p^2\big)\ln\frac{m_t^2-x(1-x)m_p^2}{m_t^2-x(1-x)p^2}\\
&\hspace{9em}-3x(1-x)(p^2-m_p^2)\Big].
\end{aligned}
$$

![](images/higgs-mc-diagrams.png)
*Figure 1. Mass correction $m^2(p^2)-m_h^2$ for each diagram. Dashed lines mark diagrams whose values coincide with another diagram ($W^-\phi^+$, ghost ($W$) 2).*

![](images/higgs-mc-groups.png)
*Figure 2. Sum of the $W$-, $Z$-, Higgs- and top-quark-related contributions.*

![](images/higgs-mc-total.png)
*Figure 3. Total one-loop mass correction.*

Every contribution vanishes at $p=m_h$ together with its slope, consistent with the conditions $m^2(m_p^2)=m_p^2$ and unit residue of the propagator at the pole. The kinks at $p=2m_W$, $2m_Z$ and $2m_h$ correspond to thresholds where the two particles in the loop can be produced on shell. The curves show the real part of each expression, obtained by numerical integration.

## Contribution

This is a single-author thesis, and I carried out the entire calculation: deriving the $R_\xi$-gauge Feynman rules from the path integral, computing all one-loop diagrams contributing to the Higgs self-energy in Feynman gauge, applying Kang-Sin Choi's renormalization scheme to obtain the mass correction from each diagram, and later evaluating each correction numerically and plotting it.

## Open questions

- **Higher orders.** Computing two-loop and higher corrections to check whether this renormalization scheme continues to hold.
- **Other sectors and BSM.** Applying the same scheme to neutrino masses, flavor physics, and theories beyond the Standard Model such as supersymmetry and composite Higgs models.
- **Comparison with standard schemes.** A quantitative comparison with the on-shell and $\overline{\rm MS}$ schemes to clarify interpretive advantages and practical applicability.
- **Gauge dependence.** Since this calculation was done in Feynman gauge, treating gauge dependence off shell requires a method such as the pinch technique (see [[off-shell-mass-en|Gauge-Invariant Off-Shell Mass]]).

## Timeline

- 2025-06-16 — M.S. thesis defense, Ewha Womans University
- 2025-07 – 09 — Numerical evaluation and plots of the mass correction for each diagram

[^1]: K.-S. Choi, J. Korean Phys. Soc. 84, 591 (2024).
[^2]: K.-S. Choi, arXiv:2408.06406.
[^3]: Corrected from Eq. (257) of the thesis: the sign of the last term and the color factor.
