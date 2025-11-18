def runge_kutta_4(f, y0, t0, t_end, h):
    """
    Реализация метода Рунге-Кутты 4-го порядка для решения ОДУ первого порядка.
    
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
        t_current = t[-1]
        y_current = y[-1]
        
        # Вычисляем коэффициенты
        k1 = h * f(t_current, y_current)
        k2 = h * f(t_current + h/2, y_current + k1/2)
        k3 = h * f(t_current + h/2, y_current + k2/2)
        k4 = h * f(t_current + h, y_current + k3)
        
        # Вычисляем новое значение
        y_new = y_current + (k1 + 2*k2 + 2*k3 + k4) / 6
        t_new = t_current + h
        
        t.append(t_new)
        y.append(y_new)
    
    return t, y


