import numpy as np
import matplotlib.pyplot as plt

times = np.linspace(-1,1, num=300)

in_transit_mask = (times < 0.3) & (times > -0.3)

transit = np.where(in_transit_mask, 0.99, 1.0 )

print(transit.shape)
print(np.sum(in_transit_mask))
print(np.unique(transit))

quadratic_scalar_a = 0.0003
quadratic_scalar_b = 0.001

linear_scalar_a = 0.0003
linear_scalar_b = 0

quadratic_baseline = 1 + quadratic_scalar_a*times + quadratic_scalar_b*pow(times,2)

linear_baseline = 1 + linear_scalar_a*times + linear_scalar_b*pow(times,2)

quadratic_flux = quadratic_baseline * transit

linear_flux = linear_baseline * transit

print(quadratic_flux)





fig, axes = plt.subplots(2, 2, figsize=(12, 8))

axes[0, 0].plot(times, linear_baseline)
axes[0, 0].set_title("Linear baseline")

axes[0, 1].plot(times, quadratic_baseline)
axes[0, 1].set_title("Quadratic baseline")

axes[1, 0].plot(times, linear_flux)
axes[1, 0].set_title("Linear flux")

axes[1, 1].plot(times, quadratic_flux)
axes[1, 1].set_title("Quadratic flux")

for ax in axes.flat:
    ax.axvspan(-0.3, 0.3, alpha=0.15, color="gray")
    ax.set_xlabel("Time")
    ax.set_ylabel("Relative flux")
    ax.grid(alpha=0.2)

plt.tight_layout()
plt.show()
