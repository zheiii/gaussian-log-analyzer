"""Read electronic excited states from Gaussian TD-DFT output files."""

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ExcitedState:
    """One electronic excited state reported by Gaussian."""

    index: int
    label: str
    energy_ev: float
    wavelength_nm: float
    oscillator_strength: float


_NUMBER = r"[-+]?\d+(?:\.\d*)?(?:[Ee][-+]?\d+)?"
_EXCITED_STATE_PATTERN = re.compile(
    rf"Excited State\s+(?P<index>\d+):\s+"
    rf"(?P<label>\S+)\s+"
    rf"(?P<energy>{_NUMBER})\s+eV\s+"
    rf"(?P<wavelength>{_NUMBER})\s+nm\s+"
    rf"f=(?P<oscillator_strength>{_NUMBER})"
)


def extract_excited_states(file_path: str | Path) -> list[ExcitedState]:
    """Return all electronic excited states printed by Gaussian TD-DFT."""

    excited_states = []

    with Path(file_path).open(encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            match = _EXCITED_STATE_PATTERN.search(line)
            if match is None:
                continue

            excited_states.append(
                ExcitedState(
                    index=int(match["index"]),
                    label=match["label"],
                    energy_ev=float(match["energy"]),
                    wavelength_nm=float(match["wavelength"]),
                    oscillator_strength=float(match["oscillator_strength"]),
                )
            )

    if not excited_states:
        raise ValueError(f"No TD-DFT excited states found in {file_path}")

    return excited_states


def extract_tddft_state_one(file_path: str | Path) -> tuple[float, float, float]:
    """Return S1 energy (eV), wavelength (nm), and oscillator strength."""

    for excited_state in extract_excited_states(file_path):
        if excited_state.index == 1:
            return (
                excited_state.energy_ev,
                excited_state.wavelength_nm,
                excited_state.oscillator_strength,
            )

    raise ValueError(f"Could not find Excited State 1 in {file_path}")
