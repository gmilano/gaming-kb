#!/usr/bin/env bash
# Puerta de higiene cycle 60. VERDE/ROJO por control, con aserciones de TAMAÑO.
cd "$(dirname "$0")/../../.." || exit 2
G=0; R=0
ok(){ echo "  VERDE  $1"; G=$((G+1)); }
no(){ echo "  ROJO   $1"; R=$((R+1)); }
F8="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
# 60-L8: una puerta basada en diff DEBE nombrar su linea base. Si depende del arbol de
# trabajo, pasa en verde antes de commitear y da rojo despues sobre el MISMO contenido,
# y el rojo no distingue "no hay defecto" de "no he medido nada". BASE es parametrizable.
BASE="${1:-}"
if [ -z "$BASE" ]; then
  if [ -n "$(git diff --name-only -- $F8)" ]; then BASE=""; else BASE="HEAD~1"; fi
fi
DIFF(){ if [ -n "$BASE" ]; then git diff -U0 "$BASE"..HEAD -- $F8; else git diff -U0 -- $F8; fi; }
echo "LINEA BASE: ${BASE:-<arbol de trabajo>}"

echo "== C1: frontmatter updated == 2026-12-23 en los OCHO =="
n=$(grep -l '^updated: 2026-12-23$' $F8 | wc -l)
[ "$n" = 8 ] && ok "8/8 ficheros con updated 2026-12-23" || no "sólo $n/8"

echo "== C2: region de frontmatter en VOCABULARIO CERRADO =="
bad=$(awk '/^---$/{c++} c==1&&/^region:/{print FILENAME": "$0}' $F8 | grep -vE 'region: (North America|EMEA|APAC|LATAM|Global)$' | wc -l)
[ "$bad" = 0 ] && ok "0 regiones fuera de vocabulario" || no "$bad fuera de vocabulario"

echo "== C3: NINGUNA fila de cabecera/ejemplo dejada como DATO =="
# defecto real = fila placeholder SIN separador debajo. Control: tabla legitima no debe disparar.
# 60-L6: una cabecera legitima SIEMPRE lleva separador debajo. El defecto real es
# la fila placeholder SIN separador, es decir, compilada como DATO. Medir la fila sola
# reproduce el falso positivo de enterprise c66 (y lo reprodujo: 11 cabeceras validas).
ph=0
for f in $F8; do
  while IFS=: read -r ln _; do
    [ -z "$ln" ] && continue
    nxt=$(sed -n "$((ln+1))p" "$f")
    case "$nxt" in *---*) : ;; *) ph=$((ph+1)); echo "   defecto real: $f:$ln" ;; esac
  done <<< "$(grep -nE '^\| *(Nombre|Name) *\| *(Repo|Repositorio) *\| *(Licencia|License) *\|' "$f")"
done
[ "$ph" = 0 ] && ok "0 filas placeholder COMPILADAS COMO DATO (cabeceras con separador = legitimas)" || no "$ph filas placeholder sin separador"
hdrs=$(grep -hcE '^\| *(Nombre|Name) *\| *(Repo|Repositorio) *\| *(Licencia|License) *\|' $F8 | paste -sd+ | bc)
echo "   aserción de tamaño: $hdrs cabeceras de ese patrón inspeccionadas (0 => la regla no midió nada)"
[ "$hdrs" -gt 0 ] && ok "la regla inspeccionó $hdrs cabeceras reales" || no "la regla no inspeccionó ninguna cabecera"
echo "   control positivo (la puerta SABE ver una fila placeholder):"
printf '| Nombre | Repo | Licencia |\n' > /tmp/c60ctl.md
if grep -qE '^\| *Nombre *\| *Repo *\| *Licencia *\|' /tmp/c60ctl.md; then ok "control positivo dispara en fichero sembrado"; else no "control positivo NO dispara: regla muerta"; fi
rm -f /tmp/c60ctl.md

