#!/usr/bin/env python3
"""
detector_sembrado.py -- cycle 54 (gaming) -- EL CENSO SEMBRADO.

QUE PROBLEMA RESUELVE
---------------------
El cycle 53 dejo `2053-R3`, la LEY DE LA AGUJA: cuando el plano es un deber que
se descarga por una API concreta, el termino de censo correcto es el NOMBRE
PROPIO de la API, porque da "recuento minusculo, cabeza perfecta".

Este pass midio el REVERSO y es caro: un recuento minusculo es exactamente la
condicion en la que un PUNADO de repos fabricados DOMINA la cabeza. La cabeza
perfecta de la aguja puede ser perfecta porque fue MANUFACTURADA a partir del
vocabulario del censo.

Caso medido (2026-12-15, `gh api search/repositories`):
  `account-erasure in:name` -> 23 repos. 23/23 estrellas=0. 23/23 MIT.
  23/23 creados en una ventana de 3 meses. 21/23 con handle de sufijo numerico.
  Y el nombre instancia UNA PLANTILLA POR VERTICAL DE INDUSTRIA:
  game, legal, fintech, patient, edtech, ecommerce, media, logistics,
  nonprofit, property, technician, marketplace, creator, fieldservice.
  Los READMEs de 7 duenos DISTINTOS citan el MISMO proveedor: `api.infrai.cc`.

Es decir: NO es ruido aleatorio ni un benchmark. Es SIEMBRA DE PROVEEDOR,
una instancia por industria, en los nichos estrechos que una KB por industria
censa. Esta flota tiene 12 industrias y 9 de ellas ya tienen su variante.

QUE DISCRIMINA Y QUE NO (medido, no supuesto)
---------------------------------------------
  delta = pushed_at - created_at:  DEBIL. Capturo 11s y 111s, pero un miembro
    de la misma familia da 733.779s (8,5 dias). No se puede usar solo.
  estrellas=0 + tamano<25KB:       NECESARIO, NO SUFICIENTE (un repo real
    pequeno y nuevo tambien los cumple).
  handle con sufijo numerico:      FUERTE (21/23), pero no cierra.
  PLANTILLA CRUZADA DE VERTICAL:   EL DISCRIMINADOR DECISIVO. El mismo tallo de
    nombre con >=3 sustantivos de industria distintos no ocurre por azar.
  proveedor comun en el README:    CONFIRMATORIO. Cierra el caso.

LA REGLA DE SALIDA: ningun indicio individual condena. Se exige el tallo
cruzado o el proveedor comun. Lo demas solo PUNTUA.

TAMBIEN TRAE: el normalizador de licencia del pass.
  El invariante MIT de esta KB (`957 B / 04911f2a5124`, cycle 53) NO se
  reprodujo bajo NINGUNO de 5 cortes sobre 6 ficheros MIT de este pass. El que
  SI reproduce es: quitar la linea de copyright Y la linea de titulo ->
  1022 B en 6/6, sha256_12 `21a2121221d2` en 5/6.
  El disidente es el MISMO TEXTO RE-AJUSTADO DE LINEA: 1022 B identicos, hash
  distinto. ==> EL RECUENTO DE BYTES ES INVARIANTE AL AJUSTE DE LINEA Y EL HASH
  NO. Para identificar una licencia el byte-count es lo ROBUSTO y el hash lo
  FRAGIL, que es lo contrario de lo que supone un verificador de SBOM por hash.

NO EJECUTA CODIGO DE TERCEROS. Sin dependencias. Sin red en el self-test.

Uso:
    python3 -I detector_sembrado.py --self-test
    python3 -I detector_sembrado.py --censo account-erasure   (requiere gh)
"""

import json
import re
import subprocess
import sys
from datetime import datetime

LIMPIO = "LIMPIO"
SOSPECHOSO = "SOSPECHOSO"
SEMBRADO = "SEMBRADO"

# Sustantivos de vertical observados en la familia medida. Se usan para
# detectar la plantilla cruzada; ampliar esta lista es seguro.
VERTICALES = (
    "game", "legal", "fintech", "patient", "health", "edtech", "learner",
    "ecommerce", "marketplace", "media", "creator", "logistics", "nonprofit",
    "property", "tenant", "technician", "fieldservice", "course", "donor",
    "seller", "travel", "energy", "auto", "retail", "insurance",
)

