import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# 1. Parameters (Disease ki characteristics)
N = 10000       # Total Population
beta = 0.3      # Infection rate
gamma = 0.1     # Recovery rate
sigma = 0.5     # Incubation rate (Exposed to Infected)
days = 160

# 2. Initial conditions (Shuru mein 1 infected banda, baqi Susceptible)
I0 = 1
E0 = 0
R0 = 0
S0 = N - I0 - E0 - R0
initial_conditions = (S0, E0, I0, R0)

# 3. SEIR Differential Equations
def seir_model(y, t, N, beta, gamma, sigma):
    S, E, I, R = y
    dSdt = -beta * S * I / N
    dEdt = beta * S * I / N - sigma * E
    dIdt = sigma * E - gamma * I
    dRdt = gamma * I
    return dSdt, dEdt, dIdt, dRdt

# 4. Time vector aur Simulation
t = np.linspace(0, days, days)
result = odeint(seir_model, initial_conditions, t, args=(N, beta, gamma, sigma))

# 5. Results nikalna aur plot karna
S, E, I, R = result.T

plt.figure(figsize=(10, 6))
plt.plot(t, S, label='Susceptible (S)', color='blue')
plt.plot(t, E, label='Exposed (E)', color='orange')
plt.plot(t, I, label='Infected (I)', color='red')
plt.plot(t, R, label='Recovered (R)', color='green')
plt.title('SEIR Model Simulation of Infectious Disease Spread')
plt.xlabel('Days')
plt.ylabel('Number of People')
plt.legend()
plt.grid(True)
plt.show()
