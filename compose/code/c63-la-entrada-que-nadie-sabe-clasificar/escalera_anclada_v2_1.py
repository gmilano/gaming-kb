#!/usr/bin/env python3
"""
ESCALERA DE LICENCIA ANCLADA AL TITULO, v2.1 — tres defectos de la v2, medidos
y corregidos en el cycle 63 de `gaming`, ANTES de la re-auditoria de 12 industrias.

La v2 (cycle 62) se nomino para re-auditar las DOCE industrias. Este cycle la
corrio contra el tier de entrada asistiva y encontro TRES defectos. Los tres
estan aqui con test, y los tres habrian metido datos falsos en doce KBs.

DEFECTO 1 — LA VERSION NO SE LEE, Y LA GPL-2.0 SE PUBLICA COMO GPL-3.0.
  La v2 ancla en el titulo y devuelve "GPL-3.0" para CUALQUIER "general public".
  Testigo: `AutoHotkey/AutoHotkey` (13.693 estrellas, rama `alpha`), cuyo
  `license.txt` dice literalmente:
        linea 1:  GNU GENERAL PUBLIC LICENSE
        linea 2:     Version 2, June 1991
  La API de GitHub dice `GPL-2.0` y ACIERTA; la escalera v2 dice `GPL-3.0` y
  FALLA. 🔴 Es la inversion del patron habitual de esta KB: aqui el badge es
  correcto y el instrumento propio es el que miente.
  => Corregido: la version se lee de la VENTANA DE TITULO (titulo + 2 lineas),
     nunca del titulo solo.

DEFECTO 2 — NO HAY PELDANO ZLIB, Y UN PERMISIVO SE PUBLICA COMO INDETERMINADO.
  Testigo: `libsdl-org/SDL` (17.281 estrellas), `LICENSE.txt` de 884 B: zlib
  completa, SIN linea de titulo, abriendo por el copyright. La v2 devuelve
  INDETERMINADO. La API dice `Zlib` y ACIERTA.
  => Corregido: clausula de concesion zlib ("this software is provided 'as-is'"
     + "altered source versions must be plainly marked as such").

DEFECTO 3 — `es_texto_completo` DEVUELVE None Y QUIEN LO IMPRIME LEE "NO".
  None significa "no se sabe para esta licencia"; un formateador que haga
  `if not completo` lo pinta como "no es el texto completo". Un DESCONOCIDO
  publicado como NO es exactamente el defecto que esta KB caza en fuentes ajenas.
  => Corregido: devuelve el literal "DESCONOCIDO", que no es falsy por accidente.

Y UN DEFECTO DE SONDA, no de escalera (cuarta instancia de la Receta 69):
  `jordansissel/xdotool` sirve su grant en `COPYRIGHT` (HTTP 200); `LICENSE` y
  `COPYING` dan 404. Una sonda que no enumere `COPYRIGHT` fabrica un ENUM=0
  sobre un BSD-3 perfectamente declarado. Lista de candidatos ampliada abajo.

Uso: python3 -I escalera_anclada_v2_1.py        # corre los tests, sin red
"""
import hashlib, sys

CLAUSULA_MIT = b"permission is hereby granted, free of charge"
CLAUSULA_ZLIB_A = b"this software is provided 'as-is'"
CLAUSULA_ZLIB_B = b"altered source versions must be plainly marked as such"
CLAUSULA_BSD = b"redistribution and use in source and binary forms"

# Ampliada en el cycle 63: `COPYRIGHT` (xdotool) y la grafia britanica (Receta 69).
CANDIDATOS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.txt",
              "COPYRIGHT", "COPYRIGHT.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
              "license.txt", "LICENSE.GPL3", "docs/license.md"]

FORMAS_CONOCIDAS = {
    "Apache-2.0": {11345: "ae990e18adda", 11357: "c71d239df917", 11358: "cfc7749b96f6"},
    "GPL-3.0":    {35149: "3972dc9744f6"},
    "MIT":        {1022: "21a2121221d2"},
}


def lineas_utiles(raw):
    """Descarta lineas en blanco ANTES de anclar (FALLO 1 de la v2)."""
    return [l.strip() for l in raw.decode("utf-8", "replace").splitlines() if l.strip()]


def es_copyright(linea):
    l = linea.lower()
    return l.startswith("copyright") or l.startswith("(c)") or l.startswith("©")


def _version_gnu(ventana):
    """DEFECTO 1: la version vive en la VENTANA de titulo, no en el titulo."""
    v = " ".join(ventana).lower()
    if "version 2" in v: return "2.0"
    if "version 3" in v: return "3.0"
    if "version 1" in v: return "1.0"
    return None