SUFIJO_NUM = re.compile(r"\d{3,}$")


def _dt(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def delta_segundos(creado, empujado):
    """Segundos entre creacion y ultimo empuje. Discriminador DEBIL."""
    return int((_dt(empujado) - _dt(creado)).total_seconds())


def tallo(nombre):
    """Quita los sustantivos de vertical del nombre y devuelve el tallo.

    `game-account-erasure` y `edtech-account-erasure` comparten el tallo
    `account-erasure`. Ese es el discriminador decisivo.
    """
    partes = [p for p in re.split(r"[-_/]", nombre.lower()) if p]
    return "-".join(p for p in partes if p not in VERTICALES)


def verticales_de(nombre):
    partes = {p for p in re.split(r"[-_/]", nombre.lower()) if p}
    return partes & set(VERTICALES)


def puntuar(repo):
    """Puntua UN repo. Devuelve (puntos, motivos). No condena por si solo."""
    pts = 0
    motivos = []
    if repo.get("stars", 0) == 0:
        pts += 1
        motivos.append("estrellas=0")
    if 0 < repo.get("size_kb", 0) <= 25:
        pts += 1
        motivos.append("tamano<=25KB")
    dueno = repo.get("full_name", "/").split("/")[0]
    if SUFIJO_NUM.search(dueno):
        pts += 2
        motivos.append("handle con sufijo numerico")
    c, p = repo.get("created_at"), repo.get("pushed_at")
    if c and p and delta_segundos(c, p) < 600:
        pts += 1
        motivos.append("delta creacion->empuje < 600s")
    if repo.get("license") == "MIT":
        pts += 1
        motivos.append("MIT")
    return pts, motivos


def clasificar_censo(repos, proveedores=None):
    """Clasifica un censo ENTERO. La familia solo es visible en conjunto.

    Un repo aislado NUNCA se declara SEMBRADO sin tallo cruzado o proveedor
    comun: esa es la regla de salida del detector.
    """
    proveedores = proveedores or {}
    por_tallo = {}
    for r in repos:
        nombre = r.get("full_name", "").split("/")[-1]
        t = tallo(nombre)
        if t:
            por_tallo.setdefault(t, set()).update(verticales_de(nombre))

    tallos_cruzados = {t for t, v in por_tallo.items() if len(v) >= 3}

    por_proveedor = {}
    for full, prov in proveedores.items():
        if prov:
            por_proveedor.setdefault(prov, set()).add(full.split("/")[0])
    proveedores_compartidos = {
        p for p, duenos in por_proveedor.items() if len(duenos) >= 3
    }

    salida = []
    for r in repos:
        full = r.get("full_name", "")
        nombre = full.split("/")[-1]
        pts, motivos = puntuar(r)
        t = tallo(nombre)
        cruzado = t in tallos_cruzados
        prov = proveedores.get(full)
        prov_comp = prov in proveedores_compartidos if prov else False
        if cruzado:
            motivos.append(f"tallo cruzado de vertical: '{t}'")
        if prov_comp:
            motivos.append(f"proveedor comun entre duenos: {prov}")
        if (cruzado or prov_comp) and pts >= 2:
            estado = SEMBRADO
        elif pts >= 3:
            estado = SOSPECHOSO
        else:
            estado = LIMPIO
        salida.append({"full_name": full, "estado": estado,
                       "puntos": pts, "motivos": motivos})
    return salida


def normalizar_licencia(texto):
    """Corte del cycle 54: fuera la linea de copyright Y la de titulo.

    Devuelve (bytes, sha256_12). El byte-count es invariante al ajuste de
    linea; el hash NO lo es.
    """
    import hashlib
    lineas = []
    for ln in texto.splitlines():
        s = ln.strip().lower()
        if s.startswith("copyright"):
            continue
        if s in ("mit license", "the mit license", "mit licence"):
            continue
        lineas.append(ln)
    while lineas and not lineas[0].strip():
        lineas.pop(0)
    cuerpo = "\n".join(lineas)
    return len(cuerpo.encode()), hashlib.sha256(cuerpo.encode()).hexdigest()[:12]


def _gh_censo(termino, n=40):
    r = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories",
         "-f", f"q={termino} in:name", "-f", f"per_page={n}"],
        capture_output=True, text=True)
    if r.returncode != 0:
        return None
    d = json.loads(r.stdout)
    return [{"full_name": i["full_name"], "stars": i["stargazers_count"],
             "size_kb": i["size"],
             "license": (i.get("license") or {}).get("spdx_id"),
             "created_at": i["created_at"], "pushed_at": i["pushed_at"]}
            for i in d.get("items", [])]