echo "== C4: toda fila NUEVA con URL de github declara licencia (aserción de tamaño) =="
# 60-L7: un compilador lee FILAS, no lineas. Contar toda linea con una URL mete en la
# muestra los enlaces EN PROSA, que no declaran licencia porque no les toca.
DIFF | grep '^+' | sed 's/^+//' | awk -F'|' '/^\|/ && NF>=4' > /tmp/c60rows.txt
rows=$(grep -c 'github.com/' /tmp/c60rows.txt)
nolic=$(grep 'github.com/' /tmp/c60rows.txt | grep -viE 'MIT|Apache|AGPL|GPL|BSD|BSL|CC-BY|NOASSERTION|NonCommercial|declarada|licencia|license|Mozilla' | wc -l)
echo "   filas nuevas con URL github: $rows (aserción: 20<=n<=200)"
if [ "$rows" -ge 20 ] && [ "$rows" -le 200 ]; then ok "tamaño de muestra dentro de rango: $rows"; else no "muestra fuera de rango: $rows -> la regla no midió nada"; fi
[ "$nolic" = 0 ] && ok "0 filas con repo y sin licencia" || no "$nolic filas con repo y SIN licencia"

echo "== C5: market.md — CINCO regiones canónicas y el bloque c60 dentro de SU span =="
anc=$(grep -n '^## Opportunities by region$' intel/market.md | head -1 | cut -d: -f1)
for reg in "North America" EMEA APAC LATAM Global; do
  rl=$(awk -v a="$anc" -v r="### $reg" 'NR>a && $0==r{print NR; exit}' intel/market.md)
  nx=$(awk -v s="$rl" 'NR>s && /^### |^## /{print NR; exit}' intel/market.md)
  hit=$(awk -v s="$rl" -v e="$nx" 'NR>s && NR<e && /^#### 🆕 Plano de LA CUENTA QUE NO JUEGA SU DUEÑO — pass cycle 60/{c++} END{print c+0}' intel/market.md)
  [ "$hit" = 1 ] && ok "### $reg (L$rl): exactamente 1 bloque c60 en su span" || no "### $reg: $hit bloques c60"
done
echo "   control NEGATIVO (no debe haber bloque c60 tras el archivo histórico):"
arch=$(grep -n 'archivo histórico' intel/market.md | head -1 | cut -d: -f1)
aft=$(awk -v a="$arch" 'NR>a && /pass cycle 60/{c++} END{print c+0}' intel/market.md)
[ "$aft" = 0 ] && ok "control negativo: 0 bloques c60 en el archivo histórico" || no "$aft bloques c60 cayeron en el archivo histórico"

echo "== C6: los dos trending son APPEND-ONLY (historia conservada) =="
for f in agents/trending.md repos/trending.md; do
  if [ -n "$BASE" ]; then del=$(git diff -U0 "$BASE"..HEAD -- $f | grep -c '^-[^-]'); else del=$(git diff -U0 -- $f | grep -c '^-[^-]'); fi
  [ "$del" -le 1 ] && ok "$f: $del líneas suprimidas (<=1, la de updated)" || no "$f: $del supresiones -> reescribió historia"
done

echo "== C7: Receta ascendente y sin duplicado =="
dup=$(grep -oE '^## 🆕 Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort | uniq -d | wc -l)
mx=$(grep -oE 'Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
[ "$dup" = 0 ] && ok "0 números de Receta duplicados (máx=$mx)" || no "$dup duplicados"
for n in 220 221 222; do grep -q "^## 🆕 Receta $n:" compose/patterns.md && ok "Receta $n presente" || no "Receta $n ausente"; done

echo "== C8: tendencias 61-65 presentes y sin duplicar =="
for n in 61 62 63 64 65; do c=$(grep -cE "^### $n\. " intel/trends.md); [ "$c" = 1 ] && ok "tendencia $n: 1" || no "tendencia $n: $c"; done

echo; echo "RESULTADO: VERDE $G · ROJO $R"; [ "$R" = 0 ] || exit 1
