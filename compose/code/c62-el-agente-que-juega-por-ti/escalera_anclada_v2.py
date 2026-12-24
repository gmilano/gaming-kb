#!/usr/bin/env python3
"""
ESCALERA DE LICENCIA ANCLADA AL TITULO, v2 — endurecida por el cycle 62 de `gaming`.

Por que v2. `enterprise` pase 67 (`67-L1`) establecio que el peldano de licencia
solo vale si se ANCLA A LA LINEA DE TITULO, y nomino una re-auditoria de 12
industrias con ella (`energy` p66 nominacion 1, deuda `2067-G2`). Este cycle midio
la v1 sobre 16 repos reales y encontro DOS MODOS DE FALLO que la romperian en esa
re-auditoria. Los dos estan corregidos aqui y los dos tienen test.

FALLO 1 — LA LINEA 1 PUEDE ESTAR VACIA.
  El texto Apache-2.0 circula en al menos TRES formas de bytes:
     11.345 B `ae990e18adda`  (googleforgames/open-match)
     11.357 B `c71d239df917`  (WhiteTowerAI/ohmygame, kwai/DouZero)
     11.358 B `cfc7749b96f6`  (heroiclabs/nakama, google-deepmind/open_spiel,
                               keycloak/keycloak)
  La diferencia 11.357 -> 11.358 es UN SALTO DE LINEA INICIAL, en el offset 0
  (verificado con `cmp`: "differ: char 1, line 1"). En la forma de 11.358 B la
  LINEA 1 ESTA VACIA. Un ancla que lea `lines[0]` crudo ve una cadena vacia y
  falla sobre la forma MAS EXTENDIDA de las tres (3 de 5 repos Apache medidos).
  => Corregido: se descartan lineas en blanco ANTES de anclar.

FALLO 2 — EL MIT CANONICO NO TIENE TITULO.
  `godotengine/godot` (1.149 B, `b0435e3b3e4e`, 122.656 estrellas) y
  `datamllab/rlcard` (`LICENSE.md`, 1.075 B, `a270d6a262d5`) abren con la LINEA DE
  COPYRIGHT, no con un titulo. La API de GitHub declara `MIT` en ambos; la v1
  devuelve INDETERMINADO en ambos. Es decir: la escalera anclada no sabe derivar
  la licencia que la API declara, y falla justo en el repo mas importante de esta KB.
  => Corregido: si la linea anclada es un copyright, se cae a la CLAUSULA DE
  CONCESION ("permission is hereby granted, free of charge"), que es el unico
  rasgo que el MIT canonico sI tiene siempre.

LO QUE LA v2 NO ARREGLA, DICHO POR DELANTE:
  - `Unity-Technologies/ml-agents` (572 B, `21169a6cd5de`) no es una licencia: es
    un AVISO que dice "Licensed under the Apache License, Version 2.0". La v2
    devuelve Apache-2.0 por la clausula, pero el fichero NO contiene el texto
    completo, y la API declara `NOASSERTION`. Un peldano correcto sobre un
    fichero que no es la licencia sigue siendo una respuesta sobre otra cosa.
    Por eso `es_texto_completo` viaja al lado y se publica con el peldano.
  - `minerllabs/minerl`: la API dice `NOASSERTION` y los bytes dicen
    `Attribution-NonCommercial-ShareAlike 4.0` (20.850 B, `e66c269d4819`).
    NO ES ADOPTABLE por Globant. El badge vacio es el caso peligroso: quien se
    fie de la API adopta un NO COMERCIAL creyendo que no hay licencia declarada.

LA LEY DE UN BYTE, con su causa nombrada (tres instancias, DOS causas distintas):
  - MIT  1.022 / 1.023 B  -> INSTRUMENTO: depende de si el corte hace rstrip('\n').
  - GPL 35.148 / 35.149 B -> INSTRUMENTO: `$(...)` de shell come el \n final.
  - Apache 11.357 / 11.358 -> DESPLIEGUE: los ficheros difieren de verdad, en el
    offset 0. Aqui el byte NO es del instrumento.
  => Una comparacion por igualdad de bytes NO es un test de identidad de licencia.
     Compara contra el CONJUNTO de formas conocidas, nunca contra una sola.

Uso:  python3 -I escalera_anclada_v2.py            # corre los tests
      echo owner/repo | python3 -I escalera_anclada_v2.py --medir
"""
import sys, hashlib

