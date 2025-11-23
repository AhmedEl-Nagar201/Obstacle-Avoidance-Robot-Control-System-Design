% ==========================================
% ECE 344 Phase 1: Robot Open Loop Analysis
% ==========================================
clc; clear; close all;

% 1. SYSTEM CONFIGURATION (Datasheet Values)
% ------------------------------------------
RATED_VOLTAGE = 6.0;        % Volts (V)
RATED_SPEED_RPM = 250.0;    % RPM at Rated Voltage
EST_SETTLING_TIME = 0.6;    % Estimated time to full speed (seconds)

% 2. DYNAMIC PARAMETER DERIVATION
% ------------------------------------------
% A. Calculate DC Gain (K)
% Convert RPM to rad/s: w = RPM * (2*pi)/60
max_speed_rad_s = RATED_SPEED_RPM * (2 * pi / 60);
K = max_speed_rad_s / RATED_VOLTAGE;

% B. Calculate Time Constant (tau)
% Assumption: Settling Time (Ts) = 4 * tau
tau = EST_SETTLING_TIME / 4.0;

fprintf('------------------------------------------------\n');
fprintf('DERIVED SYSTEM PARAMETERS\n');
fprintf('------------------------------------------------\n');
fprintf('Max Speed (rad/s): %.2f\n', max_speed_rad_s);
fprintf('Calculated K:      %.3f (rad/s)/V\n', K);
fprintf('Calculated Tau:    %.3f s\n', tau);
fprintf('Transfer Function: G(s) = %.3f / (%.3f s + 1)\n', K, tau);

% 3. SIMULATION
% ------------------------------------------
% Define the Transfer Function
s = tf('s');
G = K / (tau * s + 1);

% Apply 6V Step Input (Scaling the system by 6 for the step)
% We simulate for 1.5 seconds to ensure we see the steady state
simulation_time = 1.5;
[y, t] = step(6 * G, simulation_time);

% 4. CALCULATE CHARACTERISTICS
% ------------------------------------------
% Use stepinfo to get exact metrics. 
% We pass y(end) to explicitly tell MATLAB the final value is the last point.
info = stepinfo(y, t, y(end)); 

fprintf('\nMODEL CHARACTERISTICS (6V Input)\n');
fprintf('------------------------------------------------\n');
fprintf('Steady State: %.2f rad/s\n', y(end));
fprintf('Rise Time:    %.3f s\n', info.RiseTime);
fprintf('Settling Time:%.3f s\n', info.SettlingTime);
fprintf('------------------------------------------------\n');

% 5. PLOTTING
% ------------------------------------------
figure('Color', 'w');
plot(t, y, 'LineWidth', 2, 'Color', [0 0.447 0.741]); hold on;
yline(y(end), '--r', 'Steady State', 'LineWidth', 1.5);

% Mark Rise Time
idx_rise = find(y >= 0.9 * y(end), 1);
if ~isempty(idx_rise)
    plot(t(idx_rise), y(idx_rise), 'go', 'MarkerFaceColor', 'g');
    text(t(idx_rise), y(idx_rise)*0.9, sprintf(' Rise: %.2fs', t(idx_rise)));
end

grid on;
title(['Open Loop Step Response (Input: ' num2str(RATED_VOLTAGE) 'V)']);
xlabel('Time (seconds)');
ylabel('Angular Velocity (rad/s)');
legend('Response', 'Steady State', 'Location', 'SouthEast');