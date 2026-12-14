# Tutorial: Working with `molmass-cli`

This step-by-step guide shows how to use `molmass-cli` in the terminal and inside Python scripts—from simple formulas to coordination compounds, hydrates, and JSON output.

## Prerequisites

- Python **3.9 or higher** installed (or a GitHub Codespace / online Python environment).
- The repository files (`molmass.py`, `pyproject.toml`, `README.md`, `LICENSE`) in your current working directory.

Check your Python version in the terminal:

```bash
python3 --version
```

---

## Step 1: Calculate a Simple Formula

Start with a basic formula such as water (`H2O`) or glucose (`C6H12O6`):

```bash
python3 molmass.py H2O
```

You get:
- Total molar mass in `g/mol`
- Atom count per element
- Mass percentage and mass contribution of each element

---

## Step 2: Check Multiple Formulas at Once

Pass several formulas separated by spaces to inspect them in one run:

```bash
python3 molmass.py H2O NaCl C6H12O6
```

---

## Step 3: Handle Brackets, Coordination Complexes, and Hydrates

`molmass-cli` supports nested parentheses/brackets (`(...)`, `[...]`) as well as hydrate/adduct notation (`*`, `·`, `.`).

Always wrap formulas with parentheses, brackets, or `*` in **quotation marks** (`"..."`) so your shell does not interpret special characters:

```bash
python3 molmass.py "Ca(OH)2" "K4[Fe(CN)6]*3H2O" "[Co(NH3)6]Cl3"
```

Tip: Pay special attention to formulas where groups repeat inside hydrates or salts, such as `"Ca(H2PO4)2*H2O"` or `"(NH4)2Fe(SO4)2*6H2O"`, and verify the atom counts against your stoichiometric calculation.

---

## Step 4: Export Structured Output with `--json`

If you want to process results in another script, log them, or inspect fields cleanly, add the `--json` flag:

```bash
python3 molmass.py "CuSO4*5H2O" --json
```

For multiple formulas, `--json` returns a JSON list of result objects:

```bash
python3 molmass.py H2O C9H8O4 --json
```

---

## Step 5: Use `molmass.py` Inside Your Own Python Code

You can import `analyze_formula` (or `parse_formula`) directly in a Python script or interactive session:

```python
from molmass import analyze_formula, parse_formula

counts = parse_formula("CuSO4*5H2O")
print("Atom counts:", counts)

data = analyze_formula("CuSO4*5H2O")
print("Molar mass (g/mol):", data["molar_mass_g_mol"])
print("Copper mass %:", data["elements"]["Cu"]["mass_percent"])
```

---

## Step 6: Optional — Install as a Global `molmass` Command

If you want to run `molmass` directly without typing `python3 molmass.py` every time, install the project in editable mode from inside the repository folder:

```bash
pip install -e .
molmass "C8H10N4O2"
```

---

## Common Pitfalls & Troubleshooting

1. **Running commands inside an AI chat box instead of the terminal:** Type shell commands into the `bash` terminal, not into a chat panel.
2. **Wrong folder:** If you see `No such file or directory`, check where you are with `pwd` and `ls`, and switch into the `molmass-cli` folder (`cd molmass-cli`).
3. **Unquoted special characters:** Always quote formulas containing `*`, `(`, `)`, `[`, or `]` in `bash` (e.g. `"[Fe(CO)5]"`).
4. **Unsupported fractional hydrates:** Currently, hydrate multipliers in this version expect whole numbers (such as `*3H2O` or `*6H2O`), not decimals like `*0.5H2O`.
