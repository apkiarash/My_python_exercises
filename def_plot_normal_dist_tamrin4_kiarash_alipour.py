import numpy as np
import matplotlib.pyplot as plt

def plot_normal(n, mean=0, std=1):
    data = np.random.normal(mean, std, n)
    plt.hist(data, bins=50, color='orange')  # changed color and bins
    plt.title(f"Normal dist with n={n}, mean={mean}, std={std}")  # small change in title
    plt.xlabel("Numbers")
    plt.ylabel("Count")
    plt.grid(True)
    plt.show()

plot_normal(10)
plot_normal(1000)
plot_normal(100000)
