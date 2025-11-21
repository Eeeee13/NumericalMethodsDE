import matplotlib.pyplot as plt
import numpy as np
from Runge_kutta_4 import runge_kutta_4
from Euler import euler_method
from Adam_bashforth import adams_bashforth_4
from Analitic_sol import analitic_sol


def f(t, y):
    return 6*t - 10*y


t0 = 1
y0 = 2
t_end = 5
h = 0.02


t, y = euler_method(f, y0, t0, t_end, h)

t_rk, y_rk = runge_kutta_4(f, y0, t0, t_end, h)

t_ab, y_ab = adams_bashforth_4(f, y0, t0, t_end, h)

t_an, y_an = analitic_sol(y0, t0, t_end, h)

import matplotlib.pyplot as plt

plt.plot(t, y, '-', label='Euler')
plt.plot(t_rk, y_rk, '.', label='runge_kutta_4')
plt.plot(t_ab, y_ab, '--', label='adams_bashforth_4')
plt.plot(t_an, y_an, '-', label='analitic', color='black' )
plt.xlabel('t')
plt.ylabel('y(t)')
plt.grid(True)
plt.legend()
plt.show()
