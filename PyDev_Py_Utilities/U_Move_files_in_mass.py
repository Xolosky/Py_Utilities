import os
import shutil

def mover_archivos(origen, destino):
    # Comprobamos si la carpeta de destino existe, si no, la creamos
    if not os.path.exists(destino):
        os.makedirs(destino)

    # Obtenemos la lista de archivos en la carpeta de origen
    archivos = os.listdir(origen)

    # Iteramos sobre los archivos y los movemos al destino
    for archivo in archivos:
        origen_archivo = os.path.join(origen, archivo)
        destino_archivo = os.path.join(destino, archivo)
        # Verificar si el elemento es un archivo antes de moverlo
        if os.path.isfile(origen_archivo):
            shutil.move(origen_archivo, destino_archivo)
            print(f"Archivo {archivo} movido a {destino}")
        else:
            print(f"Elemento {archivo} no es un archivo, se omite.")

if __name__ == "__main__":
    carpeta_origen = r"C:\Users\s.arevalo.munoz\OneDrive - Accenture\Pictures\Screenshots"
    carpeta_destino = r"C:\Users\s.arevalo.munoz\OneDrive - Accenture\Pictures\Screenshots\OLD"

    mover_archivos(carpeta_origen, carpeta_destino)
