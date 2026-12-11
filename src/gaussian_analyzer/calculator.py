"""High-level calculations based on Gaussian log files."""

from gaussian_analyzer.energy import extract_last_scf_energy
from gaussian_analyzer.reorganization import calculate_hole_reorganization_energy


def calculate_hole_from_files(
    neutral_at_neutral_file: str,
    cation_at_cation_file: str,
    cation_at_neutral_file: str,
    neutral_at_cation_file: str,
) -> tuple[float, float]:
    """Calculate hole reorganization energy from four Gaussian log files."""

    neutral_at_neutral = extract_last_scf_energy(neutral_at_neutral_file)
    cation_at_cation = extract_last_scf_energy(cation_at_cation_file)
    cation_at_neutral = extract_last_scf_energy(cation_at_neutral_file)
    neutral_at_cation = extract_last_scf_energy(neutral_at_cation_file)

    return calculate_hole_reorganization_energy(
        neutral_at_neutral=neutral_at_neutral,
        cation_at_cation=cation_at_cation,
        cation_at_neutral=cation_at_neutral,
        neutral_at_cation=neutral_at_cation,
    )
