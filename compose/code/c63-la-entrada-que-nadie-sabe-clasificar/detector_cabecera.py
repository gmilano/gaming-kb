#!/usr/bin/env python3
"""c63 — DETECTOR DE CABECERA HUERFANA (la fila que se compila como entidad).

Por que existe. El encargo de la flota lo dice con un caso real: una fila
`| Nombre | Repo | Licencia |` se compilo como una entidad de KB LITERALMENTE
LLAMADA "nombre", mas de una vez y en varias industrias. Una cabecera de tabla
Markdown es segura SOLO si la sigue su fila separadora `| --- |`.

FALSO POSITIVO CONOCIDO, medido en este mismo pase y declarado para que nadie
"arregle" datos buenos:
  Esta KB usa tablas TRANSPUESTAS (clave en la primera columna):
      | Campo | Valor medido |
      |---|---|
      | Repo | https://github.com/FirstGearGames/FishNet |
      | Estrellas | 2.1k |
  Ahi `Repo` y `Licencia` son CLAVES legitimas, no cabeceras. El detector las
  marca, y marcarlas es correcto como AVISO y erroneo como VEREDICTO.
  => Por eso informa `AVISO`, nunca `ROTA`, cuando la fila esta DENTRO de una
     tabla que ya tiene separador mas arriba.

Uso: python3 -I detector_cabecera.py fichero.md [fichero.md ...]
"""
import re, sys

SEP = re.compile(r'^\|[\s:|-]+\|$')
SOSPECHOSA = re.compile(r'^\|\s*(#|Repo|Nombre|Name|Licencia|License|Description|'
                        r'Descripcion|TBD|TODO|ejemplo|example|placeholder)\s*\|', re.I)


def revisar(path):
    lineas = open(path, encoding='utf-8').read().split('\n')
    en_tabla_con_separador = False
    huerfanas, avisos = [], []
    for i, l in enumerate(lineas):
        if not l.startswith('|'):
            en_tabla_con_separador = False
            continue
        if SEP.match(l):
            en_tabla_con_separador = True
            continue
        if SOSPECHOSA.match(l):
            sigue_sep = i + 1 < len(lineas) and SEP.match(lineas[i + 1])
            if sigue_sep:
                continue                      # cabecera correcta
            if en_tabla_con_separador:
                avisos.append((i + 1, l))     # clave de tabla transpuesta
            else:
                huerfanas.append((i + 1, l))  # se compila como entidad
    return huerfanas, avisos


if __name__ == '__main__':
    total = 0
    for p in sys.argv[1:]:
        h, a = revisar(p)
        total += len(h)
        print(f"{p}: {len(h)} HUERFANAS, {len(a)} avisos (tabla transpuesta)")
        for n, l in h:
            print(f"   ROTA  L{n}: {l[:72]}")
    print()
    print("RESULTADO:", "ninguna cabecera se compila como entidad."
          if total == 0 else f"{total} FILAS SE COMPILARIAN COMO ENTIDAD.")
    sys.exit(0 if total == 0 else 1)
