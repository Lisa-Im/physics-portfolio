---
title: "우주론 발표 준비 — 초기 우주와 양자중력"
tags: [notes, cosmology, inflation]
publish: true
---

> [!note] 정리 중인 공부 노트
> 공부하면서 적은 노트를 거의 그대로 옮긴 것이다. 계속 다듬는 중이다.

# 0. base
1. FRW 우주론은 '왜 우주가 처음부터 그런 상태였는가' 까지는 설명하지는 않는다.
2. 그러한 초기조건이 주어졌을 때 어떻게 진화하는 가를 말한다. 
---
-  왜 우주는 애초에 homogeneous / isotropic 한가
-  왜 classical spacetime으로 기술 가능한가?
-  a(t) 라는 classical background 자체가 어디서 왓나?
=> 양자중력 / 초끈이론 / early universe theory

1. 양자중력은 어디서 들어오는 가
	- 표준 FRW cosmology 에서는 우주를 classical spacetime 으로 놓고 시작한다. 그런데 Big Bang으로 거슬러 올라가면 $a(t) \rightarrow 0$ , 밀도와 곡률이 커지고, 결국 classical GR이 singularity 를 만든다.
	- horizon / flatness 문제는 "표준 Big Bang 모형이 관측을 맞추려면 초기조건이 너무 특수해야 한다" 는 문제
	- singularity 근처에서는 곡률이 Planck scale 에 가까워져서, 고전적인 Einstein equation 만으로는 부족하다고 생각됨. 이 떄 필요한 것이 양자 중력
		- spacetime 자체도 양자화되어야 하는가?
		- $a(t)$도 quantum variable 인가?
		- Big Bang singularity 는 실제 물리적 특이점 인가? 아니면 이론의 한계인가ㅓ?
		- 우주의 "초기상태"는 어떤 원리로 결정되는 가?
2. 초끈 이론은 우주론이랑 관련이 있는가
	- 초끈이론은 양자중력을 포함하는 후보 이론. 우주론과는 다음 관점에서 연결됨
		1. Inflation 의 기원
			- 초끈이론에서는 compactification 에서 나오는 moduli field, axion-like field, brane position 같은 것들이 inflaton 후보가 될 수 있음. inflaton 을 손으로 넣는게 아니라, 고에너지 이론에서 자연스럽게 나오는 장들로 만들 수가 있음. 
		2. 우주의 진공 에너지 / dark energy
			- vacuum, landscape, moduli stabilization 같은 문제가 여기에 연결됨. 
		3. Big Bang 이전 또는 singularity resolution
			- string cosmology, pre- big bang scenario , ekpyrotic/cyclic universe 같은 아이디어들. "Big Bang이 절대적 시작인가?"를 묻는 시도. 
		4. 초기 우주의 양자 요동
			- inflation 에서는 quantum fluctuation 이 classical density perturbation 으로 바뀌어서 CMB anisotropy 와 large-scale structure 의 씨앗이 된다. QFT in curved spacetiem 에 가까운 문제이며, 더 근본적으로 가면 quantum gravity 와 연결됨. 

# 1. 구조. 
0. 
1. 관측적으로 우주 팽창은 매우 강하게 지지된다
2. 이론적으로는 GR + cosmological principle 에서 FRW metric 이 나온다.
3. FRW metric의 핵심 자유도는 scale factor a(t)이다.
4. Einstein equation 은 a(t)의 운동 방정식, 즉 Friedmann equation 을 준다.
5. 하지만 이 설명은 초기조건 (cosmological principle) 자체를 설명하지는 않는다. 
6. horizon / flatness / singularity 문제는 표준 FRW cosmology 의 한계를 드러낸다. 
7. inflation 은 일부 초기조건 문제를 해결하려는 effective field theory 적 해법이다.
8. 그러나 inflation 자체도 "inflatin 은 무엇인가?" "초기 quantum state는 무엇인가"를 남긴다.
9. 여기서 양자중력 / 초끈이론이 우주론과 연결된다. 
---
1. cosmological principle $\rightarrow$ FRW metric
	- 관측적으로 우주는 큰 스케일에서 homogeneous & isotropic.
	- 따라서 spatial 3차원은 maximally symmetric space (MSS)이며, 여기에 Lorentzian spacetime 으로 시간축을 추가
	- 여기에 MSS를 깨지 않으면서 추가 가능한 유일한 자유도는 scale factor a(t).
	- 따라서 다음과 같은 FRW metric을 얻을 수 있다. $$ds^2 = -dt^2 + a^2(t)\left[\frac{dr^2}{1-k(r/R_0)^2}+r^2d\Omega^2\right] $$
	- $R_0$는 higher dimension 으로 embeding 함으로써 공간을 이해하는 과정에서 정의되는 값. "곡률반경 curvature radius"
