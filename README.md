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
