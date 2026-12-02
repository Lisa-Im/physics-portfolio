---
title: "Charges from Dressed Matter: Construction — 읽기 노트"
tags: [reading, dressed-matter, infrared, gauge-invariance]
publish: true
---

> [!note] 읽는 중인 노트
> 초록과 서론을 읽으며 생긴 질문(**Q**)을 중심으로 적어 둔 노트이다. 질문들은 계속 풀어 가는 중이다.

- 논문: E. Bagan, M. Lavelle, D. McMullan, *Charges from Dressed Matter: Construction*, Annals Phys. 282 (2000) 471, [hep-ph/9909257](https://arxiv.org/abs/hep-ph/9909257)
- 이어지는 논문: *Charges from Dressed Matter: Physics and Renormalisation*, Annals Phys. 282 (2000) 503, [hep-ph/9909262](https://arxiv.org/abs/hep-ph/9909262)

# Abstract
- There is a widespread belief in particle physics that there is no relativistic description of a charged particle. This is claimed to be due to persistent, long range interactions which distort the in and out going plane waves and generate infra-red divergences.
	- ==Q== : 'there is no relativistic description of a charged particle' 자체가 정확히 어떤 상황을 의미하는 것인지 파악X : 뭐 이번에 scattering amplitude Sigma 구해보내 Xi gauge dependency 가 안 사라졌던 거나 Massless photon 때문에 IR divergence 생겼던거?'
		- 질량 0인 광자 때문에 soft photon 의 무한한 방출이 필연적이라, 평면파가 fock space에서 잘 정의가 안된다? infraparticle 문제?
	- ==Q== : long range interaction 과 infra-red divergence 가 사라지지 않는 것은 무슨 상관? massless photon? 근데 photon 이 massless 인 것과 coulomb potential 이 무슨 상관?
- In this paper we will show that this is not the case in QED. We construct **locally gauge invariant charged fields which do create in and out Fock states**. In a companion paper we demonstrate that the Green's functions of these fields have a good pole structure describing particle propagation. 
# 1. Introduction
- hadronic physics 는 UV domain 에서 partonic variables를 사용하는 것에 기반한다...?
	- ==Q== : partonic variable in the ultraviolet domain
	- ==Q== : realm of soft physics where the dynamics of quarks and gluons underline jet formation and hardronisation
- 하지만 realm of soft physics 에서는 어떤 variable들을 적용해야 하는지 모른다.
- 관련하여 strong interaction phenomenology 가 중요한 힌트가 될 수 있지만, 이는 상당 부분 effective quark model 에 기반한다
	- ==Q== : effective quark model? effective theory...?
- However, the 'quarks' which compose these models are, although undoubtedly useful in very many ways, in no sense organic to Quantum Chromodynamics (QCD).
	- effective model 의 변수들은 QCD의 라그랑지안 장들과 동일 시 될 수 없다. Q : why?
- --
- 올바른 IR variable을 파악하게 되면, understanding the structure of the underlying field theories of the standard model, understanding hadronisation and confinement
	- ==Q== : hadronisation? confinement?
- 그래서 기본 상호작용의 게이지이론을 통해 physical charged fields를 구성하고자 한다. 
	- ==Q== : 위에서 올바른 variable 어쩌구 했던거랑, charged fields 구성이란 뭔 상관?
- 1차적으로는 perturbative한 theory를, 그리고 차후 non-perturbative 한 것으로의 확장을 목표로 한다. 
- --
- 먼저 'unphysical variable' 을 사용하는 것이 scattering 을 서술하는데에 있어서 어떤 문제를 야기하는지 확인
	- ==Q== : unphysical variable? 
- LSZ approach 에서는 산란 전후 아주 멀리 떨어진 시간 영역에서 field 들이 더 이상 상호작용 하지 않는 다고 가정
	- ==Q== : LSZ approach? LSZ formula? 어떤 걸 지칭하는 건지 모르겠엄. 
- **The experimental fact of hadronisation tells us that this cannot be true if our asymptotic fields are just taken to be the Lagrangian quark fields**
	- ==Q== : 잘은 이해 안 되는데 일단 실험적인 결과로 보았을 때, 위의 가정이 어불성설 이라는 것 같음. (혹은 라그랑지안에 기술되어 있는 장들로는 위의 가정이 성립될 수 없다는 것 같음)
- 이 내용은 'principle of local parton hardon duality' 로 논문 [1] , [2] 에 기술되어 있음
- matching onto free partons 는 쿼크와 글루온이 매우 멀리 떨어져 있어도 여전히 상호작용하게 만들고, 이는 on-shell Green's function 이나 S-matrix elements 에서 나타는 IR divergence의 원인이다.
- QED에서 조차 느린 감쇠로 인한 상호작용의 무시 불가능함은 IR divergence로 이어진다. [3],[4],[5],[6],[7],[8],[9],[10]
- --
- 이에 대한 대응 방법으로 가장 널리 쓰이는 방법은 on-shell Green's function 과 S-matrix elements를 포기하고 final state soft photon 을 합산하는 것이다. (그를 통한 IR divergence 상쇄)
- 다만 이러한 접근은 'What are the correct IR degrees of freedom' 에 대한 답이 되지 못한다. 
	- ==Q== : IR degrres of freedom 이 지칭하는 바를 모르겠음. 위에서 계속해서 말하는 'correct IR variable' 이 무엇인지를 답하지 못한다는 건지. 그렇다면 'correct IR variable' 이라는 건 현재 라그랑지안의 field 들이 부정확하는 건지 
- 또 다른 접근은 redefine the division of the Hamiltonian into free and interaction terms 를 통해 새로운 interaction 이 asymptotic time  에서 무시가능하게 만드는 것. [3],[8], [11], [12] . 다만 이 시도들은 QCD로의 확장은 불가했다. 
- 추가적으로 이러한 접근은 QED 단계에서부터 loss of a particle description  을 수반한다. [8]
	- ==Q== :  particle description....?
- 세번째 선택지는 이 논문이 취하는 선택지로, experimentally observed particles entering and leaving scattering processes do not directly correspond to the variables which we have in the Lagrangian 
	- 라그랑지안의 그 장들이랑 실제 실험애서 상호작용하는 particle 들이랑 매칭되지 않는다. 서로 다르다는 주장을 선택.
	- E.g., when an electron emerges from a scattering process it is accompanied by an eletromagnetic field which is not accounted for by the free Lagrangian fermion $\psi$ 
		- ==Q== : 이 말 자체가 이해가 안됨. 전자 산란에서 나오는 전자가 왜 라그랑지안의 psi 가 아니라는 건지. 
- 어쨌든, 이러한 장들을 포함시키는 것을 **dressing the Lagrangian matter field** 라 부른다.
	- 비슷한 선행 연구들 : [13], [14], [15], [16], [17], [18], [19],  [20], [21], [22], [23], [24], [25], [26], [27], [28]
- --
- 계속해서 얘기한 '올바른 장' 이란
- We will present below **two requirements** for the construction of such fields and further show how the descriptions which satisfy these conditions may be obtained in a systematic fashion which can be extended to other theories and which will permit the eventual inclusion of non-perturbative dynamics
1. The prime requirement, as far as we are concerned in this paper, is that a physical field must satisfy Gauss' law $$\partial_iF^{i0}=-eJ^0 $$
	- we have seen that the interaction in gauge theories cannot be neglected at large time $$\begin{aligned}&A_\mu(x) \quad\rightarrow\quad A_\mu(x) + \partial_\mu\theta(x) \\ &\psi(x) \quad\rightarrow\quad e^{ie\theta(x)}\psi(x)  \end{aligned}$$
	- since the coupling does not vanish, the matter field $\psi$ , is not gauge invariant at large times and cannot be identified with a physical particle such as an electron even in the asymptotic region
		- ==Q== : 저 'coupling' 이 정확히 무엇을 말하는 것이지...? 게이지 변환 했을 때 $\psi$ 앞에 붙는 항을 일컫는 건가?

## 노트에 나온 참고문헌
- [1] Y. I. Azimov, Y. L. Dokshitzer, V. A. Khoze, and S. I. Troian, Z. Phys. C27, 65 (1985)
- [2] Y. I. Azimov, Y. L. Dokshitzer, V. A. Khoze, and S. I. Troian, Z. Phys. C31, 213 (1986).
- [3] J. Dollard, J. Math. Phys. 5, 729 (1964).
- [4] V. Chung, Phys. Rev. B 140, 1110 (1965).
- [5] T. W. B. Kibble, Phys. Rev. 173, 1527 (1968).
- [6] T. W. B. Kibble, Phys. Rev. 174, 1882 (1968).
- [7] T. W. B. Kibble, Phys. Rev. 175, 1624 (1968).
- [8] P. P. Kulish and L. D. Faddeev, Theor. Math. Phys. 4, 745 (1970).
- [9] F. V. Havemann, Collinear Divergences and Asymptotic States, Zeuthen Report No. PHE-85-14, 1985 (unpublished), scanned at KEK.
- [10] R. Horan, M. Lavelle, and D. McMullan, Pramana J. Phys. 51, 317 (1998), hep-th/9810089, Erratum-ibid, 51 (1998) 235.
