"""Utilities for reading energies from Gaussian output files."""

from pathlib import Path


def extract_last_scf_energy(file_path: str | Path) -> float:
    """Return the final SCF energy in Hartree from a Gaussian log file."""
    energies = []

    with Path(file_path).open(encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            if "SCF Done:" not in line:
                continue

            try:
                energy_text = line.split("=", maxsplit=1)[1].split()[0]
                energies.append(float(energy_text))
            except (IndexError, ValueError) as error:
                raise ValueError(
                    f"Could not parse an SCF energy in {file_path}: {line.strip()}"
                ) from error

    if not energies:
        raise ValueError(f"No 'SCF Done:' line found in {file_path}")

    return energies[-1]