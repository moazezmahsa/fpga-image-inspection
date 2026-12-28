"""Reference model: the exact result the VHDL design must produce."""

import numpy as np

EDGE_THRESHOLD = 128

# Provisional limits, see decision D2 in docs/spec.md
EDGE_MIN = 430
EDGE_MAX = 452


def sobel_edges(image, threshold=EDGE_THRESHOLD):
    """Return an array of 0 and 1, the same size as the 8-bit input image."""
    p = image.astype(int)  # uint8 arithmetic would wrap around
    gx = (p[:-2, 2:] + 2 * p[1:-1, 2:] + p[2:, 2:]) - (
        p[:-2, :-2] + 2 * p[1:-1, :-2] + p[2:, :-2]
    )
    gy = (p[2:, :-2] + 2 * p[2:, 1:-1] + p[2:, 2:]) - (
        p[:-2, :-2] + 2 * p[:-2, 1:-1] + p[:-2, 2:]
    )
    edges = np.zeros(image.shape, dtype=np.uint8)  # the border stays 0
    edges[1:-1, 1:-1] = (np.abs(gx) + np.abs(gy)) > threshold
    return edges


def edge_count(image):
    return int(sobel_edges(image).sum())


def is_ok(count, edge_min=EDGE_MIN, edge_max=EDGE_MAX):
    return edge_min <= count <= edge_max
