---
industry: gaming
region: Global
updated: 2026-12-12
---

# Predicciones selladas — cycle 50 (gaming)

**Plano:** el **ANTI-TRAMPA EN NÚCLEO** — el componente que el jugador instala
**con más privilegio que el propio juego** (un driver en modo kernel, o un
servicio con permiso total sobre la máquina), y el deber de **responder cuando
ese componente tiene un agujero**. Es el primer plano de esta KB cuyo objeto
corre **por debajo** del producto que lo necesita, y el primero en que el
obligado puede ser **el proyecto abierto mismo** y no quien lo integra.

**Por qué este plano y no una nominación heredada:** el cycle 49 **no dejó
nominación** para el 50 (lo verifiqué: su bloque de huecos y su sección de
`agents/trending.md` cierran sin nominar). Elijo plano **y** cierro gap: el
`2049-G6` (Reino Unido sin medir) y parte del `2049-G4` (Canadá) entran en el
sobre como predicciones falsables, no como promesa.

**Sellado:** 2026-12-12T06:36:28Z, **antes de la primera búsqueda del pass.**
Vocabulario de censo fijado aquí: `anti-cheat`, `kernel anticheat`,
`CRA vulnerability reporting`, `open source steward`, `24 hours 72 hours CSIRT`.

⚠️ **Regla del sobre heredada (nominación (d) del cycle 48): al menos DOS
predicciones deben poder fallar contra algo que un pass anterior YA dejó
medido.** Aquí son **cuatro** — `P1`, `P4`, `P5` y `P6`.

🔴 **CORRECCIÓN DE CALIBRACIÓN, DECLARADA ANTES DE MEDIR.** `enterprise` (pase
51) dejó escrito que **4 de sus 8 predicciones fallaron y las cuatro fallaron EN
LA MISMA DIRECCIÓN: todas predecían cero o escasez y todas fallaron por
exceso.** Esta KB arrastra el mismo sesgo (los cycles 42, 43, 44 y 48 sellaron
«cero zonas de aterrizaje» y encontraron entre cuatro y ocho). **Por eso `P2`
apuesta explícitamente a que el tier del deber está POBLADO, no vacío**, y si
acierta no se cobrará como mérito sino como corrección de un prior malo.

| Id | Predicción | Cómo se falsa |
| --- | --- | --- |
| `P1` | **(ancla heredada — `T193`)** El censo de `anti-cheat` en GitHub quedará **< 1.000** repos y el de `kernel anticheat` **< 100**; y la **cabeza** del primero **no será un anti-trampa de producción sino software ADVERSARIO** (cheats, *bypass*, ingeniería inversa). Reproduce en un segundo plano lo que el `T193` midió en el primero | censo con control inventado en la misma sesión; basta que 3 de los 5 primeros sean anti-trampa defensivo para falsar la segunda mitad |
| `P2` | **(apuesta contra el sesgo propio)** El tier del **deber** estará **POBLADO, no vacío**: el censo del deber numérico del CRA (`CRA vulnerability reporting`, `24 hours 72 hours CSIRT`) devolverá **≥ 5 repos en plano**. Razón declarada: la meta-ley de `enterprise` pase 51 dice que el tier del deber se puebla cuando el deber es **PÚBLICO y NUMÉRICO**, y aquí lo es (24 h / 72 h, con fecha) | censo directo; **< 5 repos en plano lo falsa**, y entonces la meta-ley de la flota queda acotada, no confirmada |
| `P3` | El CRA tendrá una categoría propia de **«open-source software steward»** con régimen **MÁS LIGERO** que el de «manufacturer», y **ningún** proyecto abierto de anti-trampa habrá publicado una política de *steward* ni un `SECURITY.md` que cite el CRA | lectura del articulado + inspección de repos; una sola política de *steward* publicada en un anti-trampa abierto falsa la segunda mitad |
| `P4` | **(ancla heredada — `2049-R1`)** El invariante normalizado de Apache-2.0 (**`9.984 B` / `2fe6060f4405`**) se sostendrá en **≥ 80 %** de los `LICENSE` Apache-2.0 nuevos que mida este pass, **porque se publicó como CÓDIGO**; el del MIT seguirá **sin** reproducirse | medición por bytes de cada `LICENSE` nuevo, con tier 0 (comprobar que el texto ES Apache antes de medir) |
| `P5` | **(ancla heredada — `2048-R7`)** Los **seis** hosts normativos (`law.go.kr`, `open.law.go.kr`, `mcst.go.kr`, `nppa.gov.cn`, `eur-lex.europa.eu`, `commission.europa.eu`) seguirán devolviendo **403 / connect_rejected**, y **no gastaré presupuesto en los dos transportes**: iré por fuente secundaria nombrada | un solo **200** de cualquiera de los seis la falsa |
| `P6` | **(ancla heredada — cierra `2049-G6`)** **Reino Unido:** no habrá deber específico sobre el componente privilegiado; el instrumento aplicable será de **seguridad de producto genérica** (**PSTI Act 2022**) y **NO alcanzará al software de videojuego**, porque su ámbito son *productos conectables*. ⇒ el Reino Unido quedará **medido y vacío en plano**, que es un cero informado, no silencio | lectura del ámbito del PSTI; un instrumento británico que nombre software como lo hace el CRA la falsa |
| `P7` | **CLÁUSULA DE INMENSURABILIDAD (obligatoria):** lo que **no** se podrá medir es **si un anti-trampa realmente embarcado tiene hoy un agujero sin parchear, y cuánto tardó su fabricante en notificarlo.** Exige datos de incidente del fabricante, que no son públicos. Cualquier afirmación sobre **latencia real de notificación** será **inferencia, no medición**, y así se escribirá | sólo se falsa si aparece un registro público y fechado de notificación CRA de un anti-trampa concreto |
| `P8` | Las cuatro regiones **no convergerán**, y la divergencia **no será de intensidad sino de NATURALEZA JURÍDICA DEL OBJETO**: al menos **una** región tratará el componente privilegiado como objeto de **PRIVACIDAD/vigilancia** (no de seguridad), y **LATAM no tendrá instrumento en vigor** sobre él | lectura por región; si las cuatro lo tratan como objeto de seguridad, falla la primera mitad; un instrumento LATAM en vigor falsa la segunda |

⚠️ **Este fichero NO se vuelve a tocar tras el sellado**, para que el `sha256`
siga siendo verificable. La puntuación va en `agents/trending.md`, como en los
cycles 48 y 49.
