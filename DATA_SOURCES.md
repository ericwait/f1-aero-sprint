# Data Sources and Setup Guide

This document provides detailed instructions for obtaining data to run the notebooks.

## F1 Telemetry Data (Notebook 01)

### FastF1 Library (Recommended - No Manual Downloads Required)

The easiest way to get F1 telemetry is using the **FastF1** library, which automatically fetches official FIA timing data.

**Installation:**
```bash
pip install fastf1
```

**Usage in Notebook 01:**

The notebook is pre-configured to use FastF1. Simply run the cells and it will:
1. Automatically download session data from the F1 API
2. Cache results in `data/telemetry/cache/` for faster subsequent runs
3. Parse and provide lap-by-lap telemetry (speed, throttle, brake, gear, etc.)

**Available Data:**
- **Seasons**: 2018-2024 (current season updated live)
- **Sessions**: FP1, FP2, FP3, Qualifying (Q), Sprint Qualifying (SQ), Race (R)
- **Channels**: Speed, throttle, brake, gear, RPM, DRS, coordinates, tire data

**Example Races to Try:**
- **Monaco 2024**: High-downforce circuit, great for aero analysis
- **Monza 2024**: Low-downforce, drag-limited (long straights)
- **Spa 2024**: Mixed-character circuit with fast corners
- **Singapore 2024**: Street circuit, maximum downforce

**Quick Start:**
```python
import fastf1

# Enable cache
fastf1.Cache.enable_cache('data/telemetry/cache')

# Load session
session = fastf1.get_session(2024, 'Monaco', 'Q')
session.load()

# Get laps for a driver
laps = session.laps.pick_driver('VER')
```

### Alternative: Manual Telemetry Files

If you have CSV/JSON telemetry from other sources (simulators, other series), place files in:
```
data/telemetry/raw/
```

Expected format:
- Columns: `time`, `lap`, `distance`, `speed`, `throttle`, `brake`, `gear`
- Units: time (s), distance (m), speed (km/h), throttle/brake (0-100%)

---

## CFD Data (Notebook 02)

### Option 1: Use Synthetic Demo Data (Default)

**No setup required!** Notebook 02 includes a synthetic vortex generator that creates a realistic Lamb-Oseen vortex field for demonstration.

This is **interview-ready** and shows all the same analysis techniques (Q-criterion, circulation, vortex tracking).

### Option 2: Public CFD Test Cases

Download canonical CFD cases for real mesh/solution files:

#### NASA Turbulence Modeling Resource
- **URL**: https://turbmodels.larc.nasa.gov/
- **Cases**: 2D airfoils (NACA 0012), 3D wings, cylinders
- **Formats**: Plot3D, VTK, CGNS

**Recommended:**
- **2D NACA 0012 Airfoil** (manageable size, clear vortex shedding)
- **3D Wing with Wingtip Vortex** (similar to Y250 physics)

**Download instructions:**
1. Visit NASA TMR website
2. Navigate to "Validation Cases" → "2D Zero Pressure Gradient Flat Plate" or "NACA 0012"
3. Download grid and solution files
4. Place in `data/cfd/nasa_cases/`

#### OpenFOAM Tutorial Cases
- **URL**: https://www.openfoam.com/documentation/tutorial-guide
- **Cases**: Cylinder flow (von Karman vortex street), cavity, airfoil
- **Formats**: OpenFOAM native (convert to VTK with `foamToVTK`)

**Example: Cylinder Flow**
```bash
# If you have OpenFOAM installed
cd $FOAM_TUTORIALS/incompressible/icoFoam/cavity
./Allrun
foamToVTK
# Copy VTK files to data/cfd/
```

#### PyVista Example Datasets
PyVista includes built-in example datasets:

```python
import pyvista as pv

# Airplane mesh with flow field
mesh = pv.examples.download_airplane()

# Turbulence dataset
mesh = pv.examples.download_turbulence()
```

### Option 3: Your Own CFD Data

If you have CFD results from:
- ANSYS Fluent
- STAR-CCM+
- OpenFOAM
- SU2

**Export to VTK/VTU format** and place in `data/cfd/custom/`

**Required fields:**
- Velocity vector field (3 components: u, v, w)
- Optional: Pressure, vorticity (can be computed if only velocity is available)

---

## ML Training Data (Notebook 03)

### Option 1: Use Features from Notebook 01

Run notebook 01 first to generate processed telemetry features, which are automatically saved to:
```
data/telemetry/processed/
```

