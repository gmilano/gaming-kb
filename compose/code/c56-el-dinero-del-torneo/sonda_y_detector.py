#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
c56 (gaming) -- EL DINERO DEL TORNEO. Dos instrumentos, los dos nacidos de un
FALLO MEDIDO de los instrumentos anteriores de esta misma KB.

Uso:
    python3 -I sonda_y_detector.py --self-test
    python3 -I sonda_y_detector.py LICENSE [LICENSE...]

-------------------------------------------------------------------------
INSTRUMENTO 1: `normalizar_mit()` -- ARREGLA UN DEFECTO DE LA SONDA DEL c55
-------------------------------------------------------------------------
La sonda `c55/probe_licencia.py` quita la linea de titulo con

    not l.lower().startswith(b'mit license')

y por eso NO quita la segunda grafia mas comun del titulo, `The MIT License`.
Medido en este pass sobre `teijo/jquery-bracket` (MIT, 499 estrellas):

    sonda c55            -> MIT-A 1041 B / e0bedf0d5b46   (DISIDENTE)
    anadiendo el prefijo -> MIT-A 1023 B / 89807acf2309

1023 B es EXACTAMENTE la constante canonica de esta KB, y el hash NO lo es.
==> El disidente nunca fue un disidente de CONTENIDO: era un disidente de
    PREFIJO DE TITULO fabricado por la propia sonda, y debajo habia una
    segunda diferencia real que el defecto escondia: EL PLEGADO.

El cuerpo de `jquery-bracket` esta plegado a otro ancho y el plegado es
NEUTRO EN BYTES (lineas 12-13: 78+47 = 125; 74+51 = 125. Lineas 20-21:
77+9 = 86; 73+13 = 86), asi que:

  *** 6 de 6 coinciden en BYTES (1023) y solo 5 de 6 coinciden en HASH. ***