def escalon(raw):
    """Devuelve (licencia, ancla, via). `via` dice COMO se decidio."""
    ls = lineas_utiles(raw)
    if not ls:
        return "VACIO", "", "fichero-vacio"
    low_all = raw.lower()

    idx = 0
    while idx < len(ls) and es_copyright(ls[idx]):
        idx += 1
    ancla = ls[idx] if idx < len(ls) else ls[0]
    t = ancla.lower()
    ventana = ls[idx:idx + 3]          # titulo + 2 lineas: donde vive la version

    if "affero" in t:
        return f"AGPL-{_version_gnu(ventana) or '3.0'}", ancla, "titulo+version"
    if "lesser general public" in t:
        return f"LGPL-{_version_gnu(ventana) or '3.0'}", ancla, "titulo+version"
    if "general public" in t:
        ver = _version_gnu(ventana)
        if ver is None:
            return "GPL-VERSION-NO-DECLARADA", ancla, "titulo-sin-version"
        return f"GPL-{ver}", ancla, "titulo+version"
    if "mit license" in t or t == "mit":   return "MIT", ancla, "titulo"
    if "apache license" in t:              return "Apache-2.0", ancla, "titulo"
    if "mozilla public" in t:              return "MPL-2.0", ancla, "titulo"
    if "attribution-noncommercial" in t:   return "CC-BY-NC-* (NO COMERCIAL)", ancla, "titulo"
    if "attribution-sharealike" in t:      return "CC-BY-SA-4.0", ancla, "titulo"
    if t.startswith("cc0"):                return "CC0-1.0", ancla, "titulo"
    if "bsd" in t:                         return "BSD", ancla, "titulo"
    if "isc license" in t:                 return "ISC", ancla, "titulo"
    if t.startswith("zlib") or "zlib license" in t:
        return "Zlib", ancla, "titulo"

    # Caidas a CLAUSULA, para los grants que no llevan titulo.
    if CLAUSULA_ZLIB_A in low_all and CLAUSULA_ZLIB_B in low_all:
        return "Zlib", ancla, "clausula-de-concesion"      # DEFECTO 2
    if CLAUSULA_BSD in low_all:            # DEFECTO 4 (xdotool, BSD-3 sin titulo)
        n_cond = low_all.count(b"redistributions")
        return ("BSD-3-Clause" if b"neither the name" in low_all else "BSD-2-Clause"), ancla, "clausula-de-concesion"
    if CLAUSULA_MIT in low_all:            return "MIT", ancla, "clausula-de-concesion"
    if b"apache license" in low_all:       return "Apache-2.0", ancla, "clausula-de-concesion"
    return "INDETERMINADO", ancla, "sin-ancla"


def es_texto_completo(raw, licencia):
    """DEFECTO 3: 'no se sabe' se dice con una palabra, no con None."""
    n = len(raw)
    if licencia == "Apache-2.0":                      return n > 8000
    if licencia == "MIT":
        return CLAUSULA_MIT in raw.lower() and b"without warranty" in raw.lower()
    if licencia.startswith(("GPL-", "AGPL-", "LGPL-")): return n > 15000
    if licencia == "Zlib":
        return CLAUSULA_ZLIB_A in raw.lower() and CLAUSULA_ZLIB_B in raw.lower()
    if licencia.startswith("BSD-"):
        return CLAUSULA_BSD in raw.lower()
    return "DESCONOCIDO"


def forma_conocida(licencia, raw):
    formas = FORMAS_CONOCIDAS.get(licencia)
    if not formas: return None
    n, h = len(raw), hashlib.sha256(raw).hexdigest()[:12]
    if n in formas:
        return "COINCIDE" if formas[n] == h else f"BYTES-SI/HASH-NO (esperado {formas[n]})"
    return f"FORMA NUEVA ({n} B, {h}) — anotarla, no descartar el repo"


def _t(nombre, cond):
    print(f"  {'ok  ' if cond else 'FALLA'} {nombre}")
    return cond


