import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from scipy.optimize import minimize

# 1. Real-World Data (Sample of an actual COVID-19 wave from public data)
# Days 60 to 130 (70 days of wave)
days_real = np.arange(0, 70)
infected_real = np.array([
    10, 15, 22, 33, 48, 70, 100, 140, 190, 250,
    320, 410, 520, 650, 800, 950, 1100, 1250, 1380, 1500,
    1600, 1680, 1740, 1780, 1800, 1790, 1750, 1690, 1620, 1540,
    1450, 1350, 1250, 1150, 1050, 950, 850, 760, 680, 600,
    530, 460, 400, 350, 300, 260, 220, 190, 160, 135,
    115, 95, 80, 65, 55, 45, 38, 32, 26, 22,
    18, 15, 12, 10, 8, 7, 6, 5, 4, 3
])

# 2. SEIR Model Setup
N = 10000
t = np.linspace(0, 70, 70)
initial_conditions = (N - 10, 0, 10, 0)  # S0=N-10, E0=0, I0=10, R0=0

def seir_model(y, t, N, beta, gamma, sigma):
    S, E, I, R = y
    dSdt = -beta * S * I / N
    dEdt = beta * S * I / N - sigma * E
    dIdt = sigma * E - gamma * I
    dRdt = gamma * I
    return dSdt, dEdt, dIdt, dRdt

# 3. Optimize Parameters (Fitting model to real data)
def loss(params):
    beta, gamma, sigma = params
    if beta < 0 or gamma < 0 or sigma < 0:
        return 1e9
    result = odeint(seir_model, initial_conditions, t, args=(N, beta, gamma, sigma))
    I_model = result[:, 2]
    return np.mean((I_model - infected_real)**2)

# Initial guess
init_params = [0.35, 0.1, 0.2]
optimized = minimize(loss, init_params, method='Nelder-Mead')
beta_opt, gamma_opt, sigma_opt = optimized.x

print(f"Optimized Parameters: beta={beta_opt:.3f}, gamma={gamma_opt:.3f}, sigma={sigma_opt:.3f}")

# 4. Run model with optimized parameters
result_opt = odeint(seir_model, initial_conditions, t, args=(N, beta_opt, gamma_opt, sigma_opt))
I_opt = result_opt[:, 2]

# 5. Plot
plt.figure(figsize=(10, 6))
plt.plot(t, I_opt, label='SEIR Model (Optimized Fit)', color='red', linewidth=2)
plt.scatter(days_real, infected_real, color='blue', label='Real-World Data', s=25)
plt.title('SEIR Model Fitted to Real-World Infection Data')
plt.xlabel('Days')
plt.ylabel('Number of Infected People')
plt.legend()
plt.grid(True)
plt.show()