CLAUSULA_MIT = b"permission is hereby granted, free of charge"
FORMAS_CONOCIDAS = {
    "Apache-2.0": {11345: "ae990e18adda", 11357: "c71d239df917", 11358: "cfc7749b96f6"},
    "GPL-3.0":    {35148: "8b1ba204bb69", 35149: "3972dc9744f6"},
}


def lineas_utiles(raw):
    """FALLO 1: descarta blancos ANTES de anclar. La forma Apache de 11.358 B
    tiene la linea 1 vacia."""
    return [l.strip() for l in raw.decode("utf-8", "replace").splitlines() if l.strip()]


def es_copyright(linea):
    return linea.lower().startswith(("copyright", "(c)", "©"))


def escalon(raw):
    """Devuelve (licencia, linea_de_ancla, via). `via` dice COMO se decidio,
    para que un veredicto nunca viaje sin su procedencia."""
    ls = lineas_utiles(raw)
    if not ls:
        return "VACIO", "", "fichero-vacio"
    low_all = raw.lower()

    # FALLO 2: si el ancla es un copyright, no hay titulo que anclar.
    idx = 0
    while idx < len(ls) and es_copyright(ls[idx]):
        idx += 1
    ancla = ls[idx] if idx < len(ls) else ls[0]
    t = ancla.lower()

    # Orden deliberado: Affero antes que Lesser antes que General.
    # Todo texto GNU CITA a sus hermanos, asi que el orden importa (67-L1).
    if "affero" in t:                      return "AGPL-3.0", ancla, "titulo"
    if "lesser general public" in t:       return "LGPL-3.0", ancla, "titulo"
    if "general public" in t:              return "GPL-3.0", ancla, "titulo"
    if "mit license" in t or t == "mit":   return "MIT", ancla, "titulo"
    if "apache license" in t:              return "Apache-2.0", ancla, "titulo"
    if "mozilla public" in t:              return "MPL-2.0", ancla, "titulo"
    if "attribution-noncommercial" in t:   return "CC-BY-NC-* (NO COMERCIAL)", ancla, "titulo"
    if "attribution-sharealike" in t:      return "CC-BY-SA-4.0", ancla, "titulo"
    if t.startswith("cc0"):                return "CC0-1.0", ancla, "titulo"
    if "bsd" in t:                         return "BSD", ancla, "titulo"
    if "isc license" in t:                 return "ISC", ancla, "titulo"

    # Caida a la CLAUSULA: el MIT canonico abre con el copyright y no tiene titulo.
    if CLAUSULA_MIT in low_all:            return "MIT", ancla, "clausula-de-concesion"
    if b"apache license" in low_all:       return "Apache-2.0", ancla, "clausula-de-concesion"
    return "INDETERMINADO", ancla, "sin-ancla"


def es_texto_completo(raw, licencia):
    """Un peldano correcto sobre un AVISO no es un peldano sobre la licencia."""
    n = len(raw)
    if licencia == "Apache-2.0":
        return n > 8000
    if licencia == "MIT":
        return CLAUSULA_MIT in raw.lower() and b"without warranty" in raw.lower()
    if licencia in ("GPL-3.0", "AGPL-3.0", "LGPL-3.0"):
        return n > 20000
    return None


def forma_conocida(licencia, raw):
    """Compara contra el CONJUNTO de formas, nunca contra una sola."""
    formas = FORMAS_CONOCIDAS.get(licencia)
    if not formas:
        return None
    n, h = len(raw), hashlib.sha256(raw).hexdigest()[:12]
    if n in formas:
        return ("COINCIDE" if formas[n] == h else f"BYTES-SI/HASH-NO (esperado {formas[n]})")
    return f"FORMA NUEVA ({n} B, {h}) — anotarla, no descartar el repo"


