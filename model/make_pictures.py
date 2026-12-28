"""Draw the README picture: parts on top, detected edges below.

Usage: python -m model.make_pictures
"""

import numpy as np
from PIL import Image

from model.inspection import sobel_edges
from model.parts import DEFECTS, make_part

SCALE = 3
parts = [make_part(1, defect) for defect in (None, *DEFECTS)]
top = np.hstack([np.pad(part, 2) for part in parts])
bottom = np.hstack([np.pad(sobel_edges(part) * 255, 2) for part in parts])
picture = np.vstack([top, bottom]).astype(np.uint8)
picture = picture.repeat(SCALE, axis=0).repeat(SCALE, axis=1)
Image.fromarray(picture).save("docs/images/parts.png")
