import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from engine import Engine
from validator import verify_constraints

class PolarizationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Minimizador de Polarización - Proyecto ADA II")
        self.root.geometry("1100x750")
        self.root.resizable(True, True)

        self.n = tk.StringVar()
        self.m = tk.StringVar()
        self.p = tk.StringVar()
        self.v = tk.StringVar()
        self.ce = tk.StringVar()
        self.ct = tk.StringVar()
        self.maxM = tk.StringVar()   # <-- nuevo

        self.engine = Engine(model_path="Proyecto.mzn", dzn_path="DatosProyecto.dzn")

        self.create_widgets()

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        input_frame = ttk.LabelFrame(main_frame, text="Datos de entrada", padding="10")
        input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)

        load_frame = ttk.Frame(input_frame)
        load_frame.grid(row=0, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=5)
        ttk.Button(load_frame, text="Cargar archivo .mpl / .pca", command=self.load_pca).pack(side=tk.LEFT, padx=5)
        ttk.Button(load_frame, text="Cargar ejemplo del proyecto", command=self.load_example).pack(side=tk.LEFT, padx=5)

        row = 1
        ttk.Label(input_frame, text="n (número de personas):").grid(row=row, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.n, width=10).grid(row=row, column=1, padx=5, pady=2)
        ttk.Label(input_frame, text="m (número de opiniones):").grid(row=row, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.m, width=10).grid(row=row, column=3, padx=5, pady=2)

        row += 1
        ttk.Label(input_frame, text="p (distribución inicial, separado por comas):").grid(row=row, column=0, columnspan=4, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.p, width=60).grid(row=row+1, column=0, columnspan=4, padx=5, pady=2)

        row += 2
        ttk.Label(input_frame, text="v (valores de opiniones, separado por comas):").grid(row=row, column=0, columnspan=4, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.v, width=60).grid(row=row+1, column=0, columnspan=4, padx=5, pady=2)

        row += 2
        ttk.Label(input_frame, text="ce (costos extra, separado por comas):").grid(row=row, column=0, columnspan=4, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.ce, width=60).grid(row=row+1, column=0, columnspan=4, padx=5, pady=2)

        row += 2
        ttk.Label(input_frame, text="ct (costo total máximo):").grid(row=row, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.ct, width=20).grid(row=row+1, column=0, padx=5, pady=2)
        ttk.Label(input_frame, text="maxM (máx. movimientos permitidos):").grid(row=row, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(input_frame, textvariable=self.maxM, width=20).grid(row=row+1, column=2, padx=5, pady=2)

        row += 2
        ttk.Label(input_frame, text="Matriz de costos c (fila por fila, separada por comas):").grid(row=row, column=0, columnspan=4, sticky=tk.W, padx=5, pady=2)
        self.c_text = tk.Text(input_frame, height=6, width=60)
        self.c_text.grid(row=row+1, column=0, columnspan=4, padx=5, pady=5)
        ttk.Label(input_frame, text="Ejemplo: 0,2,4,5,7 en una línea, cada fila en una línea distinta").grid(row=row+2, column=0, columnspan=4, sticky=tk.W, padx=5)

        row += 3
        ttk.Button(input_frame, text="Ejecutar MiniZinc", command=self.run_model).grid(row=row, column=0, columnspan=4, pady=10)

        result_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        result_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        self.output_text = tk.Text(result_frame, wrap=tk.WORD, width=60, height=30)
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar.set)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(0, weight=1)
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)

    def load_pca(self):
        filepath = filedialog.askopenfilename(filetypes=[("Archivos MPL (*.mpl)", "*.mpl"), ("Archivos PCA (*.pca)", "*.pca"), ("Todos los archivos", "*.*")])
        if not filepath:
            return
        try:
            data = self.engine.load_data_from_pca(filepath)
            self.n.set(str(data['n']))
            self.m.set(str(data['m']))
            self.p.set(','.join(map(str, data['p'])))
            self.v.set(','.join(map(str, data['v'])))
            self.ce.set(','.join(map(str, data['ce'])))
            self.ct.set(str(data['ct']))
            self.maxM.set(str(data['maxM']))   # <-- nuevo
            self.c_text.delete(1.0, tk.END)
            self.c_text.insert(tk.END, "\n".join(','.join(map(str, row)) for row in data['c']))
            messagebox.showinfo("Éxito", "Archivo cargado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar el archivo:\n{e}")

    def load_example(self):
        example = {
            'n': 20,
            'm': 5,
            'p': [12, 4, 0, 4, 0],
            'v': [0.0, 0.25, 0.5, 0.75, 1.0],
            'ce': [1.0, 2.0, 1.0, 1.0, 3.0],
            'ct': 20.0,
            'maxM': 18,   # <-- nuevo, según el enunciado actualizado sección 2.4
            'c': [
                [0, 2, 4, 5, 7],
                [1, 0, 3, 4, 6],
                [3, 2, 0, 2, 4],
                [4, 2, 1, 0, 2],
                [8, 5, 3, 2, 0]
            ]
        }
        self.n.set(str(example['n']))
        self.m.set(str(example['m']))
        self.p.set(','.join(map(str, example['p'])))
        self.v.set(','.join(map(str, example['v'])))
        self.ce.set(','.join(map(str, example['ce'])))
        self.ct.set(str(example['ct']))
        self.maxM.set(str(example['maxM']))   # <-- nuevo
        self.c_text.delete(1.0, tk.END)
        self.c_text.insert(tk.END, "\n".join(','.join(map(str, row)) for row in example['c']))
        self.engine.set_data(**example)
        messagebox.showinfo("Éxito", "Datos de ejemplo cargados.")

    def get_data_from_gui(self):
        try:
            n = int(self.n.get())
            m = int(self.m.get())
            p = [int(x.strip()) for x in self.p.get().split(',')]
            v = [float(x.strip()) for x in self.v.get().split(',')]
            ce = [float(x.strip()) for x in self.ce.get().split(',')]
            ct = float(self.ct.get())
            maxM = int(self.maxM.get())   # <-- nuevo
            c_text = self.c_text.get(1.0, tk.END).strip()
            rows = [row.strip() for row in c_text.split('\n') if row.strip() != '']
            if len(rows) != m:
                raise ValueError(f"La matriz c debe tener {m} filas, se encontraron {len(rows)}.")
            c = []
            for row in rows:
                values = [float(x.strip()) for x in row.split(',')]
                if len(values) != m:
                    raise ValueError(f"Cada fila de c debe tener {m} elementos.")
                c.append(values)
            return {
                'n': n,
                'm': m,
                'p': p,
                'v': v,
                'ce': ce,
                'ct': ct,
                'maxM': maxM,
                'c': c
            }
        except Exception as e:
            raise ValueError(f"Error en los datos ingresados: {e}")

    def run_model(self):
        try:
            data = self.get_data_from_gui()
            self.engine.set_data(**data)
            self.engine.generate_dzn()
            stdout, stderr = self.engine.run_minizinc()
            if stderr:
                self.output_text.delete(1.0, tk.END)
                self.output_text.insert(tk.END, "ERROR al ejecutar MiniZinc:\n\n")
                self.output_text.insert(tk.END, stderr)
                return

            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(tk.END, "=== RESULTADOS ===\n\n")
            self.output_text.insert(tk.END, stdout)
            self.output_text.insert(tk.END, "\n\n=== VERIFICACIÓN DE RESTRICCIONES ===\n")
            verification = verify_constraints(stdout, data['n'], data['ct'], data['maxM'])
            if verification['q'] is not None:
                self.output_text.insert(tk.END, f"Distribución final: {verification['q']}\n")
            if verification['polarizacion'] is not None:
                self.output_text.insert(tk.END, f"Polarización: {verification['polarizacion']}\n")
            if verification['mediana_idx'] is not None:
                self.output_text.insert(tk.END, f"Mediana índice: {verification['mediana_idx']}\n")
            if verification['mediana_val'] is not None:
                self.output_text.insert(tk.END, f"Valor mediana: {verification['mediana_val']}\n")
            if verification['movimientos_totales'] is not None:
                self.output_text.insert(tk.END, f"Movimientos totales: {verification['movimientos_totales']}\n")
            if verification['costo_total'] is not None:
                self.output_text.insert(tk.END, f"Costo total: {verification['costo_total']}\n")
            for check_name, passed, msg in verification['checks']:
                status = "✅" if passed else "❌"
                self.output_text.insert(tk.END, f"{status} {check_name}: {msg}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = PolarizationApp(root)
    root.mainloop()