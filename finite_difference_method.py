import numpy as np
import matplotlib.pyplot as plt

def solve_ode_fdm(a, b, n, f_func):

    h = (b - a) / (n + 1)  
    x = np.linspace(a, b, n + 2)  

    A = np.zeros((n + 2, n + 2))  
    F = np.zeros(n + 2)
    
    A[0, 0] = 1
    F[0] = 1
    
    for i in range(1, n + 1):
        
        A[i, i-1] = 1/h**2 + 1/(2*h)   
        A[i, i]   = -2/h**2 + 2         
        A[i, i+1] = 1/h**2 - 1/(2*h)   
        F[i] = f_func(x[i])
    
    N = n + 1 
    A[N, N-1] = -2/h
    A[N, N]   = 4 + 2/h
    F[N] = 0
    
    y = np.linalg.solve(A, F)
    
    return x, y

if __name__ == "__main__":
    a, b = 0.2, 3.0
    n = 100
    
    def f(x):
        return 2*x + 1
    
    x, y = solve_ode_fdm(a, b, n, f)
    
    plt.figure(figsize=(12, 8))
    
    plt.plot(x, y, 'b-', linewidth=2)
    plt.xlabel('x')
    plt.ylabel('y(x)')
    plt.title('y\'\' - y\' + 2y = 2x + 1')
    plt.grid(True)
    
    plt.show()
    