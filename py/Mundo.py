import os

archivo = "archivo.txt"

# Verifica si el archivo existe antes de borrarlo
if os.path.exists(archivo):
    os.remove(archivo)
    print(f"El archivo {archivo} ha sido eliminado.")
else:
    print(f"El archivo {archivo} no existe.")

#programa para borrar archivos desde python
