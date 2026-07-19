# utils.py
import re

def parse_pca_file(filepath):
    """
    Lee un archivo .pca y devuelve un diccionario con los datos parseados.
    Formato esperado (actualizado):
        Línea 1: n
        Línea 2: m
        Línea 3: p (separado por comas)
        Línea 4: v (separado por comas)
        Línea 5: ce (separado por comas)
        Líneas 6..(5+m): matriz c, una fila por línea
        Línea (6+m): ct
        Línea (7+m): maxM
    """
    with open(filepath, 'r') as f:
        lines = [line.strip() for line in f if line.strip() != '']
    if len(lines) < 6:
        raise ValueError("El archivo .pca no tiene el formato esperado.")

    n = int(lines[0])
    m = int(lines[1])
    p = [int(x.strip()) for x in lines[2].split(',')]
    v = [float(x.strip()) for x in lines[3].split(',')]
    ce = [float(x.strip()) for x in lines[4].split(',')]
    c = []
    for i in range(m):
        row = [float(x.strip()) for x in lines[5 + i].split(',')]
        if len(row) != m:
            raise ValueError(f"Fila {i+1} de la matriz c debe tener {m} elementos.")
        c.append(row)
    ct = float(lines[5 + m])
    maxM = int(float(lines[6 + m]))

    return {'n': n, 'm': m, 'p': p, 'v': v, 'ce': ce, 'c': c, 'ct': ct, 'maxM': maxM}


def parse_minizinc_output(output_text):
    """
    Extrae valores clave de la salida de MiniZinc usando expresiones regulares.
    Retorna un diccionario con los datos encontrados.
    """
    result = {}
    q_match = re.search(r"Distribución final \(q\): \[(.*?)\]", output_text)
    if q_match:
        result['q'] = [int(x.strip()) for x in q_match.group(1).split(',')]

    pol_match = re.search(r"Polarización: (-?[\d.]+)", output_text)
    if pol_match:
        result['polarizacion'] = float(pol_match.group(1))

    med_idx_match = re.search(r"Mediana \(índice\): (\d+)", output_text)
    if med_idx_match:
        result['mediana_idx'] = int(med_idx_match.group(1))

    med_val_match = re.search(r"Valor de la mediana: ([\d.]+)", output_text)
    if med_val_match:
        result['mediana_val'] = float(med_val_match.group(1))

    mov_match = re.search(r"Movimientos totales: (\d+)", output_text)
    if mov_match:
        result['movimientos_totales'] = int(mov_match.group(1))

    costo_match = re.search(r"Costo total: (-?[\d.]+)", output_text)
    if costo_match:
        result['costo_total'] = float(costo_match.group(1))

    return result