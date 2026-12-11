import pytest

from gaussian_analyzer.tddft import extract_excited_states, extract_tddft_state_one


def test_extract_excited_states(tmp_path):
    log_file = tmp_path / "tddft.log"
    log_file.write_text(
        "Excited State   1:      Singlet-A      3.9561 eV  313.40 nm  f=0.0014  <S**2>=0.000\n"
        "Excited State   2:      Singlet-A      3.9687 eV  312.41 nm  f=1.0207  <S**2>=0.000\n"
    )

    states = extract_excited_states(log_file)

    assert len(states) == 2
    assert states[0].index == 1
    assert states[0].energy_ev == pytest.approx(3.9561)
    assert states[1].oscillator_strength == pytest.approx(1.0207)
    assert extract_tddft_state_one(log_file) == pytest.approx((3.9561, 313.40, 0.0014))
