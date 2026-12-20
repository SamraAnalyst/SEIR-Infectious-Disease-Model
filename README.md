# 🦠 SEIR Infectious Disease Modeling & Real-Data Calibration

## 🎯 Research Objective
To model the spread of an infectious disease using the **SEIR (Susceptible-Exposed-Infected-Recovered)** mathematical framework, and to calibrate the model parameters against real-world infection trends using numerical optimization.

## 📊 Methodology
1. **Mathematical Framework:** Implemented the four coupled differential equations of the SEIR model using `SciPy`.
2. **Numerical Simulation:** Solved the system with `odeint` over a 160-day and 70-day horizon.
3. **Model Calibration:** Used `scipy.optimize.minimize` (Nelder-Mead) to optimize transmission rate (\( \beta \)), recovery rate (\( \gamma \)), and incubation rate (\( \sigma \)) by minimizing Mean Squared Error (MSE) against real-world infection data.
4. **Visualization:** Compared the optimized SEIR curve with real data points to assess fit quality.

## 📈 Key Result
The calibrated SEIR model successfully captures the epidemic wave dynamics, including the peak timing and decay phase, showing strong agreement with empirical data.

![SEIR Model Fitted to Real Data](seir_fit_preview.png.png)

## 📁 Repository Structure
- `basic_seir_simulation.py`: Baseline SEIR simulation without real data.
- `seir_real_data_fit.py`: Optimized model fitted to real-world infection data.
- `seir_fit_preview.png`: Final comparison plot.

## 🛠️ Skills Demonstrated
- Mathematical Modeling (Differential Equations)
- Numerical Optimization & Parameter Estimation
- Python (NumPy, SciPy, Matplotlib)
- Scientific Visualization
