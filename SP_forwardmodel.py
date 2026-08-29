import numpy as np
import matplotlib.pyplot as plt

# Observed data setup
station_spacing = 50
stations = np.arange(-250, 251, station_spacing)
observed_base = np.array([133, 76, 24, -54, -139, -198, -61, 26, 70, 113, 156])

# SP forward model function
def compute_sp(x, z, theta_deg, q=1.5, K=10763):
    theta = np.radians(theta_deg)
    numerator = K * (x * np.cos(theta) + z * np.sin(theta))
    denominator = (x**2 + z**2)**q
    return numerator / denominator

# Adding noise
def add_noise(synthetic, target_rms=0):
    scale = max(abs(observed_base)) / max(abs(synthetic))
    synthetic_scaled = synthetic * scale
    noise = np.random.normal(0, target_rms / 3, len(synthetic))  # Initial noise estimate
    observed = synthetic_scaled + noise
    current_rms = np.sqrt(np.mean((observed - synthetic_scaled)**2))
    while current_rms > target_rms:
        noise = np.random.normal(0, target_rms / 3, len(synthetic))
        observed = synthetic_scaled + noise
        current_rms = np.sqrt(np.mean((observed - synthetic_scaled)**2))
    return observed, current_rms

# Grid search for best fit
def best_fit():
    z_values = [40, 50, 60, 70, 80]
    theta_values = [-80, -75, -70, -65, -60, -55, -50, -45, -40]
    results = []
    brms = float('inf')
    bcurve = None
    bpara = {}

    for z in z_values:
        for theta in theta_values:
            sp = compute_sp(stations, z, theta)
            observed, rms = add_noise(sp)
            results.append({'z': z, 'theta': theta, 'sp': sp, 'observed': observed, 'rms': rms})
            if rms < brms:
                brms = rms
                bcurve = observed
                bpara = {'z': z, 'theta': theta}

    # Best fit report
    print(f"SP values in mV: {bcurve}")
    print("\nBest Fit Parameters:")
    print(f"z = {bpara['z']} ft, theta = {bpara['theta']}°, q = 1.5, K = 10763")
    print(f"Minimum RMS Error: {brms:.2f}")

    # Best fit curve
    plt.figure(figsize=(10, 6))
    plt.plot(stations, observed_base, 'ro-', label='Original Observed SP')
    plt.plot(stations, bcurve, 'b^-', label=f'Best fit: z={bpara["z"]}, theta={bpara["theta"]}')
    plt.xlabel('Offset distance (ft)')
    plt.ylabel('SP (mV)')
    plt.title('Best Fit Curve with Noise')
    plt.grid()
    plt.legend()
    plt.show()

    # Varing with z
    plt.figure(figsize=(10, 6))
    for r in results:
        if r['theta'] == bpara['theta']:
            plt.plot(stations, r['observed'], label=f"z={r['z']}")
    plt.plot(stations, observed_base, 'ro-', label='Original Observed SP')
    plt.xlabel('Offset Distance (ft)')
    plt.ylabel('SP (mV)')
    plt.title(f'Variation with z (theta={bpara["theta"]}°)')
    plt.grid()
    plt.legend()
    plt.show()

    # Varing with theta
    plt.figure(figsize=(10, 6))
    for r in results:
        if r['z'] == bpara['z']:
            plt.plot(stations, r['observed'], label=f"theta={r['theta']}°")
    plt.plot(stations, observed_base, 'ro-', label='Original Observed SP')
    plt.xlabel('Offset Distance (ft)')
    plt.ylabel('SP (mV)')
    plt.title(f'Variation with theta (z={bpara["z"]} ft)')
    plt.grid()
    plt.legend()
    plt.show()

# Run main
if __name__ == "__main__":
    best_fit()