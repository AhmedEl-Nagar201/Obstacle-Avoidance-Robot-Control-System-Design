import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# 1. DATASHEET & SYSTEM CONFIGURATION
# ==========================================
# Enter the values directly from your components list here.

# Motor Specs
RATED_VOLTAGE = 6.0       # Volts (V)
RATED_SPEED_RPM = 250.0   # Revolutions Per Minute at Rated Voltage

# HYPOTHETICAL ASSUMPTION (The "Why" for Tau)
# "Based on typical DC gear motors, we assume the robot reaches 
# steady-state speed in approximately 0.6 seconds."
ESTIMATED_TIME_TO_FULL_SPEED = 0.6  # Seconds (Settling Time)

# Simulation Settings
SIM_DURATION = 1.0        # Total simulation time in seconds
INPUT_VOLTAGE = 6.0       # The step input we apply (Logic "11")

# ==========================================
# 2. DYNAMIC CALCULATION OF PARAMETERS
# ==========================================

# A. Calculate Gain (K)
# Formula: K = Max Speed (rad/s) / Voltage
max_speed_rad_s = RATED_SPEED_RPM * (2 * np.pi / 60)
K = max_speed_rad_s / RATED_VOLTAGE

# B. Calculate Time Constant (tau)
# Logic: A 1st order system settles (reaches 98%) at 4 * tau.
# Therefore: tau = Settling Time / 4
tau = ESTIMATED_TIME_TO_FULL_SPEED / 4.0

print("-" * 50)
print(f"DERIVED SYSTEM PARAMETERS (Phase 1)")
print("-" * 50)
print(f"Assumption: Motor settles in {ESTIMATED_TIME_TO_FULL_SPEED} seconds")
print(f"Formula Used: tau = SettlingTime / 4")
print(f"Calculated Tau:      {tau:.3f} s")
print(f"Calculated Gain K:   {K:.3f} (rad/s)/V")
print(f"Transfer Function:   {K:.3f} / ({tau:.3f}s + 1)")
print("-" * 50)

# ==========================================
# 3. TRANSFER FUNCTION & SIMULATION
# ==========================================

# Define Transfer Function G(s) = K / (tau*s + 1)
num = [K]          # Numerator
den = [tau, 1]     # Denominator
system = signal.TransferFunction(num, den)

# Time vector
t = np.linspace(0, SIM_DURATION, 1000)

# Input vector (Step Input of 6V)
u = np.full_like(t, INPUT_VOLTAGE)

# Simulate the System Response
# lsim calculates the output (y) for a linear system given input (u)
t, y, x = signal.lsim(system, U=u, T=t)

# ==========================================
# 4. CALCULATE CHARACTERISTICS
# ==========================================

# Steady State Value (Final value of simulation)
steady_state_val = y[-1]

# Rise Time Calculation (Time to go from 0% to 90% of final value)
# We find the first index where y > 0.9 * steady_state
rise_idx = np.where(y >= 0.9 * steady_state_val)[0][0]
rise_time = t[rise_idx]

# Settling Time Calculation (Standard approximation: 4 * tau)
settling_time = 4 * tau

print(f"MODEL CHARACTERISTICS")
print("-" * 50)
print(f"Steady State Speed:  {steady_state_val:.2f} rad/s")
print(f"Rise Time (0-90%):   {rise_time:.3f} s")
print(f"Settling Time (Est): {settling_time:.3f} s")
print("-" * 50)

# ==========================================
# 5. PLOTTING
# ==========================================

plt.figure(figsize=(10, 6))

# Plot the Response Curve
plt.plot(t, y, linewidth=2.5, color='#007acc', label='Wheel Speed Output')

# Plot the Steady State Line (dashed red)
plt.axhline(y=steady_state_val, color='r', linestyle='--', alpha=0.6, label=f'Max Speed ({steady_state_val:.2f} rad/s)')

# Mark Rise Time point
plt.plot(rise_time, y[rise_idx], 'go', label=f'Rise Time ({rise_time:.2f}s)')

# Formatting for the Report
plt.title(f'Hypothetical Step Response (Input: {INPUT_VOLTAGE}V)', fontsize=14, fontweight='bold')
plt.xlabel('Time (seconds)', fontsize=12)
plt.ylabel('Angular Velocity (rad/s)', fontsize=12)
plt.grid(True, which='both', linestyle='--', alpha=0.7)
plt.legend(loc='lower right', frameon=True)
plt.tight_layout()

# Show the plot
plt.show()