#!/usr/bin/env python3
"""Inserta el bloque de cada region AL FINAL de su propio `###`, dentro del
ancla unica `## Opportunities by region`.

Convencion MEDIDA en gaming al abrir el pass 58: dentro de cada region las
entradas van en orden de cycle ASCENDENTE, asi que lo nuevo va al final del
bloque, justo antes del `### ` de la region siguiente. (Las OCHO paginas
anteponen a nivel de fichero; esto es otra cosa y por eso va aparte.)

Se procesa de abajo arriba para que los indices no se muevan.
"""
import collections

PATH = "/home/user/gaming-kb/intel/market.md"
BASE = "/tmp/claude-0/-home-user-globant-kb/d503f783-71ea-526a-b959-4de0322dddcb/scratchpad/reg"
# (region, region siguiente que marca el final de su bloque, fichero)
PLAN = [("### LATAM", "### Global", "latam.md"),
        ("### APAC", "### LATAM", "apac.md"),
        ("### EMEA", "### APAC", "emea.md"),
        ("### North America", "### EMEA", "na.md")]

def ventana(lines):
    """El fichero tiene DOS juegos de encabezados de region: el canonico y el del
    `## Opportunities by region - archivo historico (passes <= 24)`. Buscar en
    todo el fichero da 2 por region; hay que acotar al bloque canonico."""
    ini = [i for i, l in enumerate(lines)
           if l.strip() == "## Opportunities by region"]
    assert len(ini) == 1, f"ancla canonica: {len(ini)} veces"
    fin = [i for i, l in enumerate(lines)
           if l.startswith("## Opportunities by region") and i > ini[0]]
    return ini[0], (fin[0] if fin else len(lines))

def idx(lines, heading):
    lo, hi = ventana(lines)
    hits = [i for i, l in enumerate(lines) if l.strip() == heading and lo < i < hi]
    if len(hits) != 1:
        raise SystemExit(f"ANCLA AMBIGUA O AUSENTE EN BLOQUE CANONICO: "
                         f"{heading} -> {len(hits)} veces")
    return hits[0]

def main():
    lines = open(PATH, encoding="utf-8").read().split("\n")
    n0 = len(lines)
    added = 0
    for region, nxt, fn in PLAN:
        r, e = idx(lines, region), idx(lines, nxt)
        assert r < e, f"{region} no precede a {nxt}"
        blk = open(f"{BASE}/{fn}", encoding="utf-8").read().rstrip("\n").split("\n")
        lines = lines[:e] + blk + lines[e:]
        added += len(blk)
        print(f"  {region:20} +{len(blk)} lineas antes de {nxt}")
    # el ancla sigue siendo UNICA
    anchors = [l for l in lines if l.strip() == "## Opportunities by region"]
    assert len(anchors) == 1, f"anclas '## Opportunities by region': {len(anchors)}"
    # ninguna region perdida
    lo, hi = ventana(lines)
    for region, _, _ in PLAN:
        c = sum(1 for i, l in enumerate(lines) if l.strip() == region and lo < i < hi)
        assert c == 1, f"{region}: {c} en bloque canonico"
    open(PATH, "w", encoding="utf-8").write("\n".join(lines))
    print(f"OK  {n0} -> {len(lines)} lineas (+{added})")

if __name__ == "__main__":
    main()
