"""Synthetic grey-scale pictures of a round part with a hole."""

import numpy as np

SIZE = 64
DEFECTS = ("missing_hole", "scratch", "chipped_edge", "shifted_hole")


def make_part(seed, defect=None):
    """Return one 8-bit picture. The same seed always gives the same picture."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:SIZE, 0:SIZE]
    cx, cy = SIZE / 2 + rng.uniform(-2, 2, size=2)
    distance = np.hypot(x - cx, y - cy)

    image = np.full((SIZE, SIZE), 40.0)
    image[distance < 22] = 160

    if defect != "missing_hole":
        offset = 9 if defect == "shifted_hole" else 0
        image[np.hypot(x - cx - offset, y - cy) < 6] = 40
    if defect == "scratch":
        image[(np.abs((x - cx) - (y - cy) - 14) < 1) & (distance < 20)] = 230
    if defect == "chipped_edge":
        image[np.hypot(x - cx - 22, y - cy) < 7] = 40

    image += rng.normal(0, 4, size=image.shape)
    return np.clip(np.rint(image), 0, 255).astype(np.uint8)
