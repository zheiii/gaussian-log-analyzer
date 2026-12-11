import numpy as np

from gaussian_analyzer.tddft import ExcitedState
from gaussian_analyzer.uvvis import simulate_uvvis_spectrum


def test_simulate_uvvis_spectrum_returns_intensity_grid():
    states = [
        ExcitedState(
            index=1,
            label="Singlet-A",
            energy_ev=3.9561,
            wavelength_nm=313.40,
            oscillator_strength=1.0207,
        )
    ]

    wavelengths, intensity = simulate_uvvis_spectrum(
        states,
        minimum_wavelength_nm=250,
        maximum_wavelength_nm=400,
        point_count=101,
    )

    assert len(wavelengths) == 101
    assert len(intensity) == 101
    assert np.all(intensity >= 0)
    assert wavelengths[np.argmax(intensity)] == 313.0
