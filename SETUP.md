# Setup Guide

Quick start instructions for getting the F1 Aero Sprint environment running.

## Choose Your Setup Method

### Method 1: Conda (Recommended)

**Advantages:**
- Better package conflict resolution
- Pre-built binaries for complex packages (VTK, PyTorch)
- Isolated environment management
- Faster installation for scientific packages

**Steps:**

```bash
# 1. Install Miniconda or Anaconda if not already installed
# Download from: https://docs.conda.io/en/latest/miniconda.html

# 2. Create environment from YAML
conda env create -f environment.yml

# 3. Activate environment
conda activate f1-aero-sprint

# 4. Verify installation
python -c "import fastf1, pyvista, sklearn; print('All packages loaded successfully!')"

# 5. Launch JupyterLab
jupyter lab
```

**Update environment:**
```bash
conda activate f1-aero-sprint
conda env update -f environment.yml --prune
```

**Remove environment:**
```bash
conda deactivate
conda env remove -n f1-aero-sprint
```

---

### Method 2: pip + venv

**Advantages:**
- Standard Python tooling
- No additional software required
- Lightweight

**Steps:**

```bash
# 1. Ensure Python 3.10+ is installed
python --version

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows (Git Bash / WSL):
source venv/Scripts/activate
# macOS / Linux:
source venv/bin/activate

# 4. Upgrade pip
pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Verify installation
python -c "import fastf1, pyvista, sklearn; print('All packages loaded successfully!')"

# 7. Launch JupyterLab
jupyter lab
```

**Deactivate environment:**
```bash
deactivate
```

---

## Troubleshooting

### VTK Installation Issues (pip)

If VTK fails to install via pip on Windows:

```bash
# Option 1: Install from conda-forge (even in venv)
conda install -c conda-forge vtk

# Option 2: Use pre-built wheel
pip install --find-links https://vtk.org/download/ vtk
```

### PyTorch GPU Support

To enable GPU acceleration (optional):

**Conda:**
```bash
conda install pytorch torchvision pytorch-cuda=11.8 -c pytorch -c nvidia
```

**Pip:**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

Check GPU availability:
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
```

### FastF1 Cache Issues

If FastF1 downloads are slow or fail:

```python
import fastf1

# Clear cache
fastf1.Cache.clear_cache('data/telemetry/cache')

# Or use a different cache location
fastf1.Cache.enable_cache('path/to/new/cache')
```

### Memory Issues with Large CFD Files

If notebooks crash on large CFD files:

```python
# Subsample mesh in notebook 02
mesh = pv.read('large_file.vtu')
mesh = mesh.decimate(0.5)  # Keep 50% of points
```

---

## Environment Info

**Python Version:** 3.10+

**Key Package Versions:**
- pandas >= 2.0.0
- numpy >= 1.24.0
- scikit-learn >= 1.3.0
- pyvista >= 0.42.0
- fastf1 >= 3.1.0
- jupyterlab >= 4.0.0

**Estimated Disk Space:**
- Conda environment: ~3-5 GB
- pip environment: ~2-3 GB
- FastF1 cache (per season): ~500 MB

---

## Quick Test

After installation, run this quick test:

```python
# test_setup.py
import sys
print(f"Python: {sys.version}")

packages = [
    'pandas', 'numpy', 'matplotlib', 'plotly', 'seaborn',
    'pyvista', 'meshio', 'sklearn', 'torch', 'fastf1',
    'jupyterlab', 'scipy', 'xarray'
]

print("\nPackage versions:")
for pkg in packages:
    try:
        mod = __import__(pkg)
        version = getattr(mod, '__version__', 'unknown')
        print(f"  {pkg:15s} {version}")
    except ImportError as e:
        print(f"  {pkg:15s} MISSING - {e}")

print("\nSetup complete!")
```

Save as `test_setup.py` and run:
```bash
python test_setup.py
```

---

## Next Steps

1. **Verify setup**: Run `test_setup.py`
2. **Launch notebooks**: `jupyter lab`
3. **Start with notebook 01**: Load real F1 data or use synthetic demo
4. **Check DATA_SOURCES.md**: For data acquisition instructions
5. **Review INTERVIEW_PREP.md**: For talking points and demo preparation

---

## Getting Help

- **Package issues**: Check package documentation
  - FastF1: https://docs.fastf1.dev/
  - PyVista: https://docs.pyvista.org/
  - PyTorch: https://pytorch.org/docs/

- **Environment conflicts**:
  - Conda: `conda list` to see all packages
  - pip: `pip list` to see all packages

- **Project issues**: Open an issue on GitHub

---

**Ready to go!** Launch JupyterLab and start with notebook 01.
