"""Command-line interface for gaussian-log-analyzer."""

import argparse
from pathlib import Path

from gaussian_analyzer.calculator import calculate_hole_from_files
from gaussian_analyzer.orbitals import calculate_gap, extract_homo_lumo
from gaussian_analyzer.tddft import extract_excited_states
from gaussian_analyzer.uvvis import save_uvvis_plot, simulate_uvvis_spectrum


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gaussian-analyzer",
        description="Extract electronic properties from Gaussian output files.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    homo_lumo = commands.add_parser("homo-lumo", help="Extract HOMO, LUMO, and gap.")
    homo_lumo.add_argument("log_file", type=Path)

    hole_reorganization = commands.add_parser(
        "hole-reorg", help="Calculate hole reorganization energy."
    )
    hole_reorganization.add_argument("neutral_at_neutral", type=Path)
    hole_reorganization.add_argument("cation_at_cation", type=Path)
    hole_reorganization.add_argument("cation_at_neutral", type=Path)
    hole_reorganization.add_argument("neutral_at_cation", type=Path)

    tddft = commands.add_parser("tddft", help="List TD-DFT excited states.")
    tddft.add_argument("log_file", type=Path)

    uvvis = commands.add_parser("uvvis", help="Save a broadened UV-Vis spectrum.")
    uvvis.add_argument("log_file", type=Path)
    uvvis.add_argument("--output", type=Path, default=Path("uvvis_spectrum.png"))
    uvvis.add_argument("--fwhm", type=float, default=30.0, help="Peak FWHM in nm.")
    uvvis.add_argument("--min-wavelength", type=float, default=200.0)
    uvvis.add_argument("--max-wavelength", type=float, default=800.0)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""

    arguments = _build_parser().parse_args(argv)

    if arguments.command == "homo-lumo":
        homo_ev, lumo_ev = extract_homo_lumo(arguments.log_file)
        gap_ev = calculate_gap(homo_ev, lumo_ev)
        print(f"HOMO: {homo_ev:.4f} eV")
        print(f"LUMO: {lumo_ev:.4f} eV")
        print(f"Gap:  {gap_ev:.4f} eV")

    elif arguments.command == "hole-reorg":
        lambda_hartree, lambda_ev = calculate_hole_from_files(
            arguments.neutral_at_neutral,
            arguments.cation_at_cation,
            arguments.cation_at_neutral,
            arguments.neutral_at_cation,
        )
        print(f"Hole reorganization energy: {lambda_hartree:.8f} Ha")
        print(f"Hole reorganization energy: {lambda_ev:.4f} eV")

    elif arguments.command == "tddft":
        for state in extract_excited_states(arguments.log_file):
            print(
                f"S{state.index:<3} {state.label:<10} "
                f"{state.energy_ev:>8.4f} eV  {state.wavelength_nm:>8.2f} nm  "
                f"f={state.oscillator_strength:.4f}"
            )

    elif arguments.command == "uvvis":
        states = extract_excited_states(arguments.log_file)
        wavelengths, intensity = simulate_uvvis_spectrum(
            states,
            minimum_wavelength_nm=arguments.min_wavelength,
            maximum_wavelength_nm=arguments.max_wavelength,
            fwhm_nm=arguments.fwhm,
        )
        output = save_uvvis_plot(wavelengths, intensity, arguments.output)
        print(f"Saved spectrum from {len(states)} states to {output}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
