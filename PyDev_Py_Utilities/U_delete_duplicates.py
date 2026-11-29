import os
import sys
import shutil

def mover_archivos_con_duplicados(origen, destino, borrar_origen=True):
    # Recorrer recursivamente el directorio origen
    for ruta_actual, directorios, archivos in os.walk(origen):
        for archivo in archivos:
            ruta_archivo = os.path.join(ruta_actual, archivo)
            # Calcular la ruta de destino del archivo
            ruta_destino = os.path.join(destino, archivo)
            # Obtener solo el nombre del archivo
            nombre_archivo = os.path.basename(ruta_archivo)
            # Verificar si el archivo ya existe en el destino
            if os.path.exists(ruta_destino):
                print(f"Duplicado: {nombre_archivo}. Se omitió.")
                if borrar_origen:
                    try:
                        os.remove(ruta_archivo)
                        print(f"Archivo Eliminado: {nombre_archivo}")
                    except PermissionError as e:
                        print(f"Error al eliminar {nombre_archivo}: {e}")
                    except FileNotFoundError as e:
                        print(f"Error al encontrar {nombre_archivo}: {e}")
            else:
                # Mover el archivo al destino
                shutil.move(ruta_archivo, destino)
                print(f"Archivo movido: {nombre_archivo} -> {ruta_destino}")
                # Eliminar el archivo del origen si se especifica
                if borrar_origen:
                    try:
                        os.remove(ruta_archivo)
                        print(f"Archivo original eliminado: {nombre_archivo}")
                    except PermissionError as e:
                        print(f"Error al eliminar {nombre_archivo}: {e}")
                    except FileNotFoundError as e:
                        print(f"Error al encontrar {nombre_archivo}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Uso: python U_delete_duplicates.py <carpeta_origen> <carpeta_destino>")
    carpeta_origen, carpeta_destino = sys.argv[1], sys.argv[2]

    # Establece True para borrar los archivos originales después de moverlos
    mover_archivos_con_duplicados(carpeta_origen, carpeta_destino, borrar_origen=True)
