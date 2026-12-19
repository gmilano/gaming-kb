#!/usr/bin/env python3
"""
sonda_nombre_y_licencia.py -- cycle 57 (gaming) -- EL DEBER PEGADO AL PLASTICO.

QUE PROBLEMA RESUELVE
---------------------
Dos defectos medidos en el cycle 57, los dos del INSTRUMENTO y no del corpus:

(1) MUDANZA DE NOMBRE INVISIBLE. `snipe/snipe-it` (15.407 estrellas) da
    `git ls-remote` -> rc=0 porque GitHub REDIRIGE en silencio, y `curl -sI`
    pasaria. Pero `gh api search/repositories repo:snipe/snipe-it` -> 422, el
    MISMO codigo que un repo inventado. El nombre real hoy es
    `grokability/snipe-it`. ==> Ningun canal AISLADO distingue
    "vivo" de "mudado": lo hace el DESACUERDO entre dos canales.

(2) EL INVARIANTE MIT CRUDO ERA UN ARTEFACTO DE MUESTREO. Los dos invariantes
    que esta KB citaba (1023 B / f9c4c77baa38 y 1020 B / ee796286d939) NO
    aparecen en ninguno de los 9 ficheros LICENSE MIT leidos por bytes en el
    cycle 57: 9 hashes distintos, 8 longitudes, horquilla de 41 B.
    El corte del cycle 54 (quitar copyright Y titulo) da 1022 B en 9 de 9,
    y sumado a los 6 de 6 del c54 son 15 de 15.

    El HASH normalizado solo acierta 6 de 9, y los dos disidentes comparten
    organizacion (Farama-Foundation: Gymnasium y PettingZoo, c181eed254a6).
    ==> Para IDENTIFICAR una licencia el byte-count normalizado es lo ROBUSTO
    y el hash lo FRAGIL. La varianza que le queda al hash es HUELLA DEL
    PUBLICADOR, que es otra pregunta.

HERENCIA, NO REESCRITURA
------------------------
`normalizar_licencia()` NO se reimplementa aqui: se importa por importlib del
`detector_sembrado.py` del cycle 54. Reescribirla habria vuelto a perder el
resultado que el c54 ya tenia medido -- que es exactamente el defecto que este
pass publica contra si mismo: el sobre del c56 sello una prediccion sobre bytes
crudos teniendo el corte correcto ejecutable en este mismo repositorio.

NO EJECUTA CODIGO DE TERCEROS. Sin dependencias. Sin red en el autotest.

Uso:
    python3 -I sonda_nombre_y_licencia.py --autotest
    python3 -I sonda_nombre_y_licencia.py --nombre owner/repo   (requiere git + gh)
    python3 -I sonda_nombre_y_licencia.py --licencia RUTA_LICENSE [...]
"""
import importlib.util
import os
import subprocess
import sys

MIT_NORM_BYTES = 1022            # medido 15/15 (c54: 6/6, c57: 9/9)
MIT_NORM_HASH_CANON = "21a2121221d2"   # 6/9 en el c57
C54 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "c54-el-censo-sembrado", "detector_sembrado.py")


def _c54():
    """Importa el normalizador del cycle 54. No se reescribe."""
    spec = importlib.util.spec_from_file_location("det_c54", os.path.normpath(C54))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- (1) nombre

def veredicto_nombre(rc_lsremote, search_encuentra):
    """Tabla de verdad de dos canales. Es la Receta 211.

    rc_lsremote:      codigo de salida de `git ls-remote`, NO el head de la tuberia.
    search_encuentra: True si `search/repositories repo:` devolvio el repo.
    """
    if rc_lsremote == 0 and search_encuentra:
        return "VIVO"
    if rc_lsremote == 0 and not search_encuentra:
        return "MUDADO"          # redirige, pero el nombre escrito ya no es suyo
    if rc_lsremote != 0 and not search_encuentra:
        return "NO_EXISTE"
    return "INCOHERENTE"         # search lo ve y git no: publicar, no resolver


