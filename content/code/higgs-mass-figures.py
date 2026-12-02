"""
Figures for "One-Loop Higgs Mass Corrections" (research page).

Rewritten from the original notebook (higgs-mass-correction.ipynb) together with
Claude, only to redraw the figures: same integrands as the notebook, with
  - p extended to 0.5-300 GeV,
  - the x-integral split at the threshold points when p > 2M,
  - a check that every curve has MC(m_p) = 0 and zero slope at p = m_p.
Outputs: higgs-mc-diagrams.png, higgs-mc-groups.png, higgs-mc-total.png
"""
import numpy as np
from scipy.integrate import quad
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import warnings; warnings.filterwarnings('ignore')

# ---- inputs (same as the notebook) ----
mw, mz, mh, mf = 80.3692, 91.1880, 125.20, 172.57   # GeV
mp  = mh                                  # pole mass
v   = 246.
g   = mw*2/v
gp  = np.sqrt(4*mz**2/v**2 - g**2)
lda = mh**2/(2*v**2)
y   = np.sqrt(2)*mf/v
Nc  = 3
K   = 1/(16*np.pi**2)

# ---- integrands ----
def L(M, m2, p2, x):
    # real part of log((M^2 - x(1-x)m^2)/(M^2 - x(1-x)p^2))
    return np.log(abs(M**2 - x*(1-x)*m2)) - np.log(abs(M**2 - x*(1-x)*p2))

def simple(M, pref):
    return lambda x, p2, m2: pref*K*(L(M, m2, p2, x) - x*(1-x)*(p2-m2)/(M**2 - x*(1-x)*m2))

def mixed(M, pref):   # gauge boson - Goldstone loops
    return lambda x, p2, m2: pref*K*((2*M**2 + (3*x**2+1)*p2)*L(M, m2, p2, x)
                                     - (2*M**2 + (3*x**2+1)*m2)*x*(1-x)*(p2-m2)/(M**2 - x*(1-x)*m2))

def ferm(x, p2, m2):  # top quark loop
    Ap = mf**2 - x*(1-x)*p2
    return Nc*2*y**2*K*(3*Ap*L(mf, m2, p2, x) - 3*x*(1-x)*(p2-m2))

# label: (integrand, loop mass, group)
D = {
    r'$W^+W^-$':       (simple(mw, -g**4*v**2), mw, 'W'),
    r'$Z^0Z^0$':       (simple(mz, -(g**2+gp**2)**2*v**2/2), mz, 'Z'),
    r'$W^+\phi^-$':    (mixed(mw, g**2/4), mw, 'W'),
    r'$W^-\phi^+$':    (mixed(mw, g**2/4), mw, 'W'),
    r'$Z^0\phi^0$':    (mixed(mz, (g**2+gp**2)/4), mz, 'Z'),
    r'$\phi^+\phi^-$': (simple(mw, -4*lda**2*v**2), mw, 'W'),
    r'$\phi^0\phi^0$': (simple(mz, -2*lda**2*v**2), mz, 'Z'),
    r'$hh$':           (simple(mh, -18*lda**2*v**2), mh, 'h'),
    r'ghost ($W$) 1':  (simple(mw, g**4*v**2/16), mw, 'W'),
    r'ghost ($W$) 2':  (simple(mw, g**4*v**2/16), mw, 'W'),
    r'ghost ($Z$)':    (simple(mz, (g**2+gp**2)**2*v**2/16), mz, 'Z'),
    r'top quark':      (ferm, mf, 'f'),
}

def MC(f, M, p):
    p2, m2, pts = p*p, mp*mp, None
    if p2 > 4*M**2:   # split the x-integral where M^2 - x(1-x)p^2 = 0
        r = np.sqrt(1 - 4*M**2/p2); pts = [(1-r)/2, (1+r)/2]
    return quad(f, 0, 1, args=(p2, m2), points=pts, limit=400)[0]

ps  = np.linspace(0.5, 300, 900)
res = {k: np.array([MC(f, M, p) for p in ps]) for k, (f, M, _) in D.items()}

# check: MC(m_p) = 0 and dMC/dp = 0 at p = m_p
for k, (f, M, _) in D.items():
    h = 0.01
    print(f'{k:20s} MC(mp)={MC(f,M,mp):.1e} dMC={(MC(f,M,mp+h)-MC(f,M,mp-h))/(2*h):.1e} MC(2)={MC(f,M,2.0):.3f}')

# ---- plots ----
plt.rcParams.update({'font.size': 11})
th = [(2*mw, r'$2m_W$'), (2*mz, r'$2m_Z$'), (2*mh, r'$2m_h$')]

def deco(ax, ty=0.95):
    ax.axhline(0, color='k', lw=0.6); ax.axvline(mh, color='gray', ls=':', lw=1)
    for t, l in th:
        ax.axvline(t, color='gray', ls='--', lw=0.8)
        ax.text(t+1, ty, l, color='gray', fontsize=9, transform=ax.get_xaxis_transform(), va='top')
    ax.text(mh+1, 0.05, r'$m_h$', color='gray', fontsize=9, transform=ax.get_xaxis_transform())
    ax.set_xlabel(r'$p$ [GeV]'); ax.set_ylabel(r'$m^2(p^2)-m_h^2$ [GeV$^2$]'); ax.grid(alpha=0.3)

keys = list(D)
fig, axs = plt.subplots(2, 1, figsize=(7, 9.5), sharex=True)
for ax, ks, tt in [(axs[0], keys[:7], 'gauge · Goldstone loops'), (axs[1], keys[7:], 'Higgs · ghost · top loops')]:
    for k in ks:   # dashed: curves identical to another diagram
        ax.plot(ps, res[k], label=k, lw=1.4, ls=(0, (4, 3)) if k in (r'$W^-\phi^+$', r'ghost ($W$) 2') else '-')
    ax.set_title(tt); ax.legend(fontsize=9, ncol=2); deco(ax, 0.95 if ax is axs[0] else 0.6)
axs[0].set_xlabel(''); fig.tight_layout(); fig.savefig('higgs-mc-diagrams.png', dpi=160)

grp = {'W': '$W$-related', 'Z': '$Z$-related', 'h': 'Higgs loop', 'f': 'top-quark loop'}
fig, ax = plt.subplots(figsize=(7, 5))
for gk, gl in grp.items():
    ax.plot(ps, sum(res[k] for k in D if D[k][2] == gk), label=gl, lw=1.6)
ax.set_title('Contributions by group'); ax.legend(); deco(ax); fig.tight_layout(); fig.savefig('higgs-mc-groups.png', dpi=160)

fig, ax = plt.subplots(figsize=(7, 5)); tot = sum(res.values())
ax.plot(ps, tot, color='C3', lw=2, label='total (1-loop)')
ax.set_title('Total one-loop correction'); ax.legend(); deco(ax); fig.tight_layout(); fig.savefig('higgs-mc-total.png', dpi=160)
print('total range', tot.max(), tot.min())
