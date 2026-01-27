# F1 Aero Performance Data Science Sprint

A focused 3-day project demonstrating advanced data science and aerodynamics analysis skills for Formula 1 applications. This repository showcases telemetry analysis, CFD post-processing, and machine learning surrogate modeling.

## Project Goals

This project demonstrates:

- **Telemetry pipeline engineering**: Ingest F1 data, segment laps, extract aero-sensitive features
- **CFD post-processing expertise**: Vortex identification (Q-criterion, vorticity), circulation quantification, flow visualization
- **ML surrogate modeling**: Predict lap time from features, quantify uncertainty, enable rapid design iteration
- **Production-ready code**: Reproducible notebooks, clear documentation, interview-ready talking points

## F1 Aerodynamics Context

Modern F1 teams use data science to:

- **Correlate CFD/wind tunnel to track performance**: Link simulated vortex strength to real lap times
- **Pre-screen geometry changes**: Use surrogates to evaluate 100s of designs before committing expensive resources
- **Quantify uncertainty**: Provide confidence bounds on aero predictions to guide ATR (Add To Run) decisions
- **Active learning**: Identify which tests maximize information gain

This project simulates that workflow end-to-end.

## Project Structure

```text
f1-aero-sprint/
├── data/
│   ├── telemetry/          # F1 telemetry data (FastF1 cache + processed features)
│   └── cfd/                # CFD solution files (VTK, VTU formats) and metrics
├── notebooks/
│   ├── 01-telemetry-ingest.ipynb    # Lap segmentation, feature extraction, visualization
│   ├── 02-cfd-postprocess.ipynb     # Vortex identification, Q-criterion, circulation analysis
│   └── 03-surrogate.ipynb           # ML models, uncertainty quantification, feature importance
├── src/                    # Reusable Python modules (future work)
├── models/                 # Trained ML models and metrics
├── requirements.txt        # Python dependencies (pip)
├── environment.yml         # Conda environment specification
└── README.md              # This file
```

## Quick Start

### Prerequisites

- Python 3.10 or higher (or Anaconda/Miniconda)
- 4GB+ RAM recommended (for CFD visualization)
- Optional: GPU for PyTorch (not required)

### Installation Option 1: Conda (Recommended)

```bash
# Clone repository
git clone <your-repo-url>
cd f1-aero-sprint

# Create conda environment from YAML
conda env create -f environment.yml

# Activate environment
conda activate f1-aero-sprint
```

### Installation Option 2: pip + venv

```bash
# Clone repository
git clone <your-repo-url>
cd f1-aero-sprint

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (Git Bash or WSL):
source venv/Scripts/activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Running the Notebooks

```bash
# Launch JupyterLab
jupyter lab

