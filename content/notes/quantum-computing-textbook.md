---
title: "양자컴퓨팅 교재 정리 — Rieffel & Polak"
tags: [notes, quantum-computing]
publish: true
---

> [!note] 정리 중인 공부 노트
> E. Rieffel, W. Polak, *Quantum Computing: A Gentle Introduction*을 읽으며 적은 노트를 거의 그대로 옮긴 것이다. 계속 다듬는 중이다.

## Ch1. Introduction
- Intro of what is quantum computing
- motivation
- history
- outline
# Part1. Quantum Building Blocks
## Ch2. Single-Qubit Quantum systems
### 2.1 The Quantum Mechanics on Photon Polarization
#### 2.1.1 A simple Experiment
#### 2.1.2 A quantum Explanation
- Quantum Mechanics 에 대한 소개 (photon polarization의 예시)
	- 단순 vector analysis 라면 A $\rightarrow$ B $\rightarrow$ C의 통과에 amplitude가 0이 되어 사라져야 하지만
	- quantum 이어서 +A 에터 xB로의 성분 분해 & 확률 / xB에서 +C로의 성분 분해 & 확률 의 구조로 인해 nonzero amplitude를 가질 수 있게 된다. 
### 2.2 Single Quantum Bits
- 기본적인 quantum-mechanical-linear algebra, orthonormality, bra-ket , dot-product 등의 소개
### 2.3 Single -Qubit Measurement.
- 양자 중첩과 양자 역학에서의 '관측'에 대한 특이성 설명. 확률 붕괴
- 근데 확률 붕괴에 의해 뽑아낼 수 있는 정보가 고전 컴퓨터와 동일하면 이 짓거리는 왜 하는 거임?
- $+\alpha$ qudits 가 qubit 보다 superior 하지 않다는 것 이해가 안 감
### 2.4 A Quantum Key Distribution Protocol (BB84)
- '양자역학' 그 자체의 특성에 의한 key distribution protocol
- BB84
1. Alice $\rightarrow$ Bob : sending qubits
2. Through classical channel, exchange information of which basis to measure the qubits.
3. Discard the qubit which chosen different basis to measure
4. Sampling some bits value to find out whether Eve exists.
5. The leftoer values became the 'key' 
- vulnerable to 'man- in-the-middle attack'
### 2.5 The state space of a Single-Qubit System
- what is state-space (of two state system (qubit))
- : vector space due to proper orthonormal basis
#### 2.5.1 Relative Phases versus Global Phases
- global phase $\rightarrow$ not physical (disappear when calculate actual probability)
- gauge redundancy 얘기 같음. 확인 필요
#### 2.5.2 Geometric Views of the State Space of a Single QUbit
#### 2.5.3 Comments on General Quantum State Spaces
- bra-ket notation : redundancy issue
- C & $\infty$ : complex number notation : one-to-one
	- $$a\ket{0}+b\ket{1} \rightarrow b/a=\alpha $$
	- $$\alpha \rightarrow \frac{1}{\sqrt{1+|\alpha|^2}}\ket{0} + \frac{\alpha}{\sqrt{1+|\alpha|^2}}\ket{1}  $$
- Bloch sphere : one-to-one
	- $$\alpha=s+it \rightarrow(s,t)\rightarrow (\frac{2s}{|\alpha|^2+1},\frac{2t}{|\alpha|^2+1},\frac{1-|\alpha|^2}{|\alpha|^2+1})   $$
- global phase $\rightarrow$ gauge redundancy?
- Bolch sphere $\rightarrow$ spinor? SU(2), O(3)?
### 2.6 References
- 추천도서 list
## Ch3. Multiple-Qubit Systems
- 한 개 이상의 qubit을 다룰 때 부터, 'quantum computing' 만의 **특이성**이 나타난다.
- > ==entanglement!==
### 3.1 Quantum State Spaces
#### 3.1.1 Direct Sums of Vector Spaces
$$\dim(V \oplus W) = \dim (V)+\dim(W)$$
$$a\ket{v_1}\oplus a\ket{v_2} = a(\ket{v_1}\oplus\ket{v_2}) $$
$$(\bra{v_2}\oplus\bra{w_2})\cdot(\ket{v_1}\oplus\ket{w_2})=\braket{v_2|v_1}+\braket{w_2|w_1} $$
$$(\ket{v_1}+\ket{v_2})\oplus\ket{w} = \ket{v_1}\oplus\ket{w}+\ket{v_2}\oplus\ket{w} ??? $$
$$V\oplus W\neq W\oplus V ???? $$
- 마지막 두 줄은 질문.
- The vector spaces V and W embeded in V$\oplus$W in the obvious canonical way, and the images are orthogonal under the standard inner product -> ?
- 고전적인 대상에 대해서는 각 입자들의 vector space (state space) 가 'direct sum' 되기 때문에 size of the state space가 number of object 에 대해 linear 하게 커진다......?
#### 3.1.2 Tensor Products of Vector Spaces
$$\dim(V\otimes W)=\dim(V ) \times \dim(W) $$
$$(\ket{v_1}+\ket{v_2})\otimes\ket{w}=\ket{v_1}\otimes\ket{w}+\ket{v_2}\otimes\ket{w} $$
$$\ket{v}\otimes(\ket{w_1}+\ket{w_2})=\ket{v}\otimes\ket{w_1}+\ket{v}\otimes\ket{w_2} $$
$$(a\ket{v})\otimes\ket{w} = \ket{v}\otimes({a\ket{w}})=a(\ket{v}\otimes\ket{w}) $$
- $k=\min(n,m)$ , all elements of $V\otimes W$ have form $\ket{v_1}\otimes\ket{w_1}+\ket{v_2}\otimes\ket{w_2}+\cdot\cdot\cdot + \ket{v_k}\otimes\ket{w_k}$
- $(1,0)^\dagger\otimes(1,0)^\dagger=(1,0,0,0)^\dagger$ -----> why?
- $V\otimes W \neq W\otimes V$ ------> ??
- Most elements $\ket{w}\in V\otimes W$ **cannot** be written as the tensor product of a vector in $V$ and a vector in $W$ (though they are all linear combinations of such elements)
- quantum object 는 tensor product를 따른다는게 main 인거 같음. 다만 direct sum 과의 수학적 차이는 잘 감이 안 옴. 
#### 3.1.3 The State Space of an n-Qubit System
- n 개의 qubit system은 n 개의 vector space의 tensor product로 표현 
- qubit $\rightarrow$ 그러니까 2-level system 이므로 $\ket{0}$ 또는 $\ket{1}$ 이 n 개 있으므로 $2^n$개의 basis.
- 한 개의 basis 당 1개의 complex number 가 붙어서 linear sum of basis $\rightarrow$ span 되므로 $2^n-1$ complex dimension (-1은 all 0인 경우?)
- For any complex vector space of dimension N, the space in which vectors that are multiples of each other are considered equivalent is called **complex projective space** of dimension $N-1$
### 3.2 Entangled States
- entangled states : element of tensor-producted space, but cannot be represented by tensor-product (not separable / unentangled.)
- 근데 이게 맞는 소리인지 모르겠음. tensor-product로 만든 vector space의 elements 이면서 tensor product로 decomposition 되지는 않는다는게. 그리고 이러한 entangle states 가 space의 majority를 차지한다고 함. (이게 뭔 소리여)
- $\alpha$) 그리고 qubit이 구분 가능 (몇 번째 qubit 인지 numbering 다는 것) 한 것이 이해가 안 감. 양자역학의 중요 pointsms undistinguishable particle 아닌가?
