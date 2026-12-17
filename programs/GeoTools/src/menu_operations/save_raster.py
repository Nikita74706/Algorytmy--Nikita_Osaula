import rasterio
from tkinter import filedialog, messagebox
from src.data_service import get_layer

def save_raster():
    data = get_layer()



    if data is None:
                messagebox.showwarning(
                    "Brak warstwy",
                    "Najpierw wczytaj warstwę rastrową."
                )
                return

    layer, profile = data

    path = filedialog.asksaveasfilename(
        title="Zapisz warstwę",
        defaultextension=".tif",
        filetypes=[
            ("GeoTIFF", "*.tif *.tiff")
        ]
    )

    if not path:
        return

    try:
        profile.update(
            dtype=layer.dtype,
            count=layer.shape[0],
            height=layer.shape[1],
            width=layer.shape[2]
        )

        with rasterio.open(path, "w", **profile) as dst:
            dst.write(layer)

        messagebox.showinfo(
            "Zapisano plik",
            "Warstwa została zapisana poprawnie."
        )

    except Exception as e:
        print(f"Error details: {e}")
        messagebox.showwarning(
            "Błąd zapisu",
            "Nie udało się zapisać warstwy."
        )

