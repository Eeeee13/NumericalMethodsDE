import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import minimize

x_left = 0
x_right = 3
y_left_value = 1
y_right_value = 5

def basis_function(k, x):
    return np.sin(k * np.pi * x / 3)

def basis_function_second_derivative(k, x):
    return -(k * np.pi / 3)**2 * np.sin(k * np.pi * x / 3)

def approximate_solution(x, coefficients):
    boundary_solution = (4/3)*x + 1
    for k in range(1, len(coefficients) + 1):
        boundary_solution += coefficients[k-1] * basis_function(k, x)
    return boundary_solution

def approximate_solution_second_derivative(x, coefficients):
    result = 0
    for k in range(1, len(coefficients) + 1):
        result += coefficients[k-1] * basis_function_second_derivative(k, x)
    return result

def collocation_method(num_basis_functions, collocation_points):
    def calculate_residuals(coefficients):
        residuals = []
        for x_point in collocation_points:
            
            residual = (approximate_solution_second_derivative(x_point, coefficients) - 
                       3 * approximate_solution(x_point, coefficients) - np.sin(x_point))
            residuals.append(residual)
        return np.array(residuals)
    
    initial_guess = np.zeros(num_basis_functions)
    solution = minimize(lambda coeffs: np.sum(calculate_residuals(coeffs)**2), initial_guess)
    return solution.x

def galerkin_method(num_basis_functions):
    matrix_A = np.zeros((num_basis_functions, num_basis_functions))
    vector_B = np.zeros(num_basis_functions)
    
    for i in range(1, num_basis_functions + 1):
        for j in range(1, num_basis_functions + 1):
            # matrix integration A
            def matrix_integrand(x):
                if hasattr(x, '__len__'):
                    return np.array([(basis_function_second_derivative(j, xi) - 
                                     3 * basis_function(j, xi)) * basis_function(i, xi) 
                                    for xi in x])
                else:
                    return (basis_function_second_derivative(j, x) - 
                            3 * basis_function(j, x)) * basis_function(i, x)
            
            matrix_A[i-1, j-1], _ = quad(matrix_integrand, x_left, x_right)
        
        # integration vector B
        def vector_integrand(x):
            if hasattr(x, '__len__'):
                return np.array([(np.sin(xi) + 3*((4/3)*xi + 1)) * basis_function(i, xi) 
                                for xi in x])
            else:
                return (np.sin(x) + 3*((4/3)*x + 1)) * basis_function(i, x)
        
        vector_B[i-1], _ = quad(vector_integrand, x_left, x_right)
    
    #  A * coefficients = B
    coefficients = np.linalg.solve(matrix_A, vector_B)
    return coefficients


num_basis_functions = 7
collocation_points = np.linspace(x_left, x_right, num_basis_functions)  

coefficients_collocation = collocation_method(num_basis_functions, collocation_points)
coefficients_galerkin = galerkin_method(num_basis_functions)

x_plot = np.linspace(x_left, x_right, 100)
y_collocation = approximate_solution(x_plot, coefficients_collocation)
y_galerkin = approximate_solution(x_plot, coefficients_galerkin)

plt.figure(figsize=(10, 6))
plt.plot(x_plot, y_collocation, 'b-', linewidth=2, label='collocation_method')
plt.plot(x_plot, y_galerkin, 'r--', linewidth=2, label='galerkin_method')
plt.scatter([x_left, x_right], [y_left_value, y_right_value], color='black', 
            zorder=5, s=100, label='boundary points')
plt.xlabel('x')
plt.ylabel('y(x)')
plt.title('y\'\' - 3y = sin(x)')
plt.legend()
plt.grid(True)
plt.show()

print("coefficients collocation_method:", coefficients_collocation)
print("coefficients galerkin_method:", coefficients_galerkin)
