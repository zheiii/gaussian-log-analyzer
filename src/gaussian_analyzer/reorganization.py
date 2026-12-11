"""Reorganization-energy calculations."""

from gaussian_analyzer.constants import HARTREE_TO_EV


def calculate_hole_reorganization_energy(
    neutral_at_neutral: float,
    cation_at_cation: float,
    cation_at_neutral: float,
    neutral_at_cation: float,
) -> tuple[float, float]:
    """Calculate hole reorganization energy in Hartree and eV."""

    cation_relaxation = cation_at_neutral - cation_at_cation
    neutral_relaxation = neutral_at_cation - neutral_at_neutral

    lambda_hartree = cation_relaxation + neutral_relaxation
    lambda_ev = lambda_hartree * HARTREE_TO_EV

    return lambda_hartree, lambda_ev
