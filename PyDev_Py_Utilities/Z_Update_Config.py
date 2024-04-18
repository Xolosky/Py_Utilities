import pandas as pd
import os

def eliminar_saltos_de_linea(texto):
    # Verificar si el valor es nulo
    if pd.isnull(texto):
        return texto
    # Si no es nulo, eliminar saltos de línea y retornar el texto modificado
    return str(texto).replace('\n', ' ')

def excel_a_txt(archivo_excel, carpeta_destino):
    # Leer el archivo Excel
    xls = pd.ExcelFile(archivo_excel)
    print("Archivo Excel cargado correctamente.")
    
    # Lista de hojas a incluir con sus respectivos rangos de columnas
    hojas_a_incluir = {
        'ZGFI_BF_JEO_DET': (1, 6),   # Columnas A:F
        'ZGFI_BF_JEO_RULE': (5, 25), # Columnas E:Y
        'ZGFI_BF_JEO_TCOD': (1, 13)  # Columnas A:M
    }
    
    # Iterar sobre cada hoja del archivo Excel
    for nombre_hoja, (columna_inicial, columna_final) in hojas_a_incluir.items():
        print(f"Leyendo hoja: {nombre_hoja}")
        # Leer la hoja del archivo Excel
        df = pd.read_excel(xls, nombre_hoja)
        
        # Aplicar función para eliminar saltos de línea en todas las celdas
        df = df.apply(lambda x: x.map(eliminar_saltos_de_linea) if x.dtype == "object" else x)
        
        # Seleccionar solo las columnas especificadas en el rango
        df = df.iloc[:, columna_inicial-1:columna_final]
        
        # Nombre del archivo de texto de salida
        nombre_archivo_txt = os.path.join(carpeta_destino, f"{nombre_hoja}.txt")
        
        # Guardar la hoja como archivo de texto con separador de tabulación
        df.to_csv(nombre_archivo_txt, sep='\t', index=False)
        print(f"Guardando como archivo de texto: {nombre_archivo_txt}")

if __name__ == "__main__":
    archivo_excel = r"C:\Users\s.arevalo.munoz\OneDrive - Accenture\Anglo American\Journal Control Remediarion\JEO\SIT\JEO_BACKUP_QP8_Custom Configurations Tables.xlsx"
    carpeta_destino = r"C:\Zpython\Load_Config"
    
    print("Iniciando proceso de conversión de Excel a TXT...")
    excel_a_txt(archivo_excel, carpeta_destino)
    print("Proceso completado.")
