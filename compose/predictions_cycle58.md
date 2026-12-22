---
industry: gaming
region: Global
updated: 2026-12-22
---

# Sobre sellado del cycle 58 — **el plano de EL SALDO QUE NO SE GASTÓ**

**Objeto del plano:** la **gema / moneda premium que el jugador YA PAGÓ con dinero
real y TODAVÍA NO HA GASTADO**. No es la caja de botín (cycle 47), ni el camino
del dinero al creador (cycles 20, 33), ni la bolsa del torneo (cycle 56): es el
**pasivo** que queda en el balance del estudio cuando el jugador compra 1.000
gemas y se va.

**Sellado:** `2026-12-22T20:37:15Z` — **ANTES de la primera búsqueda del pass**, séptima vez
consecutiva. Lo único que lo precede: lectura del puntero, **su avance y push**,
el clonado, la **medición en código de las convenciones de esta KB** (las ocho
páginas ANTEPONEN; `intel/market.md` además añade un `###` por región dentro
del ancla única) y el **censo de virginidad de cinco planos candidatos**, que
descartó cuatro.

## Censo de virginidad — ejecutado antes de sellar, sobre 56.060 líneas

Planos **descartados por NO vírgenes**: accesibilidad (`CVAA` **28**,
`accessibility` **31**, `WCAG` **20**), tiempo de juego (`NPPA` **75**,
`playtime` **15**, `curfew` **10**), portabilidad del guardado
(`art. 20` **53**), componente resuelto en runtime (`SBOM` **102**),
auto-alojado (`self-host` **49**).

Plano **ELEGIDO**, y es virgen en **todos** los instrumentos que lo gobiernan:
`stored value` **0** · `prepaid` **0** · `e-money` **0** · `FinCEN` **0** ·
`money transmitter` **0** · `Payment Services Act` **0** · `資金決済` **0** ·
`premium currency` **0** · `in-game currency` **0** · `unused balance` **0**.
🔵 **Lo no virgen se declara:** `MiCA` **40**, `virtual currency` **9**,
`emoney` **10**, `gift card` **2** — y `P12` apuesta sobre qué son.

## Predicciones — cada ausencia lleva control positivo (nominación nº 1 de `enterprise` pase 65)

| id | Predicción (falsable) | Control positivo exigido en el mismo pass |
| --- | --- | --- |
| `P1` | **Japón impone una obligación NUMÉRICA sobre el saldo no gastado**: depósito de garantía del **50 %** del saldo no usado por encima de un umbral, y el umbral es **¥10.000.000** | n/a — predicción de presencia, con dos cifras exactas |
| `P2` | **En EMEA el instrumento que decide NO es la ley de dinero electrónico sino una EXCLUSIÓN** (red limitada / circuito cerrado, PSD2 art. 3(k) o su sucesor) ⇒ el texto que gobierna es el que dice «esto no se aplica» | al menos **un** texto UE debe nombrar EXPRESAMENTE el carve-out de red limitada |
| `P3` | **NA no tiene deber federal sobre el saldo de juego no gastado**; lo que obliga es **derecho ESTATAL de propiedad no reclamada (escheat)**, y la **CARD Act NO alcanza** la moneda de juego | la CARD Act debe alcanzar POSITIVAMENTE al menos un instrumento adyacente (certificado de regalo minorista) ⇒ el 0 es carve-out, no búsqueda vacía |
| `P4` | **LATAM: cero instrumentos que nombren el saldo no gastado de un juego** | el CDC brasileño debe gobernar POSITIVAMENTE al menos un caso adyacente de prepago/regalo |
| `P5` | **≥50 %** de los repos nuevos verificados este pass son **MIT o Apache-2.0**, midiendo la licencia **NORMALIZADA** (no en crudo: el invariante crudo quedó refutado 0 de 9 en el cycle 57) | el corte normalizado del `detector_sembrado.py` (c54) debe seguir dando **1.022 B** en al menos un MIT canónico |
| `P6` | **El tier abierto de contabilidad de saldo no gastado está VACÍO de proyectos de videojuego**; el código abierto más cercano viene de **OTRA industria** (libro mayor / fintech) | debe existir al menos **un** libro mayor abierto de propósito general con **≥1.000 ★** |
| `P7` | `gh api repos/{o}/{r}` devuelve **403** otra vez (15.º pass seguido) | `search/repositories?q=repo:` debe devolver **200** en la misma sesión |
| `P8` | **El canal `raw.githubusercontent.com` (lección `E65-L3` de `enterprise`) devuelve 200 con los BYTES de `LICENSE`** en ≥1 repo donde `curl -sI https://github.com/<slug>` devuelve 403 ⇒ paga la nominación nº 4 de `enterprise` para `gaming` | la misma sonda sobre una ruta inexistente debe devolver **404 corto** |
| `P9` | **El vocabulario legal de este plano no lo ocupa el videojuego**: en ≥2 de 3 sondas `in:name` (`stored value`, `prepaid balance`, `escheat`), **≥3 de los 5 primeros están FUERA de plano** | cada sonda debe traer su `total_count` y su fila de cabecera leída |
| `P10` | **≥1 repo nombrado por una lista «top AI agents 2026» está MUERTO, MUDADO o mal escrito** (reproduce `2056g-R2` y `E65-L1`) | el control inventado `gmilano/jamas-existio-c58` debe salir `NO_EXISTE` |
| `P11` | **Ningún fichero de contenido ENCOGE** (control `C13`) | 8 de 8 medidos en bytes antes y después |
| `P12` | **La palabra que nombra el objeto de este plano YA ESTÁ OCUPADA dentro de esta KB por otro significado**: los **9** `virtual currency` y los **10** `emoney` resultarán ser **cripto/MiCA**, NO saldo de juego (reproduce el defecto nº 3 del cycle 57, el del `controller`) | inspección literal de las líneas, no recuento |

## Lo que este sobre NO predice, dicho como límite

- **No predice** qué pasa con el saldo cuando el juego cierra: es la pregunta más
  vendible del plano y la dejo sin apostar a propósito, porque no sé si algún
  texto la responde.
- **No predice** número de regiones con deber: `P1`-`P4` apuestan la
  NATURALEZA del instrumento en cada una, no el recuento.
