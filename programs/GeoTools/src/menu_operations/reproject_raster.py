import numpy as np
from tkinter import messagebox, simpledialog
from rasterio.warp import Resampling, calculate_default_transform, reproject

from src.data_service import get_layer, set_layer


def reproject_raster():
    data = get_layer()

    if data is None:
        messagebox.showwarning(
            "Brak warstwy",
            "Najpierw wczytaj warstwę rastrową."
        )
        return

    layer, profile = data

    epsg_input = simpledialog.askstring(
        "Reprojekcja rastra",
        "Podaj kod EPSG (np. 2180 lub EPSG:2180):"
    )

    if not epsg_input:
        return

    epsg_clean = epsg_input.strip().upper()
    if epsg_clean.isdigit():
        dst_crs = f"EPSG:{epsg_clean}"
    elif epsg_clean.startswith("EPSG:") and epsg_clean[5:].isdigit():
        dst_crs = epsg_clean
    else:
        messagebox.showwarning(
            "Niepoprawny EPSG",
            "Wpisz poprawny kod EPSG, np. 2180 lub EPSG:2180."
        )
        return

    src_crs = profile.get("crs")
    if src_crs is None:
        messagebox.showwarning(
            "Brak układu współrzędnych",
            "Wczytany raster nie ma zdefiniowanego układu CRS."
        )
        return

    try:
        src_height = profile["height"]
        src_width = profile["width"]
        src_transform = profile["transform"]

        left = src_transform.c
        top = src_transform.f
        right = left + src_width * src_transform.a
        bottom = top + src_height * src_transform.e

        dst_transform, dst_width, dst_height = calculate_default_transform(
            src_crs,
            dst_crs,
            src_width,
            src_height,
            left=left,
            bottom=bottom,
            right=right,
            top=top,
        )

        new_profile = profile.copy()
        new_profile.update(
            crs=dst_crs,
            transform=dst_transform,
            width=dst_width,
            height=dst_height,
        )

        destination = np.empty(
            (layer.shape[0], dst_height, dst_width),
            dtype=layer.dtype,
        )

        for band_idx in range(layer.shape[0]):
            reproject(
                source=layer[band_idx],
                destination=destination[band_idx],
                src_transform=src_transform,
                src_crs=src_crs,
                dst_transform=dst_transform,
                dst_crs=dst_crs,
                resampling=Resampling.nearest,
            )

        set_layer((destination, new_profile))

        messagebox.showinfo(
            "Reprojekcja zakończona",
            f"Zmieniono układ współrzędnych na {dst_crs}."
        )

    except Exception as e:
        messagebox.showwarning(
            "Błąd reprojekcji",
            f"Nie udało się wykonać reprojekcji.\nSzczegóły: {e}"
        )
