import numpy as np
import pytest

from model.inspection import edge_count, is_ok, sobel_edges
from model.parts import make_part

SEEDS = range(200)


def test_flat_image_has_no_edges():
    assert sobel_edges(np.full((8, 8), 200, dtype=np.uint8)).sum() == 0


def test_vertical_step_marks_the_two_columns_beside_it():
    image = np.zeros((5, 6), dtype=np.uint8)
    image[:, 3:] = 255
    expected = np.zeros((5, 6), dtype=np.uint8)
    expected[1:-1, 2:4] = 1
    assert np.array_equal(sobel_edges(image), expected)


def test_good_parts_are_ok():
    assert all(is_ok(edge_count(make_part(seed))) for seed in SEEDS)


@pytest.mark.parametrize("defect", ["missing_hole", "scratch", "chipped_edge", "shifted_hole"])
def test_defects_are_nok(defect):
    assert not any(is_ok(edge_count(make_part(seed, defect))) for seed in SEEDS)
