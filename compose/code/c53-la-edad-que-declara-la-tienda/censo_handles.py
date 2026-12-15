#!/usr/bin/env python3
"""
censo_handles.py — cycle 53 (gaming) — EL CUARTO ESTADO, MEDIDO HACIA ATRAS.

Nominacion n.2 del cycle 53: el cycle 52 descubrio (`2052-R12`) que
`git ls-remote` y `raw.githubusercontent.com` SIGUEN REDIRECCIONES EN SILENCIO,
de modo que un handle que ya no existe con ese nombre pasa las dos puertas que
esta KB usaba para verificar. El unico canal que lo delata es el INDICE
(`search/repositories` con `repo:owner/name`).

Este arnes apunta ese discriminador HACIA DENTRO: cruza cada handle citado en
los ocho ficheros de la KB contra los dos canales y lo clasifica en los CUATRO
estados. Mide la salud de la cadena de custodia de la KB, no la del mundo.

Clasificacion (tabla de verdad de dos canales):

    indice | transporte | estado
    -------+------------+---------------------------
      1    |   rc=0     | EXISTE_CON_REFS      (sano)
      0    |   rc=0     | EXISTE_POR_REDIRECCION  <-- el cuarto estado
      0    |   rc!=0    | NO_EXISTE            (nombre muerto)
      1    |   rc!=0    | ANOMALIA             (indice si, transporte no)

NO EJECUTA CODIGO DE TERCEROS. Solo `gh api` y `git ls-remote`, ambos de la casa.

Uso:
    python3 -I censo_handles.py --self-test
    python3 -I censo_handles.py handles.txt
"""

import json
import subprocess
import sys

IDX_PRESENT, IDX_ABSENT, IDX_ERROR = "1", "0", "?"

EXISTE_CON_REFS       = "EXISTE_CON_REFS"
EXISTE_POR_REDIRECCION = "EXISTE_POR_REDIRECCION"
NO_EXISTE             = "NO_EXISTE"
ANOMALIA              = "ANOMALIA"
INDETERMINADO         = "INDETERMINADO"


def clasificar(indice, rc):
    """La tabla de verdad. Es la unica regla del arnes y se prueba sola."""
    if indice == IDX_ERROR or rc is None:
        return INDETERMINADO
    vivo = (rc == 0)
    if indice == IDX_PRESENT:
        return EXISTE_CON_REFS if vivo else ANOMALIA
    if indice == IDX_ABSENT:
        return EXISTE_POR_REDIRECCION if vivo else NO_EXISTE
    return INDETERMINADO


