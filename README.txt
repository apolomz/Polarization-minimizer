=== Proyecto de Minimización de Polarización (MinPol) ===
ADA II - Universidad del Valle

INTEGRANTES:
  - Felipe Garcia - 2343105
  - Jhoan Fernandez - 2222772

DESCRIPCIÓN DE ARCHIVOS:
- Proyecto.mzn          : Modelo en MiniZinc que resuelve el problema (incluye restricción de máximo de movimientos, maxM).
- ProyectoGUIFuentes/   : Contiene el código fuente de la interfaz gráfica.
    - gui.py            : Interfaz gráfica con Tkinter.
    - engine.py         : Lógica de generación de .dzn y ejecución de MiniZinc.
    - utils.py          : Utilidades para parsear archivos .pca y salidas.
    - validator.py      : Verificación de restricciones a partir de la salida.
- DatosProyecto/        : Archivos .pca de prueba (incluye el ejemplo del proyecto).
- MisInstancias/        : 5 instancias generadas para retar a otros proyectos.

FORMATO DE ENTRADA (.mpl / .pca):
  Línea 1: n
  Línea 2: m
  Línea 3: p (m enteros, separados por comas)
  Línea 4: v (m reales, separados por comas)
  Línea 5: ce (m reales, separados por comas)
  Líneas 6..(5+m): matriz c, una fila por línea
  Línea (6+m): ct (costo total máximo)
  Línea (7+m): maxM (máximo número de movimientos permitidos)

INSTRUCCIONES PARA EJECUTAR LA APLICACIÓN:
1. Asegurarse de tener instalado MiniZinc y que el comando "minizinc" esté en el PATH,
   y que el solver Gecode esté disponible (verificar con: minizinc --solvers).
2. IMPORTANTE: ejecutar el programa desde el directorio raíz del proyecto (donde está
   Proyecto.mzn), NO desde dentro de ProyectoGUIFuentes/, ya que engine.py usa rutas
   relativas ("Proyecto.mzn" y "DatosProyecto.dzn") que se resuelven respecto al
   directorio desde el que se lanza el comando.
3. Ejecutar desde terminal, parado en la raíz del proyecto:
     python ProyectoGUIFuentes/gui.py
4. En la interfaz:
   - Cargar un archivo .pca usando el botón "Cargar archivo .pca", o
   - Usar "Cargar ejemplo del proyecto" para probar con los datos del enunciado.
   - También se pueden ingresar datos manualmente (incluyendo maxM).
5. Hacer clic en "Ejecutar MiniZinc".
6. Los resultados y la verificación de restricciones aparecerán en el panel derecho.

VIDEO EXPLICATORIO:


FECHA DE ENTREGA: 22 de julio de 2026