# --------------------------------------------------------------------------
# SELF-TEST: fixtures REALES medidos el 2026-12-15, positivos y negativos.
# --------------------------------------------------------------------------

FAMILIA = [
    ("SullivanReed9648/property-account-erasure", 0, 12, "MIT",
     "2026-09-27T00:00:00Z", "2026-09-27T00:08:00Z"),
    ("EthanBrooks6593/edtech-account-erasure", 0, 16, "MIT",
     "2026-09-30T00:00:00Z", "2026-09-30T00:02:00Z"),
    ("EthanBrooks6593/game-account-erasure", 0, 9, "MIT",
     "2026-10-02T00:00:00Z", "2026-10-02T00:00:11Z"),
    ("OwenSullivan6849/ecommerce-account-erasure", 0, 13, "MIT",
     "2026-10-26T00:00:00Z", "2026-10-26T00:05:00Z"),
    ("NilsBerg9082/media-account-erasure", 0, 7, "MIT",
     "2026-09-17T00:00:00Z", "2026-09-17T00:01:00Z"),
    ("FinnianFox6458/logistics-account-erasure", 0, 16, "MIT",
     "2026-10-02T20:16:38Z", "2026-10-02T20:16:49Z"),
    ("EmilWinter9086/legal-account-erasure", 0, 14, "MIT",
     "2026-12-08T00:00:00Z", "2026-12-08T00:03:00Z"),
    ("BrockFletcher8721/patient-account-erasure-java", 0, 13, "MIT",
     "2026-09-27T00:00:00Z", "2026-09-27T00:09:00Z"),
]

# Negativos: repos reales verificados en los dos canales en este mismo pass.
REALES = [
    ("heroiclabs/nakama", 13885, 180000, "Apache-2.0",
     "2017-01-14T00:00:00Z", "2026-12-14T00:00:00Z"),
    ("ethyca/fides", 484, 90000, "Apache-2.0",
     "2021-01-01T00:00:00Z", "2026-08-06T00:00:00Z"),
    ("lupidan/apple-signin-unity", 751, 3956, "MIT",
     "2019-06-01T00:00:00Z", "2026-09-13T00:00:00Z"),
    ("Timothylock/go-signin-with-apple", 251, 118, "MIT",
     "2019-06-01T00:00:00Z", "2026-12-07T00:00:00Z"),
]

MIT_AJUSTADO = """MIT License

Copyright (c) 2019 Alguien

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software, to deal in the Software without restriction.

THE SOFTWARE IS PROVIDED "AS IS".
"""

MIT_UNA_LINEA = """Copyright (c) 2019 Otro

Permission is hereby granted, free of charge, to any person obtaining a copy of this software, to deal in the Software without restriction.

THE SOFTWARE IS PROVIDED "AS IS".
"""


def _mk(t):
    return {"full_name": t[0], "stars": t[1], "size_kb": t[2],
            "license": t[3], "created_at": t[4], "pushed_at": t[5]}


