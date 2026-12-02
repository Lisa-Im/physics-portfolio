---
title: "Gauge-Invariant Off-Shell Mass (한국어)"
tags: [research, gauge-invariance, pinch-technique]
publish: true
---

[English](off-shell-mass-en)

K.-S. Choi and H. Im, *Gauge-Invariant Off-Shell Mass*, [arXiv:2607.08426](https://arxiv.org/abs/2607.08426) [hep-th] (2026).

> pinch technique을 임의의 길이의 fermion line으로 확장하여 $R_\xi$ gauge 의존성이 다이어그램 전체에서 상쇄됨을 보이고, 이로부터 off-shell에서도 gauge-invariant한 fermion mass function을 정의한다.

## 문제

양자장론에서 fermion의 질량은 보통 propagator의 pole로 정의된다. pole mass는 gauge parameter에 의존하지 않으며(Nielsen identity), 물리적 질량으로 해석된다. 그러나 산란 과정에서 fermion은 대부분 내부선, 즉 off-shell 상태로 나타나며, 이때 질량에 관한 정보는 self-energy $\Sigma(q)$에 담겨 있다.

$R_\xi$ gauge에서 gauge boson의 propagator는 Feynman gauge 부분과 longitudinal 부분으로 나뉜다.

$$
\Delta^{ab}_{\mu\nu}(\ell)=\delta^{ab}\left[\frac{-i\,g_{\mu\nu}}{\ell^2}
+ i(1-\xi)\frac{\ell_\mu\ell_\nu}{\ell^4}\right]
$$

longitudinal 부분 때문에 1-loop self-energy는 gauge 의존 항 $\Sigma_P(q)=(1-\xi)(\slashed{q}-m)\,\Omega(q)$를 가진다. 이 항은 on-shell($\slashed{q}=m$)에서는 사라지지만 off-shell에서는 남는다.

산란 진폭 전체는 gauge에 의존하지 않으므로, self-energy의 $\xi$ 의존성은 vertex와 box 다이어그램의 $\xi$ 의존성과 합쳐져야 비로소 상쇄된다. 그래서 진폭으로부터 self-energy만 떼어 내어 $\xi$에 의존하지 않는 양으로 계산하는 것은 매우 어렵다. 이 연구는 이 문제를 pinch technique으로 다룬다.

## 계산: 임의의 길이의 fermion line

외부 photon $n+1$개가 붙은 quark line을 생각한다. 내부 propagator는 $n$개이다.

$$
\mathcal{M}_n=\bar{u}(p')\,\gamma^{\mu_1}S(q_1)\gamma^{\mu_2}\cdots
\gamma^{\mu_n}S(q_n)\gamma^{\mu_{n+1}}\,u(p)
$$

여기에 가상 gluon 하나를 붙인 1-loop 다이어그램을 모두 고려한다. 가상 gluon의 양 끝 vertex $-ig\,t^a\gamma^\mu$, $-ig\,t^b\gamma^\nu$와 propagator의 $\delta^{ab}$가 만나 color factor $t^at^a=C_F$가 붙는다. 외부 boson이 모두 photon이므로 비가환 vertex는 나타나지 않으며, QED는 $C_F\to1$, $g\to e$인 경우에 해당한다.

다이어그램은 가상 gluon의 양 끝 사이에 들어가는 외부 photon vertex의 개수 $k$로 분류한다. $k=0$은 내부 propagator 위의 self-energy이고($n$개), $k\ge1$인 경우는 $n-k+2$개가 있다. $k=n+1$은 가상 gluon이 fermion line의 양 끝을 잇는 경우 하나뿐이다.

![](images/off-shell-mass-k-topology.png)
*그림 1. 외부 photon $n+1$개가 붙은 quark line에 가상 gluon 하나가 붙은 1-loop 다이어그램. 가상 gluon의 양 끝 사이에 들어가는 외부 photon vertex의 개수 $k$로 다이어그램을 분류한다.*

각 다이어그램의 $\xi$ 의존 부분은 longitudinal 항에서 나온다. $\ell_\mu$가 fermion line에 $\slashed{\ell}$을 만들면 Ward–Takahashi identity

$$
\slashed{\ell}=i\left[S^{-1}(q+\ell)-S^{-1}(q)\right]
$$

에 의해 이웃한 propagator 하나가 지워지고(pinch), 결과는 propagator가 하나 줄어든 항들의 합이 된다. 외부 fermion 쪽에 생기는 $(\slashed{p}-m)u(p)$ 꼴의 항은 on-shell 조건으로 사라진다.

![](images/off-shell-mass-paper-fig2.png)
*그림 2. $n=1$(Compton)의 예. self-energy($\mathcal{S}$), vertex($\mathcal{R}$, $\mathcal{L}$), box($\mathcal{B}$) 네 topology에서, longitudinal 항의 양 끝 vertex를 각각 왼쪽(L) 또는 오른쪽(R)으로 pinch한 결과이다. 점선은 pinch 뒤에 남는 longitudinal gauge boson이다. (논문 Figure 2)*

이렇게 얻은 항들을 모두 나열하면, $k$번째 분류에서 나온 항은 $k-1$번째와 $k+1$번째 분류에서 나온 항과 부호가 반대인 짝을 이루어 상쇄된다. 이 상쇄는 $k=0$부터 $k=n+1$까지 모든 분류를 더했을 때 완결되며, 어느 한 분류만으로는 $\xi$ 의존성이 사라지지 않는다. 그 결과 임의의 $n$에 대해 $\xi$ 의존 부분은 모두 상쇄되고, 남는 것은 Feynman gauge($\xi=1$) 부분이다.

## 결과: gauge-invariant off-shell mass

위의 상쇄로부터 gauge parameter에 의존하지 않는 일반화된 self-energy $\hat\Sigma(q)$를 정의할 수 있으며, 이는 Feynman gauge self-energy와 같다.

$$
\hat\Sigma(q)=\Sigma_\xi(q)\big|_{\xi=1}
$$

이를 on-shell renormalization하여

$$
\hat\Sigma_{\rm ren}(q)=\hat\Sigma(q)-\hat\Sigma(m)-(\slashed{q}-m)\,\hat\Sigma'(m)
$$

로 두고, mass function을

$$
m(q)=m+\hat\Sigma_{\rm ren}(q)
$$

로 정의한다. 여기서 $m$은 physical mass, 즉 관측된 질량 값이다. on-shell 조건에 의해 $m(q)$는 pole에서 $m(m)=m$을 만족하며, $\hat\Sigma$가 $\xi$에 의존하지 않으므로 모든 $q$에서 gauge-invariant하다($\partial m/\partial\xi=0$). 즉 fermion mass를 하나의 숫자가 아니라 off-shell까지 정의된 momentum의 함수로 다룰 수 있다.

논문은 같은 self-energy를 $\hat\Sigma(q)=\hat A(q^2)\,\slashed{q}+\hat B(q^2)$로 나누어 infrared finite한 scalar mass function

$$
\hat M(q^2)=\frac{m_B+\hat B(q^2)}{1-\hat A(q^2)}
$$

도 정의하며, 이를 Schwinger–Dyson 방정식이나 lattice 계산의 mass function과 비교할 수 있는 gauge-invariant한 양으로 제시한다.

## 기여

이 논문의 계산을 수행했다. 외부 photon이 붙은 임의의 길이의 fermion line(내부 propagator $n$개)에 가상 gauge boson 하나가 붙은 1-loop 다이어그램 전체에 pinch technique을 적용하여, $R_\xi$ gauge 의존 부분이 모두 상쇄됨을 보였다.

## 열린 질문

- **외부 gluon이 붙은 경우.** 외부 boson이 gluon이면 three-gluon vertex의 longitudinal 부분이 추가로 pinch를 일으키고, ghost도 함께 들어온다. 외부 photon의 경우에 보인 상쇄 구조가 이때 어떻게 확장되는지 확인하는 것이 다음 목표다.
- **다중 loop.** loop의 수가 늘어나도 같은 상쇄가 성립한다는 일반적인 명제가 필요하다. 그 첫 단계로, 2-loop에서 상쇄가 다이어그램 전체에 걸쳐 일어나는지 명시적으로 확인하는 것이 남아 있다.

## 타임라인

- 2026-03-04 — 서강대 저널클럽 발표, "Renormalization and Gauge dependency"
- 2026-04-01 — 서강대 저널클럽 발표, Binosi–Papavassiliou의 pinch technique 리뷰
- 2026-04 — 이화여대 대학원 동창회 장학금 학술제 발표, "Gauge-invariant off-shell mass"
- 2026-07-09 — arXiv 공개 (arXiv:2607.08426)
