"""

The style of the Matplotlib plots in this book. It is based on the xkcd style of Matplotlib.

To use another font, put its files into the fonts folder, change the three constants
and run the notebooks again.

"""

import matplotlib.pyplot as plt
from matplotlib import font_manager

FONT_NAME = "Comic Neue"
REGULAR_FILE = "fonts/ComicNeue-Regular.ttf"
BOLD_FILE = "fonts/ComicNeue-Bold.ttf"

def use_xkcd_style():
    """
    Make all the plots after this call look hand-drawn.

    Input:
        None

    Return:
        None
    """
    for font_file in (REGULAR_FILE, BOLD_FILE):
        font_manager.fontManager.addfont(font_file)

    plt.rcParams.update({
        "figure.dpi": 150,
        "figure.facecolor": "white",
        "font.size": 11,
        "font.weight": "bold",
        "axes.labelweight": "bold",
        "figure.labelweight": "bold",
        "axes.linewidth": 1.5,
        # the second font is only for signs that the first one does not have
        "font.family": [FONT_NAME, "DejaVu Sans"],
        # the powers of ten on a logarithmic axis
        "mathtext.fontset": "custom",
        "mathtext.rm": FONT_NAME + ":bold",
        # size, length and randomness of the waves in the lines
        "path.sketch": (1, 100, 2)
    })
