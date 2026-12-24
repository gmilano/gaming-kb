#!/usr/bin/env python3
"""
Sonda `61-L3` — EL NOMBRE OBSOLETO QUE PASA DOS CONTROLES.

Medido en gaming cycle 61 (2026-12-24): `ente-io/ente` responde por `git ls-remote`
y por `raw.githubusercontent.com` -- mismo HEAD, mismo LICENSE byte a byte -- y
`search/repositories` lo RECHAZA, porque el nombre canonico es `ente/ente`.

git y raw SIGUEN la redireccion de GitHub en silencio. La API de busqueda NO.
Una KB que verifique "por doble canal" usando git+raw publica el nombre muerto
y lo da por bueno.

TEST FALSABLE, en una linea:

    python3 -I sonda_nombre_canonico.py ente-io/ente

  VEREDICTO esperado si la leccion se sostiene: DESACUERDO
    git=OK  raw=OK  search=RECHAZADO

  Si los tres canales coinciden, `61-L3` queda REFUTADA para ese repo.

Control positivo obligatorio (un nombre vivo debe dar ACUERDO en los tres):

    python3 -I sonda_nombre_canonico.py ente/ente
"""
import json
import subprocess
import sys


def run(cmd, timeout=40):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except Exception as exc:  # noqa: BLE001
        return 1, "", str(exc)


def canal_git(full):
    """git ls-remote --symref: SIGUE redirecciones."""
    rc, out, _ = run(["git", "ls-remote", "--symref",
                      "https://github.com/%s" % full, "HEAD"])
    if rc != 0 or not out.strip():
        return "RECHAZADO", None
    head = [l.split()[0] for l in out.splitlines() if not l.startswith("ref:")]
    return "OK", (head[0][:10] if head else None)


def canal_raw(full, branch="main"):
    """raw.githubusercontent.com: SIGUE redirecciones."""
    for br in (branch, "master"):
        for fn in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
            url = "https://raw.githubusercontent.com/%s/%s/%s" % (full, br, fn)
            rc, out, _ = run(["curl", "-sS", "--max-time", "25",
                              "-o", "/dev/null", "-w", "%{http_code}", url])
            if rc == 0 and out.strip() == "200":
                return "OK", "%s@%s" % (fn, br)
    return "RECHAZADO", None


def canal_search(full):
    """search/repositories: NO sigue redirecciones -> es el canal de la verdad."""
    owner, _, name = full.partition("/")
    rc, out, err = run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", "q=%s user:%s" % (name, owner), "-f", "per_page=5"])
    blob = out or err
    if "cannot be searched" in blob or "Validation Failed" in blob:
        return "RECHAZADO", "la API no conoce a ese propietario"
    try:
        data = json.loads(out)
    except Exception:  # noqa: BLE001
        return "INDETERMINADO", "respuesta no parseable"
    for item in data.get("items", []):
        if item["full_name"].lower() == full.lower():
            return "OK", item["full_name"]
    return "RECHAZADO", "no aparece en resultados"


def main():
    if len(sys.argv) != 2 or "/" not in sys.argv[1]:
        print(__doc__)
        return 2
    full = sys.argv[1].strip().strip("/")

    resultados = {}
    for etiqueta, fn in (("git", canal_git), ("raw", canal_raw),
                         ("search", canal_search)):
        estado, detalle = fn(full)
        resultados[etiqueta] = estado
        print("  %-7s %-14s %s" % (etiqueta, estado, detalle or ""))

    estados = set(resultados.values())
    print()
    if len(estados) == 1:
        print("VEREDICTO: ACUERDO (%s en los tres canales)" % estados.pop())
        print("  -> para este repo, `61-L3` NO se manifiesta.")
        return 0

    print("VEREDICTO: DESACUERDO -> `61-L3` CONFIRMADA para %s" % full)
    if resultados["search"] == "RECHAZADO" and resultados["git"] == "OK":
        print("  -> git y raw siguieron una REDIRECCION. El nombre tabulado esta")
        print("     OBSOLETO. Toma el canonico de `search`, no de git/raw.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
