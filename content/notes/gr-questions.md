---
title: "일반상대론 청강 질문 리스트 (서강대, 2025-2)"
tags: [notes, general-relativity]
publish: true
---

> [!note] 정리 중인 공부 노트
> 서강대 일반상대론 수업(2025-2)을 청강하며 복습 중에 생긴 질문들이다. 노란 표시는 수업에서 받은 답변이다.

질문 리스트 입니다. 가장 첫 수업에서부터 복습하면서 나온 질문들을 순서대로 적어두었습니다. 

1. 4차원 시공간에서 잘 정의된다는 것의 명확한  정의ㄹ 잘 모르겠습니다. wave? 유체? 아니면 e.o.m이 Lorentz invariant 한 무언가? extended object(point particle 또는 string)이 왜 4차원이 아닌지도 잘 모르겠습니다.
	- ==점입자는 0차원이고, 끈은 1차원입니다. 따라서 Lorentz invariance 이외에도 추가적인 대칭이 존재합니다.==
2. $$\frac{dR}{d\theta}= \begin{pmatrix}-\sin\theta & -\cos\theta \\ \cos\theta & -\sin\theta\end{pmatrix} = \begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix} = \begin{pmatrix}0&-1\\1&0\end{pmatrix}R(\theta)$$ 이 계산 흐름에 의문이 있는 것은 아닙니다. 다만 첫번째 $R$ 을 $\theta$로 미분한 것이 $\left.\frac{dR}{d\theta}\right|_{\theta=0}$ 과 $R$의 곱으로 표현되는 것이 $R$의 생김과 상관 없이 항상 가능한 것인지 궁금합니다. (그러니까 임의의 행렬 M에 대해서도 성립하는 식인지 궁금합니다.) 
	- ==강의록 4.1절을 참고하세요 / 상관없이 항상 가능한 것이 맞음==
3. $$\begin{aligned} \left.\frac{d^nR}{d\theta^n}\right|_{\theta=0}&=\begin{pmatrix}0&-1\\1&0\end{pmatrix} \\ \\ R(\theta)&=\exp\left(\theta\begin{pmatrix}0&-1\\1&0\end{pmatrix} \right) \end{aligned}$$ 이 두 줄의 식에 있어서, 윗줄의 식에서 어떻게 아랫줄의 식이라는 결론이 나오는 것인지 모르겠습니다.
	- ==n계 미분이 아닌, 1계 미분이어야 합니다. 그러면 미분방정식을 풀 수 있습니다.==
4. Lie algebra에 대한 설명 도중 '그 때 그 때 선택에 따라 복소수화 한다.' 라는 말씀을 하셨었는데, 이게 같은 group에 대해서도 여러가지 representation 선택을 할 수 있다는 말씀이신가요? 
	- ==네. 대표적으로 SU(2)의 경우 복소수 fundamental representation을 선택하기도 하고, 실수 adjoint representation을 선택하기도 합니다.==
5. 렉쳐노트 4.7절 <전자기 퍼텐셜 부분>에 보면 '이는 전자기 퍼텐셜이 추가된 schrodinger 방정식과 정확히 일치하는 형태이며, 이를 통해 게이지 퍼텐셜이 곧 전자기 퍼텐셜과 일치하는 값이라는 사실을 알 수 있다.' 라고 되어 있는데요, 이는 '같아야만 하는 것인지, 아니면 계산해서 구해놓고 보니 둘이 일치하는 우연인지' 알고 싶습니다.
	- ==수학적으로는 같아야 합니다. ==
6. 렉쳐노트 4.8절 <참고사항> 에 보면 미분 기호 $\partial_\mu \rightarrow D_\mu$ 로의 변환이 이론을 최소한으로 변화시키는 minimal coupling이라고 하셨는데, 그러면 maximal coupling 도 있는 건지, 있다면 minimal 로 선택하는 것이든 maximal 로 선택하는 것에 따른 물리적인 의미의 차이가 있는지 알고 싶습니다.
	- ==Minimal coupling은 신규 변수의 개수가 1개로 최소화 된다는 의미입니다. Maximal coupling은 신규 변수가 무한대이므로, 사실상 고려하는 것이 불가능합니다. ==
