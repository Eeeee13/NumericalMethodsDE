import matplotlib.pyplot as plt
import numpy as np
from Runge_kutta_4 import runge_kutta_4
from Euler import euler_method
from Adam_bashforth import adams_bashforth_4


# Определяем функцию правой части
def f(t, y):
    return 6*t - 10*y

# Задаем параметры
t0 = 1
y0 = 2
t_end = 5
h = 0.05

# Вызываем метод Эйлера
t, y = euler_method(f, y0, t0, t_end, h)

# Решаем методом Рунге-Кутты
t_rk, y_rk = runge_kutta_4(f, y0, t0, t_end, h)

t_ab, y_ab = adams_bashforth_4(f, y0, t0, t_end, h)


# Визуализируем результат
import matplotlib.pyplot as plt

plt.plot(t, y, 'o-', label='Метод Эйлера')
plt.plot(t_rk, y_rk, 'o-', label='Рунге-Кутта 4-го порядка')
plt.semilogy(t_ab, y_ab, 'o-', label='Ошибка Адамс-Бэшфорт')
plt.xlabel('t')
plt.ylabel('y(t)')
plt.grid(True)
plt.legend()
plt.show()