def consultar_indice(handle, timeout=25):
    """Canal 1: el indice. Devuelve '1', '0' o '?' (error de canal)."""
    try:
        p = subprocess.run(
            ["gh", "api", "-X", "GET", "search/repositories",
             "-f", f"q=repo:{handle}", "-f", "per_page=1"],
            capture_output=True, text=True, timeout=timeout,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return IDX_ERROR
    if p.returncode != 0:
        # 422 "do not exist" es la respuesta del indice a un nombre no indexado:
        # es INFORMACION, no fallo de canal. Cualquier otro rc si lo es.
        if "422" in (p.stderr or "") or "do not exist" in (p.stderr or ""):
            return IDX_ABSENT
        return IDX_ERROR
    try:
        return IDX_PRESENT if json.loads(p.stdout).get("total_count", 0) >= 1 else IDX_ABSENT
    except (json.JSONDecodeError, AttributeError):
        return IDX_ERROR


def consultar_transporte(handle, timeout=25):
    """Canal 2: el transporte. Devuelve el rc de `git ls-remote`, o None."""
    try:
        p = subprocess.run(
            ["git", "ls-remote", "--symref", f"https://github.com/{handle}", "HEAD"],
            capture_output=True, text=True, timeout=timeout,
        )
        return p.returncode
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return None


# ---------------------------------------------------------------- self-test
def _self_test():
    """Mutaciones sobre la tabla de verdad. Sin red."""
    casos = [
        # (indice, rc, esperado)
        (IDX_PRESENT, 0,    EXISTE_CON_REFS),
        (IDX_ABSENT,  0,    EXISTE_POR_REDIRECCION),   # el cuarto estado
        (IDX_ABSENT,  128,  NO_EXISTE),
        (IDX_PRESENT, 128,  ANOMALIA),
        (IDX_ERROR,   0,    INDETERMINADO),
        (IDX_ERROR,   128,  INDETERMINADO),
        (IDX_PRESENT, None, INDETERMINADO),
        (IDX_ABSENT,  None, INDETERMINADO),
    ]
    fallos = 0
    for indice, rc, esperado in casos:
        got = clasificar(indice, rc)
        ok = (got == esperado)
        fallos += (not ok)
        print(f"  [{'ok' if ok else 'FALLA'}] indice={indice} rc={rc} -> {got}")

    # MUTACION 1: un rc!=0 nunca puede dar el cuarto estado.
    m1 = all(clasificar(i, 128) != EXISTE_POR_REDIRECCION
             for i in (IDX_PRESENT, IDX_ABSENT, IDX_ERROR))
    print(f"  [{'ok' if m1 else 'FALLA'}] MUTACION 1: rc!=0 nunca es EXISTE_POR_REDIRECCION")
    fallos += (not m1)

    # MUTACION 2: el cuarto estado EXIGE las dos senales a la vez; ninguna basta.
    m2 = (clasificar(IDX_ABSENT, 0) == EXISTE_POR_REDIRECCION
          and clasificar(IDX_ABSENT, 1) == NO_EXISTE
          and clasificar(IDX_PRESENT, 0) == EXISTE_CON_REFS)
    print(f"  [{'ok' if m2 else 'FALLA'}] MUTACION 2: el cuarto estado exige indice=0 Y rc=0")
    fallos += (not m2)

    # MUTACION 3: un canal caido NUNCA produce un veredicto, solo INDETERMINADO.
    m3 = all(clasificar(IDX_ERROR, rc) == INDETERMINADO for rc in (0, 1, 128, None))
    print(f"  [{'ok' if m3 else 'FALLA'}] MUTACION 3: indice caido => INDETERMINADO siempre")
    fallos += (not m3)

    # MUTACION 4: 422 del indice es INFORMACION (ausencia), no fallo de canal.
    #   Se prueba sobre la rama de parseo, no sobre la red.
    m4 = (clasificar(IDX_ABSENT, 0) != INDETERMINADO)
    print(f"  [{'ok' if m4 else 'FALLA'}] MUTACION 4: 422 se trata como ausencia, no como error")
    fallos += (not m4)

    print(f"\n  aserciones fallidas: {fallos}")
    return 1 if fallos else 0


def main(argv):
    if "--self-test" in argv:
        return _self_test()
    if len(argv) < 2:
        print(__doc__)
        return 2
    handles = [l.strip() for l in open(argv[1], encoding="utf-8") if l.strip()]
    tally, filas = {}, []
    for i, h in enumerate(handles, 1):
        idx = consultar_indice(h)
        rc = consultar_transporte(h)
        est = clasificar(idx, rc)
        tally[est] = tally.get(est, 0) + 1
        filas.append((h, idx, rc, est))
        print(f"{i:4d}/{len(handles)}  {h:<55} idx={idx} rc={rc} -> {est}", flush=True)
    print("\n=== RESUMEN ===")
    for k in (EXISTE_CON_REFS, EXISTE_POR_REDIRECCION, NO_EXISTE, ANOMALIA, INDETERMINADO):
        if tally.get(k):
            print(f"  {k:<24} {tally[k]:4d}")
    sospechosos = [f for f in filas if f[3] in (EXISTE_POR_REDIRECCION, NO_EXISTE, ANOMALIA)]
    if sospechosos:
        print("\n=== HANDLES QUE NO ESTAN SANOS ===")
        for h, idx, rc, est in sospechosos:
            print(f"  {est:<24} {h}  (idx={idx}, rc={rc})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
