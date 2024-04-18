'''
Created on 18-04-2024

@author: s.arevalo.munoz
'''

import json

def cargar_parametros(ruta_archivo):
    with open(ruta_archivo) as f:
        parametros = json.load(f)
    return parametros

# Ruta del archivo de parámetros
ruta_parametros = "C:/Zpython/test/parametros/config.json"

# Cargar los parámetros
parametros = cargar_parametros(ruta_parametros)

# Ejemplo de uso de los parámetros
ruta_capturas = parametros["ruta_capturas"]
archivo_salida = parametros["archivo_salida"]
extension_imagen = parametros["extension_imagen"]
tiempo_espera = parametros["tiempo_espera"]
campos_por_defecto = parametros["campos_por_defecto"]
otra_opcion = parametros["otra_opcion"]

# Mostrar las variables como log
print("Ruta de capturas:", ruta_capturas)
print("Archivo de salida:", archivo_salida)
print("Extensión de imagen:", extension_imagen)
print("Tiempo de espera:", tiempo_espera)
print("Campos por defecto:", campos_por_defecto)
print("Otra opción:", otra_opcion)