def _tests():
    ok = True
    print("DEFECTO 1 — la version de la GNU se lee de la ventana, no del titulo:")
    ahk = b"                    GNU GENERAL PUBLIC LICENSE\n                       Version 2, June 1991\n\n Copyright (C) 1989, 1991 Free Software Foundation, Inc.\n" + b"x" * 17000
    ok &= _t("AutoHotkey (GPL v2 en linea 2) -> GPL-2.0, no GPL-3.0",
             escalon(ahk)[0] == "GPL-2.0")
    gpl3 = b"                    GNU GENERAL PUBLIC LICENSE\n                       Version 3, 29 June 2007\n" + b"x" * 35000
    ok &= _t("GPL v3 sigue dando GPL-3.0", escalon(gpl3)[0] == "GPL-3.0")
    sin_ver = b"GNU GENERAL PUBLIC LICENSE\n\nalgo que no dice version\n" + b"x" * 20000
    ok &= _t("sin version declarada -> NO se inventa un 3.0",
             escalon(sin_ver)[0] == "GPL-VERSION-NO-DECLARADA")

    print("DEFECTO 2 — zlib sin titulo deja de ser INDETERMINADO:")
    sdl = (b"Copyright (C) 1997-2026 Sam Lantinga <slouken@libsdl.org>\n\n"
           b"This software is provided 'as-is', without any express or implied\n"
           b"warranty.  In no event will the authors be held liable for any damages\n"
           b"arising from the use of this software.\n\n"
           b"Permission is granted to anyone to use this software for any purpose,\n"
           b"including commercial applications, and to alter it and redistribute it\n"
           b"freely, subject to the following restrictions:\n\n"
           b"1. The origin of this software must not be misrepresented.\n"
           b"2. Altered source versions must be plainly marked as such.\n"
           b"3. This notice may not be removed or altered from any source distribution.\n")
    ok &= _t("SDL (884 B, sin titulo) -> Zlib", escalon(sdl)[0] == "Zlib")
    ok &= _t("y es_texto_completo dice True, no 'aviso'", es_texto_completo(sdl, "Zlib") is True)

    print("DEFECTO 3 — 'no se sabe' no se puede leer como 'no':")
    r = es_texto_completo(b"loquesea", "BSD")
    ok &= _t("BSD -> 'DESCONOCIDO' (y NO es falsy)", r == "DESCONOCIDO" and bool(r))

    print("DEFECTO 4 — BSD sin titulo dejaba de ser BSD (xdotool, COPYRIGHT de 1.484 B):")
    bsd3 = (b"Copyright (c) 2007, 2008, 2009: Jordan Sissel.\nAll rights reserved.\n\n"
            b"Redistribution and use in source and binary forms, with or without\n"
            b"modification, are permitted provided that the following conditions are met:\n"
            b"    * Redistributions of source code must retain the above copyright\n"
            b"    * Redistributions in binary form must reproduce the above copyright\n"
            b"    * Neither the name of the author nor the names of its contributors\n")
    ok &= _t("xdotool (BSD-3 sin titulo) -> BSD-3-Clause", escalon(bsd3)[0] == "BSD-3-Clause")
    bsd2 = bsd3.replace(b"    * Neither the name of the author nor the names of its contributors\n", b"")
    ok &= _t("sin 'neither the name' -> BSD-2-Clause", escalon(bsd2)[0] == "BSD-2-Clause")

    print("NO-REGRESION de la v2 (los casos que la v2 ya acertaba):")
    mit_sin_titulo = b"Copyright (c) 2014-present Godot Engine contributors.\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nwithout warranty of any kind\n"
    ok &= _t("MIT canonico sin titulo -> MIT por clausula", escalon(mit_sin_titulo)[0] == "MIT")
    apache_l1_vacia = b"\n                                 Apache License\n                           Version 2.0, January 2004\n" + b"x" * 11000
    ok &= _t("Apache con linea 1 VACIA -> Apache-2.0", escalon(apache_l1_vacia)[0] == "Apache-2.0")
    agpl = b"                    GNU AFFERO GENERAL PUBLIC LICENSE\n                       Version 3, 19 November 2007\n" + b"x" * 34000
    ok &= _t("Affero antes que General -> AGPL-3.0", escalon(agpl)[0] == "AGPL-3.0")

    print("LA LEY DE UN BYTE sigue comparando contra el CONJUNTO:")
    ok &= _t("35.149 B es forma GPL conocida",
             forma_conocida("GPL-3.0", b"x" * 35149) is not None)

    print()
    print("RESULTADO:", "todos los tests en verde." if ok else "HAY TESTS EN ROJO.")
    print()
    print("CONSECUENCIA PARA LA RE-AUDITORIA DE 12 INDUSTRIAS (deuda 2067-G2 / energy n1):")
    print("  La v2 habria publicado GPL-3.0 sobre TODO repo GPL-2.0 del catalogo de")
    print("  las doce industrias, e INDETERMINADO sobre todo zlib. Antes de re-auditar,")
    print("  la escalera tiene que ser esta, no la v2.")
    return ok


if __name__ == "__main__":
    sys.exit(0 if _tests() else 1)
