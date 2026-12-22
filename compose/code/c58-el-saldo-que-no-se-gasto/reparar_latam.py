#!/usr/bin/env python3
"""c58 — repara DOS bloques regionales LATAM mal archivados en intel/market.md.

Defecto medido al abrir el pass 58:
  * LATAM del cycle 55 vivia DENTRO de `### Global`.
  * LATAM del cycle 57 vivia bajo `## Players globales`, FUERA del ancla
    `## Opportunities by region`.
Ambos se reubican dentro de `### LATAM` en ORDEN DE CYCLE ASCENDENTE, que es la
convencion medida en las otras tres regiones (c53 < c55 < c56 < c57).

Invariante: NINGUNA linea se pierde ni se duplica. Se verifica por multiset.
"""
import sys, collections

PATH = "/home/user/gaming-kb/intel/market.md"

def find_exact(lines, heading, start=0):
    """Ancla EXACTA. Un `in` casa subcadenas en los titulares de las otras tres
    regiones y el primer intento de este script se comio las cuatro: por eso la
    comparacion es de igualdad y no de pertenencia."""
    for i in range(start, len(lines)):
        if lines[i].strip() == heading:
            return i
    raise SystemExit(f"NO ENCONTRADO (exacto): {heading}")

def find_sub(lines, needle, start=0):
    for i in range(start, len(lines)):
        if lines[i].startswith("### ") and needle in lines[i]:
            return i
    raise SystemExit(f"NO ENCONTRADO: {needle}")

def main():
    orig = open(PATH, encoding="utf-8").read().split("\n")
    before = collections.Counter(orig)

    # 1-indexed en el analisis -> 0-indexed aqui
    c57_s, c57_e = 9453 - 1, 9492 - 1      # inclusive
    c55_s, c55_e = 7181 - 1, 7222 - 1
    assert "LATAM (added 2026-12-19, cycle 57)" in orig[c57_s], orig[c57_s][:90]
    assert "LATAM (added 2026-12-17, cycle 55)" in orig[c55_s], orig[c55_s][:90]

    blk57 = orig[c57_s:c57_e + 1]
    blk55 = orig[c55_s:c55_e + 1]

    # quitar de abajo hacia arriba
    rest = orig[:c57_s] + orig[c57_e + 1:]
    rest = rest[:c55_s] + rest[c55_e + 1:]

    # insertar: c57 antes de '### Global', c55 antes del LATAM del c56
    g = find_exact(rest, "### Global")
    rest = rest[:g] + blk57 + rest[g:]
    lat0 = find_exact(rest, "### LATAM")
    c56 = find_sub(rest, "LATAM (added 2026-12-17, cycle 56)", lat0)
    rest = rest[:c56] + blk55 + rest[c56:]

    after = collections.Counter(rest)
    if before != after:
        d = (before - after) + (after - before)
        raise SystemExit(f"ABORTADO: el multiset de lineas cambio: {list(d)[:3]}")

    # el orden dentro de LATAM debe ser ascendente por cycle
    lat = find_exact(rest, "### LATAM")
    end = find_exact(rest, "### Global", lat)
    seq = [int(l.split("cycle ")[1].split(")")[0])
           for l in rest[lat:end] if "(added" in l and "cycle " in l]
    if seq != sorted(seq):
        raise SystemExit(f"ABORTADO: orden no ascendente en LATAM: {seq}")

    open(PATH, "w", encoding="utf-8").write("\n".join(rest))
    print(f"OK  lineas {len(orig)} -> {len(rest)} (iguales: {len(orig)==len(rest)})")
    print(f"OK  orden de cycles dentro de ### LATAM: {seq}")

if __name__ == "__main__":
    main()
