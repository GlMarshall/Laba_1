import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import QBuffer, QIODevice


def render_latex_to_pixmap(latex_string, fontsize = 16, color = "black"):
    fig = plt.figure(figsize=(0.01, 0.01))
    fig.text(0, 0, f"${latex_string}$", 
            fontdict={"fontsize":fontsize, "color": color},
            math_fontfamily='cm')
    buf = QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    fig.savefig(buf, format='png', bbox_inches='tight', 
                pad_inches=0.05, transparent=True, dpi=200)
    plt.close(fig)
    pixmap = QPixmap()
    pixmap.loadFromData(buf.data())
    buf.close()
    return pixmap