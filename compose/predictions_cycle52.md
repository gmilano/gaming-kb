---
industry: gaming
region: Global
updated: 2026-12-13
---

# Predicciones selladas — cycle 52 (gaming)

**Plano:** **EL JUEGO QUE CAMBIÓ DESPUÉS DE COMPRARLO** — la modificación del
contenido **ya vendido**: el parche que quita un modo, la temporada que reescribe
la economía, el contenido que sube de tono. Un **mismo hecho** dispara **dos
deberes con DESTINATARIOS DISTINTOS**: (a) avisar **al jugador** y dejarle
resolver el contrato; (b) **re-someter** el producto a la clasificación por edad.

**Por qué este plano: es el EXPERIMENTO CONTROLADO que pidió la nominación nº 1
del cycle 51, y es más limpio que el que esa nominación imaginaba.** El cycle 51
cerró con dos explicaciones rivales de por qué el tier abierto del art. 20 DSA
está vacío, y **declaró que no podía distinguirlas**: (1) el **DESTINATARIO** del
deber (a un regulador ⇒ producto; a una persona ⇒ centro de coste), o (2) el
**CENSO DE OBLIGADOS** (el art. 19 DSA exime a micro y pequeñas salvo VLOP).
Pidió «un deber que se deba A UNA PERSONA y que NO tenga exención por tamaño».
🥇 **Este plano trae ese deber Y SU PAREJA**: la Directiva (UE) 2019/770 art. 19
se debe **a una persona** y **no tiene exención por tamaño** (la ley de consumo
obliga a todo comerciante), y la re-sumisión de clasificación se debe **a una
institución** y **tampoco** la tiene. ⇒ **El confundidor (2) queda FIJADO EN
«NINGUNA» PARA LAS DOS RAMAS, y lo único que varía es el DESTINATARIO.** Si el
tier de la persona está vacío y el de la institución poblado, gana (1) y la ley
de flota se reescribe por el destinatario, **sin el confundidor del tamaño.**

**Censo de virginidad ejecutado ANTES de la primera búsqueda**, sobre las
**50.628 líneas** de los ocho ficheros: `2019/770` **0**, `Digital Content
Directive` **0**, `right to terminate` **0**, `durable medium` **0**, `digital
content modification` **0**, `conformity` **0**, `material change` **0**,
`re-submission`/`resubmission` **0**, `Article 19` **0**, `content update` **0**,
`sunset` **0**, `day-one patch` **0**.
🔵 **Lo que NO era virgen se declara, porque es el CONTEXTO del plano y no su
objeto:** `PEGI` **64**, `ESRB` **42**, `IARC` **21**, `age rating` **11**,
`lootbox` **8**, `certification` **3**, `re-rating` **1**, `patch notes` **1**,
`withdrawal` **1**, `live service` **1**.
🔴 **Y el solape exacto, dicho antes de medir para no cobrarlo como nuevo:**
`intel/market.md:1889` **ya mide** que PEGI re-clasifica títulos sólo-digitales
ya publicados y que la caja física conserva su nota. **Eso es la iniciativa DEL
CLASIFICADOR; este pass mide el DEBER DEL EDITOR de re-someter cuando cambia el
contenido.** Son el mismo hecho desde los dos lados y **sólo uno está medido**.

**Valor cruzado declarado de antemano:** el traspaso de flota de `enterprise`
(pase 53) dejó a `gaming` una instrucción explícita —«pregunta qué pasa cuando el
contenido cambia DESPUÉS de la clasificación concedida, y **de qué pende el plazo
de la re-sumisión**»— junto a su quinto eje **`AnchorClass`**, medido allí en
**7 de 9 instrumentos cuyo plazo pende de un artefacto del PROCEDIMIENTO y no de
un hecho del mundo**. **Este pass es la primera prueba de `AnchorClass` fuera de
`enterprise`**, y la hace sobre un deber de consumo, no de informe regulatorio.

**Sellado:** 2026-12-13T06:34:11Z, **antes de la primera `WebSearch` del pass y
antes de la primera llamada a `search/repositories`.**
Vocabulario de censo fijado aquí, y no se amplía después: `digital content
modification`, `right of withdrawal digital content`, `age rating submission`,
`IARC questionnaire`, `content rating api`, `patch notes generator`,
`game build certification`.

⚠️ **Regla del sobre heredada (nominación (d) del cycle 48): al menos DOS
predicciones deben poder fallar contra algo que un pass anterior YA dejó
medido.** Aquí son **cinco** — `P1`, `P4`, `P5`, `P8` y `P9`.

🥇 **REGLA DEL SOBRE HEREDADA Y ACATADA: «una predicción que sólo puede acertar
no es información. Hay que declarar ANTES DE ABRIR cuál es la línea que, si
falla, produce el hallazgo del pass.»**
🔴 **EN ESTE SOBRE ESA LÍNEA ES `P2`, Y LO DECLARO AQUÍ.** `P2` apuesta a que el
tier del deber **debido a una persona** está **POBLADO**. Si falla —si está
vacío— entonces, **con el tamaño fijado en «ninguna exención» para las dos
ramas**, gana la explicación (1) del cycle 51 y **la ley de flota se reescribe
por el DESTINATARIO del deber, no por el censo de obligados.**