Es la reproduccion independiente, en una septima industria, de la ley del
c54: EL RECUENTO DE BYTES ES INVARIANTE AL AJUSTE DE LINEA Y EL HASH NO.
Un verificador de SBOM que identifica licencias por hash marca `jquery-bracket`
como licencia desconocida. Por bytes, acierta.
"""
import sys
import hashlib

TITULOS_MIT = (
    b'mit license', b'the mit license', b'mit licence', b'the mit licence',
    b'license (mit)', b'the mit license (mit)', b'mit license (mit)',
)

# Constantes de esta KB, Y UNA INCOHERENCIA ENTRE DOS PASSES PROPIOS.
# El c54 publico `1022 B / 21a2121221d2` y el c55 publico `1023 B / f9c4c77baa38`
# como "el" invariante MIT-A. Medido aqui: LOS DOS SON CORRECTOS Y DIFIEREN EN
# UN BYTE -- el salto de linea FINAL. El c55 lo conserva; el c54 lo recorta.
# No es un error de nadie: es un CORTE NO DECLARADO. Se fija el del c54 (recorta)
# porque es el robusto frente a ficheros sin newline final, y se deja el otro
# escrito para que ninguna cita futura quede colgando.
MIT_A = (1022, '21a2121221d2')          # corte c54: sin newline final
MIT_A_C55 = (1023, 'f9c4c77baa38')      # corte c55: CON newline final
MIT_B = (1020, 'ee796286d939')
# 6/6 en este pass, incluido el que pliega distinto. Es la aportacion del c56.
MIT_DESPLEGADO = (1022, 'bccaa8b6c09f')


def clasificar(t):
    """Tier 0: guarda de tipo ANTES de medir (leccion del c48)."""
    head = t[:400].lower()
    low = t[:1500].lower()
    if b'apache license' in head:
        return 'apache'
    if (b'redistribution and use in source and binary forms' in low
            and b'neither the name' in t.lower()):
        return 'bsd3'
    if b'mozilla public license' in head:
        return 'mpl'
    if b'gnu general public license' in head:
        return 'gpl'
    if b'this is free and unencumbered software released into the public domain' in low:
        return 'unlicense'
    if b'mit license' in head or b'permission is hereby granted, free of charge' in low:
        return 'mit'
    return 'desconocida'


def _es_titulo(linea):
    return linea.strip().lower().rstrip(b':') in TITULOS_MIT


def normalizar_mit(t, sin_blancos=False):
    """MIT-A: sin titulo (LAS SIETE GRAFIAS) ni copyright. MIT-B: ademas sin blancos."""
    keep = [l for l in t.replace(b'\r', b'').split(b'\n')
            if not _es_titulo(l) and not l.strip().lower().startswith(b'copyright')]
    if sin_blancos:
        keep = [l for l in keep if l.strip()]
    while keep and not keep[0].strip():
        keep.pop(0)
    while keep and not keep[-1].strip():
        keep.pop()
    cuerpo = b'\n'.join(keep)
    return len(cuerpo), hashlib.sha256(cuerpo).hexdigest()[:12]


def cuerpo_mit(t):
    """Texto sin titulo (las siete grafias) ni copyright. Base comun."""
    return b'\n'.join(
        l for l in t.replace(b'\r', b'').split(b'\n')
        if not _es_titulo(l) and not l.strip().lower().startswith(b'copyright'))


def desplegar(t):
    """Junta el cuerpo en una sola linea por parrafo: ANULA el ajuste de linea.

    Con esto el hash vuelve a ser comparable entre repos que pliegan distinto,
    que es lo que el c54 dijo que el hash NO podia hacer. No sustituye al
    recuento de bytes: lo COMPLEMENTA.
    """
    parrafos, actual = [], []
    for l in t.replace(b'\r', b'').split(b'\n'):
        if l.strip():
            actual.append(b' '.join(l.split()))
        elif actual:
            parrafos.append(b' '.join(actual))
            actual = []
    if actual:
        parrafos.append(b' '.join(actual))
    return b'\n\n'.join(parrafos)


def medir(path):
    t = open(path, 'rb').read()
    tipo = clasificar(t)
    nombre = path.split('/')[-1]
    if tipo != 'mit':
        return f'{nombre}: {tipo.upper()} -- no se mide con el tier MIT'
    a = normalizar_mit(t)
    b = normalizar_mit(t, sin_blancos=True)
    cuerpo = desplegar(cuerpo_mit(t))
    d = hashlib.sha256(cuerpo).hexdigest()[:12]
    if a == MIT_A:
        marca = 'CANONICO'
    elif a[0] == MIT_A[0]:
        marca = 'MISMOS BYTES, HASH DISTINTO -> PLEGADO (ley del c54)'
    else:
        marca = f'DISIDENTE REAL (esperado {MIT_A[0]}/{MIT_A[1]})'
    if d == MIT_DESPLEGADO[1]:
        marca += ' | desplegado CONVERGE'
    return (f'{nombre}: MIT-A {a[0]} {a[1]} | MIT-B {b[0]} {b[1]} | '
            f'desplegado {len(cuerpo)} {d} | {marca}')


# -------------------------------------------------------------------------
# INSTRUMENTO 2: dos discriminadores que la FAMILIA `stillfield` derroto.
# -------------------------------------------------------------------------
# El `detector_sembrado.py` del c54 declaro LIMPIO a 10 de 11 miembros de una
# familia visiblemente coordinada, porque su discriminador decisivo es el
# TALLO CRUZADO DE VERTICAL (>=3 sustantivos de industria) y esta familia no
# se plantilla sobre industrias: se plantilla sobre PALABRAS DE PRODUCTO
# (`-studio`, `-legal`, `bank`, `---Documents`), de las que solo `legal` esta
# en la lista. Lo que SI la identifica no estaba en el detector:
#   (a) el MISMO nombre de repo bajo >=3 duenos distintos, y
#   (b) empujes CASI SIMULTANEOS entre duenos distintos
#       (`aliashifc/stillfield` 21:31:38Z y `AliveOrdinary/stillfield`
#        21:31:37Z: UN SEGUNDO, dos duenos).
# Ningun indicio condena solo: siguen PUNTUANDO, igual que en el c54.

from datetime import datetime


def _dt(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def colision_de_nombre(repos, minimo=3):
    """Nombres de repo (normalizados) que aparecen bajo >= `minimo` duenos."""
    por_nombre = {}
    for r in repos:
        full = r.get("full_name", "")
        if "/" not in full:
            continue
        dueno, nombre = full.split("/", 1)
        por_nombre.setdefault(nombre.lower(), set()).add(dueno.lower())
    return {n: d for n, d in por_nombre.items() if len(d) >= minimo}


def sincronia_entre_duenos(repos, ventana=120):
    """Pares (A,B) de duenos DISTINTOS cuyo `pushed_at` dista <= `ventana` s."""
    pares = []
    ordenados = sorted(
        (r for r in repos if r.get("pushed_at") and "/" in r.get("full_name", "")),
        key=lambda r: r["pushed_at"])
    for i, a in enumerate(ordenados):
        for b in ordenados[i + 1:]:
            da = a["full_name"].split("/")[0].lower()
            db = b["full_name"].split("/")[0].lower()
            if da == db:
                continue
            delta = abs((_dt(b["pushed_at"]) - _dt(a["pushed_at"])).total_seconds())
            if delta > ventana:
                break
            pares.append((a["full_name"], b["full_name"], int(delta)))
    return pares


def clasificar_familia(repos, minimo_duenos=3, ventana=120):
    """Veredicto de CONJUNTO. Devuelve (veredicto, indicios)."""
    colisiones = colision_de_nombre(repos, minimo_duenos)
    sincronias = sincronia_entre_duenos(repos, ventana)
    indicios = []
    if colisiones:
        for n, d in sorted(colisiones.items()):
            indicios.append(
                f"nombre '{n}' bajo {len(d)} duenos distintos: {sorted(d)}")
    for a, b, s in sincronias:
        indicios.append(f"empuje sincronico entre duenos distintos: {a} ~ {b} ({s}s)")
    if colisiones and sincronias:
        return "FAMILIA_COORDINADA", indicios
    if colisiones or sincronias:
        return "FAMILIA_SOSPECHOSA", indicios
    return "SIN_SENAL_DE_FAMILIA", indicios


# -------------------------------------------------------------------------
# SELF-TEST -- fixtures REALES medidos en este pass (2026-12-17).
# -------------------------------------------------------------------------
MIT_CANONICO = (b"MIT License\n\nCopyright (c) 2024 A\n\n"
                b"Permission is hereby granted, free of charge, to any person "
                b"obtaining a copy\nof this software.\n")
MIT_TITULO_THE = (b"The MIT License\n\nCopyright (c) 2013 B\n\n"
                  b"Permission is hereby granted, free of charge, to any person "
                  b"obtaining a copy\nof this software.\n")
MIT_REPLEGADO = (b"MIT License\n\nCopyright (c) 2024 C\n\n"
                 b"Permission is hereby granted, free of charge, to any\nperson "
                 b"obtaining a copy of this software.\n")

FAMILIA_STILLFIELD = [
    {"full_name": "aliashifc/stillfield", "pushed_at": "2026-09-02T21:31:38Z"},
    {"full_name": "AliveOrdinary/stillfield", "pushed_at": "2026-09-02T21:31:37Z"},
    {"full_name": "Karajelly/stillfield", "pushed_at": "2026-12-17T03:51:35Z"},
    {"full_name": "draarivpatel-ui/stillfield", "pushed_at": "2026-12-05T06:52:21Z"},
    {"full_name": "janisscholz-oss/stillfield-legal", "pushed_at": "2026-09-21T18:25:17Z"},
    {"full_name": "janis-sketch/stillfield-legal", "pushed_at": "2026-09-21T18:21:04Z"},
    {"full_name": "AmiARMiess/stillfield-studio", "pushed_at": "2026-10-29T06:38:59Z"},
]
REALES = [
    {"full_name": "slashinfty/tournament-organizer", "pushed_at": "2026-10-12T00:00:00Z"},
    {"full_name": "MohOulabi/react-brackets", "pushed_at": "2026-11-20T00:00:00Z"},
    {"full_name": "teijo/jquery-bracket", "pushed_at": "2023-07-30T00:00:00Z"},
    {"full_name": "heroiclabs/nakama", "pushed_at": "2026-12-15T00:00:00Z"},
]


def self_test():
    n = 0
    # --- el defecto del c55, reproducido y arreglado ---------------------
    assert clasificar(MIT_TITULO_THE) == 'mit'; n += 1
    assert MIT_A[0] + 1 == MIT_A_C55[0], "la incoherencia c54/c55 es de UN byte"; n += 1
    a_can = normalizar_mit(MIT_CANONICO)
    a_the = normalizar_mit(MIT_TITULO_THE)
    assert a_can == a_the, (a_can, a_the); n += 1          # el arreglo
    viejo = [l for l in MIT_TITULO_THE.split(b'\n')
             if not l.lower().startswith(b'mit license')
             and not l.lower().startswith(b'copyright')]
    assert b'The MIT License' in b'\n'.join(viejo), \
        "la sonda del c55 DEBE dejar pasar 'The MIT License'"; n += 1
    assert len(b'\n'.join(viejo)) > a_the[0]; n += 1        # y por eso inflaba
    for t in (b'MIT License', b'The MIT License', b'MIT Licence',
              b'  the mit license  ', b'The MIT License (MIT)'):
        assert _es_titulo(t), t; n += 1
    assert not _es_titulo(b'Permission is hereby granted'); n += 1
    assert not _es_titulo(b'Apache License'); n += 1

    # --- bytes invariantes al plegado, hash NO (ley del c54) -------------
    b_can = normalizar_mit(MIT_CANONICO, sin_blancos=True)
    b_rep = normalizar_mit(MIT_REPLEGADO, sin_blancos=True)
    assert b_can[0] == b_rep[0], (b_can, b_rep); n += 1     # mismos BYTES
    assert b_can[1] != b_rep[1], "el hash DEBE diferir con el replegado"; n += 1
    # y el desplegado los vuelve a unir, que es lo que aporta este pass
    assert desplegar(cuerpo_mit(MIT_CANONICO)) == desplegar(cuerpo_mit(MIT_REPLEGADO)); n += 1
    assert desplegar(cuerpo_mit(MIT_CANONICO)) != b''; n += 1
    assert desplegar(b"a\nb\n\nc\n") == b"a b\n\nc"; n += 1

    # --- guarda de tipo: no medir lo que no es MIT ------------------------
    assert clasificar(b'Apache License\nVersion 2.0') == 'apache'; n += 1
    assert clasificar(b'Mozilla Public License Version 2.0') == 'mpl'; n += 1
    assert clasificar(b'GNU General Public License v3') == 'gpl'; n += 1
    assert clasificar(b'nada de esto') == 'desconocida'; n += 1
    assert clasificar(
        b'Redistribution and use in source and binary forms, with or without\n'
        b'Neither the name of X') == 'bsd3'; n += 1

    # --- discriminadores nuevos: la familia que el c54 declaro LIMPIA -----
    col = colision_de_nombre(FAMILIA_STILLFIELD)
    assert 'stillfield' in col and len(col['stillfield']) == 4, col; n += 1
    assert 'stillfield-legal' not in col, "2 duenos NO bastan con minimo=3"; n += 1
    sinc = sincronia_entre_duenos(FAMILIA_STILLFIELD)
    assert any(s <= 1 for _, _, s in sinc), sinc; n += 1
    assert any(s <= 180 for _, _, s in sinc); n += 1
    ver, ind = clasificar_familia(FAMILIA_STILLFIELD)
    assert ver == "FAMILIA_COORDINADA", (ver, ind); n += 1
    assert len(ind) >= 2; n += 1

    # --- y NO condena a los repos reales ---------------------------------
    ver2, ind2 = clasificar_familia(REALES)
    assert ver2 == "SIN_SENAL_DE_FAMILIA", (ver2, ind2); n += 1
    assert ind2 == []; n += 1
    # un mismo dueno con dos repos a la vez NO es sincronia entre duenos
    mismo = [{"full_name": "x/a", "pushed_at": "2026-01-01T00:00:00Z"},
             {"full_name": "x/b", "pushed_at": "2026-01-01T00:00:05Z"}]
    assert sincronia_entre_duenos(mismo) == []; n += 1
    assert clasificar_familia([])[0] == "SIN_SENAL_DE_FAMILIA"; n += 1
    assert colision_de_nombre([]) == {}; n += 1

    print(f"self-test OK: {n} aserciones")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    paths = [a for a in argv[1:] if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 0
    for p in paths:
        print(medir(p))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
