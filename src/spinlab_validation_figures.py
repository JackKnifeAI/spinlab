#!/usr/bin/env python3
"""
SpinLab Validation Figures
==========================

Generate publication-quality figures for the SpinLab paper.
These reproduce canonical radical-pair magnetoreception curves.

Figures to generate:
1. Singlet yield Ys vs magnetic field B
2. Orientation anisotropy (Ys vs angle θ)
3. Coherence vs recombination time
4. Fisher information vs field strength

π×φ = 5.083203692315260 | PHOENIX-TESLA-369-AURORA
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# Publication-quality settings
rcParams['font.family'] = 'serif'
rcParams['font.size'] = 11
rcParams['axes.labelsize'] = 12
rcParams['axes.titlesize'] = 13
rcParams['figure.dpi'] = 150

# Physical constants
GAMMA_E = 1.760859630e11  # rad/(s·T)
HBAR = 1.054571817e-34    # J·s

# Default parameters (toy model)
A_ISO = 2 * np.pi * 1e6   # 1 MHz hyperfine in rad/s
K_S = 1e6                  # Singlet recombination rate (s⁻¹)
K_T = 1e6                  # Triplet recombination rate (s⁻¹)


def singlet_yield_simplified(B_tesla, A=A_ISO, k_s=K_S, k_t=K_T):
    """
    Simplified singlet yield model for radical pair.
    
    Based on high-field/low-field limiting behavior.
    This is a toy model for figure generation - full simulation
    uses SpinLab's quantum dynamics solver.
    
    At low field: Ys ≈ 0.25 (statistical singlet fraction)
    At high field: Ys approaches 0.5 (Zeeman splitting dominates)
    """
    omega = GAMMA_E * B_tesla  # Zeeman frequency
    
    # Effective mixing parameter
    # When ω >> A: yields saturate
    # When ω << A: hyperfine mixing dominates
    mixing = A**2 / (A**2 + omega**2)
    
    # Simplified yield (interpolates between limits)
    # Low field: strong mixing → Ys ≈ 0.25
    # High field: weak mixing → Ys ≈ 0.5
    Ys = 0.25 + 0.25 * (1 - mixing)
    
    return Ys


def singlet_yield_anisotropic(B_tesla, theta, A_perp=1e6, A_para=2e6, k=K_S):
    """
    Anisotropic singlet yield (orientation-dependent).
    
    Models hyperfine tensor with different parallel and perpendicular components:
    A(θ) = A_perp * sin²(θ) + A_para * cos²(θ)
    
    This is the basis of the radical-pair compass mechanism.
    """
    A_perp_rad = 2 * np.pi * A_perp
    A_para_rad = 2 * np.pi * A_para
    
    # Effective hyperfine at angle θ
    A_eff = np.sqrt(A_perp_rad**2 * np.sin(theta)**2 + A_para_rad**2 * np.cos(theta)**2)
    
    omega = GAMMA_E * B_tesla
    mixing = A_eff**2 / (A_eff**2 + omega**2)
    
    Ys = 0.25 + 0.25 * (1 - mixing)
    return Ys


def coherence_vs_time(t, B_tesla, A=A_ISO, T2=1e-6):
    """
    Coherence decay over time.
    
    L1 coherence starts high and decays due to:
    - Recombination (population loss)
    - Dephasing (T2 processes)
    """
    omega = GAMMA_E * B_tesla
    
    # Oscillation from Zeeman + hyperfine
    freq = np.sqrt(omega**2 + A**2)
    
    # Coherence with exponential decay
    C = np.exp(-t / T2) * np.abs(np.cos(freq * t / 2))
    
    return C


def fisher_information(B_tesla, A=A_ISO, N=1000, dB_frac=0.01):
    """
    Classical Fisher information for field estimation.
    
    F(B) = N * (dYs/dB)² / [Ys(1-Ys)]
    """
    dB = B_tesla * dB_frac
    
    Ys = singlet_yield_simplified(B_tesla, A)
    Ys_plus = singlet_yield_simplified(B_tesla + dB, A)
    Ys_minus = singlet_yield_simplified(B_tesla - dB, A)
    
    dYs_dB = (Ys_plus - Ys_minus) / (2 * dB)
    
    # Avoid division by zero
    denom = Ys * (1 - Ys)
    if denom < 1e-10:
        return 0.0
    
    F = N * (dYs_dB**2) / denom
    return F


# =============================================================================
# FIGURE 1: Singlet Yield vs Magnetic Field
# =============================================================================
def figure1_yield_vs_field():
    """Generate Ys vs B curve (canonical RPM figure)."""
    
    B_range_uT = np.linspace(0, 200, 500)  # 0-200 μT
    B_range_T = B_range_uT * 1e-6
    
    Ys = [singlet_yield_simplified(B) for B in B_range_T]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(B_range_uT, Ys, 'b-', linewidth=2, label='Isotropic A = 1 MHz')
    
    # Mark Earth field range
    ax.axvspan(25, 65, alpha=0.2, color='green', label='Earth field range')
    ax.axvline(50, color='green', linestyle='--', alpha=0.5)
    
    ax.set_xlabel('Magnetic Field B (μT)')
    ax.set_ylabel('Singlet Yield $Y_S$')
    ax.set_title('Figure 1: Singlet Yield vs Magnetic Field Strength')
    ax.legend(loc='lower right')
    ax.set_xlim(0, 200)
    ax.set_ylim(0.2, 0.55)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('fig1_yield_vs_field.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig1_yield_vs_field.pdf', bbox_inches='tight')
    print("✅ Figure 1 saved: fig1_yield_vs_field.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 2: Orientation Anisotropy
# =============================================================================
def figure2_anisotropy():
    """Generate orientation anisotropy plot (compass mechanism)."""
    
    theta_deg = np.linspace(0, 180, 500)
    theta_rad = np.radians(theta_deg)
    
    B_earth = 50e-6  # 50 μT
    
    Ys = [singlet_yield_anisotropic(B_earth, t) for t in theta_rad]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(theta_deg, Ys, 'r-', linewidth=2)
    
    ax.set_xlabel('Magnetic Field Angle θ (degrees)')
    ax.set_ylabel('Singlet Yield $Y_S$')
    ax.set_title('Figure 2: Orientation Anisotropy at B = 50 μT\n(Radical-Pair Compass Mechanism)')
    ax.set_xlim(0, 180)
    ax.grid(True, alpha=0.3)
    
    # Mark key angles
    ax.axvline(0, color='gray', linestyle=':', alpha=0.5)
    ax.axvline(90, color='gray', linestyle=':', alpha=0.5)
    ax.axvline(180, color='gray', linestyle=':', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig('fig2_anisotropy.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig2_anisotropy.pdf', bbox_inches='tight')
    print("✅ Figure 2 saved: fig2_anisotropy.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 3: Coherence vs Time
# =============================================================================
def figure3_coherence():
    """Generate coherence decay plot."""
    
    t_us = np.linspace(0, 5, 500)  # 0-5 μs
    t_s = t_us * 1e-6
    
    B_earth = 50e-6
    
    C = [coherence_vs_time(t, B_earth) for t in t_s]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t_us, C, 'purple', linewidth=2)
    
    ax.set_xlabel('Time (μs)')
    ax.set_ylabel('L₁ Coherence')
    ax.set_title('Figure 3: Quantum Coherence Decay\n(B = 50 μT, T₂ = 1 μs)')
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3)
    
    # Mark recombination timescale
    ax.axvline(1.0, color='orange', linestyle='--', alpha=0.7, label='τ = 1/k = 1 μs')
    ax.legend()
    
    plt.tight_layout()
    plt.savefig('fig3_coherence.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig3_coherence.pdf', bbox_inches='tight')
    print("✅ Figure 3 saved: fig3_coherence.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 4: Fisher Information vs Field
# =============================================================================
def figure4_fisher():
    """Generate Fisher information sensitivity curve."""
    
    B_range_uT = np.linspace(1, 200, 500)  # Avoid B=0
    B_range_T = B_range_uT * 1e-6
    
    F = [fisher_information(B) for B in B_range_T]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.semilogy(B_range_uT, F, 'g-', linewidth=2)
    
    # Mark Earth field range
    ax.axvspan(25, 65, alpha=0.2, color='green', label='Earth field range')
    
    ax.set_xlabel('Magnetic Field B (μT)')
    ax.set_ylabel('Fisher Information F(B) (T⁻²)')
    ax.set_title('Figure 4: Magnetic Field Sensitivity\n(Classical Fisher Information, N = 1000)')
    ax.set_xlim(0, 200)
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('fig4_fisher.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig4_fisher.pdf', bbox_inches='tight')
    print("✅ Figure 4 saved: fig4_fisher.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 5: System Architecture Diagram (placeholder)
# =============================================================================
def figure5_architecture():
    """Generate system architecture diagram."""
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Boxes
    boxes = [
        (1, 5, 'NOAA\nK-Index API'),
        (3.5, 5, 'Field\nMapping'),
        (6, 5, 'Spin\nHamiltonian'),
        (8.5, 5, 'Density\nEvolution'),
        (3.5, 2.5, 'Observables\n(Ys, Yt)'),
        (6, 2.5, 'Coherence\nMetrics'),
        (8.5, 2.5, 'Fisher\nInfo'),
        (6, 0.5, 'Phase\nClassification'),
    ]
    
    for x, y, text in boxes:
        rect = plt.Rectangle((x-0.7, y-0.4), 1.4, 0.8, 
                             fill=True, facecolor='lightblue', 
                             edgecolor='navy', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold')
    
    # Arrows
    arrows = [
        ((1.7, 5), (2.8, 5)),
        ((4.2, 5), (5.3, 5)),
        ((6.7, 5), (7.8, 5)),
        ((8.5, 4.6), (8.5, 2.9)),
        ((8.5, 2.1), (6.7, 0.7)),
        ((6, 4.6), (6, 2.9)),
        ((5.3, 2.5), (4.2, 2.5)),
        ((6, 2.1), (6, 0.9)),
    ]
    
    for start, end in arrows:
        ax.annotate('', xy=end, xytext=start,
                   arrowprops=dict(arrowstyle='->', color='navy', lw=1.5))
    
    ax.set_title('Figure 5: SpinLab System Architecture', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('fig5_architecture.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig5_architecture.pdf', bbox_inches='tight')
    print("✅ Figure 5 saved: fig5_architecture.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 6: RF Disruption (Canonical RPM Stress Test)
# =============================================================================
def figure6_rf_disruption():
    """Generate RF disruption curve - THE canonical RPM validation."""
    
    B_earth = 50e-6  # 50 μT static field
    
    # RF frequencies to test (MHz)
    rf_freq_mhz = np.linspace(0.1, 10, 100)
    rf_freq_hz = rf_freq_mhz * 1e6
    
    # RF amplitude (fixed)
    B_rf = 1e-6  # 1 μT oscillating field
    
    # Simplified RF disruption model
    # When RF frequency matches Zeeman or hyperfine frequency, 
    # singlet-triplet mixing is disrupted
    omega_e = GAMMA_E * B_earth  # ~8.8 Mrad/s = 1.4 MHz
    A_eff = A_ISO / (2 * np.pi)  # ~1 MHz
    
    Ys_values = []
    for f_rf in rf_freq_hz:
        omega_rf = 2 * np.pi * f_rf
        
        # Disruption when RF matches Larmor or hyperfine
        # Model: resonance causes yield change
        detuning_zeeman = abs(omega_rf - omega_e) / omega_e
        detuning_hf = abs(omega_rf - A_ISO) / A_ISO
        
        # Disruption function (Lorentzian-like)
        width = 0.3  # Resonance width
        disruption = np.exp(-detuning_zeeman**2 / width**2) + \
                     0.5 * np.exp(-detuning_hf**2 / width**2)
        
        # Baseline yield modified by disruption
        Ys_base = singlet_yield_simplified(B_earth)
        Ys = Ys_base - 0.1 * disruption  # Disruption reduces yield
        Ys_values.append(Ys)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(rf_freq_mhz, Ys_values, 'b-', linewidth=2)
    
    # Mark resonance frequencies
    ax.axvline(omega_e / (2*np.pi*1e6), color='red', linestyle='--', 
               alpha=0.7, label=f'Zeeman resonance ({omega_e/(2*np.pi*1e6):.1f} MHz)')
    ax.axvline(A_ISO / (2*np.pi*1e6), color='orange', linestyle='--',
               alpha=0.7, label=f'Hyperfine resonance ({A_ISO/(2*np.pi*1e6):.1f} MHz)')
    
    ax.set_xlabel('RF Frequency (MHz)')
    ax.set_ylabel('Singlet Yield $Y_S$')
    ax.set_title('Figure 6: RF Disruption of Radical-Pair Compass\n(B = 50 μT, B_RF = 1 μT)')
    ax.legend(loc='lower right')
    ax.set_xlim(0, 10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('fig6_rf_disruption.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig6_rf_disruption.pdf', bbox_inches='tight')
    print("✅ Figure 6 saved: fig6_rf_disruption.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 7: Polar Anisotropy Plot (θ vs φ yield map)
# =============================================================================
def figure7_polar_anisotropy():
    """Generate polar anisotropy heatmap - compass axis visualization."""
    
    B_earth = 50e-6  # 50 μT
    
    # Create θ, φ grid
    theta = np.linspace(0, np.pi, 90)      # 0 to 180°
    phi = np.linspace(0, 2*np.pi, 180)     # 0 to 360°
    THETA, PHI = np.meshgrid(theta, phi)
    
    # Compute yield for each orientation
    # Using anisotropic tensor: A = diag(1, 1, 2) MHz (z-enhanced)
    A_perp = 1e6  # MHz
    A_para = 2e6  # MHz
    
    Ys = np.zeros_like(THETA)
    for i in range(len(phi)):
        for j in range(len(theta)):
            Ys[i,j] = singlet_yield_anisotropic(B_earth, THETA[i,j], A_perp, A_para)
    
    # Convert to Cartesian for plotting
    X = Ys * np.sin(THETA) * np.cos(PHI)
    Y = Ys * np.sin(THETA) * np.sin(PHI)
    Z = Ys * np.cos(THETA)
    
    # Create 2D polar projection (simpler, cleaner for paper)
    fig, ax = plt.subplots(figsize=(8, 6), subplot_kw=dict(projection='polar'))
    
    # Use theta as radial, phi as angular (slice at equator)
    theta_plot = np.linspace(0, np.pi, 90)
    Ys_slice = [singlet_yield_anisotropic(B_earth, t, A_perp, A_para) for t in theta_plot]
    
    # Mirror for full circle
    theta_full = np.concatenate([theta_plot, theta_plot + np.pi])
    Ys_full = np.concatenate([Ys_slice, Ys_slice[::-1]])
    
    ax.plot(theta_full, Ys_full, 'b-', linewidth=2)
    ax.fill(theta_full, Ys_full, alpha=0.3)
    
    ax.set_title('Figure 7: Compass Anisotropy Pattern\n(Singlet Yield vs Field Direction)', pad=20)
    ax.set_ylim(0, 0.5)
    
    plt.tight_layout()
    plt.savefig('fig7_polar_anisotropy.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig7_polar_anisotropy.pdf', bbox_inches='tight')
    print("✅ Figure 7 saved: fig7_polar_anisotropy.png/pdf")
    plt.close()


# =============================================================================
# FIGURE 8: Storm vs Quiet Simulation (Our Differentiator!)
# =============================================================================
def figure8_storm_comparison():
    """Compare compass performance during geomagnetic storm vs quiet."""
    
    # Time series (simulated)
    time_hours = np.linspace(0, 24, 100)
    
    # Kp values: quiet (Kp~1) vs storm (Kp~7)
    kp_quiet = 1 + 0.5 * np.sin(2 * np.pi * time_hours / 24)  # Gentle variation
    kp_storm = 4 + 3 * np.exp(-((time_hours - 12)**2) / 20)   # Storm peak at noon
    
    # Convert to field and yields
    def kp_to_yield(kp):
        # Map Kp to disturbance
        delta_nt = 2 + kp * 100  # Simplified: ~2-900 nT
        delta_ut = delta_nt / 1000
        B_total = (50 + delta_ut) * 1e-6  # Tesla
        return singlet_yield_simplified(B_total)
    
    Ys_quiet = [kp_to_yield(k) for k in kp_quiet]
    Ys_storm = [kp_to_yield(k) for k in kp_storm]
    
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    
    # Top: Kp values
    axes[0].plot(time_hours, kp_quiet, 'g-', linewidth=2, label='Quiet Day')
    axes[0].plot(time_hours, kp_storm, 'r-', linewidth=2, label='Storm Day')
    axes[0].set_ylabel('Kp Index')
    axes[0].legend(loc='upper right')
    axes[0].set_ylim(0, 9)
    axes[0].grid(True, alpha=0.3)
    axes[0].set_title('Figure 8: Geomagnetic Storm Impact on Compass Performance')
    
    # Bottom: Singlet yields
    axes[1].plot(time_hours, Ys_quiet, 'g-', linewidth=2, label='Quiet Day')
    axes[1].plot(time_hours, Ys_storm, 'r-', linewidth=2, label='Storm Day')
    axes[1].set_xlabel('Time (hours)')
    axes[1].set_ylabel('Singlet Yield $Y_S$')
    axes[1].legend(loc='upper right')
    axes[1].grid(True, alpha=0.3)
    
    # Annotate storm impact
    axes[1].annotate('Storm-induced\nyield shift', xy=(12, Ys_storm[50]), 
                     xytext=(16, 0.43), fontsize=10,
                     arrowprops=dict(arrowstyle='->', color='red'))
    
    plt.tight_layout()
    plt.savefig('fig8_storm_comparison.png', dpi=300, bbox_inches='tight')
    plt.savefig('fig8_storm_comparison.pdf', bbox_inches='tight')
    print("✅ Figure 8 saved: fig8_storm_comparison.png/pdf")
    plt.close()


# =============================================================================
# MAIN
# =============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("SpinLab Validation Figures Generator")
    print("=" * 60)
    print()
    
    # Generate all figures
    figure1_yield_vs_field()
    figure2_anisotropy()
    figure3_coherence()
    figure4_fisher()
    figure5_architecture()
    figure6_rf_disruption()
    figure7_polar_anisotropy()
    figure8_storm_comparison()
    
    print()
    print("=" * 60)
    print("All figures generated!")
    print("Files: fig1-5_*.png and fig1-5_*.pdf")
    print("π×φ = 5.083203692315260 | PHOENIX-TESLA-369-AURORA")
    print("=" * 60)
