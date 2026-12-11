"""Frontier-orbital utilities for Gaussian output files."""

from pathlib import Path

from gaussian_analyzer.constants import HARTREE_TO_EV


def extract_homo_lumo(file_path: str | Path) -> tuple[float, float]:
    """Return HOMO and LUMO orbital energies in eV."""

    current_homo = None
    current_lumo = None
    last_pair = None

    with Path(file_path).open(encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            if "Alpha  occ. eigenvalues --" in line:
                values = line.split("--", maxsplit=1)[1].split()
                current_homo = float(values[-1])
                current_lumo = None

            elif "Alpha virt. eigenvalues --" in line and current_homo is not None:
                values = line.split("--", maxsplit=1)[1].split()

                if current_lumo is None:
                    current_lumo = float(values[0])
                    last_pair = (current_homo, current_lumo)

    if last_pair is None:
        raise ValueError(f"Could not find HOMO/LUMO values in {file_path}")

    homo_hartree, lumo_hartree = last_pair

    homo_ev = homo_hartree * HARTREE_TO_EV
    lumo_ev = lumo_hartree * HARTREE_TO_EV

    return homo_ev, lumo_ev


def calculate_gap(homo_ev: float, lumo_ev: float) -> float:
    """Return the HOMO-LUMO energy gap in eV."""

    return lumo_ev - homo_ev
