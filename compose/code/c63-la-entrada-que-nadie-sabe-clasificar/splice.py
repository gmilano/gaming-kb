#!/usr/bin/env python3
"""Antepone un bloque JUSTO DESPUES del frontmatter y refresca `updated:`.

Las convenciones de `gaming` se MIDIERON en codigo antes de escribir (el commit
del cycle 62 fue +1.154 lineas y CERO borrados): LOS OCHO FICHEROS ANTEPONEN.
Este script no borra NUNCA: inserta y deja la historia debajo.

Uso: splice.py <fichero.md> <bloque.md> <YYYY-MM-DD>
     splice.py <fichero.md> <bloque.md> <fecha> --bajo '### LATAM'
         -> antepone el bloque bajo ese encabezado (market.md, por region)
"""
import sys

def main():
    destino, bloque, fecha = sys.argv[1], sys.argv[2], sys.argv[3]
    bajo = None
    if "--bajo" in sys.argv:
        bajo = sys.argv[sys.argv.index("--bajo") + 1]

    texto = open(destino, encoding="utf-8").read()
    nuevo = open(bloque, encoding="utf-8").read().rstrip("\n") + "\n"
    lineas = texto.split("\n")

    # refresca `updated:` dentro del frontmatter, sin tocar nada mas
    for i, l in enumerate(lineas[:8]):
        if l.startswith("updated:"):
            lineas[i] = f"updated: {fecha}"
            break

    if bajo:
        try:
            idx = next(i for i, l in enumerate(lineas) if l.strip() == bajo.strip())
        except StopIteration:
            sys.exit(f"ERROR: no existe el ancla {bajo!r} en {destino} — NO se escribe nada")
        corte = idx + 1
    else:
        # fin del frontmatter: el segundo '---'
        marcas = [i for i, l in enumerate(lineas) if l.strip() == "---"]
        if len(marcas) < 2:
            sys.exit(f"ERROR: {destino} no tiene frontmatter YAML — NO se escribe nada")
        corte = marcas[1] + 1

    salida = "\n".join(lineas[:corte]) + "\n\n" + nuevo + "\n" + "\n".join(lineas[corte:])
    open(destino, "w", encoding="utf-8").write(salida)
    print(f"  ok  {destino}: +{len(nuevo.splitlines())} lineas"
          + (f" bajo {bajo!r}" if bajo else " tras el frontmatter"))

if __name__ == "__main__":
    main()