7. 수업에서 action 이 안 변하는 symmetry는 surface term의 변화를 허용 한다 고 하셨는데, 이건 혹시 Noether theorem 얘기이신 건가요?
	- ==Surface term은 운동방정식에 영향을 주지 않기 때문입니다. (그렇기에 Noether theorem 역시 surface term 을 별개로 고려합니다.==
8. Field strength $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ 가 gauge covariant 라고 하셨는데, 왜 gauge invariant 가 아닌지 모르겠습니다. abelian gauge를 상정하셨으니, gauge invariant 라고 해도 되지 않나요?
	- ==네, abelian 의 경우에는 gauge invariant gkqslek.==
9. Exponential map 에 대한 설명 부분이 전체적으로 이해 되지 않습니다. 이게 $x^\mu\rightarrow x'^\mu$를 이해할 수 있는 유일한 수단인지, 아니면 이해 할 수 있는 여러가지 방법 중 하나 인지도 모르겠습니다. 
	- ==모든 Lie group 은 Lie algebra의 exponential 로 작성 가능하며, exponentail map은 그 중에 하나의 예시입니다. ==
10. $$x'^\mu = e^{V^\nu\frac{\partial}{\partial x^\nu}}\cdot x^\mu $$ 이 식에 대해서 infinitesimal 한 변화를 finite 하게 적었다고 설명해주셨는데, 그 부분이 이해가 잘 되지 않습니다. $x^\mu\rightarrow x'^\mu$ 로의 infinitesiaml (불명확)한 변화를 finite (명확) 하게 기술하였다는 말씀이신가요?
	- ==Infinitesiaml 변환은 벡터 V로 나타나는 반면, finite 한 변환은 exponential map으로 나타납니다.==
11. 렉쳐노트 6.2장 <등가원리> 부분에서 보면 $$\partial_\lambda\tilde g_{\mu\nu}|_{y=0}=0 $$ 이라는 조건이 적혀져 있는데, 이건 앞의 taylor 전개 한 식에서 앞의 상수항만 남기기 위함인가요?
	- ==네==
12. 평평한 시공간-특수상대성이론 정해진-의 정의가 $\eta$ 아닌가요? $\eta_{\mu\nu}$가 적적한 좌표 하에서만 주어지는 값이며 좌표계와 무관하게 불변하는 값이 아니라는 것을 모르겠습니다. 그러니까 중력이 없는 상황이라면 당연하게 $g_{\mu\nu}(0)=\eta_{\mu\nu}$여야 하는 것 아닌가요?
	- ==$\eta$ 는 직교좌교계에서만 성립합니다. 극좌표계에서는 평평한 공간이라 할지라도 metric이 $\eta$가 아닙니다. 
13. 'singular' 하다는 단어의 정확한 뜻을 잘 모르겠습니다. 좌표가 연속적으로 이어지지 않고 끊기는 부분이 있다면 singular 하다고 표현 하는 건가요?
	- ==미분 불가능 또는 발산하는 상황을 말합니다.==
14. matrix는 tensor의 일종으로 이해해도 될까요? matrix가 한쪽방향으로만 (위첨자로만 있던지, 아래첨자로만 있던지) 인덱스가 있는 tensor 인 것처럼 보여서요.
	- ==시공간상에서 기하학적인 의미를 갖는 matrix는 tensor입니다. ==
15. 렉쳐노트 6.11장 < Levi-Civita symbol > 부분에서 보면 다음과 같은 부분을 찾을 수가 있습니다. $$\frac{\partial x'^{\mu_1}}{\partial x^{\nu_1}}\frac{\partial x'^{\mu_2}}{\partial x^{\nu_2}}\cdot\cdot\cdot \frac{\partial x'^{\mu_D}}{\partial x^{\nu_D}}$$라는 항이 $$\left(\det\frac{\partial x'}{\partial x} \right) $$ 라는 항으로 바뀌는 것을 확인할 수 있었습니다. 이렇게 바뀌는 것이 맞나요? det의 D 제곱이어야 하지 않나 싶어 여쭤봅니다.
	- ==1차원 행렬의 판별식은 a이며, 2차원 행렬의 판별식은 ad-bc입니다. 이처럼 D차원 행렬의 판별식은 D 제곱 항이 들어갑니다. ==
