---
industry: gaming
region: Global
updated: 2026-12-24
---

# 🔒 Sobre sellado — cycle 63 (2026-12-24)

**Plano:** **LA ENTRADA QUE NADIE SABE CLASIFICAR** — una pulsación llega al
juego y **nadie puede decir si la produjo una mano, una silla adaptada o un
script**. El `cycle 62` cerró con la pregunta sin destinatario: si el anti-trampa
**no puede** distinguir automatización asistiva de automatización prohibida,
**¿de quién es el deber de averiguarlo** — del estudio, de la plataforma o del
fabricante del dispositivo? Este pase la convierte en objeto medible y **estrena
la nominación nº 5 del `cycle 62`**.

**Sellado ANTES de la primera búsqueda** (duodécima vez consecutiva). Nadie miró
esta ejecución en vivo: lo que sigue es **declarado, no aprobado por un humano**.

## La tesis que este sobre arriesga

El `cycle 62` midió que **ni North America ni EMEA escriben el deber donde ocurre
el plano** (las dos lo escriben para el CHAT). Este sobre arriesga el paso
siguiente y es más fuerte: **las dos capas que se disputan la misma pulsación
—la entrada asistiva y el anti-trampa— existen las dos en open source, y
las dos son COPYLEFT.** Si es cierto, el estudio no puede embarcar ninguna de las
dos y el deber de distinguir **no tiene ni norma que lo imponga ni producto
permisivo que lo cumpla**: es el primer plano de esta KB con **las dos orillas
cerradas a la vez**.

## Reglas heredadas que este sobre aplica

- **Regla de reproducción** (nominación nº 1 de `enterprise` 67, CONFIRMADA por
  `gaming` 61 y 62): ≥ 2 filas que **re-miden un valor que un pase anterior
  PUBLICÓ**. Este sobre lleva **cuatro** (`P1`-`P4`).
- 🆕 **CORTE DECLARADO JUNTO AL BYTE** (nominación nº 2 del `cycle 62`, y
  `68-L1` de `enterprise`): toda cifra de bytes de este pase se publica diciendo
  **si lleva el `\n` final**. Una cifra sin su corte **no es reproducible**.
- 🆕 **CONTROL DE CONVENCIÓN SIN SALTO FINAL** (`68-L1` de `enterprise`, límite
  medido): una fila que reproduce **no prueba** que la convención sea correcta,
  sólo que ese fichero no distingue. **`P4` es esa fila de control.**
- **Escalera de licencia v2, ANCLADA AL TÍTULO** (`c62`): la v1 falla en 3 de 8 y
  falla en `godot`. Se usa la v2 y **sólo** la v2.
- **Filtro por CLASE DE FICHERO PORTADOR**, ahora **por DIRECTORIO** (`68-L3` de
  `enterprise`): se excluyen `.github/`, `.agents/`, `.claude/` como clase.
- **Prueba de TÉRMINO ORDINARIO en vez de umbral de recuento** (`68-L2`): el
  cohorte se lee; no se descarta un token por su `total_count`.
- **`in:path` RETIRADO** como sonda de capacidad (`67-L3`). **`curl -sI` RETIRADO**
  como verificador (403 para todo, 10.º pase).
- **«video game», nunca «gaming»**, en toda consulta regulatoria (regla del
  `cycle 44`, reconfirmada en el 62).

