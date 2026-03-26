"""
╔══════════════════════════════════════════════════════════════════╗
║           QUANTUM FINANCE v3.0 · ADVANCED ENGINE                ║
║  Monte Carlo · Phase Space · Wigner · Entropy · Regime Shift    ║
╚══════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from scipy.ndimage import gaussian_filter1d, gaussian_filter
from scipy.stats import entropy as sp_entropy
from scipy.signal import hilbert
import colorsys
import json

# ════════════════════════════════════════════════════════════
# PAGE CONFIG
# ════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Quantum Finance v3",
    page_icon="⚛",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ════════════════════════════════════════════════════════════
# SESSION STATE FOR ANIMATION
# ════════════════════════════════════════════════════════════
if "anim_frame" not in st.session_state:
    st.session_state.anim_frame = 0
if "anim_running" not in st.session_state:
    st.session_state.anim_running = False

# ════════════════════════════════════════════════════════════
# CSS — CINEMATIC DARK THEME
# ════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;700&family=Outfit:wght@300;400;600;700;800;900&family=IBM+Plex+Mono:wght@300;400;500&display=swap');

:root {
    --bg: #03050a;
    --bg2: #080d18;
    --bg3: #0b1220;
    --border: #14243d;
    --border-hi: #1e3a60;
    --cyan: #7df9ff;
    --cyan-d: #2a8a90;
    --blue: #4e7bff;
    --blue-d: #2245a0;
    --green: #00ff9c;
    --yellow: #ffe66d;
    --red: #ff4d6d;
    --magenta: #e040fb;
    --orange: #ff8a50;
    --text: #e8f0ff;
    --text-d: #6a84b0;
    --text-dd: #3a5280;
}

.stApp { background: var(--bg) !important; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-right: 1px solid var(--border) !important;
}
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown li,
section[data-testid="stSidebar"] label {
    color: var(--text-d) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.82rem !important;
}
section[data-testid="stSidebar"] .stSlider label,
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stCheckbox label {
    color: var(--cyan) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

/* Typography */
h1,h2,h3,h4,h5,h6 { font-family:'Outfit',sans-serif!important; color:var(--text)!important; }
.stMarkdown p,.stMarkdown li,.stMarkdown span {
    color:var(--text-d)!important;
    font-family:'IBM Plex Mono',monospace!important;
}
.stTabs [data-baseweb="tab-list"] { gap: 0; border-bottom: 1px solid var(--border); }
.stTabs [data-baseweb="tab"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.76rem !important;
    letter-spacing: 0.06em;
    color: var(--text-dd) !important;
    border-bottom: 2px solid transparent;
    padding: 10px 20px;
}
.stTabs [aria-selected="true"] {
    color: var(--cyan) !important;
    border-bottom-color: var(--cyan) !important;
    background: rgba(125,249,255,0.03) !important;
}

/* Cards */
.qcard {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 22px 26px;
    margin-bottom: 14px;
    position: relative;
    overflow: hidden;
}
.qcard::before {
    content:''; position:absolute; top:0; left:0; right:0; height:1px;
    background: linear-gradient(90deg, transparent 5%, var(--cyan) 50%, transparent 95%);
    opacity: 0.35;
}

/* Metrics */
.mrow { display:flex; gap:10px; margin-bottom:18px; flex-wrap:wrap; }
.mbox {
    flex:1; min-width:140px;
    background:var(--bg3); border:1px solid var(--border); border-radius:8px;
    padding:14px 18px; text-align:center; position:relative; overflow:hidden;
    transition: border-color 0.3s, transform 0.2s;
}
.mbox:hover { border-color: var(--border-hi); transform: translateY(-1px); }
.mbox::after {
    content:''; position:absolute; bottom:0; left:15%; right:15%; height:2px; border-radius:1px;
}
.mbox.c1::after { background:var(--cyan); box-shadow:0 0 10px var(--cyan); }
.mbox.c2::after { background:var(--green); box-shadow:0 0 10px var(--green); }
.mbox.c3::after { background:var(--yellow); box-shadow:0 0 10px var(--yellow); }
.mbox.c4::after { background:var(--red); box-shadow:0 0 10px var(--red); }
.mbox.c5::after { background:var(--magenta); box-shadow:0 0 10px var(--magenta); }
.mbox.c6::after { background:var(--blue); box-shadow:0 0 10px var(--blue); }
.mbox.c7::after { background:var(--orange); box-shadow:0 0 10px var(--orange); }

.mlabel {
    font-family:'JetBrains Mono',monospace; font-size:0.58rem; color:var(--text-dd);
    text-transform:uppercase; letter-spacing:0.14em; margin-bottom:5px;
}
.mval {
    font-family:'Outfit',sans-serif; font-size:1.35rem; font-weight:700; color:var(--text);
}
.mval.c1{color:var(--cyan)} .mval.c2{color:var(--green)} .mval.c3{color:var(--yellow)}
.mval.c4{color:var(--red)} .mval.c5{color:var(--magenta)} .mval.c6{color:var(--blue)}
.mval.c7{color:var(--orange)}
.msub { font-family:'IBM Plex Mono'; font-size:0.62rem; color:var(--text-dd); margin-top:2px; }

/* Phase bar */
.pbar { display:flex; gap:0; margin:12px 0 22px 0; border-radius:6px; overflow:hidden; height:36px; border:1px solid var(--border); }
.pseg {
    flex:1; display:flex; align-items:center; justify-content:center;
    font-family:'JetBrains Mono',monospace; font-size:0.68rem; letter-spacing:0.07em;
    color:#2a3a5a; background:var(--bg3); transition:all 0.5s;
}
.pseg.on { color:var(--bg); font-weight:700; }
.pseg.p1.on { background:var(--cyan); box-shadow:inset 0 0 20px rgba(0,0,0,0.15); }
.pseg.p2.on { background:var(--yellow); box-shadow:inset 0 0 20px rgba(0,0,0,0.15); }
.pseg.p3.on { background:var(--red); box-shadow:inset 0 0 20px rgba(0,0,0,0.15); }

/* Hero */
.hero { padding:16px 0 0 0; }
.hero-t { font-family:'Outfit'; font-size:2.6rem; font-weight:900; color:var(--text);
           letter-spacing:-0.03em; line-height:1.05; text-shadow:0 0 50px rgba(125,249,255,0.08); }
.hero-s { font-family:'IBM Plex Mono'; font-size:0.78rem; color:var(--text-dd); letter-spacing:0.05em; margin-top:6px; }
.hero-l { width:50px; height:2px; background:var(--cyan); margin:14px 0 20px 0; box-shadow:0 0 16px rgba(125,249,255,0.2); }

/* Plotly frame */
.stPlotlyChart { border:1px solid var(--border); border-radius:10px; overflow:hidden; }

/* Section header */
.sec-h {
    font-family:'Outfit'; font-size:1.0rem; font-weight:700; color:var(--text);
    letter-spacing:-0.01em; margin:20px 0 8px 0; padding-left:12px;
    border-left:3px solid var(--cyan);
}

/* Concept grid */
.cgrid { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:10px; margin-top:14px; }
.citem {
    background:var(--bg3); border:1px solid var(--border); border-radius:8px; padding:16px;
    transition:border-color 0.3s, transform 0.2s;
}
.citem:hover { border-color:var(--cyan-d); transform:translateY(-2px); }
.cico { font-size:1.2rem; margin-bottom:6px; }
.cttl { font-family:'Outfit'; font-size:0.82rem; font-weight:600; color:var(--text); margin-bottom:3px; }
.cdsc { font-family:'IBM Plex Mono'; font-size:0.64rem; color:var(--text-dd); line-height:1.5; }

hr { border:none!important; height:1px!important; background:var(--border)!important; margin:28px 0!important; }
#MainMenu,footer,header{visibility:hidden;}
div[data-testid="stDecoration"]{display:none;}
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# ENHANCED DATA ENGINE
# ════════════════════════════════════════════════════════════
@st.cache_data
def generate_market_data(seed, n_hist, n_future, trend_strength, volatility_base,
                         cycle_amp, n_monte_carlo, jump_intensity):
    rng = np.random.RandomState(seed)

    # ── Historical price: multi-scale + jump diffusion ──
    t = np.arange(n_hist)
    trend = 100 + trend_strength * t
    cycle1 = cycle_amp * np.sin(t / 9.0)
    cycle2 = (cycle_amp * 0.45) * np.sin(t / 21.0 + 0.7)
    cycle3 = (cycle_amp * 0.25) * np.sin(t / 4.5 + 1.3)
    micro  = (cycle_amp * 0.12) * np.sin(t / 2.1 + 2.5)

    # Brownian + Poisson jumps
    noise = np.zeros(n_hist)
    for i in range(1, n_hist):
        noise[i] = noise[i-1] + rng.normal(0, volatility_base)
        if rng.random() < jump_intensity:
            noise[i] += rng.normal(0, volatility_base * 5)

    price = trend + cycle1 + cycle2 + cycle3 + micro + noise

    # ── Time-varying uncertainty ──
    unc = (volatility_base * 6 + 0.5) + \
          0.45 * np.sin(np.linspace(0, 5*np.pi, n_hist))**2 + \
          0.30 * np.cos(np.linspace(0, 2.5*np.pi, n_hist))**2 + \
          0.25 * np.abs(np.diff(np.concatenate([[0], noise])))
    unc = gaussian_filter1d(unc, sigma=5)

    # ── Three main branches ──
    base = price[-1]
    t_f = np.linspace(0, 1, n_future)
    branch_up   = base + 7.0*t_f + 1.8*np.sin(2.7*t_f) + gaussian_filter1d(rng.normal(0,0.15,n_future).cumsum(), 2)
    branch_mid  = base + 2.7*t_f + 1.0*np.sin(2.5*t_f+0.8) + gaussian_filter1d(rng.normal(0,0.10,n_future).cumsum(), 2)
    branch_down = base - 4.0*t_f + 1.5*np.sin(2.6*t_f+1.5) + gaussian_filter1d(rng.normal(0,0.12,n_future).cumsum(), 2)

    # ── Monte Carlo fan ──
    mc_paths = np.zeros((n_monte_carlo, n_future))
    for k in range(n_monte_carlo):
        drift = rng.normal(0.02, 0.06)
        vol   = volatility_base * rng.uniform(0.6, 2.2)
        path  = np.zeros(n_future)
        path[0] = base
        for i in range(1, n_future):
            path[i] = path[i-1] + drift + rng.normal(0, vol)
            if rng.random() < jump_intensity * 0.5:
                path[i] += rng.normal(0, vol * 4)
        mc_paths[k] = gaussian_filter1d(path, sigma=1.5)

    mc_percentiles = {
        "p5":  np.percentile(mc_paths, 5,  axis=0),
        "p25": np.percentile(mc_paths, 25, axis=0),
        "p50": np.percentile(mc_paths, 50, axis=0),
        "p75": np.percentile(mc_paths, 75, axis=0),
        "p95": np.percentile(mc_paths, 95, axis=0),
    }

    # ── Probability density ──
    n_y = 200
    y_range = np.linspace(price.min() - 10, price.max() + 10, n_y)
    density = np.zeros((n_hist, n_y))
    for i in range(n_hist):
        sigma = unc[i] * 1.2
        density[i] = np.exp(-0.5*((y_range - price[i])/sigma)**2) / (sigma*np.sqrt(2*np.pi))

    # ── Wigner-like quasi-probability ──
    analytic = hilbert(price - price.mean())
    phase_angle = np.angle(analytic)
    amplitude = np.abs(analytic)

    n_w = 100
    w_x = np.linspace(-3, 3, n_w)
    w_p = np.linspace(-3, 3, n_w)
    wigner = np.zeros((n_w, n_w))
    for i in range(n_hist):
        x0 = (price[i] - price.mean()) / (price.std() + 1e-9)
        p0 = np.diff(price, prepend=price[0])[i] / (volatility_base * 10 + 1e-9)
        sx = unc[i] * 0.8
        sp = 0.5
        wigner += np.outer(
            np.exp(-0.5*((w_x - x0)/sx)**2),
            np.exp(-0.5*((w_p - p0)/sp)**2)
        )
    wigner /= wigner.max()
    # Interference fringes
    X, P = np.meshgrid(w_x, w_p, indexing='ij')
    wigner -= 0.15 * np.sin(8*X) * np.sin(6*P) * np.exp(-0.3*(X**2 + P**2))
    wigner = gaussian_filter(wigner, sigma=1.5)

    # ── Returns, regime, entropy ──
    returns = np.diff(price, prepend=price[0])
    log_returns = np.diff(np.log(price), prepend=0)

    regime = gaussian_filter1d(np.abs(returns) / (unc + 0.01), sigma=8)
    regime = (regime - regime.min()) / (regime.max() - regime.min() + 1e-9)

    ent = np.array([sp_entropy(d + 1e-12) for d in density])
    ent = (ent - ent.min()) / (ent.max() - ent.min() + 1e-9)

    # ── Rolling statistics ──
    win = min(20, n_hist // 4)
    rolling_vol = np.array([np.std(returns[max(0,i-win):i+1]) for i in range(n_hist)])
    rolling_skew = np.array([
        float(np.mean(((returns[max(0,i-win):i+1] - np.mean(returns[max(0,i-win):i+1]))/
               (np.std(returns[max(0,i-win):i+1])+1e-9))**3))
        for i in range(n_hist)
    ])
    rolling_kurt = np.array([
        float(np.mean(((returns[max(0,i-win):i+1] - np.mean(returns[max(0,i-win):i+1]))/
               (np.std(returns[max(0,i-win):i+1])+1e-9))**4)) - 3.0
        for i in range(n_hist)
    ])
    rolling_vol = gaussian_filter1d(rolling_vol, 3)
    rolling_skew = gaussian_filter1d(rolling_skew, 3)
    rolling_kurt = gaussian_filter1d(rolling_kurt, 3)

    # ── Cross-correlation matrix (simulated multi-asset) ──
    n_assets = 6
    asset_names = ["QF-Alpha", "QF-Beta", "QF-Gamma", "QF-Delta", "QF-Omega", "QF-Sigma"]
    corr_base = np.array([
        [1.0, 0.72, 0.45, -0.30, 0.18, 0.55],
        [0.72, 1.0, 0.60, -0.15, 0.35, 0.48],
        [0.45, 0.60, 1.0,  0.10, 0.42, 0.30],
        [-0.30,-0.15, 0.10, 1.0, -0.55, -0.20],
        [0.18, 0.35, 0.42, -0.55, 1.0,  0.25],
        [0.55, 0.48, 0.30, -0.20, 0.25, 1.0],
    ])

    return {
        "price": price, "unc": unc, "t_hist": t,
        "branch_up": branch_up, "branch_mid": branch_mid, "branch_down": branch_down,
        "t_future": np.arange(n_hist-1, n_hist-1+n_future),
        "mc_paths": mc_paths, "mc_pct": mc_percentiles,
        "density": density, "y_range": y_range,
        "wigner": wigner, "w_x": w_x, "w_p": w_p,
        "returns": returns, "log_returns": log_returns,
        "regime": regime, "entropy": ent,
        "phase_angle": phase_angle, "amplitude": amplitude,
        "rolling_vol": rolling_vol, "rolling_skew": rolling_skew, "rolling_kurt": rolling_kurt,
        "corr": corr_base, "asset_names": asset_names,
        "n_hist": n_hist, "n_future": n_future, "n_mc": n_monte_carlo,
    }


# ════════════════════════════════════════════════════════════
# PLOTLY THEME
# ════════════════════════════════════════════════════════════
BG = "#03050a"
BG3 = "#0b1220"

def base_layout(title="", height=480, **kw):
    lo = dict(
        paper_bgcolor=BG, plot_bgcolor=BG,
        font=dict(family="IBM Plex Mono, JetBrains Mono, monospace", color="#6a84b0", size=10),
        xaxis=dict(gridcolor="#0f1a2c", gridwidth=0.5, zeroline=False,
                   tickfont=dict(color="#4a6490", size=9), title_font=dict(color="#4a6490", size=10)),
        yaxis=dict(gridcolor="#0f1a2c", gridwidth=0.5, zeroline=False,
                   tickfont=dict(color="#4a6490", size=9), title_font=dict(color="#4a6490", size=10)),
        margin=dict(l=55, r=25, t=48, b=45),
        hoverlabel=dict(bgcolor="#0b1220", bordercolor="#1e3050",
                        font=dict(family="JetBrains Mono", color="#e8f0ff", size=11)),
        legend=dict(bgcolor="rgba(11,18,32,0.92)", bordercolor="#14243d", borderwidth=1,
                    font=dict(color="#6a84b0", size=10)),
        height=height,
        **kw,
    )
    if title:
        lo["title"] = dict(text=title, font=dict(family="Outfit", size=16, color="#e8f0ff"),
                           x=0.02, xanchor="left")
    return lo

# Quantum colorscale
Q_SCALE = [[0,"#03050a"],[0.12,"#08102a"],[0.25,"#102050"],
            [0.4,"#1a3a80"],[0.55,"#4e7bff"],[0.7,"#7df9ff"],
            [0.85,"#c0f0ff"],[1.0,"#f0faff"]]

WIGNER_SCALE = [[0,"#1a0030"],[0.15,"#3a0068"],[0.3,"#6a00a0"],
                [0.45,"#0040c0"],[0.5,"#03050a"],[0.55,"#006030"],
                [0.7,"#00c050"],[0.85,"#ffe66d"],[1.0,"#ffffff"]]


# ════════════════════════════════════════════════════════════
# CHART BUILDERS
# ════════════════════════════════════════════════════════════

def build_main_chart(data, phase, collapse_to, show_mc, anim_pct):
    fig = go.Figure()
    p, t, u = data["price"], data["t_hist"], data["unc"]
    n_show = max(3, int(anim_pct * len(p)))

    ts, ps, us = t[:n_show], p[:n_show], u[:n_show]

    # Uncertainty band
    fig.add_trace(go.Scatter(
        x=np.concatenate([ts, ts[::-1]]), y=np.concatenate([ps+us, (ps-us)[::-1]]),
        fill="toself", fillcolor="rgba(78,123,255,0.05)",
        line=dict(width=0), showlegend=False, hoverinfo="skip"))
    for w, a in [(1,"rgba(78,123,255,0.18)")]:
        fig.add_trace(go.Scatter(x=ts, y=ps+us, mode="lines", line=dict(color=a,width=w), showlegend=False, hoverinfo="skip"))
        fig.add_trace(go.Scatter(x=ts, y=ps-us, mode="lines", line=dict(color=a,width=w), showlegend=False, hoverinfo="skip"))

    # Glow layers
    for w, a in [(16,0.03),(8,0.08),(4,0.16)]:
        fig.add_trace(go.Scatter(x=ts, y=ps, mode="lines",
            line=dict(color=f"rgba(0,217,255,{a})", width=w), showlegend=False, hoverinfo="skip"))

    # Main line
    fig.add_trace(go.Scatter(x=ts, y=ps, mode="lines", line=dict(color="#7df9ff", width=2),
        name="Observed Price", hovertemplate="t=%{x}<br>Price=%{y:.2f}<extra></extra>"))

    # Measurement line
    if anim_pct > 0.8:
        fig.add_vline(x=data["n_hist"]-1, line_width=1, line_dash="dot", line_color="rgba(220,230,255,0.15)")

    # Monte Carlo fan
    if show_mc and phase >= 2:
        tf = data["t_future"]
        pct = data["mc_pct"]
        # 90% band
        fig.add_trace(go.Scatter(x=np.concatenate([tf,tf[::-1]]),
            y=np.concatenate([pct["p95"], pct["p5"][::-1]]),
            fill="toself", fillcolor="rgba(78,123,255,0.04)", line=dict(width=0),
            showlegend=False, hoverinfo="skip"))
        # 50% band
        fig.add_trace(go.Scatter(x=np.concatenate([tf,tf[::-1]]),
            y=np.concatenate([pct["p75"], pct["p25"][::-1]]),
            fill="toself", fillcolor="rgba(78,123,255,0.08)", line=dict(width=0),
            showlegend=False, hoverinfo="skip"))
        # Some individual MC paths
        for k in range(min(30, data["n_mc"])):
            fig.add_trace(go.Scatter(x=tf, y=data["mc_paths"][k], mode="lines",
                line=dict(color="rgba(78,123,255,0.06)", width=0.7), showlegend=False, hoverinfo="skip"))
        # Median
        fig.add_trace(go.Scatter(x=tf, y=pct["p50"], mode="lines",
            line=dict(color="rgba(78,123,255,0.45)", width=1.5, dash="dot"), name="MC Median"))

    # Branches
    if phase >= 2:
        branches = [
            ("branch_up","#00ff9c","Bull ▲", 0.3 if phase==3 and collapse_to!="bull" else 1.0),
            ("branch_mid","#ffe66d","Neutral ●", 0.3 if phase==3 and collapse_to!="neutral" else 1.0),
            ("branch_down","#ff4d6d","Bear ▼", 0.3 if phase==3 and collapse_to!="bear" else 1.0),
        ]
        tf = data["t_future"]
        for key, col, nm, op in branches:
            bd = data[key]
            fig.add_trace(go.Scatter(x=tf, y=bd, mode="lines",
                line=dict(color=col, width=8), opacity=op*0.08, showlegend=False, hoverinfo="skip"))
            fig.add_trace(go.Scatter(x=tf, y=bd, mode="lines",
                line=dict(color=col, width=2.2, dash="dash"), opacity=op, name=nm,
                hovertemplate=f"{nm}<br>t=%{{x}}<br>P=%{{y:.2f}}<extra></extra>"))

    # Collapse marker
    if phase == 3:
        bmap = {"bull":data["branch_up"],"neutral":data["branch_mid"],"bear":data["branch_down"]}
        cmap = {"bull":"#00ff9c","neutral":"#ffe66d","bear":"#ff4d6d"}
        r = bmap[collapse_to]; c = cmap[collapse_to]
        ei = len(r)-1
        fig.add_trace(go.Scatter(x=[data["t_future"][ei]], y=[r[ei]], mode="markers",
            marker=dict(size=38, color=c, opacity=0.10), showlegend=False, hoverinfo="skip"))
        fig.add_trace(go.Scatter(x=[data["t_future"][ei]], y=[r[ei]], mode="markers",
            marker=dict(size=20, color=c, opacity=0.20, line=dict(width=1,color="#fff")),
            showlegend=False, hoverinfo="skip"))
        fig.add_trace(go.Scatter(x=[data["t_future"][ei]], y=[r[ei]], mode="markers",
            marker=dict(size=8, color="#ffffff", symbol="circle"),
            name=f"Collapsed → {collapse_to}",
            hovertemplate=f"Realized: {collapse_to}<br>P=%{{y:.2f}}<extra></extra>"))

    fig.update_layout(**base_layout("Market State · Superposition & Monte Carlo", height=540))
    fig.update_xaxes(title_text="Time Step")
    fig.update_yaxes(title_text="Price / Expected Amplitude")
    return fig


def build_wavefunction(data):
    fig = go.Figure()
    fig.add_trace(go.Heatmap(
        z=data["density"].T, x=data["t_hist"], y=data["y_range"],
        colorscale=Q_SCALE, showscale=False,
        hovertemplate="t=%{x}<br>P=%{y:.1f}<br>ρ=%{z:.4f}<extra></extra>"))
    fig.add_trace(go.Scatter(x=data["t_hist"], y=data["price"], mode="lines",
        line=dict(color="rgba(125,249,255,0.55)", width=1.2, dash="dot"),
        showlegend=False, hoverinfo="skip"))
    fig.update_layout(**base_layout("Probability Density  Ψ(price, t)", height=350))
    return fig


def build_wigner(data):
    fig = go.Figure()
    fig.add_trace(go.Heatmap(
        z=data["wigner"].T, x=data["w_x"], y=data["w_p"],
        colorscale=WIGNER_SCALE, showscale=False, zmid=0,
        hovertemplate="x=%{x:.2f}<br>p=%{y:.2f}<br>W=%{z:.3f}<extra></extra>"))
    # Contour overlay
    fig.add_trace(go.Contour(
        z=data["wigner"].T, x=data["w_x"], y=data["w_p"],
        colorscale=[[0,"rgba(255,255,255,0)"],[1,"rgba(255,255,255,0.15)"]],
        showscale=False, contours=dict(start=-0.3, end=1.0, size=0.1, coloring="lines"),
        line=dict(width=0.5), hoverinfo="skip"))
    fig.update_layout(**base_layout("Wigner Quasi-Probability  W(x, p)", height=380))
    fig.update_xaxes(title_text="Position (normalized)")
    fig.update_yaxes(title_text="Momentum (normalized)")
    return fig


def build_phase_space(data):
    fig = go.Figure()
    p = data["price"]; r = data["returns"]
    colors = data["regime"]

    fig.add_trace(go.Scattergl(
        x=p, y=r, mode="markers",
        marker=dict(
            size=5, color=colors, colorscale=[[0,"#4e7bff"],[0.5,"#ffe66d"],[1,"#ff4d6d"]],
            opacity=0.65, line=dict(width=0)),
        hovertemplate="Price=%{x:.2f}<br>Return=%{y:.3f}<extra></extra>",
        showlegend=False))
    # Trail line
    fig.add_trace(go.Scattergl(
        x=p, y=r, mode="lines", line=dict(color="rgba(125,249,255,0.08)", width=0.8),
        showlegend=False, hoverinfo="skip"))
    fig.update_layout(**base_layout("Phase Space  (Price × Return)", height=380))
    fig.update_xaxes(title_text="Price")
    fig.update_yaxes(title_text="Return Δp")
    return fig


def build_regime_entropy(data):
    fig = make_subplots(rows=3, cols=1, shared_xaxes=True, vertical_spacing=0.06,
                        row_heights=[0.35, 0.35, 0.30])
    t = data["t_hist"]

    # Regime
    fig.add_trace(go.Scatter(x=t, y=data["regime"], mode="lines",
        fill="tozeroy", fillcolor="rgba(78,123,255,0.06)",
        line=dict(color="#4e7bff", width=1.5), name="Regime Score"), row=1, col=1)

    # Entropy
    fig.add_trace(go.Scatter(x=t, y=data["entropy"], mode="lines",
        fill="tozeroy", fillcolor="rgba(255,77,109,0.06)",
        line=dict(color="#ff4d6d", width=1.5), name="Entropy"), row=2, col=1)

    # Rolling vol
    fig.add_trace(go.Scatter(x=t, y=data["rolling_vol"], mode="lines",
        fill="tozeroy", fillcolor="rgba(0,255,156,0.06)",
        line=dict(color="#00ff9c", width=1.5), name="Rolling σ"), row=3, col=1)

    lo = base_layout("Regime · Entropy · Volatility", height=400)
    for i, (title, rng) in enumerate([("Regime",[0,1.1]),("Entropy",[0,1.1]),("σ",None)]):
        ax = f"yaxis{i+1}" if i > 0 else "yaxis"
        lo[ax] = dict(gridcolor="#0f1a2c", gridwidth=0.5, zeroline=False,
                      tickfont=dict(color="#4a6490",size=9), title=title, title_font=dict(color="#4a6490",size=10))
        if rng:
            lo[ax]["range"] = rng
    lo["xaxis3"] = dict(gridcolor="#0f1a2c", title="Time", tickfont=dict(color="#4a6490",size=9),
                        title_font=dict(color="#4a6490",size=10))
    fig.update_layout(**lo)
    return fig


def build_higher_moments(data):
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.08,
                        row_heights=[0.5, 0.5])
    t = data["t_hist"]

    fig.add_trace(go.Scatter(x=t, y=data["rolling_skew"], mode="lines",
        line=dict(color="#e040fb", width=1.5), name="Skewness",
        fill="tozeroy", fillcolor="rgba(224,64,251,0.05)"), row=1, col=1)
    fig.add_hline(y=0, line_width=0.5, line_color="rgba(255,255,255,0.1)", row=1, col=1)

    fig.add_trace(go.Scatter(x=t, y=data["rolling_kurt"], mode="lines",
        line=dict(color="#ff8a50", width=1.5), name="Excess Kurtosis",
        fill="tozeroy", fillcolor="rgba(255,138,80,0.05)"), row=2, col=1)
    fig.add_hline(y=0, line_width=0.5, line_color="rgba(255,255,255,0.1)", row=2, col=1)

    lo = base_layout("Higher Moments · Skewness & Kurtosis", height=340)
    lo["yaxis"]  = dict(gridcolor="#0f1a2c", zeroline=False, tickfont=dict(color="#4a6490",size=9),
                        title="Skew", title_font=dict(color="#4a6490",size=10))
    lo["yaxis2"] = dict(gridcolor="#0f1a2c", zeroline=False, tickfont=dict(color="#4a6490",size=9),
                        title="Kurt", title_font=dict(color="#4a6490",size=10))
    lo["xaxis2"] = dict(gridcolor="#0f1a2c", title="Time", tickfont=dict(color="#4a6490",size=9),
                        title_font=dict(color="#4a6490",size=10))
    fig.update_layout(**lo)
    return fig


def build_correlation_matrix(data):
    fig = go.Figure()
    corr = data["corr"]
    names = data["asset_names"]

    fig.add_trace(go.Heatmap(
        z=corr, x=names, y=names,
        colorscale=[[0,"#ff4d6d"],[0.5,"#03050a"],[1,"#00ff9c"]],
        zmid=0, showscale=True,
        colorbar=dict(tickfont=dict(color="#4a6490",size=9), title=dict(text="ρ",font=dict(color="#6a84b0"))),
        hovertemplate="%{x} × %{y}<br>ρ = %{z:.2f}<extra></extra>",
        text=np.round(corr, 2), texttemplate="%{text}", textfont=dict(color="#e8f0ff", size=10)))

    lo = base_layout("Cross-Correlation Matrix · Multi-Asset", height=380)
    lo["xaxis"] = dict(tickfont=dict(color="#6a84b0",size=9), tickangle=45)
    lo["yaxis"] = dict(tickfont=dict(color="#6a84b0",size=9), autorange="reversed")
    fig.update_layout(**lo)
    return fig


def build_vol_surface(data):
    t = data["t_hist"]
    unc = data["unc"]
    strikes = np.linspace(-3, 3, 50)
    T, K = np.meshgrid(t[::3], strikes)
    unc_i = unc[::3]
    vol_surface = np.outer(np.ones_like(strikes), unc_i) * np.exp(-0.4*K**2)
    # Add term-structure curvature
    vol_surface *= (1 + 0.15 * np.outer(np.abs(strikes), np.ones(len(unc_i))))

    fig = go.Figure(data=[go.Surface(
        x=T, y=K, z=vol_surface,
        colorscale=Q_SCALE, showscale=False, opacity=0.88,
        hovertemplate="t=%{x}<br>K=%{y:.1f}<br>σ=%{z:.3f}<extra></extra>",
        contours=dict(
            z=dict(show=True, usecolormap=True, project_z=True, highlightcolor="rgba(125,249,255,0.2)", width=1),
        )
    )])
    fig.update_layout(
        **base_layout(height=450),
        title=dict(text="Implied Volatility Surface  σ(t, K)", font=dict(family="Outfit",size=16,color="#e8f0ff"), x=0.02),
        scene=dict(
            xaxis=dict(title="Time",backgroundcolor=BG,gridcolor="#0f1a2c",tickfont=dict(color="#4a6490",size=8)),
            yaxis=dict(title="Strike Δ",backgroundcolor=BG,gridcolor="#0f1a2c",tickfont=dict(color="#4a6490",size=8)),
            zaxis=dict(title="σ_impl",backgroundcolor=BG,gridcolor="#0f1a2c",tickfont=dict(color="#4a6490",size=8)),
            bgcolor=BG,
            camera=dict(eye=dict(x=1.6, y=-1.6, z=0.9)),
        ))
    return fig


def build_returns_distribution(data):
    fig = go.Figure()
    r = data["log_returns"][1:]

    # Histogram
    fig.add_trace(go.Histogram(
        x=r, nbinsx=60,
        marker=dict(color="rgba(78,123,255,0.5)", line=dict(color="rgba(78,123,255,0.8)", width=0.5)),
        name="Empirical", opacity=0.7))

    # Gaussian overlay
    x_g = np.linspace(r.min(), r.max(), 200)
    mu, sig = r.mean(), r.std()
    gauss = np.exp(-0.5*((x_g-mu)/sig)**2) / (sig*np.sqrt(2*np.pi))
    gauss_scaled = gauss * len(r) * (r.max()-r.min()) / 60

    fig.add_trace(go.Scatter(x=x_g, y=gauss_scaled, mode="lines",
        line=dict(color="#ff4d6d", width=1.8, dash="dash"), name="Gaussian fit"))

    fig.update_layout(**base_layout("Return Distribution · Fat Tails", height=320))
    fig.update_xaxes(title_text="Log Return")
    fig.update_yaxes(title_text="Count")
    return fig


def build_animated_main_chart(data, phase, collapse_to, show_mc):
    """Build animated Plotly figure with frames for cinematic playback."""
    n = data["n_hist"]
    p, t, u = data["price"], data["t_hist"], data["unc"]
    tf = data["t_future"]
    nf = data["n_future"]

    n_frames = 60
    frames = []

    for fi in range(n_frames):
        prog = fi / (n_frames - 1)
        traces = []

        # Phase 1: build historical (0 → 0.5)
        if prog <= 0.5:
            hp = prog / 0.5
            k = max(3, int(hp * n))
            ts, ps, us = t[:k], p[:k], u[:k]

            # Band
            traces.append(go.Scatter(
                x=np.concatenate([ts,ts[::-1]]), y=np.concatenate([ps+us,(ps-us)[::-1]]),
                fill="toself", fillcolor="rgba(78,123,255,0.05)",
                line=dict(width=0), showlegend=False, hoverinfo="skip"))
            # Glow + line
            traces.append(go.Scatter(x=ts, y=ps, mode="lines",
                line=dict(color="rgba(0,217,255,0.12)", width=8), showlegend=False, hoverinfo="skip"))
            traces.append(go.Scatter(x=ts, y=ps, mode="lines",
                line=dict(color="#7df9ff", width=2), name="Observed Price"))

        # Phase 2+3: full history + branches
        else:
            ts, ps, us = t, p, u
            traces.append(go.Scatter(
                x=np.concatenate([ts,ts[::-1]]), y=np.concatenate([ps+us,(ps-us)[::-1]]),
                fill="toself", fillcolor="rgba(78,123,255,0.05)",
                line=dict(width=0), showlegend=False, hoverinfo="skip"))
            traces.append(go.Scatter(x=ts, y=ps, mode="lines",
                line=dict(color="rgba(0,217,255,0.12)", width=8), showlegend=False, hoverinfo="skip"))
            traces.append(go.Scatter(x=ts, y=ps, mode="lines",
                line=dict(color="#7df9ff", width=2), name="Observed Price"))

            # Branch progress
            if prog <= 0.8:
                bp = (prog - 0.5) / 0.3
            else:
                bp = 1.0
            fk = max(2, int(bp * nf))

            collapse_prog = max(0, (prog - 0.8) / 0.2) if prog > 0.8 else 0

            for key, col, nm in [("branch_up","#00ff9c","Bull"),("branch_mid","#ffe66d","Neutral"),("branch_down","#ff4d6d","Bear")]:
                bd = data[key][:fk]
                op = 1.0
                if collapse_prog > 0:
                    if (collapse_to == "bull" and key != "branch_up") or \
                       (collapse_to == "neutral" and key != "branch_mid") or \
                       (collapse_to == "bear" and key != "branch_down"):
                        op = max(0.08, 1.0 - collapse_prog * 0.9)

                traces.append(go.Scatter(x=tf[:fk], y=bd, mode="lines",
                    line=dict(color=col, width=2.2, dash="dash"), opacity=op, name=nm))

            # MC paths
            if show_mc and bp > 0.3:
                for k in range(min(20, data["n_mc"])):
                    traces.append(go.Scatter(x=tf[:fk], y=data["mc_paths"][k,:fk], mode="lines",
                        line=dict(color="rgba(78,123,255,0.05)", width=0.6), showlegend=False, hoverinfo="skip"))

            # Collapse point
            if collapse_prog > 0.5:
                bmap = {"bull":data["branch_up"],"neutral":data["branch_mid"],"bear":data["branch_down"]}
                cmap = {"bull":"#00ff9c","neutral":"#ffe66d","bear":"#ff4d6d"}
                r = bmap[collapse_to]; c = cmap[collapse_to]
                ci = min(fk-1, nf-1)
                traces.append(go.Scatter(x=[tf[ci]], y=[r[ci]], mode="markers",
                    marker=dict(size=12, color="#fff", symbol="circle"), name="Collapsed"))

        frames.append(go.Frame(data=traces, name=str(fi)))

    # Initial traces (first frame)
    fig = go.Figure(data=frames[0].data if frames else [], frames=frames)

    # Play/pause buttons
    fig.update_layout(
        **base_layout("⚛ Cinematic Animation · Market Evolution", height=560),
        updatemenus=[dict(
            type="buttons", showactive=False,
            x=0.02, y=-0.06, xanchor="left",
            buttons=[
                dict(label="▶ Play", method="animate",
                     args=[None, dict(frame=dict(duration=80, redraw=True), fromcurrent=True, mode="immediate")]),
                dict(label="❚❚ Pause", method="animate",
                     args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")]),
            ],
            font=dict(color="#7df9ff", size=11, family="JetBrains Mono"),
            bgcolor="rgba(11,18,32,0.9)", bordercolor="#14243d",
        )],
        sliders=[dict(
            active=0, steps=[dict(args=[[str(i)],dict(frame=dict(duration=80,redraw=True),mode="immediate")],
                                  label="", method="animate") for i in range(n_frames)],
            x=0.15, len=0.82, y=-0.04,
            currentvalue=dict(prefix="Frame: ", font=dict(color="#4a6490",size=10,family="JetBrains Mono")),
            tickcolor="#14243d", bordercolor="#14243d",
            font=dict(color="#4a6490"),
            bgcolor="#0b1220", activebgcolor="#1e3a60",
        )]
    )
    fig.update_xaxes(title_text="Time Step")
    fig.update_yaxes(title_text="Price")
    return fig


# ════════════════════════════════════════════════════════════
# SIDEBAR
# ════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:10px 0 6px 0;">
        <span style="font-family:Outfit;font-size:1.3rem;font-weight:900;color:#e8f0ff;letter-spacing:-0.02em;">
            ⚛ QUANTUM<br>FINANCE
        </span>
        <div style="font-family:'IBM Plex Mono';font-size:0.6rem;color:#3a5280;margin-top:4px;">v3.0 · Advanced Engine</div>
        <div style="width:35px;height:2px;background:#7df9ff;margin:8px auto;box-shadow:0 0 10px rgba(125,249,255,0.25);"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### ⚙ Market Parameters")
    seed = st.slider("Random Seed", 1, 200, 42)
    n_hist = st.slider("History Length", 80, 400, 200)
    n_future = st.slider("Forecast Horizon", 20, 150, 70)

    st.markdown("---")
    st.markdown("#### 📊 Dynamics")
    trend_str = st.slider("Trend Strength", 0.0, 0.3, 0.10, 0.01)
    vol_base = st.slider("Base Volatility", 0.05, 0.50, 0.14, 0.01)
    cycle_amp = st.slider("Cycle Amplitude", 0.5, 10.0, 3.5, 0.1)
    jump_int = st.slider("Jump Intensity", 0.0, 0.15, 0.03, 0.005, help="Poisson jump probability per step")
    n_mc = st.slider("Monte Carlo Paths", 50, 500, 200, 50)

    st.markdown("---")
    st.markdown("#### 🎯 Phase Control")
    phase = st.selectbox("Active Phase", ["1 · Market Reading","2 · Superposition","3 · Collapse"], index=1)
    phase_num = int(phase[0])

    collapse_to = "neutral"
    if phase_num == 3:
        collapse_to = st.selectbox("Collapse Outcome", ["bull","neutral","bear"], index=1)

    st.markdown("---")
    st.markdown("#### 🎨 Display")
    show_mc = st.checkbox("Show Monte Carlo Fan", value=True)
    show_animation = st.checkbox("Show Animated Chart", value=True)
    anim_pct = st.slider("History Reveal %", 0.1, 1.0, 1.0, 0.05,
                          help="Manually control how much history is visible")

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.58rem;color:#2a4060;text-align:center;padding:6px 0;font-family:'IBM Plex Mono';line-height:1.7;">
        Jump Diffusion Process<br>
        Wigner Quasi-Probability<br>
        Monte Carlo Simulation<br>
        Phase Space Dynamics<br>
        Higher-Order Moments<br>
        ─── ⚛ ───
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# GENERATE DATA
# ════════════════════════════════════════════════════════════
data = generate_market_data(seed, n_hist, n_future, trend_str, vol_base, cycle_amp, n_mc, jump_int)


# ════════════════════════════════════════════════════════════
# LAYOUT
# ════════════════════════════════════════════════════════════

# Hero
st.markdown("""
<div class="hero">
    <p class="hero-t">Quantum Finance</p>
    <p class="hero-s">Monte Carlo · Phase Space · Wigner Distribution · Regime Detection · Entropy Dynamics</p>
    <div class="hero-l"></div>