16. tensor density의 weight $w$는 계산해봐야만 알 수 있는 값인가요? 그러니까 가령 인덱스의 갯수를 보고 알 수 있다던가 하는 것이 아니라, 일일히 좌표변환을 해봐서 det 가 튀어나오는지 여부를 보아야 그제서야 알 수 있는 값인가요?
	- ==네. .다만, 대부분의 텐서는 w=0입니다. sqrt(-g)가 곱해진 경우에만 weight 를 갖습니다. ==
17. 관측 가능한 물리량은 좌표 변환에 대해서 불변이어야 할 것은로 생각됩니다. 그럼 관측 가능한 모든 물리량은 tensor density 가 아닌 $w=0$의 tensor 라고 생각해도 되나요?
	- ==맞는 말씀이기는 합니다만, sqrt(-g)의 경우에는 이를 적분한 값이 w=0이므로 관측량이 됩니다.==
18. tensor density의 정의와 pseudo vector 사이의 관계가 알고 싶습니다. 그러니까 pseudo vector 가 determinant 값이 -1 이고, weight $w=1$ 인 (1,0) tensor density 로 이해해도 될까요?
	- ==pseudo vector는 Levi=Civita 기호를 암묵적으로 포함하고 있는 벡터를 말합니다. (벡터의 curl)==
19. 수업 설명 중에 
	- Active Transformation of physical quantity using the same coordinate system
	라고 적어주셨는데, 사실 저 quantity를 원래 event 로 썼다가 바꾸셨습니다. event 로 쓰면 왜 안 되는지 모르겠습니다.
	- ==원래 acitve transformation의 정의가 물리량의 변화를 말합니다. == 
20. 렉쳐노트 8.4장 < Christoffel Symbol > 에서 connection $\Gamma$의 존재가 잘 이해가 되지 않습니다. 그러니까 가령 양자역학에서는 e.o.m이 $\psi \rightarrow \psi e^{i\theta}$에 대해 불변하기 위해 $A_\mu$가 등장합니다. 그런데 $\Gamma$는 '어떤 변환'에 대해 불변하기 위한 것인지 모르겠습니다. coordinate transform 때문이라면, 그건 상대론인지 여부와는 상관 없이 항상 필요한 것이지 않나요? (coordinate transform 은 평평하 euclidean space 에서도 할 수 있으니까요)
	- ==네. Christoffel symbol은 공간이 휘어져 있지 않더라도 항상 필요한 물리량입니다.==
21. 렉쳐노트 8.4장 에서 connection $\Gamma$의 인덱스가 왜 3개여야 하는지 모르겠습니다. $$\nabla_\mu V^\mu = (\partial_\mu + \Gamma_\mu)V^\mu $$ 로 해서 1개면 충분하지 않나요?
	- ==네. 1개도 충분하지만, 최대한 많은 인덱스로 일반화하면 3개가 나옵니다. ==
22. 렉쳐노트 8.4장에서 다음과 같은 수식 2줄이 등장합니다. $$\begin{aligned} \nabla_\lambda T^{\mu\nu} = \partial_\lambda T^{\mu\nu}+\Gamma^\mu_{\lambda\rho}T^{\rho\nu}+\Gamma^\nu_{\lambda\rho}F^{\mu\rho} \\ \\ \nabla_\lambda T^\mu_{\ \ \ \ \nu} = \partial_\lambda T^\mu_{\ \ \ \ \nu} +\Gamma^\mu_{\lambda\rho}T^\rho_{\ \ \ \ \nu}-\Gamma^\rho_{\lambda\nu}F^\mu_{\ \ \ \ \rho} \end{aligned}$$ 여기서 $F$ 들은 $T$를 오타낸 것이지요?
	- ==네, 오타입니다==
23. 렉쳐노트 8.5장 < Covariantly Constant> 부분에서 '이처럼, covariant derivative를 취했을 떄, 0이 되는 값을 "covariantly constant"라고 한다.' 라고 되어 있는데요, 그럼 혹시 그냥 derivative 에선 nonzero 인데, covariant derivative 에 대해서만 0인 것도 가능한가요?
	- ==네. 대표적으로 극좌계 메트릭 텐서가 그렇습니다. ==
