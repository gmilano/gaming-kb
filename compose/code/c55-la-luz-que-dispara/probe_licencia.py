#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
c55 — Sonda de identidad de licencia con guarda de tipo, AHORA CON TIER BSD-3-CLAUSE.

Uso:  python3 -I probe_licencia.py LICENSE [LICENSE...]

Continua la Receta 176 (cycle 49), que publico las sondas de MIT y Apache-2.0 como
CODIGO tras medir que la constante publicada como PROSA volvio 0/3. Este fichero
anade el tier de BSD-3-Clause **y documenta que ese tier FALLA**, que es el
resultado del cycle 55.

CONSTANTES VIGENTES (re-medidas en el cycle 55 sobre el plano de la luz que dispara):
  Apache-2.0   cuerpo TERMS..END OF TERMS   9984 B / 2fe6060f4405   (1/1 este pass)
  MIT-A        sin titulo ni copyright      1023 B / f9c4c77baa38   (9/9 este pass)
  MIT-B        ademas sin lineas en blanco  1020 B / ee796286d939   (9/9 este pass)

  BSD-3-Clause  NO TIENE CONSTANTE. Ver nota al pie.
"""
import sys
import hashlib


def clasificar(t):
    """Tier 0: comprobar que el texto ES de la licencia que se cree, antes de medir.

    Leccion del cycle 48: la sonda del MIT sin guarda de tipo devolvio 15.566 para
    una MPL-2.0 y 33.449 para una AGPL-3.0 — numeros con pinta de validos.
    """
    head = t[:400].lower()
    low = t[:1500].lower()
    if b'apache license' in head:
        return 'apache'
    if b'mit license' in head or b'permission is hereby granted, free of charge' in low:
        return 'mit'
    if (b'redistribution and use in source and binary forms' in low
            and b'neither the name' in t.lower()):
        return 'bsd3'
    if b'this is free and unencumbered software released into the public domain' in low:
        return 'unlicense'
    return 'desconocida'


def medir(path):
    t = open(path, 'rb').read().replace(b'\r', b'')   # el CR fuera, leccion del cycle 46
    tipo = clasificar(t)
    nombre = path.split('/')[-1]

    if tipo == 'apache':
        i = t.find(b'TERMS AND CONDITIONS')
        j = t.find(b'END OF TERMS AND CONDITIONS')
        if i < 0 or j < 0:
            return f'{nombre}: APACHE? marcadores ausentes'
        b = t[i:j]                                     # fuera el APPENDIX, que cada repo rellena
        return f'{nombre}: Apache-2.0 {len(b)} {hashlib.sha256(b).hexdigest()[:12]}'

    if tipo == 'mit':
        keep = [l for l in t.split(b'\n')
                if not l.lower().startswith(b'mit license')
                and not l.lower().startswith(b'copyright')]
        v1 = b'\n'.join(keep).lstrip(b'\n')             # variante A
        v2 = b'\n'.join([l for l in keep if l.strip()])  # variante B: sin lineas en blanco
        return (f'{nombre}: MIT-A {len(v1)} {hashlib.sha256(v1).hexdigest()[:12]}  '
                f'MIT-B {len(v2)} {hashlib.sha256(v2).hexdigest()[:12]}')

    if tipo == 'bsd3':
        # Se quita la linea de copyright y las lineas en blanco, igual que en MIT-B.
        # NO BASTA: ver NOTA_BSD3. Se devuelve el numero para que el proximo pass
        # pueda reproducir el FALLO, no para citarlo como constante.
        keep = [l for l in t.split(b'\n') if not l.lower().strip().startswith(b'copyright')]
        v = b'\n'.join([l for l in keep if l.strip()])
        return (f'{nombre}: BSD-3-Clause {len(v)} {hashlib.sha256(v).hexdigest()[:12]} '
                f'[NO ES CONSTANTE — ver NOTA_BSD3]')

    if tipo == 'unlicense':
        return f'{nombre}: Unlicense {len(t)} {hashlib.sha256(t).hexdigest()[:12]}'

    return f'{nombre}: OTRA/DESCONOCIDA {len(t)} {t[:60]!r}'


NOTA_BSD3 = """
NOTA_BSD3 — POR QUE BSD-3-CLAUSE NO TIENE CONSTANTE DE BYTES (cycle 55)
=======================================================================
Medido este pass, con la normalizacion de arriba:

  electronicarts/IRIS               crudo 1513 B -> 1433 B / 706f1fd00f6a
  electronicarts/IRIS-Unreal-Plugin crudo 1503 B -> 1433 B / 706f1fd00f6a   (2/2)
  google/leveldb                    crudo 1484 B -> 1348 B / 7657ec3702b5
  numpy/numpy                       crudo 1543 B -> 1427 B / 10d90eb6a959
  protocolbuffers/protobuf          crudo 1732 B -> 1607 B / 9d1c8e14dfc0

=> 2/2 DENTRO del mismo titular y 0/3 FUERA de el. El 2/2 no es un invariante:
   es el mismo fichero de EA dos veces, y su unica diferencia real es el ANO del
   copyright ('2023-2026' contra '2024') mas unos saltos finales.

DOS CAUSAS INDEPENDIENTES, las dos verificadas leyendo los ficheros:

  (a) La clausula 3 mete el NOMBRE DEL TITULAR DENTRO DEL CUERPO NORMATIVO:
      'Neither the name of Electronic Arts, Inc.' / '...of Google Inc.'. No es una
      cabecera separable como el titulo del MIT ni un apendice separable como el de
      Apache: es texto operativo. numpy ni siquiera usa esa redaccion.

  (b) El cuerpo va PLEGADO A DISTINTO ANCHO en cada repo: 13 lineas en EA
      (un parrafo por linea) contra 27 / 30 / 32 en leveldb / numpy / protobuf.

=> LA LEY DE FLOTA QUEDA ACOTADA, NO REFUTADA: 'una licencia tiene identidad de
   bytes' vale cuando su campo variable es SEPARABLE (titulo en MIT, apendice en
   Apache-2.0). BSD-3-Clause es el contraejemplo, y por eso no se publica par
   alguno para ella. Quien quiera uno tendra que normalizar tambien el PLEGADO y
   el nombre dentro de la clausula 3 — y entonces ya no estara midiendo el fichero
   sino una reescritura suya.
"""

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        print(NOTA_BSD3)
        sys.exit(2)
    for p in sys.argv[1:]:
        print(medir(p))
