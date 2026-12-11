import pytest

from gaussian_analyzer.reorganization import calculate_hole_reorganization_energy


def test_calculate_hole_reorganization_energy():
    lambda_hartree, lambda_ev = calculate_hole_reorganization_energy(
        neutral_at_neutral=-2818.27673790,
        cation_at_cation=-2818.09786551,
        cation_at_neutral=-2818.09195610,
        neutral_at_cation=-2818.27017743,
    )

    assert lambda_hartree == pytest.approx(0.01246988)
    assert lambda_ev == pytest.approx(0.3393227)
