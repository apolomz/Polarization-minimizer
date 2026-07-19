# engine.py
import subprocess
import os
from utils import parse_pca_file

class Engine:
    def __init__(self, model_path="Proyecto.mzn", dzn_path="DatosProyecto.dzn"):
        self.model_path = model_path
        self.dzn_path = dzn_path
        self.data = None

    def load_data_from_pca(self, filepath):
        self.data = parse_pca_file(filepath)
        return self.data

    def set_data(self, n, m, p, v, ce, ct, c, maxM):
        if len(c) != m:
            raise ValueError(f"La matriz c debe tener {m} filas, pero tiene {len(c)}.")
        for i, row in enumerate(c):
            if len(row) != m:
                raise ValueError(
                    f"La fila {i+1} de c debe tener {m} elementos, pero tiene {len(row)}.")
        self.data = {'n': n, 'm': m, 'p': p, 'v': v, 'ce': ce, 'ct': ct, 'c': c, 'maxM': maxM}

    def generate_dzn(self, data=None):
        if data is None:
            data = self.data
        if data is None:
            raise ValueError("No hay datos cargados. Use load_data_from_pca o set_data.")
        n, m, p, v, ce, ct, c, maxM = data['n'], data['m'], data['p'], data['v'], data['ce'], data['ct'], data['c'], data['maxM']

        with open(self.dzn_path, 'w') as f:
            f.write(f"n = {n};\n")
            f.write(f"m = {m};\n")
            f.write(f"p = {p};\n")
            f.write(f"v = {v};\n")
            f.write(f"ce = {ce};\n")
            f.write(f"ct = {ct};\n")
            f.write(f"maxM = {maxM};\n") 
            f.write("c = [|\n")
            for row in c:
                f.write("    " + ",".join(str(x) for x in row) + " |\n")
            f.write("|];\n")
        return self.dzn_path

    def run_minizinc(self, timeout=60):
        if not os.path.isfile(self.model_path):
            raise FileNotFoundError(f"No se encontró el modelo: {self.model_path}")
        if not os.path.isfile(self.dzn_path):
            raise FileNotFoundError(f"No se encontró el archivo .dzn: {self.dzn_path}. Ejecute generate_dzn primero.")
        command = ["minizinc", "--solver", "COIN-BC", self.model_path, self.dzn_path]
        result = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
        return result.stdout, result.stderr