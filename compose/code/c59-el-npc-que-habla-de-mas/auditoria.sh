#!/bin/bash
# Puerta de higiene del cycle 59 — se corre ANTES del commit.
cd "$(git rev-parse --show-toplevel)" || exit 1
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
P=0; FA=0
ok(){ printf "  ✅ %s\n" "$1"; P=$((P+1)); }
no(){ printf "  🔴 %s\n" "$1"; FA=$((FA+1)); }

echo "C1 frontmatter 4 campos + delimitadores"
n=0; for f in $F; do [ "$(sed -n 1p "$f")" = "---" ] && [ "$(sed -n 5p "$f")" = "---" ] && grep -q '^industry: gaming$' <(sed -n 2p "$f") && n=$((n+1)); done
[ $n -eq 8 ] && ok "frontmatter 8/8" || no "frontmatter $n/8"

echo "C2 region en vocabulario CERRADO"
bad=$(for f in $F; do sed -n 3p "$f"; done | grep -vcE '^region: (North America|EMEA|APAC|LATAM|Global)$')
[ "$bad" -eq 0 ] && ok "region 8/8 dentro del set" || no "$bad fuera del set"

echo "C3 updated = 2026-12-22"
n=$(for f in $F; do sed -n 4p "$f"; done | grep -c '^updated: 2026-12-22$')
[ "$n" -eq 8 ] && ok "updated 8/8" || no "updated $n/8"

echo "C4 newline final"
n=0; for f in $F; do [ -n "$(tail -c1 "$f")" ] || n=$((n+1)); done
[ $n -eq 8 ] && ok "newline 8/8" || no "newline $n/8"

echo "C5 (C13 heredado) ningun fichero de contenido ENCOGE"
n=0; for f in $F; do o=$(git show HEAD:"$f" 2>/dev/null | wc -c); c=$(wc -c <"$f"); [ "$c" -gt "$o" ] && n=$((n+1)) || no "  $f encogio/igual ($o -> $c)"; done
[ $n -eq 8 ] && ok "crecen 8/8"

echo "C6 un solo '## Opportunities by region' vigente"
a=$(grep -c '^## Opportunities by region$' intel/market.md)
[ "$a" -eq 1 ] && ok "heading vigente unico" || no "hay $a"

echo "C7 las 4 regiones, una vez cada una en la seccion vigente"
for r in "North America" EMEA APAC LATAM; do
  c=$(awk '/^## Opportunities by region$/{f=1} /^## Opportunities by region — archivo/{f=0} f' intel/market.md | grep -c "^### $r$")
  [ "$c" -eq 1 ] && ok "### $r x1" || no "### $r x$c"
done

echo "C8 NINGUNA region prohibida (solo-LATAM u otras variantes)"
v=$(grep -hoE '^region: (Latam|LatAm|Brazil|Europe|Asia|Americas)$' $F | wc -l)
[ "$v" -eq 0 ] && ok "sin variantes" || no "$v variantes"

echo "C9 orden PREPEND (7 ficheros rotulan 'cycle N'; patterns.md rotula por Receta)"
F7="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md"
n=0; for f in $F7; do a=$(grep -n 'cycle 59' "$f"|head -1|cut -d: -f1); b=$(grep -n 'cycle 58' "$f"|head -1|cut -d: -f1); [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ] && n=$((n+1)) || no "  $f orden 59=$a 58=$b"; done
[ $n -eq 7 ] && ok "orden 7/7 en los que rotulan cycle"
# patterns.md: su convencion es el numero de Receta; el bloque nuevo (216-219) debe preceder al viejo (212)
pa=$(grep -n '^## 🆕 Receta 216' compose/patterns.md|head -1|cut -d: -f1)
pb=$(grep -n '^## 🆕 Receta 212' compose/patterns.md|head -1|cut -d: -f1)
[ -n "$pa" ] && [ -n "$pb" ] && [ "$pa" -lt "$pb" ] && ok "patterns.md antepone (216 en $pa < 212 en $pb)" || no "patterns.md orden 216=$pa 212=$pb"

echo "C10 series ASCENDENTES dentro del bloque nuevo"
r=$(grep -o '^## 🆕 Receta 2[0-9][0-9]' compose/patterns.md | head -4 | grep -o '[0-9]\+$' | tr '\n' ' ')
[ "$r" = "216 217 218 219 " ] && ok "Recetas $r" || no "Recetas '$r'"
t=$(grep -o '^### [0-9]\+\.' intel/trends.md | head -3 | grep -o '[0-9]\+' | tr '\n' ' ')
[ "$t" = "58 59 60 " ] && ok "trends $t" || no "trends '$t'"

echo "C11 censo #441-#448 presente y sin hueco"
m=0; for i in 441 442 443 444 445 446 447 448; do grep -q "#$i" repos/trending.md && m=$((m+1)); done
[ $m -eq 8 ] && ok "censo 8/8" || no "censo $m/8"

echo "C12 MARCADOR-COMO-DATO: ninguna fila de cabecera/ejemplo como dato"
bad=$(python3 -I -c "
import re
F='$F'.split()
pat=re.compile(r'^\| *(Nombre|Name|Repo|Licencia|License|Ejemplo|TODO|TBD|XXX|placeholder) *\| *(Repo|Licencia|License|Descripcion|Description) *\|')
sep=re.compile(r'^\|[\s\-:|]+\|\$')
o=0
for f in F:
    L=open(f,encoding='utf-8').read().split(chr(10))
    for i,l in enumerate(L):
        if pat.match(l) and not (i+1<len(L) and sep.match(L[i+1].strip())): o+=1
print(o)")
[ "${bad:-1}" -eq 0 ] && ok "0 filas marcador HUERFANAS (las de cabecera llevan separador y son legitimas)" || no "$bad filas marcador huerfanas"

echo "C13 repos MUERTOS no citados como recomendacion"
for d in "gmilano/control-inventado-cycle59" "roostorg/roost"; do
  c=$(grep -l "github.com/$d" $F 2>/dev/null | wc -l)
  [ "$c" -eq 0 ] && ok "$d no enlazado" || no "$d enlazado en $c ficheros"
done

echo "C14 sobre sellado byte-identico"
h1=$(sha256sum compose/predictions_cycle59.md | cut -c1-12)
h2=$(sha256sum /tmp/claude-0/-home-user-globant-kb/96b0adee-19ce-504d-9c68-8f4b6d79bc9d/scratchpad/sealed_cycle59.md | cut -c1-12)
[ "$h1" = "$h2" ] && ok "sobre $h1 == copia externa" || no "sobre $h1 != $h2"

echo; echo "════ VERDE $P · ROJO $FA ════"; [ $FA -eq 0 ] || exit 1