def self_test():
    n = 0

    # --- tallo y verticales -------------------------------------------
    assert tallo("game-account-erasure") == "account-erasure"; n += 1
    assert tallo("edtech-account-erasure") == "account-erasure"; n += 1
    assert tallo("patient-account-erasure-java") == "account-erasure-java"; n += 1
    assert verticales_de("game-account-erasure") == {"game"}; n += 1
    assert verticales_de("course-marketplace-seller-erasure") == {
        "course", "marketplace", "seller"}; n += 1
    assert tallo("nakama") == "nakama"; n += 1
    assert verticales_de("nakama") == set(); n += 1

    # --- delta ---------------------------------------------------------
    assert delta_segundos("2026-10-02T20:16:38Z", "2026-10-02T20:16:49Z") == 11; n += 1
    assert delta_segundos("2026-09-18T02:15:25Z", "2026-09-18T02:17:16Z") == 111; n += 1

    # --- la familia entera sale SEMBRADO --------------------------------
    provs = {t[0]: "api.infrai.cc" for t in FAMILIA}
    res = clasificar_censo([_mk(t) for t in FAMILIA], provs)
    assert len(res) == len(FAMILIA); n += 1
    assert all(r["estado"] == SEMBRADO for r in res), \
        [r for r in res if r["estado"] != SEMBRADO]; n += 1
    assert any("tallo cruzado" in m for r in res for m in r["motivos"]); n += 1
    assert any("proveedor comun" in m for r in res for m in r["motivos"]); n += 1

    # --- los repos reales salen LIMPIO ----------------------------------
    res2 = clasificar_censo([_mk(t) for t in REALES], {})
    assert all(r["estado"] == LIMPIO for r in res2), \
        [r for r in res2 if r["estado"] != LIMPIO]; n += 1
    assert len(res2) == 4; n += 1

    # --- REGLA DE SALIDA: un repo aislado NO se condena ------------------
    solo = clasificar_censo([_mk(FAMILIA[5])], {})
    assert solo[0]["estado"] != SEMBRADO, \
        "un repo aislado no puede declararse SEMBRADO"; n += 1
    assert solo[0]["estado"] == SOSPECHOSO; n += 1

    # --- dos verticales no bastan: hace falta el tercero -----------------
    dos = clasificar_censo([_mk(FAMILIA[1]), _mk(FAMILIA[2])], {})
    assert all(r["estado"] != SEMBRADO for r in dos), \
        "dos verticales no deben bastar para SEMBRADO"; n += 1
    tres = clasificar_censo(
        [_mk(FAMILIA[1]), _mk(FAMILIA[2]), _mk(FAMILIA[4])], {})
    assert all(r["estado"] == SEMBRADO for r in tres), \
        "tres verticales con el mismo tallo si deben bastar"; n += 1

    # --- proveedor comun solo cuenta con >=3 duenos distintos -----------
    pocos = clasificar_censo(
        [_mk(FAMILIA[1]), _mk(FAMILIA[2])],
        {FAMILIA[1][0]: "api.infrai.cc", FAMILIA[2][0]: "api.infrai.cc"})
    assert all(r["estado"] != SEMBRADO for r in pocos), \
        "un solo dueno no es proveedor compartido"; n += 1

    # --- puntuacion ------------------------------------------------------
    pts, _ = puntuar(_mk(FAMILIA[5]))
    assert pts >= 3, pts; n += 1
    pts2, _ = puntuar(_mk(REALES[0]))
    assert pts2 == 0, pts2; n += 1
    pts3, mot3 = puntuar(_mk(REALES[2]))
    assert "MIT" in mot3 and pts3 == 1, (pts3, mot3); n += 1

    # --- normalizador de licencia: byte-count invariante al ajuste ------
    b1, h1 = normalizar_licencia(MIT_AJUSTADO)
    b2, h2 = normalizar_licencia(MIT_UNA_LINEA)
    assert b1 == b2, (b1, b2); n += 1
    assert h1 != h2, "el hash DEBE diferir con el reajuste de linea"; n += 1
    assert "copyright" not in "\n".join(
        l for l in MIT_AJUSTADO.splitlines()
        if not l.strip().lower().startswith("copyright")).lower(); n += 1
    b3, _ = normalizar_licencia("Copyright (c) X\n\nABC\n")
    assert b3 == len("ABC"), b3; n += 1
    b4, h4 = normalizar_licencia("MIT License\n\nCopyright (c) Y\n\nABC\n")
    assert b4 == len("ABC") and h4 == normalizar_licencia("ABC")[1]; n += 1

    # --- el detector no depende de la red --------------------------------
    assert clasificar_censo([], {}) == []; n += 1
    assert puntuar({"full_name": "a/b"})[0] == 1; n += 1

    print(f"self-test OK: {n} aserciones")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if "--censo" in argv:
        term = argv[argv.index("--censo") + 1]
        repos = _gh_censo(term)
        if repos is None:
            print("gh api fallo", file=sys.stderr)
            return 2
        print(f"censo '{term} in:name' -> {len(repos)} repos")
        for r in clasificar_censo(repos, {}):
            print(f"  {r['estado']:<11} pts={r['puntos']} {r['full_name']}")
            for m in r["motivos"]:
                print(f"      - {m}")
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