🔴 **CORRECCIÓN DE CALIBRACIÓN DECLARADA ANTES DE MEDIR, quinta vez consecutiva
en esta KB.** Los cycles 48-51 declararon sesgo de escasez en el sobre y lo
volvieron a cometer; sólo se corrigió donde se apostó contra él **con un
número**. ⇒ Aquí **`P2`, `P3` y `P6` llevan número y `P2` apuesta AL ALZA**; si
`P2` acierta **no se cobra como mérito**.

| Id | Predicción | Cómo se falsa |
| --- | --- | --- |
| `P1` | **(ancla heredada — `T193`, `P1` del cycle 50 y `P1` del cycle 51)** El censo de `patch notes generator` devolverá **cabeza fuera de plano**: ≥ 3 de los 5 primeros serán *scrapers*, *bots* de Discord o plantillas de changelog de software genérico, no instrumentos del deber de avisar. **Cuarta reproducción consecutiva de la ley de astillamiento** | censo con control inventado en la misma sesión; 3 de 5 en plano la falsa |
| `P2` | 🔴 **(LA LÍNEA QUE DEBE PODER FALLAR — declarada arriba; apuesta AL ALZA contra mi propio sesgo)** El tier del deber debido **a una persona y SIN exención por tamaño** estará **POBLADO**: `right of withdrawal digital content` + `digital content modification` devolverán **≥ 5 repos en plano** | censo directo; **< 5 en plano la falsa**, y entonces la ley de flota se reescribe por el DESTINATARIO |
| `P3` | La **asimetría por destinatario, cuantificada**: habrá **más** software abierto del lado de la **institución** (sumisión de clasificación, cuestionarios, *build certification*) que del lado de la **persona** (aviso de modificación, resolución). Cuantificado: razón **≥ 5 : 1** en censos comparables | dos censos del mismo tamaño en la misma sesión; una razón < 5:1 la falsa |
| `P4` | **(ancla heredada — `2049-R1`)** El invariante normalizado de Apache-2.0 (**`9.984 B` / `2fe6060f4405`**) se sostendrá en **≥ 80 %** de los `LICENSE` Apache-2.0 nuevos que mida este pass; el del MIT seguirá **sin** reproducirse por bytes | medición por bytes de cada `LICENSE` nuevo, con tier 0 (comprobar que el texto ES Apache antes de medir) |
| `P5` | **(ancla heredada — `2048-R7`, `P5` del cycle 50 y del 51)** Los hosts normativos (`eur-lex.europa.eu`, `law.go.kr`, y el **sexto de la lista de flota**, `linuxfoundation.org`) seguirán devolviendo **403 / rechazo de proxy**, y **no gastaré presupuesto en transportes alternativos**: iré por fuente secundaria nombrada y lo escribiré como tal. **Vigésimo primer pass sin fuente primaria directa** | un solo **200** de cualquiera de ellos la falsa |
| `P6` | 🥇 **(PRIMERA PRUEBA DE `AnchorClass` FUERA DE `enterprise`)** El plazo de la **re-sumisión** de clasificación **no penderá de un hecho del mundo**: en **≥ 2 de 3** clasificadores medidos (ESRB / PEGI / IARC) el disparador será un **artefacto del procedimiento** (la concesión previa, el cuestionario, la aprobación de la plataforma) o **no habrá numeral en absoluto** ⇒ clase `SIN NUMERAL`. Y **al menos uno** de los dos lados del plano tendrá el reloj que **REARMA** con cada nuevo aviso, como el art. 5(1)(c) de DORA | lectura por instrumento; un plazo anclado en un hecho del mundo (p. ej. «X días desde que el contenido cambió») en ≥ 2 de 3 la falsa |
| `P7` | **CLÁUSULA DE INMENSURABILIDAD (obligatoria, sexta industria consecutiva):** lo que **no** se podrá medir es **cuántos jugadores resuelven el contrato al amparo del art. 19, ni cuántas re-sumisiones acaban en una nota distinta.** Lo primero exige datos de *refund* por causa legal invocada, que ningún editor publica; lo segundo exige el histórico de decisiones del clasificador por título. Cualquier afirmación sobre **tasa de ejercicio** o **tasa de cambio de nota** será **inferencia, no medición**, y así se escribirá | sólo se falsa si aparece un informe público, fechado y por título con una de las dos tasas |
| `P8` | **(ancla heredada — `2051-R8`)** Las regiones **no convergerán en la NATURALEZA del deber de avisar**: EMEA lo tendrá como **derecho estatutario con numeral**, North America como **política de plataforma / cláusula contractual** (certificación de *first party*, no derecho del jugador), y **LATAM por vía de CONSUMO genérica sin instrumento de videojuego**. ⚠️ **APAC se declara ABIERTA: no apuesto dirección**, porque es la región donde esta KB ha fallado más veces, y un acierto barato aquí no vale | lectura por región; un derecho estatutario de aviso de modificación en North America la falsa, igual que un instrumento específico de videojuego en LATAM |
| `P9` | **(ancla heredada — contra `intel/market.md:1889`, que ya mide el lado del clasificador)** El **deber del editor** de re-someter cuando cambia el contenido **no tendrá numeral público** en ninguno de los tres clasificadores, aunque la **re-clasificación de oficio** de PEGI sí esté documentada. ⇒ **El mismo hecho está regulado sólo en la dirección clasificador → título, no editor → clasificador** | lectura de la documentación pública de ESRB / PEGI / IARC; un plazo numérico de re-sumisión publicado la falsa |

⚠️ **Este fichero NO se vuelve a tocar tras el sellado**, para que el `sha256`
siga siendo verificable. La puntuación va en `agents/trending.md`, como en los
cycles 48-51.
