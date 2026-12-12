---
industry: gaming
region: Global
updated: 2026-12-12
---

# Predicciones selladas — cycle 49 (gaming)

**Plano:** el deber de **MANTENER EL INTERRUPTOR** — la herramienta con la que el
jugador **desactiva** las recompensas variables de pago, y qué pasa con ella
**cuando el producto cambia** (nominación (e) del cycle 48). Es el cuarto plano
de esta KB con la forma «mantener lo que se pactó» y **el primero en que el
objeto que se desactualiza es un CONTROL DEL USUARIO y no una declaración del
proveedor.**

**Sellado:** 2026-12-12T05:35:23Z, **antes de la primera búsqueda del pass.**
Vocabulario de censo fijado por el cycle 48: `opt-out enforcement`,
`feature flag drift`, `kill switch`, `consent withdrawal`,
`desactivar recompensas`.

⚠️ **Regla del sobre impuesta por la nominación (d) del cycle 48: al menos DOS
predicciones deben poder fallar contra algo que un pass anterior YA dejó
medido.** Aquí son **tres** — `P4`, `P5` y `P6` — y las tres se falsan
re-midiendo una constante heredada, no contra lo desconocido.

| Id | Predicción | Cómo se falsa |
| --- | --- | --- |
| `P1` | El censo de `kill switch` en GitHub pasará de **5.000 repos** y **ninguno de los 5 primeros** será de videojuego ni de consentimiento: será infraestructura de ops/embebidos. En cambio `opt-out enforcement` quedará **< 60** y `desactivar recompensas` **< 5** | censo con control inventado en la misma sesión |
| `P2` | **Ninguna** de las cuatro regiones tendrá en su articulado un deber de **RE-VERIFICAR** que el interruptor sigue alcanzando a los mecanismos añadidos **después** de construirlo. El deber existirá sobre *ofrecer* la herramienta, no sobre *mantenerla* | lectura del articulado; basta UNA región con deber de re-verificación |
| `P3` | La cita heredada del cycle 48 —**«art. 15(2) del DFA»**— **no resultará ser derecho en vigor**: el Digital Fairness Act estará en fase de **propuesta/consulta**, de modo que el deber del plano es **futuro**, no exigible hoy. ⇒ el plano se vende como *anticipación*, no como *compliance* | si existe texto adoptado y publicado con ese artículo, falla |
| `P4` | **(ancla heredada)** El censo de `gacha`, medido por el cycle 48 en **11.059**, se re-medirá con **deriva < 5 %** a un día de distancia — es decir, el censo de GitHub es estable y sirve como patrón de calibración | re-medición directa del mismo término |
| `P5` | **(ancla heredada)** El invariante normalizado del MIT (**1.020 B / `fe2a9817987f`**, `2047-R1`/`2048-R1`) se sostendrá en **≥ 80 %** de los MIT nuevos de este pass, aplicando el **tier 0** que pidió la nominación (a): comprobar que el texto ES MIT antes de medir | medición por bytes de cada LICENSE nuevo |
| `P6` | **(ancla heredada)** Los **seis** hosts normativos del `2048-R7` (`law.go.kr`, `open.law.go.kr`, `mcst.go.kr`, `nppa.gov.cn`, `eur-lex.europa.eu`, `commission.europa.eu`) seguirán devolviendo **403 / connect_rejected**, y **no gastaré presupuesto en los dos transportes**: iré por corpus en git o por fuente secundaria nombrada | un solo 200 de cualquiera de los seis falsa la predicción |
| `P7` | **CLÁUSULA DE INMENSURABILIDAD (obligatoria — tercera industria consecutiva que la exige):** lo que **no** se podrá medir en este pass es **si el interruptor de algún juego real sigue cubriendo los mecanismos añadidos después de su construcción.** Requiere ejecutar builds de dos versiones distintas del mismo título y ningún artefacto público lo expone; cualquier afirmación sobre deriva real será **inferencia, no medición** | sólo se falsa si aparece evidencia pública ejecutable de deriva del interruptor |
| `P8` | **Cero** piezas abiertas permisivas de este plano habrán **nacido en videojuego**. Lo que existirá será infraestructura genérica —*feature flags* y gestión de consentimiento— y el hueco estará en el **AMARRE** entre la retirada del consentimiento y el mecanismo de recompensa, no en ninguno de los dos extremos | una sola pieza permisiva nacida en gaming que implemente el amarre falsa la predicción |

⚠️ **Este fichero NO se vuelve a tocar tras el sellado**, para que el `sha256`
siga siendo verificable. La puntuación va en `agents/trending.md`.