These CSV files contain lap-level features ready for ML modeling.

### Option 2: Use Synthetic Data (Default)

Notebook 03 automatically generates synthetic lap data if no real features are found. This is **fully functional** for demonstration and interview purposes.

---

## File Organization

After running all notebooks with real data, your directory should look like:

```
f1-aero-sprint/
├── data/
│   ├── telemetry/
│   │   ├── cache/              # FastF1 cache (auto-generated)
│   │   │   └── [session files]
│   │   ├── processed/          # Features from notebook 01
│   │   │   └── 2024_Monaco_Q_VER_features.csv
│   │   └── raw/                # Optional: custom telemetry files
│   ├── cfd/
│   │   ├── nasa_cases/         # Optional: NASA test cases
│   │   ├── openfoam/           # Optional: OpenFOAM results
│   │   ├── custom/             # Optional: your CFD data
│   │   └── vortex_metrics.json # Output from notebook 02
│   └── ...
├── models/
│   ├── rf_laptime_predictor.pkl    # Trained model from notebook 03
│   ├── feature_names.json
│   └── model_metrics.json
└── ...
```

---

## Quick Start Checklist

### Minimal Setup (Synthetic Data Only - 5 minutes)
- [x] Install Python packages: `pip install -r requirements.txt`
- [x] Run notebooks in order (all use synthetic data by default)
- **Result**: Fully functional demo with all visualizations

### Recommended Setup (Real F1 Data - 15 minutes)
- [x] Install FastF1: `pip install fastf1`
- [x] Run notebook 01 with real F1 session (downloads automatically)
- [x] Use synthetic CFD in notebook 02 (or download NASA case)
- [x] Run notebook 03 with real telemetry features
- **Result**: Production-quality analysis with real F1 data

### Full Setup (Real F1 + CFD Data - 30-60 minutes)
- [x] Install FastF1 and run notebook 01
- [x] Download NASA airfoil or OpenFOAM cylinder case
- [x] Convert to VTK format if needed
- [x] Update notebook 02 to load real CFD file
- [x] Run notebook 03 with real features
- **Result**: Complete portfolio-ready analysis

---

## Data Sizes

**FastF1 Telemetry:**
- Per session: ~5-20 MB (cached)
- Multiple sessions: ~100-500 MB for full season

**CFD Cases:**
- 2D airfoil: 1-10 MB
- 3D coarse mesh: 50-200 MB
- 3D fine mesh: 500 MB - 2 GB (not recommended for demo)

**Recommendation**: Use coarse meshes for demos to keep runtimes fast and interactive.

---

## Troubleshooting

### FastF1 Issues

**Problem**: `KeyError` or missing data for recent races
- **Solution**: F1 data availability lags by ~1 hour after session end. Use races from earlier in 2024 or 2023.

**Problem**: Slow downloads
- **Solution**: Cache is enabled. First download is slow; subsequent runs are instant.

### CFD File Issues

**Problem**: PyVista can't read file
- **Solution**: Ensure file is VTK, VTU, or VTP format. Convert from native CFD formats:
  - ANSYS Fluent: File → Export → EnSight or VTK
  - OpenFOAM: `foamToVTK` utility
  - STAR-CCM+: Export → ParaView/VTK

**Problem**: No velocity field found
- **Solution**: Check field names with `mesh.array_names`. Rename or compute velocity if needed.

### Memory Issues

**Problem**: Notebook kernel crashes on large CFD files
- **Solution**: Use smaller mesh or subsample:
  ```python
  mesh = pv.read('large_file.vtu')
  mesh = mesh.decimate(0.5)  # Keep 50% of points
  ```

---

## Data Ethics and Legal

**F1 Telemetry (FastF1):**
- Uses official FIA public timing data
- **Legal**: Yes, public API for media and fan use
- **Commercial use**: Check FastF1 license and F1 media guidelines

**CFD Cases (NASA, OpenFOAM):**
- **Legal**: Yes, public domain or open-source licenses
- **Attribution**: Cite sources if publishing results

**Your Own Data:**
- Ensure you have rights to share/publish
- Remove proprietary info before open-sourcing

---

## Next Steps

1. **Start with defaults**: Run all notebooks with synthetic/FastF1 data
2. **Validate one section**: Pick one notebook to enhance with real data
3. **Iterate**: Expand to multiple sessions, tracks, or CFD cases
4. **Interview prep**: Practice explaining data sources and analysis choices

For questions or data issues, check the main [README.md](README.md) or open an issue.
