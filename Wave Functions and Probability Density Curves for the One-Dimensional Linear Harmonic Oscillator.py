import numpy as np
import math
import matplotlib.pyplot as plt

def hermite(n, xi):
    """Calculate Hermite polynomial H_n(xi) - array version"""
    if n==0:
        return np.ones_like(xi)  # Return array of ones with same shape as xi
    elif n==1:
        return 2*xi
    else:
        # Initialize first two polynomials
        H_prev_prev = np.ones_like(xi)  # H_0
        H_prev = 2*xi                   # H_1
        # Recursive calculation
        for i in range(2, n + 1):
            H_current = 2*xi*H_prev - 2*(i-1)*H_prev_prev
            H_prev_prev = H_prev
            H_prev = H_current
        return H_prev
    
def wave_function(n, xi):
    """Calculate harmonic oscillator wave function ψ_n(xi)"""
    # Normalization constant
    normalization = 1.0/math.sqrt(2**n*math.factorial(n)*math.sqrt(math.pi))

    # Hermite polynomial
    H_n = hermite(n, xi)
    
    # Wave function
    psi = normalization * H_n * np.exp(-xi**2 / 2)
    
    return psi

def probability_density(n, xi):
    """Calculate probability density |ψ_n(xi)|²"""
    psi_value = wave_function(n, xi)
    return np.abs(psi_value)**2

# Create range for xi
xi_range = np.linspace(-6, 6, 1000)

# Plot wave functions and probability densities for first few energy levels
plt.figure(figsize=(12, 8))

# Plot wave functions
a = input("Enter minimum n value: ")
b = input("Enter maximum n value: ")
plt.subplot(2, 1, 1)
for n in range(int(a), int(b)+1):
    psi_n = wave_function(n, xi_range)  
    plt.plot(xi_range, psi_n, linewidth=2, label=f'n = {n}')

plt.xlabel('ξ')
plt.ylabel('ψ_n(ξ)')
plt.legend()
plt.grid(True, alpha=0.3)

# Plot probability densities
plt.subplot(2, 1, 2)
for n in range(int(a), int(b)+1):
    prob_density_n = probability_density(n, xi_range)
    plt.plot(xi_range, prob_density_n, linewidth=2, label=f'n = {n}')

plt.xlabel('ξ')
plt.ylabel('|ψ_n(ξ)|²')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()