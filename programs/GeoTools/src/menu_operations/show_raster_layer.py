import matplotlib.pyplot as plt
import rasterio
import numpy as np
from tkinter import messagebox, simpledialog

from src.data_service import get_layer

def show_raster_layer():
    data = get_layer()

    if data is None:
            messagebox.showwarning(
                "Brak warstwy",
                "Najpierw wczytaj warstwę rastrową."
            )
            return

    if data is None:
        return

    layer, _ = data

    rgb = np.moveaxis(layer[0:3], 0, -1)
    plt.imshow(rgb)
    plt.show()