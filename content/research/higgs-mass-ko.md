---
title: "One-Loop Higgs Mass Corrections (한국어)"
tags: [research, higgs, renormalization]
publish: true
---

[English](higgs-mass-en)

H. Im, *One-Loop Higgs Mass Corrections Using a New-Old Renormalization Approach*, 석사학위 논문, 이화여자대학교 (2025). [도서관](https://lib.ewha.ac.kr/search/detail/CATTOT000002289577)

지도교수 김찬주 · 연구 지도 최강신

> 표준모형에서 Higgs 질량의 1-loop 보정을 Feynman gauge에서 계산하고, pole mass를 기준으로 propagator를 다시 쓰는 재규격화 방식으로 fine-tuning 없이 물리적인 질량 보정을 얻는다.

## 문제

Higgs boson의 질량은 실험으로 측정되지만, 이론적으로는 quantum correction에 매우 민감하다. loop 보정을 cutoff $\Lambda$로 계산하면 self-energy가 높은 에너지 scale에 크게 의존하고, 관측된 질량을 맞추려면 bare mass와 보정이 아주 정밀하게 상쇄되어야 한다. 이것이 fine-tuning 문제, 또는 hierarchy 문제이다.

이 논문은 표준모형 안에서 Higgs 질량의 1-loop 보정을 직접 계산하고, 보통의 counterterm 방식 대신 physical mass의 정의에 기반한 재규격화 방식을 적용하여, 불필요한 fine-tuning 없이 질량 보정을 정의할 수 있는지를 살펴본다.

## 방법: Feynman rule과 1-loop 다이어그램

표준모형의 Lagrangian에서 출발하여 path integral로 $R_\xi$ gauge의 gauge fixing과 Faddeev–Popov ghost를 도입하고, 이로부터 Higgs self-energy 계산에 필요한 propagator와 vertex의 Feynman rule을 유도했다. 계산은 Feynman gauge($\xi=1$)에서 진행했다.

Higgs self-energy에 기여하는 1-loop 다이어그램을 모두 골라 각각의 산란 진폭을 계산했다. 고려한 다이어그램은 다음과 같다.

- gauge boson loop: $W^+W^-$, $Z^0Z^0$, 한 점에서 닫히는 $W$·$Z$ loop
- gauge boson과 Goldstone boson이 섞인 loop: $W^\pm\phi^\mp$, $Z^0\phi^0$, 한 점에서 닫히는 $W$·$Z$–$\phi$ loop
- scalar loop: $\phi^+\phi^-$, $\phi^0\phi^0$, $\phi$–Higgs, Higgs loop
- Faddeev–Popov ghost loop
- tadpole: $W$, $\phi$, Higgs
- fermion loop

## 재규격화: pole mass를 기준으로 한 mass function

이 논문은 최강신 교수의 재규격화 방식[^1][^2]을 따른다. 상호작용이 없는 bare mass를 $m_B$, 1PI self-energy를 $\Sigma(p^2)$라 하면 dressed propagator는

$$
\Delta(p^2)=\frac{i}{p^2-m_B^2-\Sigma(p^2)}
$$

이다. pole mass $m_p$를 $m_p^2=m_B^2+\Sigma(m_p^2)$로 정의하고 이를 이용해 $m_B$를 소거한 뒤, pole 근처에서 field를 rescaling하면 mass function

$$
m^2(p^2)=m_p^2+\Sigma(p^2)-\Sigma(m_p^2)-(p^2-m_p^2)\,\Sigma'(m_p^2)
$$

을 얻는다. bare mass의 발산은 $\Sigma(m_p^2)$와 같은 구조를 가지므로 $\Sigma(p^2)$와 합쳐지면서 상쇄되고, $m^2(p^2)$에는 유한한 기여만 남는다. 따라서 bare mass와 보정 사이의 미세 조정이 필요하지 않다.

또한 loop 안에 아주 무거운 입자(질량 $m_{\rm heavy}$)가 있더라도, $m^2(p^2)$에 남는 $m_{\rm heavy}$ 의존성은 $m_{\rm heavy}\to\infty$에서 커지지 않는다. 즉 무거운 입자의 효과가 Higgs 질량을 끌어올리지 않는다.

이 mass function은 $\Sigma(p^2)$에서 pole에서의 값 $\Sigma(m_p^2)$와 기울기 항 $(p^2-m_p^2)\Sigma'(m_p^2)$를 빼 준 형태로, [[off-shell-mass-ko|Gauge-Invariant Off-Shell Mass]]에서 정의한 $\hat\Sigma_{\rm ren}(q)$와 같은 구조이다.

## 결과

각 다이어그램의 보정은 cutoff $\Lambda$를 포함한 형태로 계산되지만, $m^2(p^2)$에서는 $\Lambda\to\infty$ 극한에서 $\Lambda$ 의존성이 모두 사라지고 유한한 식이 남는다. 예를 들어 $W^+W^-$ loop의 기여는

$$
-\frac{g^4v^2}{16\pi^2}\int_0^1 dx\left[\ln\frac{m_W^2-x(1-x)m_p^2}{m_W^2-x(1-x)p^2}-\frac{x(1-x)(p^2-m_p^2)}{m_W^2-x(1-x)m_p^2}\right]
$$

이고, top quark loop의 기여는 color factor $N_c=3$을 포함하여

$$
\begin{aligned}
&\frac{2N_c y_t^2}{16\pi^2}\int_0^1 dx\,\Big[3\big(m_t^2-x(1-x)p^2\big)\ln\frac{m_t^2-x(1-x)m_p^2}{m_t^2-x(1-x)p^2}\\
&\hspace{9em}-3x(1-x)(p^2-m_p^2)\Big]
\end{aligned}
$$

이다.[^3]

![](images/higgs-mc-diagrams.png)
*그림 1. 다이어그램별 질량 보정 $m^2(p^2)-m_h^2$. 점선은 다른 다이어그램과 값이 같아 겹치는 경우($W^-\phi^+$, ghost ($W$) 2)이다.*

![](images/higgs-mc-groups.png)
*그림 2. $W$, $Z$, Higgs, top quark 관련 기여의 합.*

![](images/higgs-mc-total.png)
*그림 3. 1-loop 전체 질량 보정.*

모든 기여는 $p=m_h$에서 0이고 기울기도 0이다. 이는 $m^2(m_p^2)=m_p^2$이고 pole에서 propagator의 residue가 1이 되도록 정한 조건과 일치한다. $p=2m_W$, $2m_Z$, $2m_h$에서 나타나는 꺾임은 loop 안의 두 입자가 실제로 만들어질 수 있는 threshold에 해당한다. 그래프는 각 식의 실수부를 수치 적분하여 그렸다.

## 기여

단독 학위논문으로, 계산 전 과정을 수행했다. path integral에서 출발하여 $R_\xi$ gauge의 Feynman rule을 유도하고, Feynman gauge에서 Higgs self-energy에 기여하는 1-loop 다이어그램 전체를 계산했다. 여기에 최강신 교수의 재규격화 방식을 적용해 각 다이어그램의 질량 보정을 구했고, 이후 각 보정을 수치 적분하여 그래프로 정리했다.

## 열린 질문

- **고차 보정.** 2-loop 이상의 보정을 계산하여 이 재규격화 방식이 고차에서도 유지되는지 확인하는 것.
- **다른 sector와 BSM.** 같은 방식을 neutrino 질량이나 flavor 물리, 그리고 supersymmetry나 composite Higgs 같은 표준모형 너머의 이론에 적용하는 것.
- **기존 scheme과의 비교.** on-shell scheme이나 $\overline{\rm MS}$ scheme과 정량적으로 비교하여 해석상의 장점과 실제 적용 가능성을 살피는 것.
- **Gauge 의존성.** 이 계산은 Feynman gauge에서 수행했으므로, off-shell에서의 gauge 의존성을 다루려면 pinch technique과 같은 방법이 필요하다. ([[off-shell-mass-ko|Gauge-Invariant Off-Shell Mass]] 참고)

## 타임라인

- 2025-06-16 — 석사학위 논문 디펜스, 이화여자대학교
- 2025-07 ~ 09 — 다이어그램별 질량 보정의 수치 계산과 그래프

[^1]: K.-S. Choi, J. Korean Phys. Soc. 84, 591 (2024).
[^2]: K.-S. Choi, arXiv:2408.06406.
[^3]: 학위논문 식 (257)의 마지막 항 부호와 color factor를 바로잡은 형태이다.
