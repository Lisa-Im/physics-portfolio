---
title: "Peskin & Schroeder 2장 — The Klein-Gordon Field"
tags: [notes, qft, peskin]
publish: true
---

> [!note] 정리 중인 공부 노트
> 공부하면서 적은 노트를 거의 그대로 옮긴 것이다. 계속 다듬는 중이다.

# 2.1 The Necessity of the Field Viewpoint
- 기존 방식 그대로의 양자화가 불가
	- reason 01 : negative energy
	- reason 02 : must consider multi-particle
	- reason 03 : causality problem (light cone 바깥으로의 propagation amplitude 가 0이어야만 함)
		- single particle / nonrelativistic : 에서도 위배
		- single particle / relativistic : 에서도 위배
		- mult-particle / qft 에서는 입자, 반입자의 상쇄로 위배 X

- stationary phase 를 이용한 integral (?)
# 2.2 Elements of Classical Field Theory
## Lagrangian Field Theory
- Euler-Lagrange equation
$$\partial_\mu(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)})-\frac{\partial\mathcal{L}}{\partial\phi}=0 $$
## Hamiltonian Field Theory
- definition of conjugate momentum $\pi(\vec{x})$ 
$$\begin{aligned} p(\vec{x}) &\equiv \frac{\partial\mathcal{L}}{\partial\dot\phi(\vec{x})}  \\ &=\frac{\partial}{\partial\dot\phi(\vec{x})}\int\mathcal{L}(\phi(\vec{y}),\dot{\phi(\vec{y})})d^3y \\ &\sim \frac{\partial}{\partial\dot\phi(\vec{x})}\sum_y\mathcal{L}(\phi(\vec{y}),\dot\phi(\vec{y}))d^3y \\ &= \pi(\vec{x})d^3x \end{aligned}$$
$$\pi(\vec{x}) \equiv \frac{\partial\mathcal{L}}{\partial\dot\phi(\vec{x})} $$
- *still classical field*
$$\mathcal{H} = \pi(\vec{x})\dot\phi(\vec{x})-\mathcal{L} $$
## Noether's theorem
$$\begin{aligned} \mathcal{L} &\rightarrow \mathcal{L}(x) + \alpha\partial_\mu J^\mu(x) \\ &=\mathcal{L}(x) +\alpha\Delta\mathcal{L} \\ \\ \phi(x) &\rightarrow \phi'(x) = \phi(x)+\alpha\Delta\phi(x) \\ \\ \alpha\Delta\mathcal{L} &=\frac{\partial\mathcal{L}}{\partial\phi}(\alpha\Delta\phi) + (\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)})\partial_\mu(\alpha\Delta\phi) \\ &= \alpha\partial_\mu(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)}\Delta\phi) + \alpha[\frac{\partial\mathcal{L}}{\partial\phi} - \partial_\mu(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)})]\Delta\phi \\ &=\alpha\partial_\mu(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)}\Delta\phi) \\ &= \alpha\partial_\mu J^\mu(x) \\ \\ J^\mu &= \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)}\Delta\phi \\ \\  \partial_\mu j^\mu(x) = 0 \quad &, \quad j^\mu(x) = \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)}\Delta\phi - J^\mu \\ \\ Q &\equiv \int j^0d^3x \end{aligned}$$
- Note, however, that the formulation of field theory in terms of a local Lagrangian density leads directly to the local form of the conservation law, Eq.(2.12)
- Nother's theorem can also be applied to spacetime transformations such as translations and rotations. 
- translation -> stress-energy tensor (= energy-momentum tensor)

- energy-momentum tensor $$T^\mu_{\ \ \ \nu} \equiv\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi)}\partial_\nu\phi - \mathcal{L}\delta^\mu_{\ \ \ \nu} $$
$$\mathcal{H} = T^{00} $$
- physical momentum $$p^i = \int T^{0i}\ d^3x = -\int\pi\ \partial_i\phi\  d^3x$$
- physical momentum $\neq$ canonical monmentum 
# 2.3 The Klein-Gordon Field as Harmonic Oscillators
- The idea is to start with a classical field theory and then "quantize" it, that is, reinterpret the dynamical variables as operators that obey canonical commutation relations. We will then "solve" the theory by finding the eigenvalues and eigenstates of the hamiltonian, using the harmonic oscillator as an analogy
- To quantize the theory, we follow the same procedure as for any other dynamical system : We promote $\phi$ and $\pi$ to operators, and impose suitable commutation relations.

$$\begin{aligned} [\phi(\vec{x}),\pi(\vec{y})] &= i\delta(\vec{x}-\vec{y}) \\ [\phi(\vec{x}),\phi(\vec{y})] &= [\pi(\vec{x})-\pi(\vec{y})] = 0 \end{aligned}$$
- peskin 에서는 일단 schrodinger picture로 접근 및 해석. 같은 과정을 Heisenberg picture 로는 불가능 한 걸까?
$$\begin{aligned} \phi(\vec{x})=\int\frac{d^3p}{(2\pi)^3}\frac{1}{\sqrt{2\omega_{\vec{p}}}}(a_{\vec{p}}e^{i\vec{p}\cdot\vec{x}}+a_{\vec{p}}^\dagger e^{-i\vec{p}\cdot\vec{x}}) \\ \pi(\vec{x}) =\int\frac{d^3p}{(2\pi)^3}(-i)\sqrt{\frac{\omega_{\vec{p}}}{2}}(a_{\vec{p}}e^{i\vec{p}\cdot\vec{x}}-a_{\vec{p}}^\dagger e^{-i\vec{p}\cdot\vec{x}}) \end{aligned}$$

- ==이후 조금 메모할 만한 수식 유도 계산 과정이 나옴. 다만 타이핑 하는 것은 무의미 해보임. peskin 23쪽에서 24쪽 까지의 내용. ==
- ==특히 (2.42) 식은 이해가 잘 되지 않음  / Figure 2.2 도 잘 이해가 되지 않음==
# 2.4 The Klein-Gordon Field in Space-Time
- 
## Causality
## The Klein-Gordon Propagator
