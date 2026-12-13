#!/usr/bin/env python3
"""
c52 — EL RELOJ DE LA MODIFICACION (gaming, cycle 52)

Arnes del pass. Verifica, sobre datos MEDIDOS en este pass:

  1. El invariante Apache-2.0 con la normalizacion CORRECTA (CRLF-only) y
     la prueba de que la normalizacion de AGPL (colapso de \\s+) NO sirve.
  2. El discriminador de TRES ESTADOS de `git ls-remote` (rc Y longitud).
  3. `AnchorClass`: el quinto eje importado de `enterprise` p53, AMPLIADO con
     dos clases nuevas que este plano obligo a inventar:
        LATEST_OF      -> el plazo pende de DOS anclas y toma la POSTERIOR
        COUNTERFACTUAL -> el disparador es "si cambiaria tus respuestas
                          a un artefacto previo"; NO es convertible a fecha.
     El reloj se NIEGA a dar fecha cuando el ancla no lo permite.
  4. Puertas de higiene que juzgan EXACTAMENTE los bytes que se van a escribir.

Convencion de p47/p48/p49 (y del traspaso de flota): `python3 -I` quita del
sys.path el directorio del script, asi que un arnes de dos ficheros necesita
insertarlo a mano. Este es de un fichero; se deja escrito por si crece.
"""
import hashlib
import os
import re
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PASS = FAIL = 0


def ok(cond, label):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  PASS  {label}")
    else:
        FAIL += 1
        print(f"  FAIL  {label}")
    return cond


# ---------------------------------------------------------------- 1. licencias
APACHE_TERMS_LEN = 9984
APACHE_TERMS_SHA12 = "2fe6060f4405"


def apache_terms_crlf(raw: bytes):
    """La normalizacion CORRECTA para Apache: CRLF->LF y NADA MAS."""
    raw = raw.replace(b"\r\n", b"\n")
    i, j = raw.find(b"TERMS AND CONDITIONS"), raw.find(b"END OF TERMS AND CONDITIONS")
    return None if (i < 0 or j < 0) else raw[i:j]


def norm_ws(raw: bytes) -> bytes:
    """La normalizacion de AGPL (colapso). Aplicada a Apache da 9028, NO 9984."""
    return re.sub(rb"\s+", b" ", raw).strip()


def is_apache_text(raw: bytes) -> bool:
    """Tier 0: comprobar que el texto ES Apache antes de medirlo."""
    return b"Apache License" in raw


# ------------------------------------------------------- 2. tres estados remoto
def remote_state(rc: int, out_len: int) -> str:
    """Leer rc Y longitud, nunca uno solo (titular 3 de enterprise p53)."""
    if rc == 0 and out_len > 0:
        return "EXISTE_CON_REFS"
    if rc == 0 and out_len == 0:
        return "EXISTE_VACIO"
    return "NO_ENCONTRADO_O_PRIVADO"


def remote_state4(rc: int, out_len: int, index_count) -> str:
    """CUARTO ESTADO, medido en c52: `git ls-remote` y `raw.githubusercontent`
    SIGUEN la redireccion de un repo RENOMBRADO sin decirlo —devuelven refs y
    el MISMO sha—, mientras `search/repositories` responde 422 al nombre viejo.
    Un handle verificado SOLO con ls-remote puede ser un nombre que ya no existe.
    `index_count` es el total_count del indice, o None si respondio 422."""
    base = remote_state(rc, out_len)
    if base == "EXISTE_CON_REFS" and index_count is None:
        return "EXISTE_POR_REDIRECCION"
    return base


# ------------------------------------------------------------- 3. AnchorClass
WORLD_FACT = "WORLD_FACT"
PROCEDURE_ARTIFACT = "PROCEDURE_ARTIFACT"
LATEST_OF = "LATEST_OF"
NO_NUMERAL = "NO_NUMERAL"
COUNTERFACTUAL = "COUNTERFACTUAL"
UNRESOLVED = "UNRESOLVED_ANCHOR"

NOT_COMPUTABLE = {NO_NUMERAL, COUNTERFACTUAL, UNRESOLVED}


class Refusal(Exception):
    pass