</div>
""", unsafe_allow_html=True)

# Phase bar
p1 = "on" if phase_num==1 else ""
p2 = "on" if phase_num==2 else ""
p3 = "on" if phase_num==3 else ""
st.markdown(f"""
<div class="pbar">
    <div class="pseg p1 {p1}">① READING</div>
    <div class="pseg p2 {p2}">② SUPERPOSITION</div>
    <div class="pseg p3 {p3}">③ COLLAPSE</div>
</div>
""", unsafe_allow_html=True)

# Metrics
cp = data["price"][-1]
cv = data["unc"][-1]
cr = data["regime"][-1]
ce = data["entropy"][-1]
sk = data["rolling_skew"][-1]
ku = data["rolling_kurt"][-1]
rv = data["rolling_vol"][-1]

st.markdown(f"""
<div class="mrow">
    <div class="mbox c1">
        <div class="mlabel">Price</div>
        <div class="mval c1">{cp:.2f}</div>
        <div class="msub">last observed</div>
    </div>
    <div class="mbox c2">
        <div class="mlabel">Eff. Volatility</div>
        <div class="mval c2">{cv:.3f}</div>
        <div class="msub">uncertainty band</div>
    </div>
    <div class="mbox c3">
        <div class="mlabel">Regime</div>
        <div class="mval c3">{cr:.3f}</div>
        <div class="msub">normalized score</div>
    </div>
    <div class="mbox c4">
        <div class="mlabel">Entropy</div>
        <div class="mval c4">{ce:.3f}</div>
        <div class="msub">information measure</div>
    </div>
    <div class="mbox c5">
        <div class="mlabel">Skewness</div>
        <div class="mval c5">{sk:.3f}</div>
        <div class="msub">rolling 20-window</div>
    </div>
    <div class="mbox c6">
        <div class="mlabel">Rolling σ</div>
        <div class="mval c6">{rv:.4f}</div>
        <div class="msub">realized vol</div>
    </div>
    <div class="mbox c7">
        <div class="mlabel">Kurtosis</div>
        <div class="mval c7">{ku:.2f}</div>
        <div class="msub">excess / fat tails</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Animated chart ──