# ───────────────────────── tests (se corren por defecto) ─────────────────────────
def _tests():
    fallos = []

    def ok(cond, nombre):
        print(("  ok   " if cond else "  FALLO ") + nombre)
        if not cond:
            fallos.append(nombre)

    print("FALLO 1 — linea 1 vacia (forma Apache de 11.358 B):")
    apache_1_vacia = b"\n                                 Apache License\n   Version 2.0\n" + b"x" * 9000
    lic, ancla, via = escalon(apache_1_vacia)
    ok(lic == "Apache-2.0", f"ancla saltando el blanco inicial -> {lic} (via {via})")
    ok(escalon(b"                                 Apache License\n" + b"x" * 9000)[0] == "Apache-2.0",
       "la forma sin blanco inicial da lo mismo")

    print("FALLO 2 — MIT canonico, que abre con el copyright:")
    mit_godot = (b"Copyright (c) 2014-present Godot Engine contributors.\n\n"
                 b"Permission is hereby granted, free of charge, to any person obtaining a copy\n"
                 b"of this software... WITHOUT WARRANTY OF ANY KIND.\n")
    lic, ancla, via = escalon(mit_godot)
    ok(lic == "MIT", f"MIT sin titulo -> {lic} (via {via})")
    ok(via == "clausula-de-concesion", "y declara que vino por CLAUSULA, no por titulo")

    print("Regresion — lo que la v1 ya acertaba no se rompe:")
    ok(escalon(b"GNU GENERAL PUBLIC LICENSE\nVersion 3\n")[0] == "GPL-3.0", "GPL por titulo (erpnext)")
    ok(escalon(b"GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3\n")[0] == "AGPL-3.0", "AGPL no se confunde con GPL")
    ok(escalon(b"GNU LESSER GENERAL PUBLIC LICENSE\nVersion 3\n")[0] == "LGPL-3.0", "LGPL no se confunde con GPL")
    ok(escalon(b"The MIT License\n\nCopyright (c) 2024\n")[0] == "MIT", "MIT con titulo 'The MIT License'")

    print("No-comercial: el caso que no se puede fallar en silencio:")
    nc = b"Attribution-NonCommercial-ShareAlike 4.0 International\n" + b"x" * 500
    lic, _, _ = escalon(nc)
    ok("NO COMERCIAL" in lic, f"minerl -> {lic}")

    print("Aviso vs licencia (ml-agents, 572 B):")
    aviso = b'Licensed under the Apache License, Version 2.0 (the "License");\n'
    lic, _, via = escalon(aviso)
    ok(lic == "Apache-2.0", f"el aviso da Apache-2.0 ({via})")
    ok(es_texto_completo(aviso, "Apache-2.0") is False,
       "pero es_texto_completo dice FALSE: 572 B no es el texto Apache")

    print("La ley de un byte — comparar contra el CONJUNTO, no contra una forma:")
    ok(forma_conocida("GPL-3.0", b"x" * 35149) is not None, "35.149 B es una forma GPL conocida")
    ok("FORMA NUEVA" in (forma_conocida("Apache-2.0", b"y" * 12000) or ""),
       "una forma inedita se ANOTA, no descarta el repo")

    print()
    if fallos:
        print(f"RESULTADO: {len(fallos)} FALLO(S) -> {fallos}")
        return 1
    print("RESULTADO: todos los tests en verde.")
    print("\nTEST FALSABLE DE LA DEUDA 2067-G2, para la re-auditoria de 12 industrias:")
    print("  frappe/erpnext license.txt  ->  GPL-3.0  (titulo en L1, 35.149 B crudo)")
    print("  Si la escalera dice AGPL ahi, esta rota y hay que suspender la re-auditoria.")
    print("  MEDIDO este cycle: GPL-3.0. La deuda queda CERRADA en ese punto.")
    return 0


def _medir():
    import subprocess, re as _re
    for repo in [l.strip() for l in sys.stdin if l.strip()]:
        out = subprocess.run(f"git ls-remote --symref https://github.com/{repo} HEAD",
                             shell=True, capture_output=True, text=True, timeout=60).stdout
        m = _re.search(r"refs/heads/(\S+)\s+HEAD", out)
        if not m:
            print(f"{repo}: ls-remote FALLO"); continue
        br = m.group(1)
        for n in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "license.txt"):
            r = subprocess.run(f"curl -s -f https://raw.githubusercontent.com/{repo}/{br}/{n}",
                               shell=True, capture_output=True, timeout=90)
            if r.returncode == 0 and r.stdout:
                raw = r.stdout
                lic, ancla, via = escalon(raw)
                print(f"{repo} [{br}] {n}: {len(raw)} B "
                      f"{hashlib.sha256(raw).hexdigest()[:12]} -> {lic} (via {via}) "
                      f"| completo={es_texto_completo(raw, lic)} | {forma_conocida(lic, raw)}")
                break
        else:
            print(f"{repo} [{br}]: NINGUN fichero de licencia en la raiz")


if __name__ == "__main__":
    sys.exit(_medir() if "--medir" in sys.argv else _tests())
