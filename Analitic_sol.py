import numpy as np

def analitic_sol(y0, t0, t_end, h):
    t = [t0]
    y = [y0]
    n = int((t_end - t0) / h)
    
    for i in range(n):
        t_new = t[-1] + h
        y_new = f(t[-1])
        t.append(t_new)
        y.append(y_new)
    
    return t, y

def f(x):
    return 0.6*x - 0.06 + 1.46* np.exp(-10*x)* np.exp(10)