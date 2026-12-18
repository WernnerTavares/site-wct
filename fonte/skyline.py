"""Silhueta de edifícios WCT: desenho próprio, gerado por regra fixa (mesma semente = mesmo desenho).
Torres residenciais esbeltas (condomínios verticais), com casa de máquinas/caixa d'água no topo.
Duas camadas: fundo (mais alta, tom claro) e frente (mais baixa, tom forte).
skyline_svg(W, H, back, front, seed, env) -> string com dois <path> em coordenadas 0..W x 0..H (base em y=H).
env: função x/W -> fator de altura (0..1), para compor (ex.: mais alto à direita).
"""
import random

def _rects_tower(r, x, w, h, H, detail):
    out = [(x, H - h, w, h + 1)]
    if detail and w > H * 0.2 and r.random() < 0.3:
        # torre escalonada: corpo inferior largo, parte superior mais estreita
        lw = w; uh = h; lh = h * r.uniform(0.45, 0.7)
        w = w * r.uniform(0.55, 0.75); x = x + (lw - w) * r.uniform(0.2, 0.8)
        h = uh * r.uniform(1.0, 1.15)
        out = [(x - (lw - w) * 0 , H - h, w, h + 1), (x - (lw - w) * 0.5, H - lh, lw, lh + 1)]
    if detail and r.random() < 0.8:
        cw = w * r.uniform(0.34, 0.52); ch = H * r.uniform(0.025, 0.045)
        cx = x + (w - cw) / 2
        out.append((cx, H - h - ch, cw, ch + 0.6))
        if r.random() < 0.3:
            aw = max(w * 0.05, 0.8); ah = H * r.uniform(0.04, 0.07)
            out.append((cx + cw * r.uniform(0.25, 0.75), H - h - ch - ah, aw, ah + 0.6))
    return out

def _layer(W, H, r, env, hmin, hmax, wmin, wmax, gmin, gmax, low_prob):
    x = -r.uniform(0, wmax); rects = []
    while x < W + wmax:
        e = env(min(max(x / W, 0), 1))
        if r.random() < low_prob:
            w = r.uniform(wmax, wmax * 1.8); h = H * r.uniform(0.10, 0.20) * max(e, 0.5)
            rects += _rects_tower(r, x, w, h, H, False)
        else:
            w = r.uniform(wmin, wmax); h = H * r.uniform(hmin, hmax) * e
            rects += _rects_tower(r, x, w, h, H, True)
        x += w + (-0.5 if r.random() < 0.4 else r.uniform(gmin, gmax))
    return rects

def _path(rects):
    return ''.join(f'M{x:.2f} {y:.2f}h{w:.2f}v{h:.2f}h{-w:.2f}z' for x, y, w, h in rects)

def skyline_svg(W, H, back='#E6E6E7', front='#D4D4D6', seed=7, env=None, front_only=False, back_only=False):
    env = env or (lambda t: 1.0)
    r = random.Random(seed)
    b = _layer(W, H, r, env, 0.5, 0.97, H * 0.12, H * 0.3, H * 0.02, H * 0.09, 0.06)
    f = _layer(W, H, r, lambda t: env(t) * 0.62, 0.4, 0.95, H * 0.12, H * 0.28, H * 0.04, H * 0.2, 0.2)
    s = ''
    if not front_only: s += f'<path fill="{back}" d="{_path(b)}"/>'
    if not back_only: s += f'<path fill="{front}" d="{_path(f)}"/>'
    return s

def ramp(lo=0.35, hi=1.0, start=0.0, end=1.0):
    """Altura cresce da esquerda (lo) para a direita (hi) entre start e end."""
    def f(t):
        if t <= start: return lo
        if t >= end: return hi
        u = (t - start) / (end - start); u = u * u * (3 - 2 * u)
        return lo + (hi - lo) * u
    return f
