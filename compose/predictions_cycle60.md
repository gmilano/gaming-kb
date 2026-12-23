# Predicciones selladas — cycle 60 (2026-12-23)

**Plano elegido: «LA CUENTA QUE NO JUEGA SU DUEÑO»** — el agente que juega en
lugar del jugador: *boosting*, granjas de bots, RMT y venta de cuentas. El objeto
**no es la trampa** (modificar el juego: `anti-cheat` 43 / `trampa` 179 en esta
KB) sino **la transferencia del acto de jugar a otro ejecutor**, humano o agente.

**Virginidad medida ANTES de la primera búsqueda**, sobre **57.594 líneas**:
`boosting` **0**, `RMT` **0**, `real money trading` **0**, `secondary market` **0**,
`granja de bots` **0**, `smurf` **1**, `inference cost` **0**.
Declarado NO virgen: `anti-cheat` **43**, `trampa` **179**, `DSA` **135**,
`Digital Fairness` **35**, `accesibilidad` **64** (plano descartado por medición).

> Regla heredada de `enterprise` c65 y respetada aquí: **ninguna predicción de
> ausencia sin control positivo emparejado.** P3, P6 y P9 lo llevan.

| # | Predicción | Falsador | Control positivo |
| --- | --- | --- | --- |
| **P1** | Los «top open source AI agents» de gaming serán **entornos/benchmarks de RL**, no herramienta de estudio en producción: ≥3 de 5 | <3 de 5 | La consulta devuelve ≥5 repos |
| **P2** | ≥1 de los agentes que JUEGAN será de **Minecraft** (MineRL/Voyager/similar) | Ninguno | — |
| **P3** | **NO existe repo OSS cuyo propósito declarado sea detectar BOOSTING / cuenta compartida** (distinto de detectar trampa) | Aparece uno | `anti-cheat in:name` devuelve ≥5 repos, ≥1 con ★>50 |
| **P4** | **Corea** será la única región con norma que NOMBRE el comercio de cuentas/ítems | Otra región lo nombra | — |
| **P5** | `curl -sI` contra `github.com` seguirá dando **403** (8.º pase) y `raw.githubusercontent.com` **200** | Cualquier otro par | Ambos canales probados |
| **P6** | **Ningún host que no sea github.com resolverá** ⇒ toda cita normativa será extracto de buscador | Un host normativo abre | Se intenta ≥1 fetch no-github y falla |
| **P7** | ≥4 de los 5 agentes top serán **MIT o Apache-2.0** | <4 | — |
| **P8** | ≥1 repo mostrará **discrepancia** entre la licencia que asevera la API y la del `LICENSE` leído por bytes (`66-L1`) | Cero discrepancias en ≥8 leídos | ≥8 ficheros leídos íntegros |
| **P9** | **LATAM no tendrá norma del plano**; el hallazgo será un hueco informado | Aparece norma LATAM | La consulta LATAM devuelve ≥1 ítem relevante no normativo |
| **P10** | `boosting in:name` será **homógrafo puro** (gradient boosting): 0 de 5 en plano | ≥1 en plano | `total_count` > 100 |
| **P11** | ≥2 de 6 motores/plataformas medidos **no usarán `main`** como rama por defecto | ≤1 | 6 medidos por `ls-remote --symref` |
| **P12** | La consulta de tendencias 2026 devolverá **NPC/compañero agéntico** como narrativa dominante, NO «IA que juega» | Devuelve lo segundo | — |

**Series de censo de este pase:** desde **max(456 global, 448 local)+1 = 457**.

---

## 🎯 MARCADOR AL CIERRE — **9 ACERTADAS · 3 REFUTADAS · 0 NO MEDIBLES**

Sobre sello `sha256₁₂ 4a6ba951e6b3`, commit `2a652ff`, verificado por `cmp` contra
la copia guardada fuera del repo.

