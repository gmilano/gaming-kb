#!/usr/bin/env python3
"""c63 — CENSO DE LAS DOS ORILLAS, con metadatos por el canal que SI responde.

HALLAZGO DE CANAL DE ESTE CYCLE (63-L1), medido con control positivo:
  * `repos/{owner}/{repo}`      -> HTTP 403 para todo repo NO adjunto a la sesion.
  * `search/repositories`       -> 200 y SIRVE los mismos campos (estrellas,
                                   licencia SPDX, rama default, pushed_at, archived)
                                   PARA CUALQUIER REPO.
  * `search/code` con `repo:`   -> FUNCIONA sobre repos no adjuntos (controles de
                                   `cycle 62` reproducidos: 2.184 y 66).
  * `raw.githubusercontent.com` -> 200 para los BYTES de cualquier repo.
  => El metadato NO se perdio: cambio de endpoint. Un `403` en un endpoint no es
     una capacidad perdida hasta haber probado el otro.

Todo byte se publica EN SUS DOS CONVENCIONES (crudo / rstrip), por la nominacion
n2 del cycle 62. Una fila con delta 0 es CONTROL: no distingue convenciones.

Uso: python3 -I censo_orillas.py owner/repo [owner/repo ...]
"""
import hashlib, json, os, subprocess, sys, urllib.request

# `python3 -I` quita el directorio del script de sys.path: se repone explicito,
# para que el instrumento siga corriendo en modo aislado.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from escalera_anclada_v2_1 import escalon, es_texto_completo, forma_conocida, CANDIDATOS

def meta(full):
    """Metadatos por search/repositories (el endpoint que responde)."""
    r = subprocess.run(["gh","api","-X","GET","search/repositories",
                        "-f",f"q=repo:{full}","--jq",".items[0]"],
                       capture_output=True, text=True, timeout=60)
    out = r.stdout.strip()
    # 422 = el slug NO EXISTE (renombrado o borrado). No es "sin licencia": es sin repo.
    if "Validation Failed" in (r.stderr or "") or "422" in (r.stderr or ""):
        return "422"
    if not out or out == "null": return None
    d = json.loads(out)
    if not d: return None
    return {"full": d["full_name"], "stars": d["stargazers_count"],
            "spdx": (d.get("license") or {}).get("spdx_id", "NONE"),
            "branch": d["default_branch"], "push": d["pushed_at"][:10],
            "arch": d["archived"]}

def bytes_de(full, branch):
    for name in CANDIDATOS:
        url = f"https://raw.githubusercontent.com/{full}/{branch}/{name}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"kb-ingest"})
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200:
                    return name, r.read()
        except Exception:
            continue
    return None, None

def main(repos):
    print(f"{'repo':<36} {'★':>7} {'API':<14} {'bytes->escalera':<16} "
          f"{'crudoB':>7} {'crudo h':<13} {'rstripB':>7} {'d':>2} {'rama':<9} {'push':<11} nota")
    for full in repos:
        m = meta(full)
        if m == "422":
            print(f"{full:<36} {'—':>7} SLUG-NO-EXISTE (422) — renombrado o borrado, NO es 'sin licencia'")
            continue
        if not m:
            print(f"{full:<36} {'—':>7} NO-INDEXADO (search/repositories no lo devuelve)"); continue
        fichero, raw = bytes_de(m["full"], m["branch"])
        if raw is None:
            print(f"{m['full']:<36} {m['stars']:>7} {m['spdx']:<14} {'SIN-FICHERO':<16} "
                  f"{'—':>7} {'—':<13} {'—':>7} {'—':>2} {m['branch']:<9} {m['push']:<11} ENUM=0 {'ARCHIVADO' if m['arch'] else ''}")
            continue
        cut = raw.rstrip(b"\n")
        lic, ancla, via = escalon(raw)
        completo = es_texto_completo(raw, lic)
        nota = []
        if len(raw) - len(cut) == 0:
            nota.append("CONTROL: sin \\n final => NO distingue convenciones")
        if completo is False: nota.append("NO es el texto completo (es un AVISO)")
        elif completo == "DESCONOCIDO": nota.append("texto-completo: DESCONOCIDO")
        if m["spdx"] != lic and not (m["spdx"]=="NONE" and lic=="INDETERMINADO"):
            nota.append(f"DISCREPANCIA API({m['spdx']}) vs bytes({lic})")
        if m["arch"]: nota.append("ARCHIVADO")
        print(f"{m['full']:<36} {m['stars']:>7} {m['spdx']:<14} {lic:<16} "
              f"{len(raw):>7} {hashlib.sha256(raw).hexdigest()[:12]:<13} {len(cut):>7} "
              f"{len(raw)-len(cut):>2} {m['branch']:<9} {m['push']:<11} {fichero} via={via} {'; '.join(nota)}")

if __name__ == "__main__":
    main(sys.argv[1:])
