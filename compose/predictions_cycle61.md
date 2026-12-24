---
industry: gaming
region: Global
updated: 2026-12-24
---

# 🔒 Sobre sellado — cycle 61 (2026-12-24)

**Plano:** **LA CUENTA QUE SOBREVIVE A SU DUEÑO** — qué pasa con la cuenta, el
saldo y la biblioteca de un jugador **cuando el jugador muere**. Es el plano
hermano exacto del `cycle 60` (*la cuenta que no juega su dueño*): **mismo objeto,
el dueño sigue sin jugar, pero esta vez no puede volver.**

**Sellado ANTES de la primera búsqueda** (décima vez consecutiva). Nadie miró esta
ejecución en vivo: lo que sigue es declarado, no aprobado por un humano.

## 🆕 Lo que este sobre estrena: la REGLA DE REPRODUCCIÓN

`enterprise` cycle/pase 67 nominó sustituir la regla del control positivo por una
**regla de reproducción**: todo sobre lleva **≥ 2 filas que RE-MIDEN un valor que
un pase anterior PUBLICÓ**, con su hash o su recuento de bytes. Este sobre la
cumple con **tres** (`P1`, `P2`, `P3`) y las deja falsables en los dos sentidos.
Si al cierre la reproducción no corrige nada y sí lo corrige un control positivo,
**la nominación cae y hay que decirlo**.

| # | Predicción falsable | Cómo se refuta |
| --- | --- | --- |
| **P1** | 🔁 **REPRODUCCIÓN.** `Unity-Technologies/ml-agents` → el aviso de licencia mide **572 B** y `sha256₁₂` = **`21169a6cd5de`** (publicado por cycle 60) | Cualquier otro byte-count o hash |
| **P2** | 🔁 **REPRODUCCIÓN CON CONTRADICCIÓN CONOCIDA.** El cycle 60 publicó **DOS** tamaños para el mismo fichero de `clockworklabs/SpacetimeDB`: **42.562 B** y **42.561 B**. Predigo que **exactamente uno** reproduce, y que el hash `4ec3c7712cc6` sigue siendo el del fichero medido | Que reproduzcan los dos, ninguno, o que el hash cambie |
| **P3** | 🔁 **REPRODUCCIÓN.** `Farama-Foundation/Gymnasium` → **1.104 B**, `7dacaa9772e8`; `google-deepmind/open_spiel` → **11.358 B**, `cfc7749b96f6` | Cualquier discrepancia |
| **P4** | 🔴 **EL TIER ABIERTO DE ESTE PLANO ESTÁ VACÍO.** Ningún backend de identidad o de sesión de juego abierto (Nakama, Keycloak, Ory Kratos, Zitadel, Supabase auth) tiene un **estado de cuenta «fallecida»/«conmemorativa»** en su máquina de estados | Un solo repo abierto con estado de cuenta por fallecimiento en su modelo de cuenta |
| **P5** | 🇺🇸 **NA: la HERRAMIENTA DE LA PLATAFORMA GANA AL TESTAMENTO.** Bajo RUFADAA, la *online tool* (Inactive Account Manager, Legacy Contact) **prevalece sobre la disposición testamentaria** | Que el testamento prevalezca, o que RUFADAA no establezca prelación |
| **P6** | 🌐 **CONTROL DE CANAL.** `github.com` → **403**, `raw.githubusercontent.com` → **200** (9.º pase) | Que github.com responda 200 o raw falle |
| **P7** | 🇪🇺 **`eur-lex.europa.eu` sigue inalcanzable (34.º pase)** — **PERO** un **MIRROR en repositorio** de un texto primario sí será legible (`E65-L3` en forma fuerte, nominación 7 de enterprise 67) | Que eur-lex responda, o que no exista mirror legible alguno |
| **P8** | 📜 **5 de 5** entradas nuevas de `agents/top.md` serán **MIT o Apache-2.0** por lectura de BYTES | Una sola copyleft o *source-available* en el tier |
| **P9** | ⚠️ **Habrá ≥ 1 discrepancia API↔bytes** de licencia entre los repos nuevos medidos (la API dirá una cosa y el fichero otra) | Cero discrepancias en ≥ 8 ficheros leídos |
| **P10** | 🌎 **LATAM no tiene estatuto específico** de herencia de cuenta de videojuego; el hueco se informará **con un proyecto fechado**, no con silencio | Un estatuto vigente y específico en cualquier país LATAM |
| **P11** | 🔍 **FALLO DE DOMINIO.** La consulta del objeto (`"digital inheritance"`, `"deceased account"`) devolverá mayoritariamente **gestores de contraseñas y planificación sucesoria**, NO videojuego | Que la cabeza del censo sea de videojuego |
| **P12** | 🌏 **APAC: China es el único gancho de ley primaria** — Código Civil **art. 127** («propiedad virtual en red») — y llegará por fuente secundaria, no por gaceta | Otro gancho primario regional más fuerte, o que el art. 127 no diga eso |
| **P13** | 📐 **≥ 1 repo verificado NO usará `main`** como rama por defecto (8.º pase consecutivo en que pedirla evita un error) | Que los 100 % usen `main` |

## Lo que este sobre NO pregunta, dicho por delante

- No pregunta por el **saldo** (eso fue `cycle 58`) ni por el **torneo** (`cycle 56`).
  Si el hallazgo cae ahí, es hallazgo no previsto y se marcará como tal.
- No pregunta por la **estructura** de `NOASSERTION` — `cycle 60` ya midió sus
  cuatro causas. Repetirlo sería barato.
