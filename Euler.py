def euler_method(f, y0, t0, t_end, h):
    """
    Реализация метода Эйлера для решения ОДУ первого порядка.
    
    Параметры:
    f: функция правой части ОДУ dy/dt = f(t, y)
    y0: начальное значение y(t0)
    t0: начальное время
    t_end: конечное время
    h: шаг интегрирования
    
    Возвращает:
    t: список значений времени
    y: список соответствующих значений y(t)
    """
    t = [t0]
    y = [y0]
    n = int((t_end - t0) / h)  # Количество шагов
    
    for i in range(n):
        t_new = t[-1] + h
        y_new = y[-1] + h * f(t[-1], y[-1])
        t.append(t_new)
        y.append(y_new)
    
    return t, y

# Определяем функцию правой части
def f(t, y):
    return 6*t - 10*y

# Задаем параметры
t0 = 1
y0 = 2
t_end = 5
h = 0.01

# Вызываем метод Эйлера
t, y = euler_method(f, y0, t0, t_end, h)

# Визуализируем результат
import matplotlib.pyplot as plt

plt.plot(t, y, 'o-', label='Метод Эйлера')
plt.xlabel('t')
plt.ylabel('y(t)')
plt.grid(True)
plt.legend()
plt.show()