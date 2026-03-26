<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly"/>
  <img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="License"/>
</p>

<br/>

<h1 align="center">⚛ Quant Finance Simulation</h1>

<p align="center">
  <strong>Interactive Cinematic Dashboard for Probabilistic Market Visualization</strong>
</p>

<p align="center">
  <em>Monte Carlo · Phase Space · Wigner Distribution · Entropy Dynamics · Regime Detection</em>
</p>

<br/>

<p align="center">
  <a href="#-quick-start">Quick Start</a> ·
  <a href="#-visualization-panels">Panels</a> ·
  <a href="#-theoretical-framework">Theory</a> ·
  <a href="#-data-engine">Engine</a> ·
  <a href="#-architecture">Architecture</a> ·
  <a href="#-configuration">Config</a> ·
  <a href="#-contributing">Contributing</a>
</p>

---

## 📋 Overview

**Quant Finance Simulation** is a Streamlit-powered interactive dashboard that reimagines financial market analysis through the lens of quantitative mechanics and statistical physics. Instead of treating price as a deterministic trajectory, the system models market dynamics as a **probabilistic state** evolving through time — incorporating uncertainty, regime behavior, scenario superposition, and wavefunction collapse.

The project serves as both a **visualization tool** and a **conceptual bridge** between quantitative finance and modern physics frameworks, including non-extensive entropy, stochastic processes with jump diffusion, and dynamical systems theory.

### Why Quant Finance?

Traditional financial models assume well-behaved Gaussian distributions and deterministic forecasting. Real markets exhibit:

- **Fat tails** — extreme events occur far more often than Gaussian models predict
- **Regime switching** — markets alternate between calm and crisis states
- **Non-classical correlations** — dependencies that shift dynamically with volatility
- **Path dependence** — history shapes future probability distributions

This dashboard makes these phenomena **visible and interactive** through 9 specialized visualization panels, a cinematic animation engine, and 12+ tunable parameters.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/azevedotau-ai/quant-finance-simulation.git
cd quant-finance-simulation

# Install dependencies
pip install -r requirements.txt

# Launch the dashboard
streamlit run app.py
```

The dashboard will open at `http://localhost:8501` with the full cinematic dark theme.

### One-line launch (if dependencies are already installed)

```bash
streamlit run app.py
```

---

## 📊 Visualization Panels

The dashboard contains **2 main charts** and **7 deep analysis tabs**, totaling 9 interactive visualization panels.

### Main Charts

| Chart                     | Description                                                                                                                                                                                        |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **⚛ Cinematic Animation** | 60-frame Plotly animation with ▶ Play / ❚❚ Pause controls and timeline scrubber. History builds progressively → branches emerge → Monte Carlo fan expands → collapse resolves to a single outcome. |
| **Market State Overview** | Full static view with price line (triple glow layers), uncertainty band, 3 scenario branches (Bull/Neutral/Bear), Monte Carlo percentile fan (P5–P95), and 30 individual MC path traces.           |

### Deep Analysis Tabs

