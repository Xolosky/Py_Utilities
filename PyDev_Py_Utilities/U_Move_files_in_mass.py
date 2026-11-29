import os
import sys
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
    if len(sys.argv) != 3:
        raise SystemExit("Uso: python U_Move_files_in_mass.py <carpeta_origen> <carpeta_destino>")
    carpeta_origen, carpeta_destino = sys.argv[1], sys.argv[2]

    mover_archivos(carpeta_origen, carpeta_destino)