24. 렉쳐노트 8.6장 에서 '편미분 기호는 텐서가 아니므로 사용해선 안된다' 라고 되어 있는데요, $\partial_\lambda g_{\mu\nu}$가 텐서가 아니므로 사용되어서는 안된다는 뜻이실까요? 정확히는, 텐서가 아니므로 물리적인 의미를 가지지 못 한다 라고 읽어도 될까요?
	- ==텐서가 아니므로 관측량이 아닙니다. 따라서, 물리법칙에 등장할 수 없습니다.==
25. metric compatibility 의 물리적인 의미를 정확히 모르겠습니다. 여기저기 산재된 질량으로 인해 구부러진 시공간에서도 Lorentz invariance를 보장하기 위함이라고 이해해도 될까요?
	- ==휘어진 공간에서도 metric이 global 하게 정의되어야 한다는 뜻입니다. ==
26. 렉쳐노트 8.7장 < Christoffel Symbol의 좌표 변환식>에서 보면 다음과 같은 수식을 찾을 수 있습니다. $$\partial'_\lambda V'^\mu = \frac{\partial x^\rho}{\partial x'^\lambda}\frac{\partial}{\partial x^\rho}(\frac{\partial x'^\mu}{\partial x^\sigma}V^\sigma)+\Gamma'^\mu_{\lambda\rho}\frac{\partial x'^\rho}{\partial x^\sigma}V^\sigma $$ 여기서 좌변은 $\nabla'_\lambda V'^\mu$ 를 오타내신게 맞을까요?
	- ==네, 오타입니다==
27. 렉쳐노트 8.7장 < Christoffel Symbol의 좌표 변환식>에서 보면 '즉, Christoffel symbol은 tensor가 아니다' 라고 되어 있는데요, Christoffel symbol은 tensor density 조차 되지 못하는 것으로 보이는데, 맞게 이해했나요?
	- ==네, 맞습니다==
28. 렉쳐노트 8.7장 < Christoffel Symbol의 좌표 변환식>에서 christoffel symbol의 좌표 변환식을 정리하는 과정에서 다음과 같은 식이 적혀 있습니다. $$\frac{\partial x^\rho}{\partial x'^\lambda}\left[ \frac{\partial}{\partial x^\rho}\left(\frac{\partial x^\sigma}{\partial x'^\nu}\frac{\partial x'^\mu}{\partial x^\sigma}\right)-\frac{\partial}{\partial x^\rho}\left(\frac{\partial x^\sigma}{\partial x'^\nu} \right)\frac{\partial x'^\mu}{\partial x^\sigma} \right] = -\frac{\partial^2x^\sigma}{\partial x'^\lambda\partial x'^\nu}\frac{\partial x'^\mu}{\partial x^\sigma} $$ 여기서 좌변에서 우변으로 넘어갈려면 좌변의 첫번째 항이 0이 되어 사라져야 합니다. 그 항이 왜 0이 되어 사라질 수 있는지 모르겠습니다.
	- ==첫 번째 항을 잘 보시면, 행렬과 역행렬의 곱이므로 단위행렬입니다. 이는 미분하면 0이 됩니다. ==
29. 렉쳐노트 8.8장 에 대한 궁금증 입니다. 왜 여타 다른 connection $A_\mu$와 christoffel symbol은 변환에 대해 따로 노는 건지 모르겠습니다. 
	- ==모든 종류의 connection 에는 동일한 변환이 적용됩니다. 예컨대, 벡터 퍼텐셜의 정확한 명칭은 U(1) connection 이며, 크리스토펠 기호의 정확한 명칭은 Levi-Civita connection 인데, 이 둘은 모두 connection의 일종입니다. ==
30. 렉쳐노트 8.10장 에서 질문입니다. metric compatibility가 Lorentz invariance를 위함인가요? 그러면 torsionless condition 의 물리적인 의미가 무엇인지 모르겠습니다. 
	- ==Metric compatibility 는 metric이 global 하게 정의되어야 하기 때문에 필요합니다. Torsionless가 아닐 경우, 중력에 새로운 보정항이 등장하는데 이는 실험적으로 관측되지 않았습니다.==