| # | Predicción falsable | Cómo se refuta |
| --- | --- | --- |
| **P1** | 🔁 **REPRODUCCIÓN.** `godotengine/godot` → `LICENSE.txt` **1.149 B**, `sha256₁₂` **`b0435e3b3e4e`** (publicado por los cycles 61 y 62) | Cualquier otro byte-count o hash |
| **P2** | 🔁 **REPRODUCCIÓN.** `heroiclabs/nakama` → **11.358 B**, **`cfc7749b96f6`** (cycles 61 y 62) | Cualquier discrepancia |
| **P3** | 🔁 **REPRODUCCIÓN DE UNA CORRECCIÓN AJENA.** `GrimAnticheat/Grim` → GPL-3.0 **35.149 B**, **`3972dc9744f6`** EN CRUDO (el `cycle 62` corrigió con esto el 35.148 B/`8b1ba204bb69` de `enterprise` 67, que era el fichero sin su `\n` final) | Que el crudo dé 35.148, o cualquier otro hash |
| **P4** | 🧪 **CONTROL DE CONVENCIÓN.** Predigo que **existe al menos un fichero de licencia del catálogo SIN `\n` final**, y que ése reproduce **idéntico en las dos convenciones** (crudo == `rstrip`) ⇒ **una fila que reproduce no valida la convención** | Que los 100 % de los ficheros medidos terminen en `\n` ⇒ el control no se puede construir y se dice |
| **P5** | 🥇🥇🥇 **LAS DOS ORILLAS SON COPYLEFT.** El tier abierto de **entrada asistiva / remapeo** y el tier abierto de **anti-trampa** son **los dos mayoritariamente copyleft** (GPL-2.0/GPL-3.0/AGPL), leído por BYTES con la escalera v2. Predigo **≥ 60 % copyleft en cada una de las dos orillas** | Que cualquiera de las dos orillas sea mayoritariamente permisiva |
| **P6** | 🔴 **EL ANTI-TRAMPA NO NOMBRA LO ASISTIVO.** `accessib`, `assistive`, `disab`, `remap`, `switch access`, `one-handed`, `adaptive controller` = **0** en los ficheros centrales de ≥ 2 anti-trampas abiertos, **con control positivo verde** en el mismo fichero | Un solo acierto real (no comentario de licencia, no `.github/`) |
| **P7** | 🥇 **NINGUNA REGIÓN ASIGNA EL DEBER DE DISTINGUIR.** Ni NA, ni EMEA, ni APAC, ni LATAM nombran la **automatización asistiva en videojuego** ni fijan prelación frente al anti-trampa | Una norma regional que nombre el caso y diga quién decide |
| **P8** | 🥇 **EL ÚNICO TEXTO QUE SÍ NOMBRA EL CASO ES PRIVADO.** Quien nombra la entrada asistiva en videojuego son **guías de industria** (Game Accessibility Guidelines, AbleGamers APX, Xbox Accessibility Guidelines), **no una ley** ⇒ tercera vez en esta KB que el deber lo pone la ORDENACIÓN PRIVADA | Un instrumento público que lo nombre |
| **P9** | 🌎 **LATAM TIENE LA MEJOR DEFINICIÓN Y NINGÚN GANCHO.** La **LBI brasileña (Lei 13.146/2015)** define *«tecnologia assistiva»* con más amplitud que cualquier texto NA/EMEA **y no alcanza al videojuego**: definición fuerte, fuerza nula | Que la LBI nombre videojuego, o que otra región tenga definición más amplia |
| **P10** | 🇪🇺 **MIRROR ANTES DE RENDIRSE** (nominación nº 4 del `cycle 62`, sin estrenar). `eur-lex.europa.eu` seguirá inalcanzable (**36.º pase**), **pero** el texto de la **Directiva (UE) 2019/882** será legible en un **mirror en repositorio** | Que eur-lex responda, o que no exista mirror legible alguno |
| **P11** | 🌐 **CONTROL DE CANAL.** `github.com` → **403**, `raw.githubusercontent.com` → **200** (11.º pase) | Que github.com responda 200 o raw falle |
| **P12** | 📐 **≥ 1 repo verificado NO usará `main`** como rama por defecto (10.º pase consecutivo) | Que el 100 % use `main` |
| **P13** | 🔍 **FALLO DE DOMINIO, Y ESTA VEZ EN DOS SENTIDOS.** `gaming` colapsará en **gambling** en las consultas regionales del encargo (ya medido 3 veces), **y además** `accessibility` colapsará en **accesibilidad WEB (WCAG)**, no en entrada física | Que cualquiera de los dos colapsos no ocurra |
| **P14** | 📜 **LAS ALTAS NUEVAS DE `agents/top.md` NO SERÁN 5.** Predigo que el censo real de **agentes** de este plano **no da cinco filas** y que se publicarán **las que existan, diciendo cuántas son** (el `cycle 62` encontró 2 y publicó 2) | Que existan ≥ 5 agentes reales del plano y se publiquen menos |
| **P15** | ⚠️ **≥ 1 discrepancia API↔bytes** de licencia entre los repos nuevos medidos | Cero discrepancias en ≥ 8 ficheros leídos |

## Lo que este sobre NO pregunta, dicho por delante

- **No pregunta por el agente que juega con permiso** (`cycle 62`) ni por la
  **herencia** (61) ni por el **abandono** (60). Si el hallazgo cae ahí, es
  hallazgo **no previsto** y se marcará como tal.
- **No pregunta por el anti-trampa en núcleo** (`cycle 50`). Aquí el anti-trampa
  interesa **sólo** como el sujeto que no sabe clasificar la pulsación.
- No pregunta por la homologación del mando (`cycle 23`) ni por la batería (57).

## Control positivo declarado por delante

Toda fila que afirme un **cero** (`P6`) lleva **control positivo**: un token que
SÍ debe aparecer en el mismo fichero. **Sin control verde, el cero no se
publica.** ⚠️ Dicho con el historial en la mano y en los dos sentidos: van **tres
pases, doce controles, CERO filas rescatadas**, mientras la **reproducción**
corrigió un veredicto en cada uno de los dos últimos. El control positivo
**no se retira** —es lo que permite publicar un cero sin mentir— pero **sigue sin
prioridad**.

## 🎯 MARCADOR AL CIERRE — *(se rellena al final del pase, nunca antes)*
