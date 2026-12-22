#!/usr/bin/env python3
"""Antepone una seccion tras el frontmatter y refresca `updated:`.

Las OCHO paginas de esta KB ANTEPONEN (medido en codigo al abrir el pass 58,
no heredado de `enterprise`, que mezcla). Si algun dia una pasa a anadir al
final, este script NO es el sitio donde arreglarlo: hay que volver a medir.
"""
import sys

def splice(path, section_path, fecha):
    lines = open(path, encoding="utf-8").read().split("\n")
    assert lines[0] == "---", f"{path}: sin frontmatter"
    close = next(i for i in range(1, 8) if lines[i] == "---")
    for i in range(1, close):
        if lines[i].startswith("updated:"):
            lines[i] = f"updated: {fecha}"
            break
    else:
        raise SystemExit(f"{path}: sin campo updated")
    region = [l for l in lines[1:close] if l.startswith("region:")][0].split(":", 1)[1].strip()
    assert region in ("North America", "EMEA", "APAC", "LATAM", "Global"), \
        f"{path}: region fuera del vocabulario cerrado: {region!r}"
    new = open(section_path, encoding="utf-8").read().rstrip("\n").split("\n")
    out = lines[:close + 1] + [""] + new + lines[close + 1:]
    open(path, "w", encoding="utf-8").write("\n".join(out))
    return len(new)

if __name__ == "__main__":
    n = splice(sys.argv[1], sys.argv[2], sys.argv[3])
    print(f"  antepuesto en {sys.argv[1]}: +{n} lineas")