if show_animation:
    st.markdown('<div class="sec-h">Cinematic Animation</div>', unsafe_allow_html=True)
    st.plotly_chart(
        build_animated_main_chart(data, phase_num, collapse_to, show_mc),
        use_container_width=True, config={"displayModeBar": False})

# ── Main static chart ──
st.markdown('<div class="sec-h">Market State Overview</div>', unsafe_allow_html=True)
st.plotly_chart(
    build_main_chart(data, phase_num, collapse_to, show_mc, anim_pct),
    use_container_width=True, config={"displayModeBar": False})

# ── Tabs for detailed panels ──
st.markdown("---")
st.markdown('<div class="sec-h">Deep Analysis Panels</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Ψ WAVEFUNCTION", "WIGNER W(x,p)", "PHASE SPACE",
    "REGIME·ENTROPY", "MOMENTS", "CORRELATIONS", "VOL SURFACE"
])

with tab1:
    st.plotly_chart(build_wavefunction(data), use_container_width=True, config={"displayModeBar": False})
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(build_returns_distribution(data), use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown("""
        <div class="qcard">
            <h4 style="font-family:Outfit;font-size:0.95rem;margin:0 0 8px 0;">Probability Density Ψ(p, t)</h4>
            <p style="font-size:0.72rem;line-height:1.7;">
            The wavefunction heatmap shows how the market's probability distribution evolves
            across time. Wider bands indicate higher uncertainty regimes. The return distribution
            (left) reveals fat tails — deviations from Gaussian behavior characteristic of
            real financial markets and captured by our jump-diffusion process.
            </p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.plotly_chart(build_wigner(data), use_container_width=True, config={"displayModeBar": False})
    st.markdown("""
    <div class="qcard">
        <h4 style="font-family:Outfit;font-size:0.95rem;margin:0 0 8px 0;">Wigner Quasi-Probability Distribution</h4>
        <p style="font-size:0.72rem;line-height:1.7;">
        The Wigner function W(x, p) represents the market state in phase space —
        simultaneously encoding position (price level) and momentum (rate of change).
        Unlike classical probability distributions, the Wigner function can take negative values,
        shown here as the dark interference fringes. These negativities are signatures
        of non-classical correlations in the market dynamics, analogous to quantum coherence.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab3:
    st.plotly_chart(build_phase_space(data), use_container_width=True, config={"displayModeBar": False})
    st.markdown("""
    <div class="qcard">
        <h4 style="font-family:Outfit;font-size:0.95rem;margin:0 0 8px 0;">Phase Space Trajectory</h4>
        <p style="font-size:0.72rem;line-height:1.7;">
        Each point represents a (price, return) pair colored by regime score.
        Blue regions indicate low-volatility regimes; red indicates high-volatility /
        crisis regimes. The attractor structure reveals the market's dynamical system
        properties — clusters, limit cycles, and chaotic transitions.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab4:
    st.plotly_chart(build_regime_entropy(data), use_container_width=True, config={"displayModeBar": False})

with tab5:
    st.plotly_chart(build_higher_moments(data), use_container_width=True, config={"displayModeBar": False})
    st.markdown("""
    <div class="qcard">
        <h4 style="font-family:Outfit;font-size:0.95rem;margin:0 0 8px 0;">Higher-Order Moments</h4>
        <p style="font-size:0.72rem;line-height:1.7;">
        <strong>Skewness</strong> captures asymmetry — negative skew means larger downside moves.
        <strong>Excess Kurtosis</strong> measures tail fatness beyond Gaussian (leptokurtic = positive).
        Together they characterize the non-Gaussian nature of returns, critical for risk
        modeling and option pricing in the quantum finance framework.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab6:
    st.plotly_chart(build_correlation_matrix(data), use_container_width=True, config={"displayModeBar": False})

with tab7:
    st.plotly_chart(build_vol_surface(data), use_container_width=True, config={"displayModeBar": False})

# ── Concepts ──
st.markdown("---")
st.markdown("""
<div class="qcard">
    <h3 style="font-family:Outfit;margin:0 0 8px 0;font-size:1.05rem;">Core Framework</h3>
    <div class="cgrid">
        <div class="citem">
            <div class="cico">🌊</div>
            <div class="cttl">Jump-Diffusion Process</div>
            <div class="cdsc">GBM with Poisson jumps generates realistic fat-tailed dynamics and sudden regime shifts.</div>
        </div>
        <div class="citem">
            <div class="cico">⚛</div>
            <div class="cttl">Scenario Superposition</div>
            <div class="cdsc">Bull, neutral, and bear trajectories coexist until observation collapses the state.</div>
        </div>
        <div class="citem">
            <div class="cico">🎲</div>
            <div class="cttl">Monte Carlo Fan</div>
            <div class="cdsc">N-path simulation with percentile bands visualizes the full probability cone of futures.</div>
        </div>
        <div class="citem">
            <div class="cico">📐</div>
            <div class="cttl">Wigner Distribution</div>
            <div class="cdsc">Quasi-probability in phase space reveals non-classical correlations and interference patterns.</div>
        </div>
        <div class="citem">
            <div class="cico">📉</div>
            <div class="cttl">Phase Space Dynamics</div>
            <div class="cdsc">Price × return trajectories expose attractor structures and regime-dependent clustering.</div>
        </div>
        <div class="citem">
            <div class="cico">🔬</div>
            <div class="cttl">Higher-Order Moments</div>
            <div class="cdsc">Rolling skewness and excess kurtosis capture non-Gaussian tail behavior in real time.</div>
        </div>
        <div class="citem">
            <div class="cico">🧊</div>
            <div class="cttl">Volatility Surface</div>
            <div class="cdsc">3D implied vol σ(t, K) with smile structure and term-structure curvature.</div>
        </div>
        <div class="citem">
            <div class="cico">🔥</div>
            <div class="cttl">Entropy & Regime Detection</div>
            <div class="cdsc">Shannon entropy and normalized regime scores identify phase transitions in market dynamics.</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)