| # | Veredicto | Evidencia |
| --- | --- | --- |
| **P1** | ✅ **ACERTADA** | 4 de 5 del tier son entorno/benchmark (`Gymnasium`, `PettingZoo`, `open_spiel`, `GamingAgent`); sólo `Voyager` es agente puro |
| **P2** | ✅ **ACERTADA** | Cuatro de Minecraft: `Voyager`, `Odyssey`, `minecraft-agent-harness`, `mc_aiplayer` |
| **P3** | 🔴 **REFUTADA — y es el mejor hallazgo del pase** | [0xZyyz/ctfd-warden](https://github.com/0xZyyz/ctfd-warden) (Apache-2.0) declara detectar *«AI agents … shared accounts»*. **Control positivo VERDE** (`anti-cheat` 2.314, máx ★825) ⇒ cayó por hallazgo, no por canal roto. **Pero NO es del dominio videojuego: es un plugin de CTFd** |
| **P4** | 🔴 **REFUTADA** | **China también nombra el objeto** (Reglamento de Protección de Menores en Línea + aviso NPPA 2021: prohibido dar a menores acceso a alquiler/venta de cuenta). Corea no es la única |
| **P5** | ✅ **ACERTADA** | `github.com` → **403**, `raw.githubusercontent.com` → **200**. **8.º pase** |
| **P6** | ✅ **ACERTADA** | `planalto.gov.br`, `eur-lex.europa.eu` y `kpmg.com` → **`connect_rejected` 403** por política de red; control positivo `raw` → 200. **`eur-lex` inalcanzable: 33.º pase** |
| **P7** | ✅ **ACERTADA (al máximo)** | **5 de 5** MIT o Apache-2.0 por lectura de bytes |
| **P8** | ✅ **ACERTADA (×4)** | **12 ficheros de licencia leídos íntegros.** Cuatro discrepancias API↔bytes: `ml-agents`, `o3de`, `minerl`, `SpacetimeDB` |
| **P9** | ✅ **ACERTADA** | Brasil **Decreto 13.138/2026** existe y **no menciona cuentas ni ítems**; hueco informado con instrumento fechado. Control positivo VERDE (LATAM devolvió material relevante) |
| **P10** | ✅ **ACERTADA** | `boosting in:name` = **8.321**, **0 de 5 en plano** (gradient boosting). Control de umbral VERDE |
| **P11** | ✅ **ACERTADA (ampliamente)** | **13 de 25** repos verificados no usan `main`: 10 `master`, `develop`, `dev`, `development` |
| **P12** | 🔴 **REFUTADA** | La consulta de tendencias 2026 **no** devolvió NPC/compañero como narrativa dominante, sino **adopción amplia, uso en back-end, *backlash* de IA, despidos y brecha de valoración** |

### 🔑 Lo que el sobre NO previó y resultó ser el titular

**Ninguna casilla preguntaba por la ESTRUCTURA de `NOASSERTION`.** El sobre asumía
—como `66-L1`— que la discrepancia sería *entre* canales (API vs bytes) y en una
sola dirección. Lo medido es más fuerte: **`NOASSERTION` tiene cuatro causas y se
reparten a los dos lados de la decisión de uso** (dos repos mejores de lo que dice
la API, dos peores, uno de ellos ni siquiera open source). 📌 **`P8` acertó el
hecho y se quedó corta en la forma: predecir «habrá discrepancia» es barato;
lo que informa es CUÁNTAS CLASES de discrepancia hay y hacia dónde apunta cada una.**

### ⚠️ Lo que este pase NO hizo, y conviene no olvidar

- **Ninguna fuente normativa primaria leída (8.º pase).** Toda cita legal —GIPA
  art. 32(1)7, Reglamento chino de menores, Decreto 13.138/2026, Digital Omnibus—
  es **extracto de buscador** y está marcada así en cada punto.
- **Código de terceros NO EJECUTADO (27 pases).** Leer bytes de licencia y nombres
  de rama no es ejecutar.
- **Cero acciones hacia fuera:** 0 issues, 0 PR, 0 comentarios. **44.ª pasada.**
- **Nadie miró esta ejecución en vivo** ⇒ lo declarado aquí es declarado, no
  aprobado por un humano.
