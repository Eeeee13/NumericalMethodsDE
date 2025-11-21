def euler_method(f, y0, t0, t_end, h):
    t = [t0]
    y = [y0]
    n = int((t_end - t0) / h)
    
    for i in range(n):
        t_new = t[-1] + h
        y_new = y[-1] + h * f(t[-1], y[-1])
        t.append(t_new)
        y.append(y_new)
    
    return t, y