# Open notebooks in order:
# 1. notebooks/01-telemetry-ingest.ipynb
# 2. notebooks/02-cfd-postprocess.ipynb
# 3. notebooks/03-surrogate.ipynb
```

Each notebook is **fully self-contained** and includes:

- Synthetic data generation (works out-of-the-box)
- Instructions for using real F1 telemetry (FastF1 library)
- Detailed explanations and interview talking points

## Notebook Summaries

### 1. Telemetry Analysis

**File**: [01-telemetry-ingest.ipynb](notebooks/01-telemetry-ingest.ipynb)

**What it does:**

- Loads F1 session data using FastF1 API (2024 Monaco GP example)
- Segments laps and aligns telemetry channels to distance
- Computes aero-sensitive features:
    - Peak speeds (drag-limited sections)
    - Minimum speeds (downforce-limited corners)
    - Throttle application metrics (aero efficiency proxy)
    - Speed gradients (traction + downforce indicators)
- Visualizes lap-to-lap comparisons and feature correlations

**Key outputs:**

- Processed feature CSVs for ML modeling
- Lap trace plots (speed, throttle, brake, gear)
- Feature correlation heatmaps

---

### 2. CFD Post-Processing

**File**: [02-cfd-postprocess.ipynb](notebooks/02-cfd-postprocess.ipynb)

**What it does:**

- Loads CFD solution data (VTK/VTU format, or synthetic vortex field for demo)
- Computes vortex identification criteria:
    - **Q-criterion**: Distinguishes vortex cores from shear layers (Q > 0 → rotation dominates)
    - **Vorticity magnitude**: Quantifies local fluid rotation
- Extracts vortex core positions and tracks centerline evolution
- Computes **circulation** (Gamma) to quantify vortex strength
- Creates 3D visualizations (isosurfaces, streamlines)

**Key outputs:**

- Vortex metrics JSON (volume, circulation, peak Q, core position)
- 3D renderings of vortex structures
- Circulation evolution plots

---

### 3. Surrogate Modeling

**File**: [03-surrogate.ipynb](notebooks/03-surrogate.ipynb)

**What it does:**

- Trains ML models (Random Forest, Gradient Boosting) to predict lap time from telemetry features
- Quantifies **prediction uncertainty** using ensemble variance (95% confidence intervals)
- Performs **feature importance analysis** (Gini + permutation methods)
- Creates **partial dependence plots** for interpretability
- Compares model performance (R², MAE, RMSE)

**Key outputs:**

- Trained models saved to `models/` directory
- Performance metrics (R² ~0.95, MAE ~0.2s on synthetic data)
- Feature importance rankings
- Uncertainty-calibrated predictions

---

## Key Technical Concepts

### Aerodynamics

- **Y250 Vortex**: Originates 250mm from centerline at front wing endplate. Critical for underbody flow conditioning and diffuser efficiency.
- **Q-Criterion**: Vortex identification method. Q = 0.5 × (||Omega||² - ||S||²), where Omega = rotation tensor, S = strain tensor. Q > 0 identifies vortex cores.
- **Circulation (Gamma)**: Integral measure of vortex strength. Gamma = ∮ u·dl = ∬ omega·dA.
- **Downforce vs Drag Trade-off**: Higher downforce (better cornering) typically increases drag (lower top speed). Optimized via wing angles and ride height.

### Machine Learning

- **Surrogate Models**: Fast approximations of expensive simulations (CFD, wind tunnel). Enable rapid design space exploration.
- **Uncertainty Quantification**: Ensemble variance, conformal prediction, or Bayesian inference to provide confidence bounds on predictions.
- **Feature Importance**: Identifies which inputs (e.g., throttle usage, peak speed) most influence outputs (lap time). Uses permutation or Shapley methods.
- **Active Learning**: Strategically selects which new data points (CFD runs, tests) maximize model improvement per unit cost.

### Data Engineering

- **Telemetry Alignment**: Synchronize time-series channels (speed, throttle, brake) to lap distance for consistent comparison.
- **Sector Segmentation**: Split laps into corners/straights to isolate aero effects (drag on straights, downforce in corners).
- **CFD File Formats**: VTK, VTU (ParaView), CGNS, Ensight Gold. Standard in motorsport CFD workflows.

---

## Results Preview

| **Metric** | **Value** | **Interpretation** |
|------------|-----------|-------------------|
| Surrogate R² (test) | 0.95+ | Strong predictive accuracy |
| Mean Prediction Error | ~0.2s | Sub-second lap time prediction |
| 95% CI Coverage | ~95% | Well-calibrated uncertainty |
| Top Feature | Mean Speed | Strongly correlated with lap time |
| Vortex Core Volume | Quantified | Proxy for Y250 strength |
| Circulation (Gamma) | Tracked | Monitors vortex stability |

*(Values from synthetic demo data. Real F1 data will vary.)*

---

## Interview Preparation

### Talking Points

#### **How have you used ML in aero workflows?**
> "I create surrogate models that map telemetry-derived features and design parameters to lap time or aero metrics like vortex strength. This pre-screens geometry changes before committing CFD or tunnel resources. I quantify uncertainty using ensemble variance or Bayesian methods, so recommendations carry auditable confidence bounds. For example, if a surrogate predicts a 0.1s lap time gain with ±0.05s uncertainty, we can assess ROI before running expensive validation."

#### **What is the Y250 vortex and why does it matter?**
> "The Y250 vortex originates at the front wing endplate, 250mm from centerline - a legacy of FIA regulations. It's critical because it energizes flow under the floor and helps seal the diffuser, directly impacting underbody downforce. I quantify it using Q-criterion to extract the vortex core, then track circulation and position through CFD slices. Strong Y250 circulation correlates with better diffuser performance, but it's sensitive to ride height and yaw, so we monitor its stability across operating conditions."

#### **How do you validate CFD/ML predictions against the track?**
> "I align CFD-predicted vortex metrics or ML lap time predictions to telemetry and setup data from track sessions. For force predictions, we correlate to wind tunnel balance data. Any residuals between simulation and reality feed into our uncertainty models - using conformal residuals or Bayesian calibration. I also use active learning to guide which tests maximize information gain, so we spend tunnel and track time on the most uncertain regions of the design space."

### Key Terms Cheat Sheet

| **Term** | **Definition** | **F1 Relevance** |
|----------|---------------|------------------|
| **Q-Criterion** | Q = 0.5(norm(Omega)² - norm(S)²); identifies vortex cores (Q > 0) | Standard for Y250, wheel wake analysis |
| **Lambda-2 Criterion** | Alternative vortex ID method; eigenvalue of S² + Omega² | Used in complex 3D flows |
| **Circulation (Gamma)** | ∮ u·dl; integral measure of vortex strength | Quantifies Y250 effectiveness |
| **Cd / Cl** | Drag / Lift coefficients (normalized forces) | Drag/downforce optimization target |
| **CoP** | Center of Pressure; balance point of aero forces | Affects handling, pitch sensitivity |
| **Ride Height** | Ground clearance; affects underbody flow | Critical for diffuser and floor performance |
| **Yaw Angle** | Car rotation relative to airflow (crosswinds) | Tests aero sensitivity to wind conditions |
| **ATR** | Add To Run; decision to commit CFD/tunnel resource | Surrogates guide ATR prioritization |
| **DOE** | Design of Experiments; systematic test planning | Optimizes data collection efficiency |

---

## Technology Stack

| **Category** | **Tools** |
|--------------|-----------|
| **Data Processing** | pandas, polars, numpy, scipy |
| **Visualization** | matplotlib, plotly, seaborn, PyVista |
| **CFD Post-Processing** | PyVista, meshio, VTK |
| **Machine Learning** | scikit-learn, PyTorch (optional) |
| **F1 Telemetry** | FastF1 (official F1 data API wrapper) |
| **Development** | JupyterLab, Git, VS Code |

---

## Development Timeline (3-Day Sprint)

### **Day 0 (Friday Evening): Bootstrap**
- [x] Set up Python environment and install packages
- [x] Create project structure
- [x] Create skeleton notebooks with synthetic data
- [x] Validate basic plotting and data loading

### **Day 1 (Saturday): Build Experiments**
- [ ] Run telemetry analysis on real 2024 F1 session (Monaco, Monza, or Spa)
- [ ] Compute CFD vortex metrics on canonical test case (or synthetic field)
- [ ] Train baseline ML surrogate and validate performance
- [ ] Create demo scripts for live interview presentation

### **Day 2 (Sunday): Validate & Polish**
- [ ] Test reproducibility across 2-3 sessions/CFD cases
- [ ] Finalize interview cheat sheet with rehearsed answers
- [ ] Prepare 10-minute demo (telemetry → CFD → surrogate workflow)
- [ ] Record demo video or create static presentation slides

---

## Further Reading

### F1 Aerodynamics
- Zhang, X. et al., "Ground Effect Aerodynamics of Race Cars", *Annu. Rev. Fluid Mech.* (2006)
- Katz, J., "Race Car Aerodynamics" (2nd Ed., 1995)
- FIA Technical Regulations (2024): https://www.fia.com/regulation/category/110

### Vortex Identification Methods
- Jeong & Hussain, "On the identification of a vortex", *J. Fluid Mech.* (1995) - Q-criterion
- Hunt, Wray & Moin, "Eddies, streams, and convergence zones in turbulent flows" (1988) - Q-criterion origin
- Chakraborty et al., "On the relationships between local vortex identification schemes" (2005) - Method comparison

### ML for Engineering
- Forrester, Sobester & Keane, "Engineering Design via Surrogate Modelling" (2008)
- Settles, "Active Learning Literature Survey" (2009)
- Raissi et al., "Physics-informed neural networks" (2019)

### FastF1 Documentation
- FastF1 Official Docs: https://docs.fastf1.dev/
- F1 Telemetry Data Examples: https://medium.com/towards-formula-1-analysis

---

## Contributing

This is a personal portfolio project, but suggestions are welcome! If you spot errors or have ideas for improvements:

1. Open an issue describing the suggestion
2. Fork the repo and create a feature branch
3. Submit a pull request with clear description

---

## License

This project is open-source under the MIT License. See [LICENSE](LICENSE) for details.

**Note on F1 Data**: This project uses publicly available F1 telemetry via the FastF1 library, which accesses official FIA timing data. No proprietary team data is included.

---

## Author

**Eric Wadsworth**

*Aspiring Senior Aero Performance Data Scientist*

- Target Role: Cadillac Formula 1 Team (Silverstone, UK)

---

## Acknowledgments

- **FastF1 Team**: For the excellent F1 telemetry API
- **PyVista Community**: For powerful 3D visualization tools
- **Cadillac F1**: For the opportunity to demonstrate these skills
- **F1 Aero Community**: For public resources on Y250 vortex analysis and CFD workflows

---

**Built with passion for data, speed, and aerodynamics.**

*"In F1, the difference between P1 and P2 is often measured in hundredths of a second. Data science helps find those hundredths."*
