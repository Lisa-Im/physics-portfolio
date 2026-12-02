---
title: "Higgs 질량 보정 수치 계산 (Python)"
tags: [code, higgs, python]
publish: true
---

[[research/higgs-mass-ko|One-Loop Higgs Mass Corrections]] 석사논문에서 구한 다이어그램별 질량 보정 식을 수치 적분해 그래프로 그린 코드이다. 2025년 7–9월에 작성했다.

- 원본 노트북: [higgs-mass-correction.ipynb](higgs-mass-correction.ipynb) (Python, SciPy `quad`, NumPy, Matplotlib)

## 하는 일

각 다이어그램의 질량 보정 $MC(p^2)=\Sigma(p^2)-\Sigma(m_p^2)-(p^2-m_p^2)\Sigma'(m_p^2)$는 Feynman parameter $x$에 대한 적분으로 주어진다. 노트북은 이 피적분 함수를 다이어그램마다 함수로 정의하고, `scipy.integrate.quad`로 $x\in[0,1]$ 적분을 수행한 뒤, $p$에 따라 실수부를 그린다. pole mass는 $m_p=m_h$로 둔다.

## 입력값

```python
mw = 80.3692   # W boson mass (GeV)
mz = 91.1880   # Z boson mass
mh = 125.20    # Higgs mass
mf = 172.57    # top quark mass
mp = mh        # pole mass

v   = 246                              # GeV
g   = mw*2/v
gp  = np.sqrt(4*(mz**2)/(v**2) - g**2)
lda = mh**2/(2*(v**2))                 # Higgs quartic coupling
y   = np.sqrt(2)*mf/v                  # top Yukawa
```

## 예: $W^+W^-$ loop

```python
def integrand01(x, p2, m2):
    return -(g**4)*(v**2)*(1/(16*(np.pi)**2))*(
        np.log((mw**2 - x*(1-x)*m2)/(mw**2 - x*(1-x)*p2) + 0j)
        - x*(1-x)*(p2-m2)/(mw**2 - x*(1-x)*m2))

def MC01(p):
    m2 = mp**2
    p2 = p**2
    result, _ = quad(integrand01, 0, 1, args=(p2, m2))
    return result
```

나머지 다이어그램도 같은 형태로, loop 입자의 질량과 앞의 계수만 다르다.

| 함수 | 다이어그램 | 계수 × $\frac{1}{16\pi^2}$ |
|---|---|---|
| `MC01` | $W^+W^-$ | $-g^4v^2$ |
| `MC02` | $Z^0Z^0$ | $-\tfrac12(g^2+g'^2)^2v^2$ |
| `MC03`, `MC04` | $W^\pm\phi^\mp$ | $\tfrac14 g^2$ (mixed 형태) |
| `MC05` | $Z^0\phi^0$ | $\tfrac14(g^2+g'^2)$ (mixed 형태) |
| `MC06` | $\phi^+\phi^-$ | $-4\lambda^2v^2$ |
| `MC07` | $\phi^0\phi^0$ | $-2\lambda^2v^2$ |
| `MC08` | $hh$ | $-18\lambda^2v^2$ |
| `MC09`, `MC10` | ghost ($W$) | $\tfrac1{16}g^4v^2$ |
| `MC11` | ghost ($Z$) | $\tfrac1{16}(g^2+g'^2)^2v^2$ |
| `MC12` | top quark | $2N_c y_t^2$, $N_c=3$ |

이후 $W$, $Z$, Higgs, top quark 관련 기여를 묶은 합과 전체 합을 그린다.

## 참고

- 노트북은 $p$를 0.1–250 GeV 범위에서 계산한다. [[research/higgs-mass-ko|연구 페이지]]의 그림은 같은 피적분 함수로 범위를 300 GeV까지 넓히고, threshold 근처에서 적분이 안정되도록 적분 구간을 나누어 다시 그린 것이다.
- threshold 위에서는 log 안이 음수가 되므로 `+0j`로 복소수로 계산하고, `quad`가 실수부만 취한다 (실행 시 `ComplexWarning`이 출력된다).
