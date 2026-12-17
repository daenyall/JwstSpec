import numpy as np
import matplotlib.pyplot as plt
from backend.DataAnalyzer import DataAnalyzer


analyzer = DataAnalyzer()

times = np.linspace(-1,1, num=300)

in_transit_mask = (times < 0.3) & (times > -0.3)

transit = np.where(in_transit_mask, 0.99, 1.0 )

# print(transit.shape)
# print(np.sum(in_transit_mask))
# print(np.unique(transit))
b_values = np.array([0, 0.0001, 0.0005, 0.001, 0.002, 0.005, 0.01])

bias_values = []
quadratic_scalar_a = 0.0003
quadratic_scalar_b = 0.001

linear_scalar_a = 0.0003
linear_scalar_b = 0

quadratic_baseline = 1 + quadratic_scalar_a*times + quadratic_scalar_b*pow(times,2)

linear_baseline = 1 + linear_scalar_a*times + linear_scalar_b*pow(times,2)

quadratic_flux = quadratic_baseline * transit

linear_flux = linear_baseline * transit

quadratic_detrend = analyzer.detrend_lightcurve(times, quadratic_flux, -0.3, 0.3)

linear_detrend = analyzer.detrend_lightcurve(times, linear_flux, -0.3, 0.3)

linear_in = np.median(linear_detrend[in_transit_mask])
quadratic_in = np.median(quadratic_detrend[in_transit_mask])

linear_out = np.median(linear_detrend[~in_transit_mask])
quadratic_out = np.median(quadratic_detrend[~in_transit_mask])

linear_transit_depth = 1 - (linear_in/linear_out)
quadratic_transit_depth = 1 - (quadratic_in/quadratic_out)

ppm_linear_transit_depth = linear_transit_depth* pow(10, 6)
ppm_quadratic_transit_depth = quadratic_transit_depth * pow(10, 6)

linear_bias = ppm_linear_transit_depth - 10000
quadratic_bias = ppm_quadratic_transit_depth - 10000


for quadratic__scalar_b in b_values:

    quadratic_baseline = 1 + quadratic_scalar_a*times + quadratic__scalar_b*pow(times,2)
    quadratic_flux = quadratic_baseline * transit
    quadratic_detrend = analyzer.detrend_lightcurve(times, quadratic_flux, -0.3, 0.3)
    quadratic_in = np.median(quadratic_detrend[in_transit_mask])
    quadratic_out = np.median(quadratic_detrend[~in_transit_mask])
    quadratic_transit_depth = (1 - (quadratic_in/quadratic_out)) * pow(10,6)
    quadratic_bias = quadratic_transit_depth - 10000
    bias_values.append(quadratic_bias)
print(bias_values)

plt.figure(figsize=(10, 5))
plt.plot(b_values, bias_values, marker="o", label="Estimation bias")
plt.axhline(0, linestyle="--", color="gray", label="Zero bias")

plt.title("Effect of baseline curvature on transit depth estimation")
plt.xlabel("Quadratic coefficient b")
plt.ylabel("Transit depth bias [ppm]")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()


plt.figure(figsize=(10, 5))

plt.plot(
    b_values[1:],
    np.array(bias_values[1:]) / b_values[1:],
    marker="o"
)

plt.title("Linearity of transit depth bias")
plt.xlabel("Quadratic coefficient b")
plt.ylabel("Bias / b [ppm]")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# fig, axes = plt.subplots(3, 2, figsize=(12, 10))

# axes[0, 0].plot(times, linear_baseline)
# axes[0, 0].set_title("Linear baseline")

# axes[0, 1].plot(times, quadratic_baseline)
# axes[0, 1].set_title("Quadratic baseline")

# axes[1, 0].plot(times, linear_flux)
# axes[1, 0].set_title("Linear flux")

# axes[1, 1].plot(times, quadratic_flux)
# axes[1, 1].set_title("Quadratic flux")

# axes[2, 0].plot(times, linear_detrend, label="Detrended")
# axes[2, 1].plot(times, quadratic_detrend, label="Detrended")

# axes[2, 0].set_title("Linear flux after detrending")
# axes[2, 1].set_title("Quadratic flux after detrending")

# for ax in axes[2]:
#     ax.plot(times, transit, "--", label="True transit")
#     ax.legend()

# for ax in axes.flat:
#     ax.axvspan(-0.3, 0.3, alpha=0.15, color="gray")
#     ax.set_xlabel("Time")
#     ax.set_ylabel("Relative flux")
#     ax.grid(alpha=0.2)

# plt.tight_layout()
# plt.show()