2. 여기에 Einstein equation 을 넣으면 Friedmann equation 이 출력
3. 다시 여기에 관측에 의거한 '팽창하고 있는 현재 우주'를 설명하는 솔루션을 택하면 => 그게 Big Bang 시나리오
4. 그러나 Big Bang 시나리오의 문제 : horizon problem, flatness problem, singularity problem
5. horizon, flatness 를 설명해주는 inflation 시나리오의 등장. 
6. Trans-Planckian problem 소개
7. Martin-Brandenberger 2001 논문 소개
---
## 9번 이후 후보안들
### 1. Quantum Cosmology - 우주의 파동함수
# 폐기안
## 1. Alan Guth, 1981 - "The Inflationary Universe"
논문 : https://inspirehep.net/literature/154280
- inflation 이라는 아이디어를 현대 우주론의 중심 문제 해결책으로 제시한 논문.
- 초록부터 표준 hot big bang cosmology 가 두 가지 이상한 초기조건을 요구함을 설명. 
	- 하나는 서로 causal contact 가 없던 영역들이 왜 균일한가 하는 horizon problem,
	- 다른 하나는 지금 우주가 거의 flat 하려면 초기 Hubble constant / 밀도 가 엄청나게 fine-tuning 되어야 한다는 flatness problem.
발표 제목 : "Guth 1981 : Inflatin was born as a Solution to the Horizon and Flatness Problems"
주의점 : Guth의 old inflation 은 완성된 모델이 아님. false vacuum 에 간힌 뒤 bubble nucleation 으로 inflation 을 끝내려 했는데, graceful exit 문제가 있었음. 그래서 발표 구조를 "Guth  가 정답을 냈다" 가 아니라 "Guth 가 문제의 형식을 바꿨고, 그 뒤 new inflation / slow-roll이 필요해졌다"로 잡아야 함.
## 2. Starobinsky, 1980 - $R + R^2$ inflation
논문 : https://inspirehep.net/literature/157549
- 보통 inflation 이라는 이름은 Guth 쪽에서 유명하지만, Starobinsky 모델은 양자장론 curved spacetime / gravitational correction 쪽에서 출발한 초기 inflation 모델로 평가됨. 
- 입자물리/QFT 배경이랑 잘 맞음. scalr field를 손으로 넣는 대신, 중력 action 에 $R^2$ correction 이 들어가면 effective scalar degree of freedom 이 생기고 inflation 처럼 작동한다는 흐름으로 갈 수 있음. 
발표 제목 : "Before Guth : Starobinsky Inflation and $R^2$ Universe"
단점 : 30분 발표 안에서 f(R) gravity, conformal transformation, Einstein frame 까지 들어가면 어려워질 수 있음
## 3. Linde, 1982 - New Inflation
논문 : https://inspirehep.net/literature/168781
- Guth 의 old inflation 이 가진 문제를 넘어서려는 new inflation 시나리오.
- 이전 inflation 의 결점을 피하면서 horizon, flatness, homogeneity, isotropy 문제에 대한 해법을 제공.
발표 제목 : "From Old Inflation to New Inflation : Why Guth's Idea Needed Linde"
Guth 1981이 문제를 제기하고 old inflation을 제안함 $\rightarrow$ 하지만 bubble nucleation/ graceful exit 문제가 있음 $\rightarrow$ Linde 1982 가 slow-roll 형태의 new inflation 으로 넘어감
## 4. Albrencht & Steinhardt, 1982 - New Inflation 의 독립적 제안
논문 : https://inspirehep.net/literature/176612
- 초록에서 GUT 의 first-order phase transition 분석이 radiatively induced spontaneous symmetry breaking model 에서는 깨진다고 말하고, early universe의 phase transition 을 제대로 분석하면 homogeneity, flatness, monopole puzzle을 설명할 수 있다고 주장
발표 제목 : "Inflation and Grand Unified Theories : The Early Universe as a Particle Physics Laboratory"
GUT phase transition, symmetry breaking, monopole problem, finite- temperature effective potential 같은 말들을 꺼낼 수 있음. 다만 너무 GUT 쪽으로 가면 수업 발표 청중이 힘들 수 있어서, 30분 발표에서는 "왜 입자물리 phase transition 이 우주론 문제와 연결되는가" 정도로 잡는 게 좋아.
## 5. Penzias & Wilson + Dicke et al., 1965 - CMB 발견
논문1 : https://inspirehep.net/literature/48760
논문2 : https://inspirehep.net/literature/49719
- 1965년 Astrophysical Journal  에 companion letter로 실린 논문들이고, CMB 발견과 이론적 해석을 함께 구성한 역사적 사건.
- 한쪽은 Bell Labs 에서 발견한 excess antenna temperature 관측, 다른 한쪽은 그것을 hot big bang 의 relic radiation 으로 해석한 Princeton 그룹의 논문. 
발표 제목 : "The Discovery of the Cosmic Microwave Background : How Noise Became Evidence for the Big Bang"
'처음엔 잡음인 줄 알았다'는 스토리가 있고, 그게 steady state cosmology 를 밀어내고 hot big band cosmology 를 강하게 지지한 역사적 전환점. 
## 6. Riess et al. 1998 / Permutter et al. 1999 - 가속팽창과 dark energy
논문 : https://inspirehep.net/literature/645356
- high-redshift Type la supernova 관측으로 우주의 가속팽창 증거를 제시한 대표 논문. 
발표 제목 : "The 1998 Supernova Discovery : Why the Universe is Accelerating"
수업의 cosmological constant, $w=-1$, dark energy, $\Omega_\Lambda$ 와 연결하기 좋고, 관측 논문 중심이라 발표가 명확함. 
