from gaussian_analyzer.energy import extract_last_scf_energy


def test_extract_last_scf_energy_returns_final_value(tmp_path):
    log_file = tmp_path / "energy.log"
    log_file.write_text(
        "SCF Done:  E(RB3LYP) =  -10.00000000     A.U. after 1 cycles\n"
        "SCF Done:  E(RB3LYP) =  -10.25000000     A.U. after 1 cycles\n"
    )

    assert extract_last_scf_energy(log_file) == -10.25
