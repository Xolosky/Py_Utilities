import os
import pyautogui
import keyboard
from datetime import datetime

# Definición de los parámetros
ruta_base = r"C:\Zpython\test\capturas"
extension_imagen = ".png"
combinacion_teclas = ['ctrl', 'alt', 'shift', 'p']
MAX_CARACTERES_PREFIJO = 20


def captura_ventana_activa(prefijo):
    # Verifica si la ruta base de capturas existe, si no, la crea
    if not os.path.exists(ruta_base):
        os.makedirs(ruta_base)
    
    # Define la ruta de la carpeta para el prefijo
    ruta_carpeta = os.path.join(ruta_base, prefijo)
    
    # Verifica si la carpeta para el prefijo existe, si no, la crea
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
    
    # Obtiene la marca de tiempo
    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Captura la ventana activa
    ventana_activa = pyautogui.getActiveWindow()
    captura = pyautogui.screenshot(region=ventana_activa.box)
    
    # Guarda la captura de pantalla en la ruta especificada
    nombre_captura = f"{prefijo}_{marca_tiempo}{extension_imagen}"
    captura.save(os.path.join(ruta_carpeta, nombre_captura))
    
    print(f"Captura de pantalla de la ventana activa '{nombre_captura}' realizada y guardada en '{ruta_carpeta}'.")


# Solicita al usuario que ingrese el prefijo del nombre del archivo
while True:
    prefijo = input(f"Ingrese el prefijo del nombre del archivo de captura de pantalla (máximo {MAX_CARACTERES_PREFIJO} caracteres): ")

    # Validación del largo máximo del prefijo
    if len(prefijo) > MAX_CARACTERES_PREFIJO:
        print(f"¡El prefijo ingresado excede el máximo permitido de {MAX_CARACTERES_PREFIJO} caracteres!")
        print("Por favor, ingrese un prefijo válido.")
    else:
        break

# Inicia la escucha de teclas para capturar la ventana activa
combinacion = '+'.join(combinacion_teclas)
keyboard.add_hotkey(combinacion, lambda: captura_ventana_activa(prefijo))

print("Presione la combinación de teclas especificada para capturar la ventana activa.")
print("Para finalizar la tarea, presione Ctrl + Esc.")

# Espera hasta que el usuario presione Ctrl + Esc para salir del programa
keyboard.wait('ctrl+esc')

print("Tarea finalizada.")