| Tab              | Panel                                   | What It Shows                                                                                                                                                                                                            |
| :--------------- | :-------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Ψ WAVEFUNCTION` | Probability Density Ψ(price, t)         | Heatmap of how the market's probability distribution evolves over time. Accompanied by a log-return histogram with Gaussian overlay revealing fat-tail deviations.                                                       |
| `WIGNER W(x,p)`  | Wigner Quasi-Probability                | Phase-space distribution encoding position (price) and momentum (return rate) simultaneously. Features synthetic interference fringes (negative values) and contour overlays — signatures of non-classical correlations. |
| `PHASE SPACE`    | Phase Space Trajectory                  | Price × Return scatter plot with regime-colored markers. Exposes attractor structures, limit cycles, and chaotic transitions in the market's dynamical system.                                                           |
| `REGIME·ENTROPY` | Regime Detection + Entropy + Volatility | Triple-panel showing normalized regime score, Shannon entropy of the density, and rolling realized volatility — all key indicators of phase transitions.                                                                 |
| `MOMENTS`        | Higher-Order Moments                    | Rolling skewness (asymmetry) and excess kurtosis (tail fatness) with a 20-step window, tracking non-Gaussian behavior in real time.                                                                                      |
| `CORRELATIONS`   | Cross-Correlation Matrix                | 6×6 annotated heatmap for a simulated multi-asset quant portfolio (QF-Alpha through QF-Sigma) with diverging red–green colorscale.                                                                                       |
| `VOL SURFACE`    | Implied Volatility Surface              | Interactive 3D surface σ(t, K) with volatility smile structure, term-structure curvature, and projected contour lines. Rotatable in-browser.                                                                             |

### Real-Time Metrics (7 KPI Cards)

The top metric bar displays seven live indicators:

| Metric              | Color   | Description                                |
| :------------------ | :------ | :----------------------------------------- |
| **Price**           | Cyan    | Last observed price level                  |
| **Eff. Volatility** | Green   | Current uncertainty band width             |
| **Regime**          | Yellow  | Normalized regime detection score (0–1)    |
| **Entropy**         | Red     | Shannon entropy of the probability density |
| **Skewness**        | Magenta | Rolling asymmetry of return distribution   |
| **Rolling σ**       | Blue    | 20-window realized volatility              |
| **Kurtosis**        | Orange  | Excess kurtosis (fat-tail indicator)       |

---

## 🔬 Theoretical Framework

The dashboard is structured around three conceptual phases, inspired by quant measurement theory:

### Phase 1 — Market Reading (Observation)

The market is observed as a continuous probability distribution evolving through time. Instead of a single price line, the system tracks a full **density function** Ψ(price, t), analogous to a quantitative state. The uncertainty band represents the regime-dependent spread of this distribution.

```
Ψ(p, t) = (1 / σ(t)√2π) · exp(−(p − μ(t))² / 2σ(t)²)
```

where `σ(t)` is a time-varying volatility function derived from the jump-diffusion process.

### Phase 2 — Superposition (Multiple Futures)

Multiple future trajectories coexist simultaneously — a **bull**, **neutral**, and **bear** scenario — representing the superposition of possible market states. The Monte Carlo fan (up to 500 paths) fills in the continuous probability cone between these discrete branches.

This phase visualizes the core quantitative insight: **before observation (measurement), all states exist simultaneously**.

### Phase 3 — Collapse (Realization)

A single outcome becomes realized, and the non-chosen branches fade — analogous to **wavefunction collapse** upon measurement. The dashboard allows selecting which branch the market collapses to, with the other scenarios dimming to near-transparency.

### Supporting Physics

| Concept                    | Implementation                                                                           |
| :------------------------- | :--------------------------------------------------------------------------------------- |
| **Jump-Diffusion Process** | Geometric Brownian Motion + Poisson jumps for fat-tailed dynamics                        |
| **Wigner Function**        | Quasi-probability W(x, p) in phase space via Hilbert transform with interference fringes |
| **Shannon Entropy**        | Information-theoretic measure from the probability density at each timestep              |
| **Regime Detection**       | Volatility-adjusted absolute returns, smoothed with Gaussian kernel                      |
| **Higher Moments**         | Rolling skewness (3rd moment) and excess kurtosis (4th moment − 3)                       |
| **Non-Extensive Entropy**  | Conceptual connection to Tsallis q-statistics for non-Gaussian systems                   |

---

## ⚙ Data Engine

### Synthetic Market Generator

The data engine produces realistic synthetic market data through a multi-layered stochastic process:

```
price(t) = trend(t) + Σ cycles(t) + noise(t) + jumps(t)
```

| Component          | Formula                  | Role                  |
| :----------------- | :----------------------- | :-------------------- |
| **Linear Trend**   | `100 + α·t`              | Long-term drift       |
| **Cycle 1**        | `A·sin(t/9)`             | Primary oscillation   |
| **Cycle 2**        | `0.45A·sin(t/21 + 0.7)`  | Secondary wave        |
| **Cycle 3**        | `0.25A·sin(t/4.5 + 1.3)` | High-frequency ripple |
| **Micro Cycle**    | `0.12A·sin(t/2.1 + 2.5)` | Microstructure noise  |
| **Brownian Noise** | `cumsum(N(0, σ))`        | Stochastic diffusion  |
| **Poisson Jumps**  | `N(0, 5σ)` at rate λ     | Sudden regime shocks  |

### Monte Carlo Simulation

For each of N paths (default 200):

1. Random drift sampled from `N(0.02, 0.06)`
2. Random volatility sampled from `σ · U(0.6, 2.2)`
3. Step-by-step simulation with per-step jump probability `λ/2`
4. Gaussian smoothing (`σ=1.5`) for path coherence
5. Percentile extraction: P5, P25, P50, P75, P95

### Wigner Function Construction

```
W(x, p) = Σᵢ G(x; x₀ᵢ, σₓ) × G(p; p₀ᵢ, σₚ) − 0.15·sin(8x)·sin(6p)·exp(−0.3(x² + p²))
```

The interference term creates non-classical negative regions visible as dark fringes in the heatmap — analogous to quant decoherence patterns.

---

## 🏗 Architecture

```
quant-finance-simulation/
├── app.py                    # Full application (~1060 lines)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .streamlit/
    └── config.toml           # Dark cinematic theme configuration