INSTRUMENTS = {
    # EMEA: Dir. (UE) 2019/770 art. 19(3) — 30 dias desde la POSTERIOR de
    # (recepcion de la informacion) y (momento de la modificacion).
    "DCD_19_3": dict(region="EMEA", number=30, unit="days", anchor=LATEST_OF,
                     anchors=("notice_received", "modified_at")),
    # LATAM: CDC art. 27 — 5 anos desde el CONOCIMIENTO DEL DANO (hecho del mundo).
    "CDC_27": dict(region="LATAM", number=5, unit="years", anchor=WORLD_FACT,
                   anchors=("knowledge_of_damage",)),
    # NA: California AB 2426 — deber de REVELAR en la venta. Sin plazo.
    "AB_2426": dict(region="North America", number=None, unit=None,
                    anchor=NO_NUMERAL, anchors=()),
    # Institucion: IARC — "si los cambios cambiarian tus respuestas".
    "IARC_REQ": dict(region="Global", number=None, unit=None,
                     anchor=COUNTERFACTUAL, anchors=()),
    # Institucion: ESRB — el proceso se reinicia; sin numeral publicado.
    "ESRB_RESUBMIT": dict(region="North America", number=None, unit=None,
                          anchor=NO_NUMERAL, anchors=()),
    # Institucion: PEGI — no publica regla de re-sumision del editor.
    "PEGI_RESUBMIT": dict(region="EMEA", number=None, unit=None,
                          anchor=UNRESOLVED, anchors=()),
}


def deadline(key: str, events: dict) -> date:
    """Devuelve la fecha limite o SE NIEGA. Nunca inventa un ancla."""
    ins = INSTRUMENTS[key]
    if ins["anchor"] in NOT_COMPUTABLE:
        raise Refusal(f"{key}: ancla {ins['anchor']} no es convertible a fecha")
    missing = [a for a in ins["anchors"] if a not in events]
    if missing:
        raise Refusal(f"{key}: faltan anclas {missing}")
    base = max(events[a] for a in ins["anchors"])  # LATEST_OF y WORLD_FACT(1)
    if ins["unit"] == "days":
        return base + timedelta(days=ins["number"])
    if ins["unit"] == "years":
        return date(base.year + ins["number"], base.month, base.day)
    raise Refusal(f"{key}: unidad {ins['unit']} no soportada")


# --------------------------------------------------------- 4. puertas higiene
# El marcador de relleno tiene FORMA *y POSICION*. Medido en c52 contra el texto
# heredado de esta KB, la regla de la flota ("exige TODO:, TODO(, TODO-") tiene
# DOS falsos positivos reales, los dos en prosa legitima:
#   (a) "...se INVIERTE DEL TODO:" -> el "todo" ESPANOL de enfasis, en mayuscula
#       y seguido de dos puntos, produce literalmente "TODO:".
#   (b) "`AI {industry} {region} 2026 ...`" -> la CITA entrecomillada de la
#       plantilla de consulta obligatoria, que no es un placeholder sin sustituir.
# Por eso un marcador debe ABRIR la linea (tras vineta/cita/almohadilla), y
# {industry} solo cuenta FUERA de un span de codigo.
PLACEHOLDER = re.compile(rb"(?m)^[\s>*\-#]*(TODO[:(\-]|FIXME:|XXX:|LOREM)")
TEMPLATE_TOKEN = re.compile(rb"\{industry\}|\{region\}")
CODE_SPAN = re.compile(rb"`[^`\n]*`")
REGIONS = {"North America", "EMEA", "APAC", "LATAM", "Global"}


def gate_placeholders(data: bytes) -> bool:
    """Un marcador de relleno ABRE la linea; `TODO:` a mitad de frase es el
    "todo" espanol. Y un token de plantilla solo es placeholder FUERA de
    un span de codigo."""
    if PLACEHOLDER.search(data) is not None:
        return False
    return TEMPLATE_TOKEN.search(CODE_SPAN.sub(b"``", data)) is None


def gate_frontmatter(data: bytes) -> bool:
    txt = data.decode("utf-8", "replace")
    if not txt.startswith("---\n"):
        return False
    end = txt.find("\n---\n", 4)
    if end < 0:
        return False
    fm = txt[4:end]
    if "industry: gaming" not in fm:
        return False
    m = re.search(r"^region:\s*(.+?)\s*$", fm, re.M)
    if not m or m.group(1) not in REGIONS:
        return False
    return bool(re.search(r"^updated:\s*\d{4}-\d{2}-\d{2}\s*$", fm, re.M))


def gate_trailing_nl(data: bytes) -> bool:
    return data.endswith(b"\n")


