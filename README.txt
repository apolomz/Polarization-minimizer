=== Polarization Minimization Project (MinPol) ===
ADA II - Universidad del Valle
TEAM MEMBERS:
  - Felipe Garcia - 2343105
  - Jhoan Fernandez - 2222772
FILE DESCRIPTION:
- Proyecto.mzn          : MiniZinc model that solves the problem (includes the maximum-moves constraint, maxM).
- ProyectoGUIFuentes/   : Contains the graphical interface source code.
    - gui.py            : Graphical interface built with Tkinter.
    - engine.py         : Logic for generating .dzn files and running MiniZinc.
    - utils.py          : Utilities for parsing .pca files and outputs.
    - validator.py      : Constraint verification based on the output.
- DatosProyecto/        : Test .pca files (includes the project's example).
- MisInstancias/        : 5 instances generated to challenge other projects.
INPUT FORMAT (.mpl / .pca):
  Line 1: n
  Line 2: m
  Line 3: p (m integers, comma-separated)
  Line 4: v (m real numbers, comma-separated)
  Line 5: ce (m real numbers, comma-separated)
  Lines 6..(5+m): matrix c, one row per line
  Line (6+m): ct (maximum total cost)
  Line (7+m): maxM (maximum number of moves allowed)
INSTRUCTIONS TO RUN THE APPLICATION:
1. Make sure MiniZinc is installed and the "minizinc" command is available in the PATH,
   and that the Gecode solver is available (verify with: minizinc --solvers).
2. IMPORTANT: run the program from the project's root directory (where Proyecto.mzn
   is located), NOT from inside ProyectoGUIFuentes/, since engine.py uses relative
   paths ("Proyecto.mzn" and "DatosProyecto.dzn") that are resolved relative to the
   directory from which the command is launched.
3. Run from a terminal, positioned at the project root:
     python ProyectoGUIFuentes/gui.py
4. In the interface:
   - Load a .pca file using the "Load .pca file" button, or
   - Use "Load project example" to test with the data from the assignment statement.
   - Data can also be entered manually (including maxM).
5. Click "Run MiniZinc".
6. The results and constraint verification will appear in the right-hand panel.
EXPLANATORY VIDEO:
DUE DATE: July 22, 2026