```

### Single-File Design Philosophy

The entire application is self-contained in `app.py` by design:

- **Portable** — clone and run with zero configuration
- **Deployable** — works directly on Streamlit Cloud, Heroku, or any Python host
- **Readable** — linear top-to-bottom flow from config → data → charts → layout

### Internal Structure

```
app.py
│
├── Page Config & Session State
│
├── CSS Theme Engine (~200 lines)
│   ├── Custom properties (15+ CSS variables)
│   ├── Metric card components
│   ├── Phase indicator bar
│   ├── Concept grid system
│   └── Plotly frame overrides
│
├── Data Engine
│   ├── generate_market_data()       # @st.cache_data, fully parameterized
│   │   ├── Jump-diffusion process
│   │   ├── Time-varying uncertainty
│   │   ├── Three scenario branches
│   │   ├── Monte Carlo fan (N paths)
│   │   ├── Probability density Ψ(p, t)
│   │   ├── Wigner function W(x, p)
│   │   ├── Returns + log returns
│   │   ├── Regime score + entropy
│   │   ├── Rolling vol / skew / kurtosis
│   │   └── Cross-correlation matrix
│   └── base_layout()                # Plotly theme factory
│
├── Chart Builders (10 functions)
│   ├── build_main_chart()            # Static overview with MC fan
│   ├── build_animated_main_chart()   # 60-frame Plotly animation
│   ├── build_wavefunction()          # Ψ(p,t) heatmap
│   ├── build_wigner()                # W(x,p) with contours
│   ├── build_phase_space()           # Price × Return scatter
│   ├── build_regime_entropy()        # Triple-panel indicators
│   ├── build_higher_moments()        # Skew + kurtosis
│   ├── build_correlation_matrix()    # Multi-asset heatmap
│   ├── build_vol_surface()           # 3D σ(t, K)
│   └── build_returns_distribution()  # Log-return histogram
│
├── Sidebar Controls (12+ parameters)
│
└── Main Layout
    ├── Hero title + phase bar
    ├── 7 metric KPI cards
    ├── Cinematic animation (optional)
    ├── Static market state chart
    ├── 7-tab deep analysis panels
    └── Core framework concept grid
```

---

## 🎛 Configuration

### Sidebar Parameters

| Parameter             | Range     | Default | Effect                                                |
| :-------------------- | :-------- | :------ | :---------------------------------------------------- |
| **Random Seed**       | 1–200     | 42      | Controls all stochastic processes for reproducibility |
| **History Length**    | 80–400    | 200     | Number of historical time steps                       |
| **Forecast Horizon**  | 20–150    | 70      | Number of forward projection steps                    |
| **Trend Strength**    | 0.00–0.30 | 0.10    | Linear drift coefficient α                            |
| **Base Volatility**   | 0.05–0.50 | 0.14    | Brownian noise amplitude σ                            |
| **Cycle Amplitude**   | 0.5–10.0  | 3.5     | Cyclical component magnitude A                        |
| **Jump Intensity**    | 0.00–0.15 | 0.03    | Poisson jump probability per step λ                   |
| **Monte Carlo Paths** | 50–500    | 200     | Number of simulated future paths                      |

### Display Toggles

| Toggle                   | Default | Description                                         |
| :----------------------- | :------ | :-------------------------------------------------- |
| **Show Monte Carlo Fan** | ✅ On   | Displays MC paths and percentile bands              |
| **Show Animated Chart**  | ✅ On   | Enables the 60-frame cinematic animation            |
| **History Reveal %**     | 100%    | Manual slider to control progressive history reveal |

### Phase Control

| Phase                  | Visualization State                                        |
| :--------------------- | :--------------------------------------------------------- |
| **1 · Market Reading** | Historical price with uncertainty band only                |
| **2 · Superposition**  | Three branches + Monte Carlo fan appear                    |
| **3 · Collapse**       | One outcome realized, others fade; collapse marker appears |

In Phase 3, an additional **Collapse Outcome** selector lets you choose which branch (`bull` / `neutral` / `bear`) becomes the realized state.

### Theme Configuration

The `.streamlit/config.toml` applies a cinematic dark theme automatically:

```toml
[theme]
base = "dark"
primaryColor = "#7df9ff"              # Cyan accent
backgroundColor = "#03050a"           # Deep space black
secondaryBackgroundColor = "#080d18"  # Card backgrounds
textColor = "#e8f0ff"                 # Cool white text
font = "monospace"
```

---

## 📦 Dependencies

| Package       | Version  | Purpose                                                |
| :------------ | :------- | :----------------------------------------------------- |
| **streamlit** | ≥ 1.30.0 | Application framework, widgets, layout                 |
| **plotly**    | ≥ 5.18.0 | Interactive charts, 3D surfaces, frame-based animation |
| **numpy**     | ≥ 1.24.0 | Numerical computation, stochastic processes            |
| **scipy**     | ≥ 1.11.0 | Gaussian filtering, Hilbert transform, Shannon entropy |

```bash
pip install -r requirements.txt
```

---

## ☁ Deployment

### Streamlit Cloud (Recommended)

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo and select `app.py` as the main file
4. Deploy — the `.streamlit/config.toml` theme is applied automatically

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "app.py", \
     "--server.port=8501", \
     "--server.address=0.0.0.0", \
     "--server.headless=true"]
```

