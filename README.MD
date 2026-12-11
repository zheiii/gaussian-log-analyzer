# Gaussian Log Analyzer

A Python toolkit for extracting common electronic-structure properties from
Gaussian output files. It is designed for reproducible analysis of DFT and
TD-DFT calculations without committing large calculation outputs to Git.

## Features

- Final SCF energy extraction
- HOMO, LUMO, and HOMO-LUMO gap in eV
- Four-point hole reorganization energy in Hartree and eV
- TD-DFT excited-state extraction: state, symmetry label, energy, wavelength,
  and oscillator strength
- Gaussian-broadened UV-Vis spectrum generation
- Command-line interface, tests, and GitHub Actions CI

## Installation

Python 3.10 or newer is required.

```bash
git clone https://github.com/YOUR-USERNAME/gaussian-log-analyzer.git
cd gaussian-log-analyzer
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Command-line usage

### HOMO, LUMO, and gap

```powershell
gaussian-analyzer homo-lumo path\to\neutral.log
```

### Hole reorganization energy

The arguments must be supplied in this exact order:

```powershell
gaussian-analyzer hole-reorg `
  path\to\neutral_at_neutral.log `
  path\to\cation_at_cation.log `
  path\to\cation_at_neutral.log `
  path\to\neutral_at_cation.log
```

The four-point expression is:

```text
lambda_hole = [E+(Q0) - E+(Q+)] + [E0(Q+) - E0(Q0)]
```

### TD-DFT states

```powershell
gaussian-analyzer tddft path\to\tddft.log
```

### UV-Vis spectrum

```powershell
gaussian-analyzer uvvis path\to\tddft.log --output artifacts\uvvis.png
```

The spectrum represents each transition as a Gaussian peak weighted by its
oscillator strength. The default FWHM is 30 nm and can be adjusted with
`--fwhm`.

## Scientific notes

- Gaussian prints frontier-orbital eigenvalues in Hartree; this package reports
  HOMO and LUMO values in eV using `1 Ha = 27.211386 eV`.
- HOMO and LUMO orbital energies depend on the functional, basis set, geometry,
  and environment. Do not mix gas-phase and implicit-solvent values.
- TD-DFT lines are parsed directly from Gaussian `Excited State` output. A
  dense UV-Vis spectrum generally requires a calculation with many requested
  excited states.
- The package does not commit `.log`, `.out`, checkpoint, cube, or formatted
  checkpoint files. Keep these inputs in `data/` locally or elsewhere.

## Development

```powershell
pytest
ruff check .
```

## License

Released under the [MIT License](LICENSE).
