---
title: "Pinch technique 리뷰 — Binosi & Papavassiliou (2009)"
tags: [reading, pinch-technique, gauge-invariance, journal-club]
date: 2026-04-01
publish: true
---

서강대 저널클럽(2026-04-01) 발표를 준비하며 정리한 노트.

- 논문: D. Binosi, J. Papavassiliou, *Pinch Technique: Theory and Applications*, Phys. Rept. 479 (2009) 1, [arXiv:0909.2536](https://arxiv.org/abs/0909.2536)
- 이어지는 연구: [[off-shell-mass-ko|Gauge-Invariant Off-Shell Mass]]

## 1. 논문 전체 흐름

1. 왜 ordinary off-shell Green's function 은 물리적으로 불편한가
	- Ordinary off-shell Green's functions are not physical objects in non-Abelian gauge theories
	- 물리적 observable은 gauge-independent인데, 개별 off-shell Green's function 은 gauge fixing parameter에 의존하고, unphysical threshold를 갖고, 고에너지에서 나쁜 거동도 보인다. PT는 이 "전체 합에서만 사라지던 상쇄"를 더 일찍, 더 구조적으로 드러내는 방법으로서 제시 *(논문 1장)*
2. PT는 정확히 무엇을 재배열하는가
	- PT reorganizes the perturbative expansion so that gauge cancellations become visible at the level of kinematically distinct subamplitudes
	- The outcome is a set of gauge-independent Green's functions satisfying Abelian-like Ward identities
		- vertex/box의 일부를 self-energy(propagator-like)쪽으로 재배치한다.
		- longitudinal momentum이 WI를 유도하고, 그 결과 propagator-like piece가 튀어 나와 원래의 self-energy 에 재배치된다. 
		- 즉, topology 가 고정된 것처럼 보이는 diagrammatic decomposition 이 실제로는 물리적으로 더 좋은 decomposition 으로 바뀐다. 
	- PT는 새로운 다이어그램을 만들어내는 것이 아니라, 이미 S-matrix안에 숨어 있던 gauge cancellation 의 구조를 드러내는 재조직화이다. *(논문 2장)*
3. 결과적으로 무엇이 좋아지는가
	- PT의 Green's function은
		- gauge-fixing parameter independence
		- ghost-free, Abelian-like Ward identity
		- physical threshold만 남음
		- analyticity / optical theorem 과의 좋은 연결
		- RG 와 resummation 에 유리함
	- "어떤 off-shell quantity를 physical 하게 볼 수 있는가"
4. 왜 BFM과 연결되는 가
	- At $\xi_Q=1$, the BFM reproduces the PT Green's functions, but the conceptual starting points of the two methods are different
	- PT가 만든 gauge-independent n-point function 이 BFM 의 $\xi_Q=1$ 결과와 일치한다.
	- 다만 PT와 BFM의 동일시는 금지!
		- BFM은 $\xi_Q$에서 gauge-invariant이지만 여전히 $\xi_Q$-dependent이고
		- PT는 애초에 gauge independent quantity를 만들려는 절차 *(논문 3장)*
5. 왜 이게 nonperturbative/SDE까지 중요한가
	- The real power of PT appears in resummation problems and gauge-invariant truncation of Schwinger-Dyson equations. *(논문 8장)*
## 2. 절별 정리
1. 1장
	1. "게이지 이론을 양자화하면 off-shell Green's function 에 비물리적 정보가 들어간다"
		- 게이지 이론을 continuum 에서 양자화하려면 gauge-fixing term 을 넣어야 하고, 
	2. "사실 cancellation 은 전체 amplitude에서만 일어나는 게 아니라, 더 미세한 수준에서 정리될 수 있다."
		1. physical amplitude 안의 cancellation 은 무작위가 아니라 아주 특정한 방식으로 일어난다. : 전체 amplitude가 gauge-independent 일 뿐 아니라, 그것을 kinematically distinct subamplitude들로 나눴을 때 그 subamplitude들도 각각 gauge-independent  하게 만들 수 있다.
		2. 그걸 가능하게 만드는 메커니즘이 PT이다. : vertex나 box 안을 도는 longitudinal momentum 이 internal line을 pinch 해서 propagator-like structure를 뽑아내고, 이걸 원래 self-energy 쪽으로 재배치 한다는 것. 그러면 conventional Green's function 대신 effective Green's function 이 생기고, 이건gauge-fixing scheme 에 독립적이고, simple Ward identity를 만족하고, physical threshold 만 가지며, 고에너지에서도 더 좋은 거동을 보인다. 
	3. "이런 걸 신경 써야 하는 이유 1"
		- observable 만 physical 하면 되지 않나? : 아니다!
		1. improved off-shell Green's function으로 perturbation theory를 다시 쓰면 이론적으로도, 현상론적으로도 큰 이득이 있다.
	4. "이런 걸 신경써야 하는 이유 2"
		- fixed-order perturbation theory 안에서도 PT는 유용하다.
		1. conventional diagrammatic expansion자체가 이미 엄청난 redundancy를 숨기고 있다. 결국 extensive cancellation 이 있을 거면, 그걸 계산 초반에 드러내는 편이 bookkeeping에 유리하다.
		2. QED intuition 과 non-Abelian theory 사이의 불일치가 본질적인 것이 아닐 수 있다. 가령 QED에서는 effective charge 개념이 자연스러운데 QCD에서는 gauge dependence 때문에 흐려진다. 이것은 non-Abelian physics가 원래 요상해서가 아니라 quantization procedure가 개별 Green's function 을 ugly 하게 만든 탓. PT를 쓰면 이러한 불일치가 상당 부분 사라진다. 
	5. "이런 걸 신경써야 하는 이유 3"
		- "fixed-order를 넘어갈 때 conventional Green's function 이 위험해지는 문제를 해결"
		1. QCD는 scale disparity 때문에 perturbative / nonperturbative interplay가 있다. 
		2. resonance 근처에서는 finite-order perturbation theory가 깨진다
		3. chiral symmetry breaking, gluon mass generation 같은 건 perturbatively 안 나온다
		4. 그래서 resummation 이나 SDE 같은 재조직화가 필요하다
		5. 문제는 fixed-order 에서는 field-theoretic principle 덕분에 자동으로 유지되던 성질들이, 이런 resummation 이나 truncation 을 하면 망가지게 된다. 이렇게 되는 원인은 개별 off-shell Green's function 이 unphysical 하기 때문. (PT는 이걸 해결!)
	6. 대표 문제
		1. Non-Abelian effective charges
			- PT effective charge는 gauge-independent, renormalization-group invariant, process-independent 하게 정의 가능. 이건 renormalon calculus, event amplitude generator, physical renormalization schemes, gauge coupling unification 연구에도 연결된다고 설명 (QCD coupling을 물리적으로 정의하게 해주는 PT)
		2. Off-shell form-factors
			- off-shell form factor 를 gauge-independent 하게 정의하려면 conventional vertex로는 부족하다.
			- ordinary vertex에서 off-shell form factor를 정의하려고 하면 residual gauge dependence가 남고, 여러 pathologies가 따라온다. PT는 gauge-independent PT vertex에서 form factor를 추출하면 이런 ambiguity 없이 정의할 수 있다. 
		3. Resonant transition amplitudes
			- Breit-Wigner treatment나 Dyson summation 은 사실 perturbation series를 재조직하는 건데, 이 때 각 차수에서 self-energy bubble만 골라 resummation 하면 원래 그 차수에서 self-energy, vertex, box 사이에 있던 cancellation 을 깨먹을 수있다. 
			- PT는 resummation 전에 conventional self-energy 안에 숨어 있는 unphysical contribution을 먼저 식별해서 제거한 다음 resummation 을 하게 만든다
		4. Schwinger-Dyson equations
			- SDE는 chiral symmetry breaking, dynamical mass generation, bound state 같은 걸 다루는 대표적 nonperturbative 도구인데, infinite tower라서 truncation 이 필수다. 그런데 conventional SDE는 unphysical Green's function으로 만들어져 있으니, truncation 을 하는 순간 all-order cancellation 을 깨먹기 쉽다. 그러면 믿을 만한 physical information 을 얻기 어렵다.
			- PT는 building block 자체를 바꿔서 이 문제를 해결하는 시도
	7. 한계점 : "PT는 path integral 에서 직접 정의되는 formalism은 아니다"
		- PT는 처음부터 생성함수에서 바로 찍혀 나오는 formalism 이 아니라,  amplitude 수준에서 수행하는 재조직화 절차이다.
		1. 현재까지 PT는 functional integral 레벨에서 나오는 a priori 정의가 없다. PT는 기본적으로 operational / diagrammatic procedure 이다. 즉 Feynman rule이 있어야 하고, 어느 subset의 diagram 위에서 특정 rearrangement를 수행해야 한다.
		2. 그래도 어떤 gauge-fixing scheme 으로 시작하든 잘 정의된 physical observable 만 있으면 최종 PT answer는 동일하다. 그리고 individual graph가 아니라 class of diagrams 단위로 다루는 비도식적 정식화도 가능하다. 
	8. "PT의 구조를 가장 잘 보여주는 것은 PT-BFM correspondence이다"
		- PT 결과는 BFM Feynman gauge 와 일치하지만, 두 방법의 출발점은 다르다.
		1. BFM 은 generating functional 레벨의 특수 gauge-fixing scheme
		2. background gauge symmetry 덕분에 BFM n-point function 은 naive QED-like WI를 만족
		3. 하지만 일반적으로는 quantum gauge-fixing parameter $\xi_Q$에 의존
		4. 놀랍게도 PT가 만드는 gfp-independent effective n-point function 은 BFM의 $\xi_Q=1$, 즉 background Feynman gauge 와 일치한다. 
	9. "PT를 구현하는 데 필요한 기술적 machinery"
		1. One-loop, two-loop의 원래 PT는 bare vertex와 longitudinal momentum 을 다이어그램별로 조작하는 방식이었다
			1. longitudinal momentum 은 bare gluon propagator나 tree-level three-gluon vertex decomposition 에서 나온다.
			2. 그 momentum 이 elementary WI를 trigger 한다.
		2. all-orders로 가려면 diagram-by diagram 방식은 한계가 있어서, STI와 BV formalism 이 필요해진다
			1. 두 루프까지는 개별 diagram 을 손으로 조작할 수 있지만, all-orders에서는 그 방식이 불가능하니 non-diagrammatic formulation 이 필요하다. 이 때 핵심 cancellation 이 사실은 어떤 special Green's function 의 STI에 암호화 되어 있다는 점을 인식하는 게 중요하다.
			2. 또한 pinching 과정에서 재배치되는 조각들이 사실 ghost Green's function, BRST composite operator와 연결된다고 설명하면서, 이를 체계적으로 다루기 위해 Batalin-Vilkovisky formalism 이 필요하다. (one-loop PT의 배후에는 BRST/STI/BV 구조가 있다)
2. 2.2 Gauge cancellations in the S-matrix and the origin of the pinch technique 
	1. elastic fermion-fermion scattering 의 전체 S-matrix T는 당연히 gauge-fixing parameter $\xi$에 독립이지만, 그걸 구성하는 conventional self-energy, vertex, box subamplitude $T_1, T_2,T_3$ 는 각각 $\xi$-dependent 하다. 즉 전체는 괜찮은데 부분들은 괜찮지 않다는 , PT의 출발 문제가 재등장.
	2. self-energy의 $\xi$-dependence는 self-energy 그래프 안에서만 사라지는 게 아니라, vertex와 box에서 온 propagator-like 조각과 함께 상쇄된다는 것이다. 이 상쇄를 이용하면 원래의 self-energy/vertex/box 분해를 넘어, 각각 gauge-independent 한 새 subamplitude를 정의 할 수 있다. 
	3. 이러한 새 분해는 단지 $\xi$-dependence를 없애는 것 이상이다. 새로운 subamplitude가 원래의 운동학적 성질, 예를 들어 'propagator-like 는 t만 의존, vertex-like는 더 많은 외부 변수 의존' 같은 성질을 유지하도록 만들 수  있다. 즉 cancellation은 되지만 classification 도 유지된다. 
	4. 그러한 propagator-like 조각은 어디서 오는가. 이것은 box와 vertex 안을 흐르는 longitudinal momentum 이 elementary Ward identity를 유도하면서 생긴다. 눈으로는 vertex나 box 인데, WI를 발동시키면 내부 propagator 를 지워버리면서 self-energy 같은 구조가 튀어나온다.
	5. 이후 subsection 에서 quark-quark scattering 을 예로 들어, box와 vertex에서 나오는 propagator-like terms가 어떻게 conventional gluon self-energy 의 gauge dependence를 정확히 지우는지 보여줄 예정. 
3. 2.3 The pinch technique mechanism of gauge fixing parameter cancellations at one loop
	1. 계산 편의를 위해 covariant $R_\xi$ gauge를 택하고, gluon propagator의 longitudinal part가 (1-$\xi$) 에 비례하는 조각을 만든다. PT는 이 longitudinal part를 추적하는 계산
	2. tree-level three-gluon vertex를 $\Gamma = \Gamma^F+\Gamma^P$로 분해하는 것이 핵심 도구. $\Gamma^P$가 longitudinal momentum 을 품고 있어서 pinching을 일으키는 쪽이고 $\Gamma^F$는 나중에 PT vertex나 PT self-energy의 '남는 진짜 부분'으로 간다. 
4. 2.3.1 The box
	1. 첫 번째로 box diagram을 본다. 겉보기에는 당연히 box는 propagator-like 가 아니어야 할 것 같지만, longitudinal gluon propagator가 fermion line에 contraction 되면 $k_\mu\gamma^\mu$가 나오고, 이것이 WI를 통해 inverse propagator 차이로 바뀐다.
	2. 그 결과 internal fermion propagator 하나가 pinch 되어 사라지고, 원래 box였던 그래프에서 일부가 사실상 t-channel propagator correction 처럼 보이는 조각으로 바뀐다. 이것이 box 안에 숨어 있던 propagator-like term 이다.
	3. 이 조각은 나중에 self-energy 쪽  cancellation 에 참여할 것이라고 정리.
5. 2.3.2 The quark-gluon vertex
	1. 다음으로 non-Abelian vertex diagram 을 본다. 여기서는 longitudinal momentum 이 bare three-gluon vertex의 $\Gamma^P$ 부분에서 나온다. 즉 box 에서는 propagator의 longitudinal part가 중요했다면, 여기서는 vertex 자체의 longitudinal decomposition 이 중요하다. 
	2. $\Gamma^P$가 fermion line을 치면 WI가 발동하고, internal quark propagator 가 pinch 된다. 그래서 vertex graph 에서도 propagator-like term 이 나온다. 이게 box에서 나온 조각과 함께 self-energy 재구성에 들어간다.
	3. PT는 box만 고치는 게 아니라, non-Abelian vertex의 일부도 self-energy 로 재할당 한다. 이게 Abelian theory 와 non-Abelian theory 의 차이를 드러내는 핵심 장면 중 하나다.
6.  2.3.3 The quark self-energy
	1. 이 부분에서는 conventional quark self-energy 자체가 가지는 $\xi$-dependence를 정리한다. 앞에서 box와 vertex에서 끌고 온 propagator-like terms 와 결합할 "원래 자리"를 보여주는 셈.
	2. self-energy 의 gauge-dependent part 를 explicit 하게 써 놓고, 바로 앞 subsections 에 얻은 pinch pieces와 합치면 전체 gauge-dependent 부분이 정확히 상쇄될 것임을 예고한다. 즉 여기서부터 PT가 단순한 qualitative story 가 아니라 algebraic cancellation 임을 보인다.
7. 2.3.4 Final cancellation of all gauge fixing parameter dependence
	1. 이제 box, vertex, self-energy 에서 모은 모든 (1-$\xi$)-dependent 조각을 더한다. 핵심 결과는 이들의 합이 0이 된다는 것이다. 전체  scattering amplitude 가 gauge-independent 인 이유가 BRST의 마법이 아니라 명시적인 topology-crossing cancellation 으로 드러난다.
	2. 이 cancellation 후에 남는 것들이 바로 PT subamplitudes 다. 저자들은 이를 self-energy-like, vertex-like, box-like 구조로 다시 분류할 수 있고, 각각이 이제 gauge-independent 하다고 정리한다. (2.3 절의 결론은 PT가 실제로 one-loop 에서 작동한다. 라는 것)
8. 2.4.1 The one-loop pinch technique quark-gluon vertex and its Ward identity
	1. 2.3에서 gauge-dependent cancellation을 끝낸 뒤, 이제 '남은 결과물'을 genuine PT Green's function 으로 해석한다. 첫 대상은 PT quark-gluon vertex $\hat\Gamma_\alpha^a$ 다. conventional vertex에서 propagator-like pinch pieces를 떼어낸 뒤 남는 부분이 바로 PT vertex.
	2. 그 다음 이 PT vertex가 만족하는 identity를 조사한다. conventional non-Abelian vertex는 STI 를 만족하지만, PT vertex는 훨씬 단순한 QED-like WI를 만족한다고 보인다. 이건 PT의 가장 중요한 성질 중 하나다.
	3. 구체적으로 $q^\alpha\hat\Gamma_\alpha^a$를 contraction 하면 quark self-energy 차이 $\hat\Sigma(p_1)-\hat\Sigma(p_2)$가 나온다. 즉 ghost-dependent STI 가 아니라 electron-photon vertex 같은 선형 WI가 복원된다. 이 부분은 "PT가 non-Abelian theory 안에서 Abelian-like control을 되찾아 준다" 로 해석할 수 있다.
	4. 마지막으로 이 결과의 renormalization 의미. QED에서처럼  $Z_1=Z_2$ 형태가 성립하는 구조가 나타난다. 즉 WI의 단순화는 단지 보기 좋은 공식이 아니라 renormalization bookkeeping 까지 정돈해 준다.
9. 2.4.2 The pinch technique gluon self-energy at one loop
	1. 이제 PT gluon self-energy $\hat\Pi_{\alpha\beta}$를 정의한다. conventional gluon self-energy 에 2.3에서의 vertex와 box로부터 얻은 propagator-like pinch pieces 를 합한 것이 PT self-energy 다. 그림으로는 "기존 self-energy + pinch contributions" 의 합으로 제시된다.
	2. 이 합은 gauge-independent 일 뿐 아니라, 계산해 보면 매우 단순한 transverse structure $P_{\alpha\beta}(q)\hat\Pi(q^2)$로 정리된다. 즉 PT self-energy 는 self-energy로서 기대되는 물리적 성질을 정말로 갖는다.
	3. 결과적으로 $\hat\Pi_{\alpha\beta}$는 conventional quantity 보다 훨씬 "observable-like" 한 object 가 된다. "PT의 대표 결과물은 gauge-independent gluon self-energy"라고 정리 가능.
10. 2.4.3 Process-independence of the pinch technique
	1. PT Green's function 을 특정 embedding process, 예를 들어 quark-quark scattering 에서 뽑아냈다면, 혹시 다른 process 에서 뽑으면 다른 답이 나올 수 있지 않을까?
	2. 답은 "아니다." fully off-shell gluonic n-point function 을 만들려면 그에 맞는 S-matrix embedding 은 필요하지만, 그 embedding 은 operational convenience일 뿐 최종 PT Green's function 의 본질을 바꾸지 않는다. 즉 PT는 process-specific trick 이 아니다. 
	3. pinching 이 작동하는 핵심은 external state의 종류가 아니라 어떤 momentum 을 special momentum 으로 보고 longitudinal decomposition 을 하느냐에 달려 있다.
	4. 결론은 process independence 가 PT의 구조적 성질이라는 것. "PT 결과를 진짜 Green's function 이라고 부를 수 있는 이유"
11. 3.4 The pinch technique / background Feynman gauge correspondence
	1. 이 절의 출발점은 BFM three-gluon vertex의 $\xi_Q$-dependence 다. 저자들은 BFM bare vertex가 일반 $\xi_Q$에서 어떤 모양인지 보고, 특히 $\xi_Q=1$일 때 PT decomposition 의 "good part" 와 매우 비슷해진다는 점에 주목한다. 이것이 PT-BFM correspondence의 실마리다.
	2. 그 다음 one-loop self-energy 와 vertex를 실제로 비교한다. 계산 결과 PT로 얻은 one-loop gluon self-energy 와 vertex가 BFM Feynman gauge 의 대응하는 Green's function 과 정확히 일치함을 보여준다.
	3. 같은 일은 three-gluon vertex, four-gluon vertex에도 이어진다고 정리한다. 즉 correspondence는 우연한 한 사례가 아니라, one-loop PT Green's function 전반에 걸쳐 나타나는 구조다. 
	4. PT가 재배열을 통해 만든 결과물, BFM 에서는 $\xi_Q$ gauge choice 하나로 바로 계산할 수 있다.
12. 3.5 The pinch technique/background Feynman gauge correspondence : conceptual issues
	1. 저자들은 correspondence가 매우 유용하다고 인정하면서도, 해석에는 주의가 필요하다고 말한다. 즉 "PT=BFM"이라고 단순 동일시하면 안된다.
	2. PT의 목표는 gauge-independent off-shell Green's function 을 만드는 것이고, BFM은 일반적으로는 단지 gauge-invariant but $\xi_Q$-dependent한 Green's function 을 준다. 즉 BFM 전체 family와 PT를 동일시 할 수는 없다. PT와 맞는 것은 특별히 $\xi_Q$=1인 BFG이다.
	3. 또 저자들은 BFM 안에서도 pinching 을 할 수 있다고 설명한다. 일반 $\xi_Q$ BFM 으로 시작해도 PT algorithm 을 적용하면 결국 같은 PT answer 가 나오므로, BFG 가 dynamically selected 된다고 볼 수 있다는 것이다.
	4. 즉 conceptual point는 둘이다. 첫째, correspondence는 사실이다. 둘째, 그렇다고 PT가 그냥 BFM의 별명은 아니다. 
13. 3.6 Generalized pinch technique
	1. 이 절은 PT가 언제는 BFG로 project 된다는 사실에서 출발한다. 그러면 반대로 "다른 $\xi_Q$의 BFM gauge 로 project 하는 PT-like procedure도 만들 수 있지 않나?" 라는 질문이 생긴다고 말한다.
	2. 이에 대한 답이 GPT 다. GPT는 original PT decomposition 의 출발점 , 즉 $\Gamma^F$ 와 $\Gamma^P$ 사이에 longitudinal momentum 을 나누는 방식을 일부러 다르게 잡아서, 원하는 $\xi_Q=\xi_0$의 BFM Green's function 으로 가도록 만든다.
	3. 하지만 저자들은 이걸 원래 PT의 목표와는 구분한다. PT의 본래 목적은 gauge-independent object를 만드는 것인데, GPT는 일부러 gauge-dependent family를 따라 움직이는 것이므로, 철학적으로는 PT의 핵심 목적에서 벗어난다. 즉 유용하지만 " 더 좋은 PT"는 아니다.
	4. 그럼에도 GPT가 쓸모 있는 이유는 있다. 예를 들어 Feynman gauge 가 아닌 gauge 에서의 SDE truncation 이나 lattice와의 비교처럼, 특정 gauge 에서 구조를 추적해야 할 때 유용할 수 있다.
	5. 절 끝에서는 one-loop vertex를 예로 들어, conventional $R_\xi$ vertex에서 appropriate decomposition 을 쓰면 BFM $\xi_Q=\xi_0$ vertex와 self-energy 를 얻는 과정을 간단히 보여준다. 즉 GPT는 "원하는 BFM gauge 로 가는 diagrammatic projector"라고 보면 된다.
14. 8.1 SDEs for non-Abelian gauge theories : difficulties with the conventional formulation
	1. "왜 conventional SDE를 그냥 truncation 하면 안 되는 가". SDE는 비섭동 문제를 다루는 핵심 도구지만, 무한 tower라 실제 계산에서는 truncation 이 필수.
	2. 첫 번째 어려움은 gauge dependence다. conventional SDE는 unphysical Green's function 들로 이루어져 있기 때문에, truncation 과정에서 원래 전체적으로만 성립하던 gauge cancellation 을 쉽게 깨뜨린다. 그러면 physical observable 예측에 residual gauge dependence가 남을 위험이 크다.
	3. 두 번째 어려움은 non-Abelian theory 의 vertices가 WI가 아니라 STI 를 만족한다는 점이다. STI에는 ghost composite operator 가 들어가서 구조가 매우 복잡해지므로, transversality 같은 기본 성질조차 truncation 뒤에 보존하기가 어렵다. 저자들은 gluon self-energy 의 $q^\alpha\Pi_{\alpha\beta}=0$를 예로 든다.
	4. 실제 gluon SDE를 보면, 개별 그래프 몇 개만 남기는 단순 truncation 은 곧 transversality violation 으로 이어질 수 있다고 설명한다. 예를 들어 ghost loop 를 빼는 순간 one-loop 수준에서도 이미 문제가 생긴다.
	5. 게다가 이런 문제는 multiplicative renormalizability 상실이나 RG-invariant quantity 형성 실패 같은 추가 문제와 결합되기 쉽다. 즉 conventional SDE truncation 은 단지 "조금 거친 근사" 가 아니라 구조 자체를 망가뜨릴 위험이 있다.
	6. 이제 PT가 이 문제를 어떻게 푸는지 방향을 제시한다. 핵심은 background Feynman gauge가 physical amplitude  에서 dynamical 하게 선택되는 privileged gauge 이며, 그에 대응하는 SDE를 쓰면 gauge artifact를 크게 줄일 수 있다는 것이다.
	7. 특히 PT/BFM 쪽 새 SDE에서는 fully dressed vertices 가 Abelian WI를 만족하므로, gluonic 과 ghost contributions가 dressed-loop expansion 의 각 차수에서 separately transverse가 된다. 바로 이점 때문에 manifestly gauge-invariant trucation 이 가능해진다고 예고하면서 8.2로 넘어간다.
15. 8.3.1 The PT as a gauge-invariant truncation scheme: advantages over the conventional SDES
	1. 이 절은 새 PT-rearranged SDE series 의 가장 큰 장점을 정리한다. 핵심은 PT rearrangement 후의 SDE 가 background gluons 를 가진 것처럼 보이는 새 diagrammatic series를 만들고, 그 안의 vertices 가 BFG ones와 일치한다는 점이다.
	2. 또한 $[1+G(q^2)]^2\Delta^{-1}(q^2)P_{\alpha\beta}$ 같은 형태가 나타나는데, 이는 BV formalism 에서의 auxiliary function $\Gamma_{\Omega A*}$와 연결된다. 즉 새 SDE는 단순히 보기 좋은 재배열이 아니라 field-theoretic interpretation 까지 갖는다.
	3. 그 다음 제일 중요한 성질을 말한다. PT rearrangement 후 생기는 several groups of diagrams 가 각각 separately transverse 다. one-loop 예에서도 ghost loop를 통째로 생략한 truncation 이 conventional formalism 에선 transversality 를 깨지만, PT rearranged form 에선 특정 grouped subset만으로도 transverse approximation 을 만들 수 있다고 보여준다. 
	4. 이 separate transversality 는 우연한 one-loop 현상이 아니라 all-order WI에서 나온다고 설명한다. background three-gluon, ghost-gluon, four-gluon, mixed ghost vertices 가 만족하는 WIs를 쓰면 gluonic sector와 ghost sector 가 nonperturbatively 도 따로 transverse가 된다는 것.
	5. 바로 이 점이 gauge-invariant truncation scheme 의 핵심 장점이다. conventional SDE에선 어떤 그래프를 빼면 transversality 가 바로 깨질 수 있지만, PT/BFM SDE에선 물리적으로 의미 있는 grouped subsets를 잘라내도 기본 gauge structure 를 유지할 수 있다.
	6. "PT-BFM SDE에서는 fully dressed vertices 가 Abelian-like WI를 만족해서, diagram subsets를 잘라내도 transversality 를유지하는 truncation 이 가능하다. "




## 3. 우리 논문과 비교 (Choi–Im, arXiv:2607.08426)
1. 스토리
	1. 문제의식
		- fermion self-energy는 off-shell에서 gauge-dependent라서, pole mass는 gauge-invariant여도 일반 virtuality에서의 "mass"는 물리적으로 정의하기 어렵다. 
		- physical amplitude 안에서는 self-energy, vertex, box의 gauge-dependent part가 WI에 의해 상쇄되므로, 그 상쇄를 internal fermion line의 관점에서 다시 조직하면 gauge-invariant 한 generalized self-energy를 만들 수 있다.
		- 이 generalized self-energy를 on-shell renormalization 한 뒤 $m_{ren}(q)=m+\hat{\Sigma}_{ren}(q)$ 를 "모든 virtuality에서 정의된 gauge-invariant off-shell mass"로 해석하겠다.
		- +) 이 모든 과정을 minimal compton amplitude에서 명시적으로 보여주겠다고 선언
	2. 메인1
		- $R_\xi$ gauge의 conventional self-energy 에서 gauge-dependent piece가 $(1-\xi)(\slashed{p}-m)$ 꼴로 나타남
		- Compton 의 s-channel 을 최소 실험실로 삼아서 S,R,L,B 네 topology에서 pinch kernel을 전개
		- Segment-local WI telescoping : pinch photon 이 꽂히는 각 vertex에서 WI가 local 하게 작동하고, 그 작동은 외부 photon vertex가 나누는 각 segment 안에 갇혀 있으며, 이 구조 덕분에 "내부 propagator만 바뀌는 항" 과 "외부 leg가 shift 되는 항"을 구분. 이 중 전자가 propagator-like pinch term  이고, 이걸 conventional self-energy 에 흡수해서 $\hat{\Sigma}$를 정의
	3. 메인2
		- R,L,B에서 나오는 propagator-like term 들을 더해 $\hat{\Sigma}(q)=\Sigma_\xi(q)+\Delta\Sigma^{(R)}+\Delta\Sigma^{(L)}+\Delta\Sigma^{(B)}$로 정의하고, 최종적으로 이게 Feynman-gauge self-energy와 일치한다고 주장.
		- modified vertex $\hat\Gamma$도 같이 정의. / 다만 main 은 vertex보단 mass
		- on-shell subtraction 을 통해 $m_{ren}(q)=m+\hat\Sigma_{ren}(q)$을 정의, 이것이 pole에서의 물리적 질량과 일치, off shell전체에서 gauge-invariant하고 process-independent 하다고 주장. 
	4. 확장과 해석
		- QED에서는 exact WI 만으로 all-order확장이 가능하고,
		- QCD로 가면 ghost가 얽혀서 BV formalism 이 필요하다.
		- Dirac dressing 에 의해, 이 gauge-invariant propagator는 "longitudinal photon cloud가 입혀진 dressed fermion propagator"로 해석 가능
		- __PT를 fermion off-shell mass의 개념적 정당화 쪽으로 재배치__
2. Papavassiliou와 겹치는 부분
	1. ordinary off-shell Green's function 은 gauge-fixing parameter에 의존하고, physical amplitude안에서만 cancellation 이 일어난다는 문제의식
	2. PT의 결과가 BFM Feynman gauge와 일치한다는 점. 
	3. all-order로 가면 QED와 QCD가 갈린다는 점. 
		- non-Abelian 의 all-order PT가 BRST,STI,BV machinery를 필요로 하고, fully off-shell object를 다루는 문제도 남음. 
3. Papavassiliou에 비해 추가로 주장하는 부분
	1. "PT self-energy"를 mass function 으로 해석하는 것 자체를 논문의 주제로 끌어올린 점. 
	2. segment-locality를 전면적인 organizing principle로 세운 점. 
	3. Dirac dressing과의 연결
