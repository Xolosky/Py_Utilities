'''
Created on 17-04-2024

@author: s.arevalo.munoz
'''
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import openpyxl
import os

# Definir el texto del encabezado y del pie de página
texto_encabezado = "SISTEM INTEGRATION TEST"
ruta_destino = r'C:\Zpython\Fiori'  
archivo_lectura = os.path.join(ruta_destino, 'test_case_fiori.xlsx')

# Verificar si la ruta de destino existe, y si no, crearla
if not os.path.exists(ruta_destino):
    os.makedirs(ruta_destino)

# Leer datos desde Excel
workbook = openpyxl.load_workbook(archivo_lectura)
sheet = workbook['Sheet1']

# Mostrar mensaje de inicio del proceso
print(f'Procesando casos de prueba desde el archivo Excel: {archivo_lectura}')
print(f'Los archivos de Word resultantes se guardarán en la ruta: {ruta_destino}')

# Contar el número total de casos de prueba
total_casos_prueba = sheet.max_row - 1  # Restamos 1 para excluir la fila de encabezados

print(f'Se encontraron {total_casos_prueba} casos de prueba en el archivo Excel.')

# Iterar sobre las filas del archivo Excel y crear un documento de Word para cada fila
for idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=1):
    # Obtener ID y nombre del caso de prueba
    id_caso = str(row[0])
    nombre_caso = str(row[1])
    ruta_carpeta_imagenes = os.path.join(ruta_destino, 'test_case', str(row[0]))  # Construir la ruta de la carpeta de imágenes

    # Verificar si la carpeta de imágenes existe. Si no existe, crearla.
    if not os.path.exists(ruta_carpeta_imagenes):
        os.makedirs(ruta_carpeta_imagenes)

    # Inicializar documento Word
    doc = Document()

    # Ajustar los márgenes del documento
    for section in doc.sections:
        section.left_margin = Pt(71.85)  # 2,54 cm en puntos (1 pulgada = 72 puntos)
        section.right_margin = Pt(71.85)
        section.top_margin = Pt(71.85)
        section.bottom_margin = Pt(71.85)

    # Agregar encabezado
    section = doc.sections[0]
    header = section.header
    paragraph = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    run = paragraph.add_run(texto_encabezado)
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(31, 73, 125)  # Color RGB (31, 73, 125)
    run.font.name = 'Calibri Light (Headings)'

    # Agregar pie de página con número de página
    footer = section.footer
    paragraph = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT  # Alinear a la derecha
    page_number = OxmlElement('w:fldSimple')
    page_number.set(qn('w:instr'), 'PAGE')
    paragraph._p.append(page_number)
    #-------------------------------
    # Crear tabla para los datos
    table = doc.add_table(rows=2, cols=4, style='Table Grid')  # Ajustar el número de columnas según la cantidad de columnas en el archivo Excel
    hdr_cells = table.rows[0].cells
    column_names = [cell.value for cell in sheet[1][:4]]  # Obtener los nombres de las columnas desde el archivo Excel

    # Agregar los nombres de las columnas como la primera fila de la tabla
    for idx, column_name in enumerate(column_names):
        hdr_cells[idx].text = column_name
        hdr_cells[idx].paragraphs[0].runs[0].bold = True  # Hacer que el texto esté en negrita

    # Agregar datos de la fila actual a la segunda fila de la tabla
    for col_idx, dato in enumerate(row[:4]):
        row_cells = table.rows[1].cells
        row_cells[col_idx].text = str(dato)
        
    # Agregar el texto "Test Steps" despues de la tabla
    paragraph = doc.add_paragraph("Positive: User with privileged access allowed to process manual journals.")
    run = paragraph.runs[0]
    run.bold = False
    run.font.color.rgb = RGBColor(0, 0, 0)  # Color verde
    run.font.name = 'Calibri'
    
        # Agregar el texto "TEST PASS" al final del documento en negrita y verde
    paragraph = doc.add_paragraph("FIORI TEST PASS")
    run = paragraph.runs[0]
    run.bold = True
    run.font.color.rgb = RGBColor(0, 176, 80)  # Color verde
    run.font.name = 'Calibri'
    
    # Agregar el texto "Test Steps" despues de la tabla
    paragraph = doc.add_paragraph("Negative: User without privileged access restricted from processing manual journals.")
    run = paragraph.runs[0]
    run.bold = False
    run.font.color.rgb = RGBColor(0, 0, 0)  # Color verde
    run.font.name = 'Calibri'
    
            
    # Agregar el texto "TEST PASS" al final del documento en negrita y verde
    paragraph = doc.add_paragraph("FIORI TEST PASS")
    run = paragraph.runs[0]
    run.bold = True
    run.font.color.rgb = RGBColor(0, 176, 80)  # Color verde
    run.font.name = 'Calibri'
    
        
#===============================================================================
# 
#     # Agregar imágenes al documento de Word
#     for filename in os.listdir(ruta_carpeta_imagenes):
#         if filename.endswith(('.png', '.jpg', '.jpeg', '.gif')):
#             ruta_imagen = os.path.join(ruta_carpeta_imagenes, filename)
#             doc.add_picture(ruta_imagen, width=Cm(14))
#===============================================================================

    # Agregar autor y comentario al documento Word
    doc.core_properties.author = os.getenv('DOC_AUTHOR', '')
    doc.core_properties.comments = 'JEO Project'
    
    # Guardar el documento Word con el nombre del caso de prueba
    nombre_archivo = f'{id_caso}_{nombre_caso}.docx'
    ruta_archivo = os.path.join(ruta_destino, nombre_archivo)
    doc.save(ruta_archivo)

    # Mostrar mensaje de éxito y detalles del caso de prueba en la consola
    print(f'Se ha creado el archivo {nombre_archivo} con éxito. '
          f'Procesado {idx}/{total_casos_prueba} casos de prueba.')

print('Todos los archivos han sido creados exitosamente.')
