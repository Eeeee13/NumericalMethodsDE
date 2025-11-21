import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

m = 50          # mass
c = 300         # demph coef (Н·с/м)
k = 8000        # linear stiffnes coef (Н/м)
k1 = 1e6        # nonlinear жесstiffnes coef (Н/м³)
X0 = 0.03       
v0 = 0          
t_b = 5         # modeling time 


def system(t, y):
    x, v = y
    dxdt = v
    dvdt = -(c*v + k*x + k1*x**3) / m
    return [dxdt, dvdt]

initial_conditions = [X0, v0]
t_span = (0, t_b)
t_eval = np.linspace(0, t_b, 1000)


solution = solve_ivp(system, t_span, initial_conditions, t_eval=t_eval, method='RK45')

plt.figure(figsize=(12, 4))


plt.subplot(1, 2, 1)
plt.plot(solution.t, solution.y[0])
plt.title('offset')
plt.xlabel('time (s)')
plt.ylabel('x(t) (m)')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(solution.t, solution.y[1])
plt.title('speed')
plt.xlabel('time (s)')
plt.ylabel("x'(t) (m/s)")
plt.grid(True)


plt.subplot(1, 2, 2)
plt.figure(figsize=(6, 4))
plt.plot(solution.y[0], solution.y[1])
plt.title('')
plt.xlabel('offset (м)')
plt.ylabel('speed (м/с)')
plt.grid(True)
plt.show()