```bash
docker build -t quant-finance-simulation .
docker run -p 8501:8501 quant-finance-simulation
```

### Heroku

Create a `Procfile`:

```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true
```

```bash
heroku create quant-finance-app
git push heroku main
```

---

## 🗺 Roadmap

- [ ] Real market data integration (Yahoo Finance / Alpha Vantage live feeds)
- [ ] Tsallis q-entropy with tunable q parameter for non-extensive statistics
- [ ] GARCH(1,1) volatility model replacing synthetic uncertainty
- [ ] Heston stochastic volatility for the Monte Carlo engine
- [ ] Multi-asset correlated jump-diffusion across N instruments
- [ ] Black-Scholes + quant corrections from Wigner function
- [ ] One-click cinematic PDF report export
- [ ] WebSocket streaming for real-time price feeds with live animation
- [ ] GPU-accelerated Monte Carlo via CuPy / JAX backend

---

## 🤝 Contributing

Contributions are welcome. To get started:

1. **Fork** this repository
2. **Create a feature branch**: `git checkout -b feature/heston-model`
3. **Commit your changes**: `git commit -m "Add Heston stochastic vol model"`
4. **Push to the branch**: `git push origin feature/heston-model`
5. **Open a Pull Request**

### Development Guidelines

- All chart builders should follow the `base_layout()` theme factory pattern
- New data computations go inside `generate_market_data()` with `@st.cache_data`
- Custom CSS classes use the `--var()` system defined in `:root`
- Keep the single-file architecture unless the change strictly requires splitting
- Test with multiple seed values to ensure visual consistency

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 📚 References & Further Reading

**Econophysics & Statistical Mechanics**

- Mantegna, R.N. & Stanley, H.E. — _An Introduction to Econophysics: Correlations and Complexity in Finance_ (Cambridge University Press, 2000)
- Bouchaud, J.P. & Potters, M. — _Theory of Financial Risk and Derivative Pricing_ (Cambridge University Press, 2003)
- Tsallis, C. — _Introduction to Nonextensive Statistical Mechanics: Approaching a Complex World_ (Springer, 2009)

**Quant Mechanics & Phase Space**

- Wigner, E.P. — _On the Quant Correction For Thermodynamic Equilibrium_ (Physical Review, 1932)
- Hillery, M. et al. — _Distribution Functions in Physics: Fundamentals_ (Physics Reports, 1984)

**Stochastic Finance**

- Merton, R.C. — _Option Pricing When Underlying Stock Returns Are Discontinuous_ (Journal of Financial Economics, 1976)
- Kou, S.G. — _A Jump-Diffusion Model for Option Pricing_ (Management Science, 2002)
- Heston, S.L. — _A Closed-Form Solution for Options with Stochastic Volatility_ (Review of Financial Studies, 1993)

---

<p align="center">
  <sub>Built with Streamlit · Plotly · NumPy · SciPy</sub>
</p>

<p align="center">
  <sub>⚛ <em>"Markets are not deterministic. They are quant."</em></sub>
</p>
