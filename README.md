# molmass-cli

A lightweight, **zero-dependency** Python CLI and library for calculating molar masses and elemental mass compositions from chemical formulas.

For a complete step-by-step walkthrough and troubleshooting tips, see [TUTORIAL.md](TUTORIAL.md).

## Features
- Supports nested parentheses and brackets: `Ca(OH)2`, `K3[Fe(CN)6]`
- Supports hydrates and adducts: `CuSO4*5H2O` or `CuSO4·5H2O`
- Outputs clean human-readable tables or structured `--json` for scripting pipelines
- Uses only the Python standard library (Python 3.9+)

## Quickstart

Clone the repository and run directly with Python:

```bash
git clone [https://github.com/](https://github.com/)<DEIN-GITHUB-USERNAME>/molmass-cli.git
cd molmass-cli
python3 molmass.py "CuSO4*5H2O"
```

### Example Output

```text
Formula:    CuSO4*5H2O
Molar Mass: 249.685 g/mol
Composition:
  Cu  x1   ->  25.45% (63.546 g/mol)
  S   x1   ->  12.84% (32.06 g/mol)
  O   x9   ->  57.67% (143.991 g/mol)
  H   x10  ->   4.04% (10.08 g/mol)
----------------------------------------
```

### JSON Mode & Multiple Formulas

```bash
python3 molmass.py H2O C6H12O6 --json
```

### Use as a Python Module

```python
from molmass import analyze_formula

result = analyze_formula("Ca(OH)2")
print(result["molar_mass_g_mol"])  # 74.0927
```

## License
MIT
