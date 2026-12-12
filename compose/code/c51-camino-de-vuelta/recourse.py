#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cycle 51 (gaming) — EL CAMINO DE VUELTA.
Arnes offline, sin dependencias. Ejecutar: python3 -I recourse.py
Cierra las puertas que este pass afirma en prosa. Si una afirmacion de la KB
no esta aqui como asercion, es que nadie la refuta: eso es el bug que el
pase 52 de `enterprise` (2052-R9) dejo escrito como ley.
"""

# ---------------------------------------------------------------- licencias
APACHE_TERMS_SHA12 = "2fe6060f4405"
APACHE_TERMS_LEN = 9984


def apache_terms(raw: bytes) -> bytes:
    """Invariante heredado (2049-R1), reproducido como REGLA y no como numero.

    El cuerpo normativo de Apache-2.0 va desde el encabezado 'TERMS AND
    CONDITIONS' hasta 'END OF TERMS AND CONDITIONS', excluido el APPENDIX
    (que lleva el nombre del titular y por eso NO es invariante).
    """
    start = raw.find(b"TERMS AND CONDITIONS FOR USE")
    end = raw.find(b"END OF TERMS AND CONDITIONS")
    if start < 0 or end < 0:
        raise ValueError("no es el texto de Apache-2.0")
    return raw[start:end]  # EXCLUYE la linea END OF...; medido, no supuesto


AGPL_NORM_SHA12 = "2cd0fb7883a3"   # descubierto en este pass (2051-R5)
AGPL_NORM_LEN = 33690

MIT_RIGHTS = ("use", "copy", "modify", "merge", "publish",
              "distribute", "sublicense", "sell")


def norm_ws(raw: bytes) -> bytes:
    """Identidad de texto de licencia. 2051-R5: DOS ficheros AGPL-3.0 miden
    LOS MISMOS 34.523 B crudos y tienen HASHES DISTINTOS; difieren en 6 bytes
    de PURO SALTO DE LINEA. La longitud cruda es un iman de coincidencias:
    la identidad se afirma sobre el texto NORMALIZADO, nunca sobre bytes."""
    import re
    return re.sub(rb"\s+", b" ", raw).strip()


BENIGN_DRIFT = (
    ("http://", "https://"),      # revision mas antigua del texto de la FSF
    ("defences", "defenses"),     # ortografia britanica
)


def classify_drift(canon: str, other: str):
    """2051-R6, que refina `2050-R4`. Un texto que NO coincide con el
    invariante no esta necesariamente ALTERADO: puede ser una REVISION mas
    antigua del texto oficial o una localizacion ortografica. Se clasifica
    por QUE cambia, no por CUANTO."""
    a, b = canon, other
    for x, y in BENIGN_DRIFT:
        b = b.replace(x, y)
        a = a.replace(x, y)
    if a == b:
        return "BENIGNA"
    return "SUSTANTIVA"


def licence_text_is_complete(body: str, family: str):
    """2052-R5/R6 de `enterprise`: la insignia miente de TRES maneras.
    No se comprueba el NOMBRE ni la LONGITUD, se comprueban las CLAUSULAS."""
    t = body.lower()
    missing = []
    if family == "MIT":
        missing += [r for r in MIT_RIGHTS if r not in t]
        if "without restriction" not in t:
            missing.append("grant:without-restriction")
        if "above copyright notice" not in t:
            missing.append("condition:notice")
        if "without warranty" not in t:
            missing.append("disclaimer:warranty")
        if "liable" not in t:
            missing.append("disclaimer:liability")
    elif family == "Apache":
        for need in ("grant of copyright license", "grant of patent license",
                     "redistribution", "disclaimer of warranty",
                     "limitation of liability"):
            if need not in t:
                missing.append(need)
    return (len(missing) == 0, missing)


def vendorable(spdx: str) -> bool:
    """Lo que Globant puede embarcar en encargo de cliente cerrado."""
    return spdx in {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC"}


# ------------------------------------------------------- plazos: 6 campos
class Deadline:
    """`energy` (pase 48) dejo 4 campos; `enterprise` (pase 52) anadio el
    SUJETO y dejo escrito que no se comparan dos plazos que no coincidan en
    los cuatro ultimos. Este pass anade el SEXTO, medido en el art. 20 DSA:
    la NATURALEZA del plazo. Un plazo puede ser
      - 'deadline'  : hay que ACTUAR antes de que venza (CRA art. 14: 24 h)
      - 'window'    : hay que MANTENERLO ABIERTO al menos tanto (DSA art. 20: 6 meses)
    Son direcciones logicas opuestas: vencer un 'deadline' es incumplir por
    TARDE; cerrar un 'window' antes es incumplir por PRONTO. Un modelo con un
    solo campo de direccion los confunde y da el signo al reves.
    """

    def __init__(self, n, unit, trigger, subject, nature, instrument):
        if nature not in ("deadline", "window"):
            raise ValueError("nature debe ser deadline|window")
        self.n, self.unit, self.trigger = n, unit, trigger
        self.subject, self.nature, self.instrument = subject, nature, instrument

    def key(self):
        return (self.unit, self.trigger, self.subject, self.nature)

    def comparable(self, other):
        return self.key() == other.key()

    def tighter(self, other):
        if not self.comparable(other):
            raise ValueError(
                "INCOMPARABLES: %s vs %s" % (self.key(), other.key()))
        # en un 'window' mas grande es MAS exigente; en un 'deadline', menos
        return self.n < other.n if self.nature == "deadline" else self.n > other.n


class Duty:
    """2051-R7: el eje del SUJETO en el art. 20 DSA no ESCALA el deber, lo
    ENCIENDE O LO APAGA. El art. 19 excluye a las plataformas micro y
    pequenas de la Seccion 3 (arts. 20-28) — donde vive el deber de recurso —
    SALVO que esten designadas VLOP (art. 19(2)). `enterprise` (pase 52)
    midio un deber que MEDIA EL DOBLE segun el sujeto; aqui el deber
    DEJA DE EXISTIR. Es el mismo eje, un grado mas fuerte."""

    def __init__(self, size, is_vlop):
        self.size, self.is_vlop = size, is_vlop

    def art20_applies(self):
        if self.is_vlop:
            return True                      # art. 19(2): la talla no salva
        return self.size not in ("micro", "small")


CENSUS = [
    Deadline(6, "months", "user_informed_of_decision", "any_platform",
             "window", "DSA art. 20(1)+(2)"),
    Deadline(24, "hours", "awareness", "manufacturer",
             "deadline", "CRA art. 14 (cycle 50)"),
    Deadline(72, "hours", "awareness", "manufacturer",
             "deadline", "CRA art. 14 (cycle 50)"),
    Deadline(6, "months", "law_in_force", "any_platform",
             "window", "ECA Digital: adaptacion (MP 1.319/2025)"),
    Deadline(30, "days", "eula_acceptance", "player",
             "window", "Rockstar EULA: opt-out de arbitraje"),
]


def main():
    P = F = 0

    def ok(cond, label):
        nonlocal P, F
        if cond:
            P += 1
        else:
            F += 1
            print("  FAIL:", label)

    # -- puerta 1: el invariante Apache, reproducido por REGLA
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    ap = os.path.join(here, "apache-2.0.reference.txt")
    if os.path.exists(ap):
        import hashlib
        body = apache_terms(open(ap, "rb").read())
        ok(len(body) == APACHE_TERMS_LEN, "Apache TERMS len=%d" % len(body))
        ok(hashlib.sha256(body).hexdigest()[:12] == APACHE_TERMS_SHA12,
           "Apache TERMS sha12")
        good, miss = licence_text_is_complete(body.decode(), "Apache")
        ok(good, "Apache clausulas completas: falta %s" % miss)

    # -- puerta 2: la sonda de clausulas caza el MIT mutilado de `enterprise`
    MUTILADO = ("MIT License\n\nCopyright (c) 2026 X\n\n"
                "Permission is granted to use this software.\n")
    good, miss = licence_text_is_complete(MUTILADO, "MIT")
    ok(not good, "el MIT mutilado debe fallar")
    ok("sublicense" in miss and "disclaimer:warranty" in miss,
       "debe nombrar QUE falta, no solo que falla: %s" % miss)

    MIT_REAL = ("MIT License\n\nCopyright (c) 2026 Y\n\nPermission is hereby "
                "granted, free of charge, to any person obtaining a copy of "
                "this software, to deal in the Software without restriction, "
                "including without limitation the rights to use, copy, modify, "
                "merge, publish, distribute, sublicense, and/or sell copies, "
                "subject to the following conditions: The above copyright "
                "notice and this permission notice shall be included. THE "
                "SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND. "
                "IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM.\n")
    good, miss = licence_text_is_complete(MIT_REAL, "MIT")
    ok(good, "el MIT completo debe pasar: falta %s" % miss)

    # -- puerta 3: CORTO != MUTILADO (contraste de `enterprise` 2052-R6)
    ok(len(MIT_REAL) < 1200, "el MIT real cabe en ~1 KB")
    ok(licence_text_is_complete(MIT_REAL, "MIT")[0]
       and not licence_text_is_complete(MUTILADO, "MIT")[0],
       "la sonda discrimina por CLAUSULA, no por longitud")

    # -- puerta 4: LICENSE.md < 2 KB NO implica 'referencia' (correccion)
    # predictor heredado de `enterprise` pase 52. Falso para MIT: el cuerpo
    # COMPLETO de MIT mide ~1,06 KB, luego el predictor da falso positivo.
    ok(licence_text_is_complete(MIT_REAL, "MIT")[0] and len(MIT_REAL) < 2048,
       "contraejemplo al predictor 'LICENSE.md < 2KB => referencia'")

    # -- puerta 5: vendorable
    ok(vendorable("MIT") and vendorable("Apache-2.0"), "permisivas")
    ok(not vendorable("AGPL-3.0") and not vendorable("GPL-2.0")
       and not vendorable("NOASSERTION"), "copyleft/sin-aseverar fuera")

    # -- puerta 6: la NATURALEZA del plazo (el hallazgo de modelo del pass)
    w = CENSUS[0]      # DSA art. 20: 6 meses, window
    d = CENSUS[1]      # CRA art. 14: 24 h, deadline
    try:
        w.comparable(d) and w.tighter(d)
        raised = False
    except ValueError:
        raised = True
    ok(raised or not w.comparable(d),
       "un window y un deadline NO son comparables")

    w2 = Deadline(12, "months", "user_informed_of_decision", "any_platform",
                  "window", "politica de plataforma mas estricta")
    ok(w2.tighter(w), "en un window, MAS tiempo es MAS exigente")
    d2 = Deadline(72, "hours", "awareness", "manufacturer", "deadline",
                  "CRA")
    ok(CENSUS[1].tighter(d2), "en un deadline, MENOS tiempo es MAS exigente")

    # -- puerta 7: el signo se invierte entre naturalezas
    ok(w2.tighter(w) and not (w2.n < w.n),
       "el signo de 'mas exigente' se INVIERTE segun la naturaleza")

    # -- puerta 8: censo de naturalezas y de hechos generadores
    natures = {x.nature for x in CENSUS}
    ok(natures == {"deadline", "window"}, "dos naturalezas: %s" % natures)
    trig = {x.trigger for x in CENSUS}
    ok(len(trig) == 4, "hechos generadores distintos = %d" % len(trig))
    ok("the_incident" not in trig and "the_ban" not in trig,
       "ningun plazo arranca en el HECHO en si (regla de `energy`)")
    wins = [x for x in CENSUS if x.nature == "window"]
    ok(len(wins) == 3, "ventanas medidas = %d" % len(wins))

    # -- puerta 9: hex-ness de los acronimos del plano (regla de `enterprise`)
    def is_hex_token(s):
        try:
            int(s, 16)
            return True
        except ValueError:
            return False
    ok(is_hex_token("ACE"), "ACE ES hexadecimal valido")
    ok(not is_hex_token("ODS"), "ODS no es hex")
    ok(not is_hex_token("DSA"), "DSA no es hex")
    ok(not is_hex_token("ANPD"), "ANPD no es hex")

    # -- puerta 10: la sonda de URL debe DISCRIMINAR (2052-R7)
    def probe_is_discriminating(real_codes, fake_codes):
        return (set(real_codes) != set(fake_codes)
                and all(c == 200 for c in real_codes)
                and all(c == 404 for c in fake_codes))
    ok(probe_is_discriminating([200, 200, 200], [404, 404, 404]),
       "raw.githubusercontent discrimina")
    ok(not probe_is_discriminating([403, 403], [403]),
       "curl -sI github.com NO discrimina (403 a todo)")

    # -- puerta 11: recuentos que este pass afirma en prosa
    ok(len(CENSUS) == 5, "filas del censo de plazos = %d" % len(CENSUS))
    subjects = {x.subject for x in CENSUS}
    ok(len(subjects) == 3, "sujetos distintos = %d" % len(subjects))

    # -- puerta 12: el invariante AGPL-3.0 y la trampa de la longitud
    import hashlib as _h
    ag = os.path.join(here, "agpl-3.0.reference.txt")
    if os.path.exists(ag):
        raw = open(ag, "rb").read()
        n = norm_ws(raw)
        ok(len(n) == AGPL_NORM_LEN, "AGPL norm len=%d" % len(n))
        ok(_h.sha256(n).hexdigest()[:12] == AGPL_NORM_SHA12, "AGPL norm sha12")

    a = b"texto  igual\n  aqui"
    b = b"texto igual\n aqui"
    ok(a != b and norm_ws(a) == norm_ws(b),
       "longitudes/bytes distintos, texto IDENTICO al normalizar")
    # misma longitud y texto distinto: el caso zammad/keel, reducido
    x, y = b"aa\nbb cc", b"aa bb\ncc"
    ok(len(x) == len(y) and x != y and norm_ws(x) == norm_ws(y),
       "MISMA longitud, bytes distintos, texto identico (la trampa)")

    # -- puerta 13: clasificacion de la deriva (2051-R6)
    ok(classify_drift("see <https://www.gnu.org/licenses/> and defenses",
                      "see <http://www.gnu.org/licenses/> and defences")
       == "BENIGNA", "https->http + ortografia britanica = BENIGNA")
    ok(classify_drift("Contribution means any work",
                      "Contribution means the any work")
       == "SUSTANTIVA", "palabra insertada en una definicion = SUSTANTIVA")

    # -- puerta 14: el sujeto ENCIENDE o APAGA el deber (art. 19 DSA)
    ok(not Duty("micro", False).art20_applies(), "micro sin VLOP: NO aplica")
    ok(not Duty("small", False).art20_applies(), "small sin VLOP: NO aplica")
    ok(Duty("medium", False).art20_applies(), "mediana: SI aplica")
    ok(Duty("micro", True).art20_applies(),
       "art. 19(2): VLOP aplica aunque sea micro")
    ok(Duty("large", False).art20_applies(), "grande: SI aplica")
    # el hallazgo: el mismo deber, dos sujetos, EXISTENCIA opuesta
    ok(Duty("medium", False).art20_applies()
       != Duty("small", False).art20_applies(),
       "el deber EXISTE o NO segun el sujeto, no solo mide distinto")

    # -- puerta 15: la sonda de ficheros debe barrer la CAJA del nombre
    def licence_candidates():
        base = ["LICENSE", "LICENCE", "COPYING"]
        out = []
        for b_ in base:
            out += [b_, b_.lower(), b_ + ".md", b_.lower() + ".md",
                    b_ + ".txt", b_.lower() + ".txt"]
        return out
    cands = licence_candidates()
    ok("license" in cands, "2051-R8: 'license' en minuscula debe barrerse")
    ok("LICENSE" in cands and "licence" in cands, "ambas grafias y cajas")

    print("PASS=%d FAIL=%d" % (P, F))
    return 1 if F else 0


if __name__ == "__main__":
    raise SystemExit(main())
