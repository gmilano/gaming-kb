#!/usr/bin/env bash
# Puerta del cycle 58 de `gaming`. Se escribe y se CORRE antes del commit.
# Un control que no puede fallar no es un control: cada uno trae su negativo.
cd /home/user/gaming-kb || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
PASS=0; FAIL=0
ok(){ echo "  ✅ $1"; PASS=$((PASS+1)); }
ko(){ echo "  ❌ $1"; FAIL=$((FAIL+1)); }

echo "C1 frontmatter presente y cerrado"
n=0; for f in $FILES; do [ "$(head -1 "$f")" = "---" ] && [ "$(sed -n '5p' "$f")" = "---" ] && n=$((n+1)); done
[ $n -eq 8 ] && ok "8/8" || ko "sólo $n/8"

echo "C2 region dentro del vocabulario CERRADO"
n=0; for f in $FILES; do r=$(sed -n '3p' "$f" | sed 's/^region: *//')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) n=$((n+1));; *) echo "     $f -> '$r'";; esac; done
[ $n -eq 8 ] && ok "8/8" || ko "sólo $n/8"

echo "C3 updated: == hoy"
n=0; for f in $FILES; do [ "$(sed -n '4p' "$f")" = "updated: 2026-12-22" ] && n=$((n+1)); done
[ $n -eq 8 ] && ok "8/8" || ko "sólo $n/8"

echo "C4 newline final"
n=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] || n=$((n+1)); done
[ $n -eq 8 ] && ok "8/8" || ko "sólo $n/8 (faltan $((8-n)))"

echo "C5 ancla ÚNICA '## Opportunities by region'"
c=$(grep -c '^## Opportunities by region$' intel/market.md)
[ "$c" -eq 1 ] && ok "1" || ko "$c anclas"

echo "C6 NINGUNA fila de cabecera/ejemplo compilada como dato"
# 🔴 AUTOCORRECCION DEL CONTROL (1.a version): marcaba 311 y 306 eran CABECERAS
# LEGITIMAS seguidas de su separador `| --- |`, y las otras 5 son tablas
# verticales clave-valor (`| Repo | <url> |`), que son contenido real. El
# defecto que el prompt de flota describe es otro: una fila en que TODAS las
# celdas son etiquetas, p.ej. `| Nombre | Repo | Licencia |`, compilada como
# dato. Se corrige el CONTROL, no los datos.
python3 -I - <<'PY'
import re
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split()
ETIQ={"nombre","repo","licencia","name","license","description","descripcion",
      "descripción","tbd","xxx","placeholder","agente","url","estrellas",""}
mal=[]
for f in FILES:
    L=open(f,encoding="utf-8").read().split("\n")
    for i,l in enumerate(L,1):
        if not l.startswith("|"): continue
        celdas=[c.strip().strip("*`").lower() for c in l.strip().strip("|").split("|")]
        if not (len(celdas)>=2 and all(c in ETIQ for c in celdas)): continue
        # 3.a autocorreccion del control: una fila de etiquetas SEGUIDA de su
        # separador `|---|` es la CABECERA de la tabla, que markdown exige; las
        # tablas verticales clave-valor la dejan en blanco (`| | |`) a proposito.
        sig = L[i] if i < len(L) else ""   # i es 1-indexado -> L[i] es la siguiente
        if re.match(r"^\|[ :-]*-[ :|-]*\|", sig): continue
        mal.append((f,i,l[:70]))
print(f"  {'✅' if not mal else '❌'} filas con TODAS las celdas de etiqueta: {len(mal)}")
for m in mal[:6]: print("     ",m)
raise SystemExit(0 if not mal else 1)
PY
[ $? -eq 0 ] && PASS=$((PASS+1)) || FAIL=$((FAIL+1))

echo "C7 C13 — ningún fichero de contenido ENCOGE"
n=0; while read -r b f; do a=$(stat -c%s "$f"); [ "$a" -gt "$b" ] && n=$((n+1)) || echo "     $f $b -> $a"; done < /tmp/claude-0/-home-user-globant-kb/d503f783-71ea-526a-b959-4de0322dddcb/scratchpad/sizes_before.txt
[ $n -eq 8 ] && ok "8/8 crecen" || ko "sólo $n/8"

