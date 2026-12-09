# Password Security Mathematical Model

This is a small Python application modelling the size and guessing risk of password spaces under a university password policy. It compares password lengths from 6 to 12 characters, estimates guessing probabilities and times, and displays two charts.

## Requirements

- Python 3.12 or later
- `matplotlib` for the charts

Python is required to run the project. A Python virtual environment contains the project libraries, but it does not include a portable Python installation. The `.venv` created on one computer is local to that computer and should not be shared as a substitute for installing Python and creating an environment.

## Setup

From this directory, create and activate a virtual environment, then install matplotlib:

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install matplotlib
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install matplotlib
```

## Run

Print the model results for the default eight-character password:

```bash
python main.py
```

Compare lengths 6 through 12:

```bash
python main.py --lengths
```

Open the visualisations in a chart window:

```bash
python visualise.py
```

Run the verification tests:

```bash
python -m unittest -v
```
