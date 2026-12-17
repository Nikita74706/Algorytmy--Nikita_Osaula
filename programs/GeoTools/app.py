import sys
import os
import pyproj
os.environ["PROJ_LIB"] = pyproj.datadir.get_data_dir()
os.environ["PROJ_DATA"] = pyproj.datadir.get_data_dir()
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.create_window import create_window
from src.create_menu_option import create_menu_option
from src.menu_operations.close_program import close_program
from src.menu_operations.load_data_and_remember_outcome import load_data_and_remember_outcome
from src.data_service import get_layer
from src.menu_operations.show_layer import show_layer
from src.menu_operations.show_layer_info import show_layer_info
from src.update_menu import update_menu
from src.menu_operations.save_data import save_data
from src.menu_operations.simple_operations import simple_operations
from src.menu_operations.set_crs import set_crs
from src.menu_operations.load_raster import load_data
from src.menu_operations.save_raster import save_raster
from src.menu_operations.show_raster_layer import show_raster_layer
from src.menu_operations.show_raster_layer_info import show_raster_layer_info
from src.menu_operations.reproject_raster import reproject_raster
from src.menu_operations.clasyfication_raster import classify

window, canvas = create_window()

create_menu_option(canvas, 350, 110, "Wczytaj warstwę", lambda: load_data_and_remember_outcome(), lambda: update_menu(canvas))
create_menu_option(canvas, 370, 110,"Wyświetl warstwę", lambda: show_layer())
create_menu_option(canvas, 390, 110,"Wyświetl informacje o warstwie", lambda: show_layer_info())
create_menu_option(canvas, 410, 110,"Zapisz warstwę", lambda: save_data())
create_menu_option(canvas, 430, 110,"Operacje",lambda: simple_operations())
create_menu_option(canvas, 450, 110,"Set crs", lambda: set_crs())
create_menu_option(canvas, 470, 110,"Zamknij program", lambda: close_program(window))
create_menu_option(canvas, 350, 510, "Wczytaj raster", lambda: load_data())
create_menu_option(canvas, 370, 510, "Zapisz raster", lambda: save_raster())
create_menu_option(canvas, 390, 510, "Wyświetl raster", lambda: show_raster_layer())
create_menu_option(canvas, 410, 510, "Wyświetl informacje o rasterze", lambda: show_raster_layer_info())
create_menu_option(canvas, 430, 510, "Reoprojekcja", lambda: reproject_raster())
create_menu_option(canvas, 450, 510, "Klasyfikacja", lambda: classify())


window.mainloop()
