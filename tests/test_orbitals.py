import pytest

from gaussian_analyzer.constants import HARTREE_TO_EV
from gaussian_analyzer.orbitals import calculate_gap, extract_homo_lumo


def test_extract_homo_lumo_returns_ev_and_gap(tmp_path):
    log_file = tmp_path / "orbitals.log"
    log_file.write_text(
        " Alpha  occ. eigenvalues --  -0.30000  -0.20000\n"
        " Alpha  occ. eigenvalues --  -0.14935\n"
        " Alpha virt. eigenvalues --  -0.00550   0.01000\n"
    )

    homo_ev, lumo_ev = extract_homo_lumo(log_file)

    assert homo_ev == pytest.approx(-0.14935 * HARTREE_TO_EV)
    assert lumo_ev == pytest.approx(-0.00550 * HARTREE_TO_EV)
    assert calculate_gap(homo_ev, lumo_ev) == pytest.approx(0.14385 * HARTREE_TO_EV)