def sondar_nombre(full_name):
    rc = subprocess.run(["git", "ls-remote", f"https://github.com/{full_name}", "HEAD"],
                        capture_output=True).returncode
    out = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                          "-f", f"q=repo:{full_name}", "-f", "per_page=1"],
                         capture_output=True)
    encuentra = b'"total_count":1' in out.stdout
    return rc, encuentra, veredicto_nombre(rc, encuentra)


# -------------------------------------------------------------- (2) licencia

def medir_licencia(texto):
    """Devuelve (bytes_norm, hash_norm, veredicto) usando el corte del c54."""
    nb, nh = _c54().normalizar_licencia(texto)
    if nb == MIT_NORM_BYTES and nh == MIT_NORM_HASH_CANON:
        v = "MIT_CANONICO"
    elif nb == MIT_NORM_BYTES:
        v = "MIT_VARIANTE_DE_PUBLICADOR"   # mismo texto, otro ajuste de linea
    else:
        v = "NO_ES_MIT_O_NO_NORMALIZA"
    return nb, nh, v


# ---------------------------------------------------------------- autotest

MIT_BASE = """MIT License

Copyright (c) 2026 Alguien

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction.
"""


def autotest():
    fallos = []

    casos = [
        (0, True, "VIVO"),
        (0, False, "MUDADO"),        # el caso snipe/snipe-it
        (128, False, "NO_EXISTE"),   # el falso conocido
        (128, True, "INCOHERENTE"),
    ]
    for rc, enc, esperado in casos:
        got = veredicto_nombre(rc, enc)
        ok = got == esperado
        print(f"  [{'OK ' if ok else 'FAIL'}] nombre rc={rc:<3} search={str(enc):<5} -> {got}")
        if not ok:
            fallos.append(f"nombre({rc},{enc})={got} != {esperado}")

    # El normalizador heredado debe quitar copyright Y titulo.
    nb, nh, v = medir_licencia(MIT_BASE)
    cuerpo_ok = nb < len(MIT_BASE.encode())
    print(f"  [{'OK ' if cuerpo_ok else 'FAIL'}] normalizador heredado recorta: "
          f"{len(MIT_BASE.encode())} B -> {nb} B  ({v})")
    if not cuerpo_ok:
        fallos.append("el normalizador del c54 no recorto nada")

    # Control de REGRESION: el invariante CRUDO no debe volver a usarse.
    for muerto in ("1023", "f9c4c77baa38", "1020", "ee796286d939"):
        if muerto in open(__file__, encoding="utf-8").read().split("MIT_NORM_BYTES")[1]:
            fallos.append(f"invariante crudo refutado reaparece: {muerto}")
    print(f"  [{'OK ' if not any('invariante' in f for f in fallos) else 'FAIL'}] "
          "ningun invariante CRUDO refutado se usa como umbral")

    # Control negativo: un texto que no es MIT no debe dar 1022 B.
    nb2, _, v2 = medir_licencia("Apache License\nVersion 2.0\n")
    ok2 = nb2 != MIT_NORM_BYTES
    print(f"  [{'OK ' if ok2 else 'FAIL'}] control negativo (no-MIT) -> {nb2} B ({v2})")
    if not ok2:
        fallos.append("un no-MIT midio 1022 B")

    print(f"\n  {'TODO OK' if not fallos else 'FALLOS: ' + '; '.join(fallos)}")
    return 1 if fallos else 0


def main(argv):
    if "--autotest" in argv:
        return autotest()
    if "--nombre" in argv:
        for fn in argv[argv.index("--nombre") + 1:]:
            rc, enc, v = sondar_nombre(fn)
            print(f"{fn:<44} ls-remote rc={rc:<3} search={'si' if enc else 'NO':<3} -> {v}")
        return 0
    if "--licencia" in argv:
        for p in argv[argv.index("--licencia") + 1:]:
            nb, nh, v = medir_licencia(open(p, encoding="utf-8", errors="replace").read())
            print(f"{p:<44} norm={nb} B  {nh}  {v}")
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
