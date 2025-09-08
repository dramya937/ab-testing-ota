import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

# Sample data
success_a, n_a = 100, 1000  # Group A: 100/1000 conversions
success_b, n_b = 120, 1000  # Group B: 120/1000 conversions

# Conversion rates
p_a = success_a / n_a
p_b = success_b / n_b
p_pool = (success_a + success_b) / (n_a + n_b)

# Standard error
se = (p_pool * (1 - p_pool) * (1/n_a + 1/n_b)) ** 0.5

# Z-test
z = (p_b - p_a) / se
p_value = 1 - stats.norm.cdf(z)

print("Conversion A:", p_a)
print("Conversion B:", p_b)
print("z-score:", z)
print("p-value:", p_value)

# Visualization
plt.bar(["A (old)", "B (new)"], [p_a, p_b], color=["gray", "blue"])
plt.ylabel("Conversion Rate")
plt.title("A/B Test Results")
plt.savefig("results.png")
plt.show()
