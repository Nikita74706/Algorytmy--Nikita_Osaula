import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from tkinter import messagebox

from src.data_service import get_layer


def classify():
    data = get_layer()
    if data is None:
            messagebox.showwarning(
                "Brak warstwy",
                "Najpierw wczytaj warstwę rastrową."
            )
            return
    layer, profile = data
    
    red = layer[0]
    green = layer[1]
    blue = layer[2]


    conditions = [
    (red > green) & (red > blue),
    (green > red) & (green > blue),
    (blue > red) & (blue > green)
]
    classification_rgb = np.select(conditions, [0, 1, 2])
    cmap = ListedColormap(["red", "green", "blue"])

    plt.imshow(classification_rgb, cmap=cmap, vmin=0, vmax=2)
    plt.axis("off")
    plt.show()