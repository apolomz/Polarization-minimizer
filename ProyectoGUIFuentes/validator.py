# validator.py
from utils import parse_minizinc_output

def verify_constraints(output_text, expected_n, expected_ct=None, expected_maxM=None):
    parsed = parse_minizinc_output(output_text)
    result = {
        'q': parsed.get('q'),
        'polarizacion': parsed.get('polarizacion'),
        'mediana_idx': parsed.get('mediana_idx'),
        'mediana_val': parsed.get('mediana_val'),
        'movimientos_totales': parsed.get('movimientos_totales'),
        'costo_total': parsed.get('costo_total'),
        'checks': []
    }

    if parsed.get('q') is not None:
        q_sum = sum(parsed['q'])
        if q_sum == expected_n:
            result['checks'].append(("Suma de q", True, f"{q_sum} = {expected_n}"))
        else:
            result['checks'].append(("Suma de q", False, f"{q_sum} ≠ {expected_n}"))

        if all(x >= 0 for x in parsed['q']):
            result['checks'].append(("q >= 0", True, "Todos los valores son no negativos"))
        else:
            result['checks'].append(("q >= 0", False, "Hay valores negativos"))

    if parsed.get('polarizacion') is not None:
        if parsed['polarizacion'] >= 0:
            result['checks'].append(("Polarización >= 0", True, f"{parsed['polarizacion']} >= 0"))
        else:
            result['checks'].append(("Polarización >= 0", False, f"{parsed['polarizacion']} < 0"))

    if parsed.get('movimientos_totales') is not None and expected_maxM is not None:
        mt = parsed['movimientos_totales']
        if mt <= expected_maxM:
            result['checks'].append(("Movimientos <= maxM", True, f"{mt} <= {expected_maxM}"))
        else:
            result['checks'].append(("Movimientos <= maxM", False, f"{mt} > {expected_maxM}"))

    if parsed.get('costo_total') is not None and expected_ct is not None:
        ctot = parsed['costo_total']
        if ctot <= expected_ct + 1e-6:   # tolerancia para redondeo de floats
            result['checks'].append(("Costo total <= ct", True, f"{ctot} <= {expected_ct}"))
        else:
            result['checks'].append(("Costo total <= ct", False, f"{ctot} > {expected_ct}"))

    return result