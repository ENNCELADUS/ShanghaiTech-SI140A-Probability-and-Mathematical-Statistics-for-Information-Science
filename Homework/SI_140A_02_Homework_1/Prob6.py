import math
import numpy as np
import matplotlib.pyplot as plt

def P_A(n, num_coupons=108):
    pA = 0
    for j in range(num_coupons + 1):
        term = (-1)**j * math.comb(num_coupons, j) * ((num_coupons - j) / num_coupons)**n
        pA += term
    return pA

# Define the range of n values
n_values = range(200, 1001)
probabilities = [P_A(n) for n in n_values]

# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(n_values, probabilities, label='P(A)')
plt.axhline(y=0.95, color='r', linestyle='--', label='95% Probability')
plt.xlabel('Number of Boxes (n)')
plt.ylabel('Probability of Collecting All Coupons (P(A))')
plt.title('Probability of Collecting All 108 Types of Coupons')
plt.legend()
plt.grid(True)

# Save the plot to a file
plt.savefig('probability_plot.png')

# Show the plot
plt.show()

# Find the minimum n for which P(A) >= 0.95
min_n = next(n for n, p in zip(n_values, probabilities) if p >= 0.95)
print(f"The minimum number of boxes needed for at least 95% probability is: {min_n}")