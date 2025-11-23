# Motor Step Response Simulation (Phase 1)

This small project models a DC motor/wheel as a first-order system and simulates its step response using `numpy`, `scipy`, and `matplotlib`.

Files
- `main.py`: Simulation script. Adjust the numeric parameters at the top of the file (rated voltage, rated speed, estimated settling time, simulation duration, input voltage) to experiment with different motors or inputs.
- `requirements.txt`: Python package dependencies for the project.
- `main.m`: Optional MATLAB/Octave script providing the same or similar motor step-response simulation for users who prefer MATLAB. Run in MATLAB/Octave to reproduce the analysis or compare results.

Prerequisites
- Python 3.8+ (tested with Python 3.8–3.11)
- PowerShell (Windows) or any shell for running the commands below

Install and run (Windows PowerShell)
```powershell
# 1) Create a virtual environment
python -m venv .venv

# 2) Activate the venv (PowerShell)
. .\.venv\Scripts\Activate.ps1

# 3) Install dependencies
pip install -r requirements.txt

# 4) Run the simulation
python main.py
```

What the script does
- Converts the rated motor speed (RPM) to radians/second and computes the DC gain `K` = (max angular speed) / (rated voltage).
- Assumes a first-order time constant `tau` derived from an estimated settling time.
- Builds the transfer function `G(s) = K / (tau*s + 1)` and simulates a step input (default 6 V).
- Prints derived parameters and model characteristics, and displays a plot of angular velocity vs time.

Changing behavior
- Edit `main.py` to change `RATED_VOLTAGE`, `RATED_SPEED_RPM`, `ESTIMATED_TIME_TO_FULL_SPEED`, `SIM_DURATION`, or `INPUT_VOLTAGE`.

Notes
- The model is a simple first-order approximation for quick analysis and teaching purposes; real motors can have higher-order dynamics.
- If you want me to add alternative input simulations (for example a 12 V input) and annotations on the plot, say so and I can update `main.py` to include those and save the figure to a file.
