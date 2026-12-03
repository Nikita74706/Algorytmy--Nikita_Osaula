import rasterio
from src.data_service import set_layer
from tkinter import filedialog, messagebox

def load_data():
    data = load_raster()
    # Обновляем слой в памяти только если файл действительно был выбран и загружен
    if data is not None:
        set_layer(data)

def load_raster():
    path = filedialog.askopenfilename(
        title="Choose layer",
        filetypes=[
            ("GeoTIFF", "*.tif *.tiff"),
            ("All files", "*.*"),
        ]
    )
    if not path:
        return None

    try:
        with rasterio.open(path) as src:
            layer = src.read()
            profile = src.profile
            # Возвращаем и сам массив пикселей, и его метаданные (CRS, размеры)
            return (layer, profile)
            
    except Exception:
        messagebox.showwarning(
            "Loading error",
            "Failed to load the selected file.\n"
            "Ensure that it is a valid GIS file."
        )
        return None

    
    