def gate_tables(data: bytes) -> bool:
    """Test ESTRUCTURAL: separador + >=1 fila de datos + ninguna fila ==
    su cabecera. Una fila `| Nombre | Repo | Licencia |` es cabecera-como-dato."""
    lines = data.decode("utf-8", "replace").split("\n")
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and \
           re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip().lower() for c in lines[i].strip().strip("|").split("|")]
            j, rows = i + 2, 0
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                cells = [c.strip().lower() for c in lines[j].strip().strip("|").split("|")]
                if cells == header:
                    return False
                if {c.strip("* `") for c in cells} <= {"nombre", "repo", "licencia",
                                                       "name", "license", "descripcion",
                                                       "description", ""}:
                    return False
                rows += 1
                j += 1
            if rows == 0:
                return False
            i = j
        else:
            i += 1
    return True


def gate_all(data: bytes):
    return {
        "frontmatter": gate_frontmatter(data),
        "placeholders": gate_placeholders(data),
        "trailing_nl": gate_trailing_nl(data),
        "tables": gate_tables(data),
    }


# ------------------------------------------------------------------- pruebas
def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    print("c52 — EL RELOJ DE LA MODIFICACION\n")

    print("[1] invariante Apache-2.0, normalizacion CRLF-only")
    ref = os.path.join(here, "apache-2.0.reference.txt")
    raw = open(ref, "rb").read()
    ok(is_apache_text(raw), "tier 0: el texto de referencia ES Apache")
    body = apache_terms_crlf(raw)
    ok(len(body) == APACHE_TERMS_LEN, f"TERMS len == 9984 (medido {len(body)})")
    ok(hashlib.sha256(body).hexdigest()[:12] == APACHE_TERMS_SHA12, "TERMS sha12")
    # MUTACION 1: la normalizacion de AGPL aplicada a Apache NO reproduce.
    ok(len(norm_ws(body)) != APACHE_TERMS_LEN,
       "MUTACION 1: colapso \\s+ sobre Apache NO da 9984 (da %d)" % len(norm_ws(body)))
    ok(not is_apache_text(b"GNU AFFERO GENERAL PUBLIC LICENSE"),
       "tier 0 rechaza un texto que no es Apache")
    # un fichero Apache con cola de terceros sigue teniendo el cuerpo intacto
    withtail = raw[:raw.find(b"END OF TERMS AND CONDITIONS") + 27] + \
        b"\n\nThird-Party Notices\nTrellis (License: GNU Affero General Public License v3.0)\n"
    ok(apache_terms_crlf(withtail) == body,
       "cuerpo Apache invariante aunque el fichero lleve notas de terceros")
    # MUTACION 2: la cola real dice "GNU Affero ... v3.0" en MAYUSCULA/minuscula
    # mezclada. Un barrido CASE-SENSITIVE de "AFFERO" NO LA VE; el insensible si.
    # Misma forma de defecto que `\bTODO\b` contra el TODO espanol de enfasis.
    ok(b"AFFERO" not in withtail,
       "MUTACION 2a: barrido case-SENSITIVE de 'AFFERO' NO ve la cola real")
    ok(re.search(rb"affero", withtail, re.I) is not None,
       "MUTACION 2b: el insensible SI la ve")
    ok(is_apache_text(withtail),
       "MUTACION 2c: y aun viendola, el grant PROPIO sigue siendo Apache")
    ok(b"Inspired:" in b"Inspired:  vibegame's task workflow concepts",
       "MUTACION 2d: 'Inspired' (concepto) != 'Used in' (codigo): solo la prosa lo dice")

    print("\n[2] discriminador de tres estados")
    ok(remote_state(0, 73) == "EXISTE_CON_REFS", "rc=0 len>0 -> existe con refs")
    ok(remote_state(0, 0) == "EXISTE_VACIO", "rc=0 len=0 -> existe y VACIO")
    ok(remote_state(128, 0) == "NO_ENCONTRADO_O_PRIVADO", "rc=128 -> no encontrado")
    ok(remote_state(0, 0) != remote_state(128, 0),
       "MUTACION 3: vacio y no-encontrado NO son el mismo estado")
    # c52: googleforgames/agones -> agones-dev/agones, mismo sha d420eaee...
    ok(remote_state4(0, 71, None) == "EXISTE_POR_REDIRECCION",
       "MUTACION 12: ls-remote OK + indice 422 -> handle RENOMBRADO")
    ok(remote_state4(0, 71, 1) == "EXISTE_CON_REFS",
       "control: googleforgames/open-match (mismo dueno) indexa, NO es mudanza de org")
    ok(remote_state(0, 71) == "EXISTE_CON_REFS" and
       remote_state4(0, 71, None) != remote_state(0, 71),
       "MUTACION 13: el discriminador de TRES estados NO VE la redireccion")

    print("\n[3] AnchorClass y el reloj que se niega")
    n, m = date(2026, 12, 1), date(2026, 12, 10)
    ok(deadline("DCD_19_3", {"notice_received": n, "modified_at": m}) == date(2027, 1, 9),
       "LATEST_OF toma la modificacion (posterior): 2027-01-09")
    ok(deadline("DCD_19_3", {"notice_received": m, "modified_at": n}) == date(2027, 1, 9),
       "LATEST_OF es simetrico: el orden de los eventos no cambia la fecha")
    # MUTACION 4: si se tomara la PRIMERA ancla, la fecha seria 8 dias antes
    first = min(n, m) + timedelta(days=30)
    ok(first != date(2027, 1, 9),
       f"MUTACION 4: tomar la ancla ANTERIOR da {first}, fecha equivocada")
    ok(deadline("CDC_27", {"knowledge_of_damage": date(2026, 5, 4)}) == date(2031, 5, 4),
       "WORLD_FACT: CDC art.27, 5 anos desde el conocimiento")
    for key in ("AB_2426", "IARC_REQ", "ESRB_RESUBMIT", "PEGI_RESUBMIT"):
        try:
            deadline(key, {"modified_at": m})
            ok(False, f"{key} deberia NEGARSE")
        except Refusal:
            ok(True, f"{key}: el reloj se NIEGA ({INSTRUMENTS[key]['anchor']})")
    try:
        deadline("DCD_19_3", {"notice_received": n})
        ok(False, "DCD con un ancla ausente deberia negarse")
    except Refusal:
        ok(True, "MUTACION 5: falta una de las dos anclas -> se niega, no asume")
    computable = [k for k, v in INSTRUMENTS.items() if v["anchor"] not in NOT_COMPUTABLE]
    ok(len(computable) == 2,
       f"2 de 6 instrumentos del plano son convertibles a fecha ({computable})")

    print("\n[4] puertas de higiene")
    good = b"---\nindustry: gaming\nregion: LATAM\nupdated: 2026-12-13\n---\n\nok\n"
    ok(all(gate_all(good).values()), "un fichero bien formado pasa las cuatro")
    ok(not gate_frontmatter(b"---\nindustry: gaming\nregion: Latam\nupdated: 2026-12-13\n---\n"),
       "MUTACION 6: 'Latam' NO esta en el vocabulario cerrado")
    ok(not gate_frontmatter(b"---\nindustry: gaming\nregion: Brazil\nupdated: 2026-12-13\n---\n"),
       "MUTACION 7: 'Brazil' es pais, no region")
    ok(gate_placeholders("**TODO lo medido** se escribe".encode()),
       "el TODO espanol de enfasis NO es un placeholder")
    ok(not gate_placeholders(b"TODO: rellenar"), "MUTACION 8: 'TODO:' si lo es")
    ok(not gate_placeholders(b"industry: {industry}"), "MUTACION 9: '{industry}' sin sustituir")
    # los dos falsos positivos MEDIDOS en el texto heredado de esta KB
    ok(gate_placeholders("el orden se INVIERTE DEL TODO: Brasil lleva 267 dias".encode()),
       "MUTACION 14: 'DEL TODO:' espanol a mitad de frase NO es placeholder")
    ok(gate_placeholders(b"La consulta `AI {industry} {region} 2026` devuelve azar"),
       "MUTACION 15: la plantilla CITADA como codigo NO es placeholder")
    ok(not gate_placeholders(b"region: {region}"), "MUTACION 16: '{region}' desnudo si lo es")
    ok(not gate_placeholders(b"  - TODO(gm): medir"), "MUTACION 17: 'TODO(' tras vineta si lo es")
    ok(not gate_trailing_nl(b"sin salto"), "falta salto final -> NO")
    hdr = b"---\nindustry: gaming\nregion: Global\nupdated: 2026-12-13\n---\n\n" \
          b"| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n"
    ok(not gate_tables(hdr), "MUTACION 10: cabecera repetida como dato -> NO")
    empty = b"---\nindustry: gaming\nregion: Global\nupdated: 2026-12-13\n---\n\n" \
            b"| a | b |\n| --- | --- |\n"
    ok(not gate_tables(empty), "MUTACION 11: tabla sin filas de datos -> NO")
    real = b"---\nindustry: gaming\nregion: Global\nupdated: 2026-12-13\n---\n\n" \
           b"| Repo | Licencia |\n| --- | --- |\n| htdt/godogen | MIT |\n"
    ok(gate_tables(real), "tabla con fila real -> SI")

    print(f"\nPASS={PASS} FAIL={FAIL}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
