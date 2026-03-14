import os

# makedirs no solo crea una carpeta sino crea todas las carpetas intermedias necesarias asegurandose que la ruta completa exista
#os.makedirs('C:\\delicious\\walnut\\waffles')

from pathlib import Path

Path('C:/delicious/walnut/waffles').mkdir()
# mkdir solo crea una carpeta, en este caso creara solo el directorio waffles, asi que debe existir las carpetas adyacentes sino generara un error FileNotFoundError
