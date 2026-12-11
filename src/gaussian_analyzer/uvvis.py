"""Generate Gaussian-broadened UV-Vis spectra from TD-DFT states."""

from collections.abc import Sequence
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from gaussian_analyzer.tddft import ExcitedState


def simulate_uvvis_spectrum(
    excited_states: Sequence[ExcitedState],
    *,
    minimum_wavelength_nm: float = 200.0,
    maximum_wavelength_nm: float = 800.0,
    point_count: int = 2_000,
    fwhm_nm: float = 30.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Return a Gaussian-broadened wavelength/intensity spectrum.

    Each transition is represented by a Gaussian peak weighted by its oscillator
    strength. The FWHM is defined in wavelength space.
    """

    if not excited_states:
        raise ValueError("At least one excited state is required")
    if minimum_wavelength_nm >= maximum_wavelength_nm:
        raise ValueError("minimum_wavelength_nm must be smaller than maximum_wavelength_nm")
    if point_count < 2:
        raise ValueError("point_count must be at least 2")
    if fwhm_nm <= 0:
        raise ValueError("fwhm_nm must be positive")

    wavelength_nm = np.linspace(
        minimum_wavelength_nm, maximum_wavelength_nm, point_count
    )
    intensity = np.zeros_like(wavelength_nm)
    sigma_nm = fwhm_nm / (2 * np.sqrt(2 * np.log(2)))

    for excited_state in excited_states:
        peak = np.exp(
            -0.5 * ((wavelength_nm - excited_state.wavelength_nm) / sigma_nm) ** 2
        )
        intensity += excited_state.oscillator_strength * peak

    return wavelength_nm, intensity


def save_uvvis_plot(
    wavelength_nm: np.ndarray,
    intensity: np.ndarray,
    output_path: str | Path,
) -> Path:
    """Save a UV-Vis spectrum plot as a PNG, PDF, or SVG file."""

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    figure, axis = plt.subplots(figsize=(8, 4.5))
    axis.plot(wavelength_nm, intensity, color="#2563eb", linewidth=2)
    axis.set_xlabel("Wavelength (nm)")
    axis.set_ylabel("Relative absorbance")
    axis.set_title("Simulated UV-Vis Spectrum")
    axis.grid(alpha=0.25)
    figure.tight_layout()
    figure.savefig(output, dpi=300)
    plt.close(figure)

    return output
