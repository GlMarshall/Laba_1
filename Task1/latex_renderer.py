import matplotlib
from typing import IO, cast
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import QBuffer, QIODevice


def render_latex_to_pixmap(latex_string: str, fontsize: int = 16, color: str = "black") -> QPixmap:
    fig: Figure = plt.figure(figsize=(0.01, 0.01))
    fig.text(0, 0, f"${latex_string}$", 
            fontdict={"fontsize":fontsize, "color": color},
            math_fontfamily='cm')
    
    buf: QBuffer = QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    fig.savefig(cast(IO, buf), format='png', bbox_inches='tight', 
                pad_inches=0.05, transparent=True, dpi=200)
    
    plt.close(fig)
    
    pixmap: QPixmap = QPixmap()
    pixmap.loadFromData(buf.data())
    buf.close()

    return pixmap