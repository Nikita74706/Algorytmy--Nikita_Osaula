import rasterio
from src.data_service import get_layer
from tkinter import messagebox

def show_raster_layer_info():
    data = get_layer()

    if data is None:
            messagebox.showwarning(
                "Brak warstwy",
                "Najpierw wczytaj warstwę rastrową."
            )
            return

    if data is None:
        return

    _, profile = data

    nodata = profile.get("nodata")
    crs = profile.get("crs")
    transform = profile.get("transform")

    bounds = rasterio.transform.array_bounds(profile["height"], profile["width"], transform)
    res = (transform.a, -transform.e)
    info = (
        f"1. NoData: {nodata}\n"
        f"2. Crs: {crs}\n"
        f"3 Bounds: {bounds}\n"
        f"4. Res: {res}"
            )
    messagebox.showinfo(
        "Informacje o warstwie",
        info
        )
