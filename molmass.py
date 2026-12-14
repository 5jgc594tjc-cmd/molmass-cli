#!/usr/bin/env python3
"""
molmass: Zero-dependency molar mass & elemental composition calculator.
Supports nested parentheses and hydrate/adduct dot notation (e.g. CuSO4*5H2O).
"""

from __future__ import annotations
import argparse
import json
import re
import sys
from collections import defaultdict
from typing import Dict

# Standard atomic weights (IUPAC, g/mol)
ATOMIC_WEIGHTS: Dict[str, float] = {
    "H": 1.008, "He": 4.0026,
    "Li": 6.94, "Be": 9.0122, "B": 10.81, "C": 12.011, "N": 14.007, "O": 15.999, "F": 18.998, "Ne": 20.180,
    "Na": 22.990, "Mg": 24.305, "Al": 26.982, "Si": 28.085, "P": 30.974, "S": 32.06, "Cl": 35.45, "Ar": 39.948,
    "K": 39.098, "Ca": 40.078, "Sc": 44.956, "Ti": 47.867, "V": 50.942, "Cr": 51.996, "Mn": 54.938, "Fe": 55.845,
    "Co": 58.933, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Ga": 69.723, "Ge": 72.630, "As": 74.922, "Se": 78.971,
    "Br": 79.904, "Kr": 83.798,
    "Rb": 85.468, "Sr": 87.62, "Y": 88.906, "Zr": 91.224, "Nb": 92.906, "Mo": 95.95, "Ru": 101.07, "Rh": 102.91,
    "Pd": 106.42, "Ag": 107.87, "Cd": 112.41, "In": 114.82, "Sn": 118.71, "Sb": 121.76, "Te": 127.60, "I": 126.90,
    "Xe": 131.29,
    "Cs": 132.91, "Ba": 137.33, "La": 138.91, "Ce": 140.12, "Nd": 144.24, "Gd": 157.25, "Yb": 173.05,
    "Hf": 178.49, "Ta": 180.95, "W": 183.84, "Re": 186.21, "Os": 190.23, "Ir": 192.22, "Pt": 195.08, "Au": 196.97,
    "Hg": 200.59, "Tl": 204.38, "Pb": 207.2, "Bi": 208.98, "U": 238.03,
}

TOKEN_PATTERN = re.compile(r"([A-Z][a-z]?|\(|\)|\[|\]|\d+)")


def _parse_segment(segment: str) -> Dict[str, int]:
    tokens = TOKEN_PATTERN.findall(segment)
    if "".join(tokens) != segment:
        raise ValueError(f"Invalid syntax in formula segment: '{segment}'")

    stack: list[Dict[str, int]] = [defaultdict(int)]
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok in ("(", "["):
            stack.append(defaultdict(int))
            i += 1
        elif tok in (")", "]"):
            if len(stack) == 1:
                raise ValueError("Unmatched closing parenthesis.")
            group = stack.pop()
            mult = 1
            if i + 1 < len(tokens) and tokens[i + 1].isdigit():
                mult = int(tokens[i + 1])
                i += 1
            for el, count in group.items():
                stack[-1][el] += count * mult
            i += 1
        elif tok[0].isupper():
            if tok not in ATOMIC_WEIGHTS:
                raise ValueError(f"Unknown chemical element: '{tok}'")
            mult = 1
            if i + 1 < len(tokens) and tokens[i + 1].isdigit():
                mult = int(tokens[i + 1])
                i += 1
            stack[-1][tok] += mult
            i += 1
        else:
            raise ValueError(f"Unexpected token '{tok}' in formula.")

    if len(stack) != 1:
        raise ValueError("Unclosed parenthesis in formula.")
    return dict(stack[0])


def parse_formula(formula: str) -> Dict[str, int]:
    """Parse a chemical formula (including hydrates like CuSO4*5H2O) into atom counts."""
    cleaned = formula.strip().replace("·", "*").replace(".", "*")
    if not cleaned:
        raise ValueError("Formula cannot be empty.")

    total_counts: Dict[str, int] = defaultdict(int)
    for part in cleaned.split("*"):
        if not part:
            raise ValueError(f"Invalid adduct separator in '{formula}'")
        match = re.match(r"^(\d+)(.+)$", part)
        if match:
            coeff = int(match.group(1))
            sub_formula = match.group(2)
        else:
            coeff = 1
            sub_formula = part
        for el, count in _parse_segment(sub_formula).items():
            total_counts[el] += count * coeff

    return dict(total_counts)


def analyze_formula(formula: str) -> dict:
    """Return molar mass (g/mol) and elemental mass percentages."""
    counts = parse_formula(formula)
    molar_mass = sum(ATOMIC_WEIGHTS[el] * count for el, count in counts.items())

    composition = {}
    for el, count in counts.items():
        mass_contribution = ATOMIC_WEIGHTS[el] * count
        composition[el] = {
            "count": count,
            "atomic_weight": ATOMIC_WEIGHTS[el],
            "total_mass": round(mass_contribution, 4),
            "mass_percent": round((mass_contribution / molar_mass) * 100, 2),
        }

    return {
        "formula": formula.strip(),
        "molar_mass_g_mol": round(molar_mass, 4),
        "elements": composition,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate molar mass and elemental composition from chemical formulas."
    )
    parser.add_argument("formulas", nargs="+", help="One or more chemical formulas (e.g. H2O, Ca(OH)2, CuSO4*5H2O)")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    results = []
    for f in args.formulas:
        try:
            results.append(analyze_formula(f))
        except ValueError as exc:
            print(f"Error parsing '{f}': {exc}", file=sys.stderr)
            sys.exit(1)

    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
        return

    for res in results:
        print(f"Formula:    {res['formula']}")
        print(f"Molar Mass: {res['molar_mass_g_mol']} g/mol")
        print("Composition:")
        for el, info in res["elements"].items():
            print(f"  {el:<3} x{info['count']:<3} -> {info['mass_percent']:>6.2f}% ({info['total_mass']} g/mol)")
        print("-" * 40)


if __name__ == "__main__":
    main()
