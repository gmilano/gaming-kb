#!/usr/bin/env python3
"""c63 — LA REGLA DEL CORTE DECLARADO (nominacion n2 del cycle 62 + 68-L1 de enterprise).

Publica TODA cifra de bytes en SUS DOS CONVENCIONES:
  crudo   = el fichero entero, tal cual lo sirve el servidor
  rstrip  = el fichero menos su(s) salto(s) de linea final(es)  <-- lo que deja $(curl ...)

Y marca la fila de CONTROL: un fichero SIN salto final reproduce IDENTICO en las dos,
asi que NO distingue las convenciones y NO puede validar ninguna (68-L1 de enterprise).

Uso:  doble_corte.py <url> [<url> ...]
Sin red: pasar ficheros locales con file://
"""
import hashlib, sys, urllib.request

def medir(url):
    if url.startswith('file://'):
        raw = open(url[7:], 'rb').read()
        code = 200
    else:
        req = urllib.request.Request(url, headers={'User-Agent': 'kb-ingest'})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read(); code = r.status
    cut = raw.rstrip(b'\n')
    return {
        'url': url, 'http': code,
        'crudo_b': len(raw), 'crudo_h': hashlib.sha256(raw).hexdigest()[:12],
        'rstrip_b': len(cut), 'rstrip_h': hashlib.sha256(cut).hexdigest()[:12],
        'delta': len(raw) - len(cut),
    }

if __name__ == '__main__':
    print(f"{'fichero':<52} {'HTTP':<5} {'crudo B':>9} {'crudo h':<13} {'rstrip B':>9} {'rstrip h':<13} {'d':>2} control")
    for u in sys.argv[1:]:
        try:
            m = medir(u)
        except Exception as e:
            print(f"{u[-52:]:<52} ERROR {e}"); continue
        # CONTROL DE CONVENCION: delta 0 => el fichero no distingue las dos convenciones
        ctrl = 'SI <= NO VALIDA LA CONVENCION' if m['delta'] == 0 else ''
        print(f"{u.split('://')[-1][-52:]:<52} {m['http']:<5} {m['crudo_b']:>9} {m['crudo_h']:<13} "
              f"{m['rstrip_b']:>9} {m['rstrip_h']:<13} {m['delta']:>2} {ctrl}")
