import numpy as np

def adams_bashforth_4(f, y0, t0, t_end, h):

    n = int((t_end - t0) / h)
    t = np.zeros(n + 1)
    y = np.zeros(n + 1)
    
    t[0] = t0
    y[0] = y0
    
    for i in range(1, 4):
        if i > n:
            break
            
        k1 = h * f(t[i-1], y[i-1])
        k2 = h * f(t[i-1] + h/2, y[i-1] + k1/2)
        k3 = h * f(t[i-1] + h/2, y[i-1] + k2/2)
        k4 = h * f(t[i-1] + h, y[i-1] + k3)
        
        y[i] = y[i-1] + (k1 + 2*k2 + 2*k3 + k4) / 6
        t[i] = t[i-1] + h
    
    for i in range(4, n + 1):
        t[i] = t[i-1] + h
        
        f_n = f(t[i-1], y[i-1])
        f_n1 = f(t[i-2], y[i-2])
        f_n2 = f(t[i-3], y[i-3])
        f_n3 = f(t[i-4], y[i-4])
        
        y[i] = y[i-1] + h/24 * (55*f_n - 59*f_n1 + 37*f_n2 - 9*f_n3)
    
    return t, y