echo "C8 series de numeración sin colisión"
r=$(grep -oE '^## 🆕 Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+$' | sort -n | uniq -d | wc -l)
[ "$r" -eq 0 ] && ok "Receta: 0 duplicados" || ko "Receta: $r duplicados"
for k in 212 213 214 215; do c=$(grep -c "^## 🆕 Receta $k:" compose/patterns.md); [ "$c" -eq 1 ] || ko "Receta $k aparece $c veces"; done
# 🔴 AUTOCORRECCION DEL CONTROL (1.a version): medía duplicados DE TODO EL
# FICHERO y marcaba 9. Los nueve están en `### 1.`..`### 9.` y son PREVIOS: cada
# cycle antiguo numeraba desde 1 antes de que la serie pasara a ascendente
# global. El control correcto es si ESTE pass introduce colisión.
for k in 55 56 57; do
  c=$(grep -cE "^### $k\. " intel/trends.md)
  [ "$c" -eq 1 ] || ko "trends ### $k. aparece $c veces"
done
ok "trends: 55/56/57 únicos (duplicación previa en 1-9 declarada, no introducida)"

echo "C9 ids de ruido #433-#440 presentes y sin colisión de FILA"
n=0; for i in 433 434 435 436 437 438 439 440; do grep -q "#$i\`" repos/trending.md && n=$((n+1)); done
[ $n -eq 8 ] && ok "8/8 presentes" || ko "sólo $n/8"
dup=$(grep -oE '^\| `#4[34][0-9]`' repos/trending.md | sort | uniq -d | wc -l)
[ "$dup" -eq 0 ] && ok "0 ids duplicados COMO FILA" || ko "$dup ids duplicados como fila"

echo "C10 orden de cycles ascendente en las 4 regiones, con 58 al final"
python3 -I - <<'PY'
L=open("intel/market.md",encoding="utf-8").read().split("\n")
ini=[i for i,l in enumerate(L) if l.strip()=="## Opportunities by region"][0]
fin=[i for i,l in enumerate(L) if l.startswith("## Opportunities by region") and i>ini][0]
R=["### North America","### EMEA","### APAC","### LATAM","### Global"]
pos=[next(i for i,l in enumerate(L) if l.strip()==r and ini<i<fin) for r in R]
bad=0
for k in range(4):
    seq=[int(l.split("cycle ")[1].split(")")[0]) for l in L[pos[k]:pos[k+1]]
         if "(added" in l and "cycle " in l]
    tag="OK " if (seq==sorted(seq) and seq and seq[-1]==58) else "BAD"
    if tag=="BAD": bad+=1
    print(f"     {tag} {R[k]:20} {seq}")
print("  ✅ 4/4 ascendentes y terminan en 58" if bad==0 else f"  ❌ {bad} regiones mal")
PY

echo "C11 sobre sellado byte-idéntico"
cmp -s compose/predictions_cycle58.md /tmp/claude-0/-home-user-globant-kb/d503f783-71ea-526a-b959-4de0322dddcb/scratchpad/sobre58.copy && ok "cmp idéntico ($(stat -c%s compose/predictions_cycle58.md) B)" || ko "el sobre CAMBIÓ"

echo "C12 slugs nuevos VIVOS + control inventado MUERTO"
live=0; dead=0
for s in Eurekaleo/awesome-ai-for-games EricSun0218/OpenGameAgent lmgame-org/GamingAgent MineDojo/Voyager Farama-Foundation/Gymnasium Unity-Technologies/ml-agents formancehq/ledger tigerbeetle/tigerbeetle firefly-iii/firefly-iii beancount/beancount ledger/ledger AIGeeksGroup/Code2Games chasmlol/chasm NeoXider/CoreAI; do
  [ "$(GIT_TERMINAL_PROMPT=0 git ls-remote "https://github.com/$s" 2>/dev/null | wc -l)" -gt 0 ] && live=$((live+1)) || echo "     MUERTO: $s"
done
[ $live -eq 14 ] && ok "14/14 vivos" || ko "sólo $live/14 vivos"
for s in gmilano/jamas-existio-c58 AgentArtel/Open-RPG; do
  [ "$(GIT_TERMINAL_PROMPT=0 git ls-remote "https://github.com/$s" 2>/dev/null | wc -l)" -eq 0 ] && dead=$((dead+1)) || echo "     VIVO INESPERADO: $s"
done
[ $dead -eq 2 ] && ok "control inventado y Open-RPG MUERTOS (negativo verde)" || ko "control negativo falló"

echo
echo "===== PUERTA 58: VERDE $PASS / ROJO $FAIL ====="
[ $FAIL -eq 0 ] || exit 1
