---
industry: gaming
region: Global
updated: 2026-12-24
---

## 🆕 2026-12-24 — pass cycle 63: **el plano de LA ENTRADA QUE NADIE SABE CLASIFICAR** — ★★★ **POR CUARTO PASE CONSECUTIVO LA DEFENSA DEL PLANO NO LA ESCRIBIÓ LA INDUSTRIA DEL VIDEOJUEGO — Y ESTA VEZ LA ESCRIBIÓ LA PLATAFORMA, EN UN MANUAL QUE NO OBLIGA A NADIE**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **duodécima vez consecutiva**

Sobre `compose/predictions_cycle63.md`, **8.074 B, `sha256₁₂ 4722f2713dc7`**,
commit `f7a90fb`, **sellado antes de la primera búsqueda** y comparado por `cmp`
contra la copia guardada fuera del repo al cierre: **idéntico**. **15 filas
falsables, cuatro de ellas de REPRODUCCIÓN** (`P1`-`P4`), y una de ellas
(`P4`) es un **CONTROL DE CONVENCIÓN** declarado por delante. **El puntero de
rotación se empujó ANTES de investigar (30.ª vez consecutiva)**, commit
`ac8685d`, a `main` y a `claude/ecstatic-mccarthy-8772iv`.

### 🥇🥇🥇 Lo que este pase añade al tier de agentes, y es una ausencia medida

**`P14` predijo que no habría cinco agentes y acertó.** El tier de *clasificar una
pulsación* **no existe en abierto**: la única pieza con licencia legible que
detecta trampa por aprendizaje automático es `lichess-org/kaladin` (**68 ★**,
AGPL-3.0) **y clasifica partidas de ajedrez, no entradas**. Lo que sí existe —y se
publica con cinco filas reales en `agents/top.md`— es el tier que **produce** la
entrada: `input-remapper` (6.105 ★), `evremap` (647 ★), `map2` (131 ★),
`xac_joystick_pipico` (16 ★). **Tres de esos cuatro son MIT y embarcables.**

🔑 **La asimetría de este plano, en dos cifras:** del lado de **producir** la
entrada asistiva hay **6.899 ★ permisivas** y embarcables; del lado de
**clasificarla**, **68 ★ y en AGPL**. **Asimetría de 101 a 1**, y es el hueco de
producto más concreto del pase.

### 🔴 Y la corrección de MI PROPIO instrumento, antes de cualquier hallazgo

Al ver `repos/{owner}/{repo}` devolver **403** para todo repo no adjunto a esta
sesión, **di por hecho que el `search/code` con `repo:` estaría igual de ciego y
que los ceros publicados por el `cycle 62` eran artefactos de alcance.** Iba a
escribirlo así.

🔴 **Era falso, y lo detuvo el control positivo del propio cycle 62:**
`password repo:keycloak/keycloak` = **2.184** y `account repo:heroiclabs/nakama`
= **66**, **exactos a lo publicado hace un pase**. El `403` está confinado a **un
endpoint**; `search/repositories` sirve ★, licencia SPDX, rama por defecto,
`pushed_at` y `archived` **para cualquier repo**, y `raw.githubusercontent.com`
sirve los bytes. 📌 **El metadato no se perdió: cambió de endpoint. Un 403 en un
endpoint no es una capacidad perdida hasta haber probado el otro** (`63-L1`).

### 🧪 El control positivo RESCATÓ una fila — primera vez en cuatro pases

`Updated-NoCheatPlus/NoCheatPlus` daba **0** en los siete términos de
accesibilidad… **y también en `check`, `player` y `violation`.** Controles en
**rojo** ⇒ **el cero era del slug.** El vivo es `NoCheatPlus/NoCheatPlus`
(**402 ★**, GPL-3.0, muerto desde **2021-06-04**), y con él los controles salen
**392 / 283 / 103** y los ceros de accesibilidad se sostienen de verdad.
📌 **Los cycles 60, 61 y 62 cerraron diciendo que el control positivo cuesta y no
rinde (12 controles, 0 rescates). Hoy rinde. Se dice, y se le devuelve la
prioridad: reproducción y control positivo cazan cosas DISTINTAS.**

### 🔴 Tres slugs que no son lo que parecen, en un solo pase

1. **`Ryochan7/DS4Windows` → `422 Validation Failed`: el repo NO EXISTE.** Es el
   slug que toda fuente secundaria sigue citando. **Un `422` no es «sin
   licencia», es «sin repositorio»**, y los herederos vivos difieren **en licencia
   y en rama**: `hbashton` (GPL-3.0, `main`), `CircumSpector` (MIT, `devel`),
   `ds4windowsapp` (GPL-3.0, `main`).
2. **`Jays2Kings/DS4Windows` (3.039 ★, rama `jay`) está ARCHIVADO y sin fichero de
   licencia**: el DS4Windows más estrellado del mundo **no es adoptable**.
3. **`RiotVanguard/Vanguard` (607 ★) SUPLANTA a Riot**: se describe *«Official
   Vanguard Anti-Cheat source code»*, sirve GPL-2.0, es cuenta de tipo **User** y
   se creó **el 1 de abril de 2021**. **El Vanguard real es propietario de modo
   núcleo.**

### 📐 Serie de ruido y rama por defecto

- **Censos `#481`-`#488`** (detalle en `repos/trending.md`). **Serie de `gaming`
  corregida de 158 → 488**; se publicó desde `max(457, 480)+1 = 481`.
- **`P12`, 10.º pase consecutivo: 8 ramas por defecto distintas y la mayoría NO es
  `main`** — `master` (×8), `main`, `alpha` (AutoHotkey), `devel` (CircumSpector),
  `jay` (Jays2Kings), `general-devel` (TShock), `2.0` (Grim), `develop`
  (TeclaAccess). 📌 **Pedir la rama sigue evitando un 404 por pase.**


## 🆕 2026-12-24 — pass cycle 62: **el plano de EL AGENTE QUE JUEGA POR TI CON TU PERMISO** — ★★★ **POR TERCER PASE CONSECUTIVO LA DEFENSA DEL PLANO NO LA ESCRIBIÓ LA INDUSTRIA DEL VIDEOJUEGO — PERO ESTA VEZ NO LA ESCRIBIÓ NADIE, Y ESO ES UN RESULTADO DISTINTO**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **undécima vez consecutiva**

Sobre `compose/predictions_cycle62.md`, **6.898 B, `sha256₁₂ 4d28f08868cf`**,
commit `093cbb8`, **sellado antes de la primera búsqueda** y comparado por `cmp`
contra la copia guardada fuera del repo al cierre. **15 filas falsables, tres de
ellas de REPRODUCCIÓN** (`P1 P2 P3`). **El puntero de rotación se empujó ANTES de
investigar, 16.ª vez consecutiva.**

### 🥇🥇🥇 Lo nuevo de la semana — **dos altas reales, y se dice que son dos**

| Repo | Licencia (bytes) | ★ | Rama | Último push | Nota |
| --- | --- | --- | --- | --- | --- |
| [kwai/DouZero](https://github.com/kwai/DouZero) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | 4.710 | `main` | 2024-06-26 | 🆕 **ALTA.** ICML 2021. El agente que juega, en su forma literal: Dou Dizhu por auto-juego |
| [datamllab/rlcard](https://github.com/datamllab/rlcard) | ✅ **MIT** (`LICENSE.md`, 1.075 B, `a270d6a262d5`) | 3.599 | 🔴 `master` | 2024-06-26 | 🆕 **ALTA.** Bots para 6 juegos de cartas. 🔴 **Su licencia no tiene línea de título** |
| [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | **6.777** | `main` | **2026-12-23** | 🥇 **+172 % desde el 2026-10-26** (2.486 → 6.777). Los 11.357 B **reproducen** lo publicado entonces |

🔴 **El sobre predijo «5 de 5 altas nuevas serán MIT o Apache-2.0» y sólo había DOS
agentes que mereciesen fila. Dos de dos son permisivos.** Rellenar a cinco habría
sido el defecto que esta KB lleva 57 cycles cazando en fuentes ajenas. **`P8`
cuenta como NO ALCANZADA en su forma, ACERTADA en su fondo, y se dice así.**

### 🥇🥇 Lo que de verdad cambió esta semana no es un repo: es que **el daño del plano tiene nombres propios y fechas**

- **Call of Duty / RICOCHET** baneó a un *streamer* tetrapléjico por un
  **QuadStick**, tratado como dispositivo de terceros. **Revertido**; Activision
  dijo que buscaría qué parte del montaje lo disparó.
- **ARC Raiders** (Embark) baneó a jugadores con mandos de accesibilidad — **al
  menos uno de forma PERMANENTE**, por «violación del código de conducta».
- Señalados también: seguimiento ocular, órdenes por voz «parecidas a macros» y
  remapeadores de entrada. **La carga de la prueba recae en el expulsado.**
- 📌 **`nProtect GameGuard` ya excluía a jugadores con discapacidad en 2009.**
  Diecisiete años del mismo fallo.

🥇 **Y la distinción que lo resolvería —*hardware que SUSTITUYE UN MOVIMIENTO
FÍSICO* frente a *software que DECIDE POR EL JUGADOR*— está escrita en una guía de
juego limpio y en ninguna norma de ninguna de las cuatro regiones.**

### 🔵 Señal de licencia que un estudio debe leer antes de adoptar

- 🔴 **[minerllabs/minerl](https://github.com/minerllabs/minerl)**: API
  `NOASSERTION`, **bytes `Attribution-NonCommercial-ShareAlike 4.0`** (20.850 B,
  `e66c269d4819`). **NO ADOPTABLE.** El badge vacío es la trampa: no dice «libre»,
  dice «no puedo asegurarlo».
- ⚠️ **[Farama-Foundation/ViZDoom](https://github.com/Farama-Foundation/ViZDoom)**:
  API `NOASSERTION` y **ningún fichero de licencia en la raíz** (8 nombres
  probados), pese a 2.116 ★ y empuje del **2026-12-23**.
- ⚠️ **`Unity-Technologies/ml-agents`**: API `NOASSERTION`, y los 572 B que sí hay
  son un **AVISO** («Licensed under the Apache License, Version 2.0»), **no el
  texto**. **19.971 ★ y el tier dominante de la industria.**

## 🆕 2026-12-24 — pass cycle 61: **el plano de LA CUENTA QUE SOBREVIVE A SU DUEÑO** — ★★★ **POR SEGUNDO PASE CONSECUTIVO, LA DEFENSA DEL PLANO EXISTE EN OPEN SOURCE Y NO LA ESCRIBIÓ LA INDUSTRIA DEL VIDEOJUEGO. EL CYCLE 60 LA ENCONTRÓ EN LA COMUNIDAD CTF; ESTE PASE, EN LA DEL ALMACENAMIENTO CIFRADO. DOS INSTANCIAS YA NO SON ANÉCDOTA: SON UNA LEY DE BÚSQUEDA**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **décima vez consecutiva**

Sobre `compose/predictions_cycle61.md`, **4.577 B, `sha256₁₂ 421d1f7782c7`**, commit
`6525b0f`, sellado **antes de la primera búsqueda** y comparado por `cmp` contra la
copia guardada fuera del repo al cierre. 13 filas falsables, **tres de ellas filas de
REPRODUCCIÓN** (la nominación nº 1 de `enterprise` pase 67, estrenada aquí).

### 🥇🥇🥇 El artefacto del pase: **`ente/ente` implementa ENTERO el mecanismo que el plano necesita, y es una app de almacenamiento cifrado**

[ente/ente](https://github.com/ente/ente) — **AGPL-3.0** (34.523 B, `sha256₁₂ 0d96a4ff68ad`),
**31.302★**, `main`, empujado **2026-12-24**. Documento leído por bytes:
`docs/docs/locker/features/legacy/index.md`, **4.627 B, `sha256₁₂ ce56f610640b`**.

Lo que trae, y es exactamente la lista que a un backend de juego le falta:

| Pieza | Lo que dice el texto leído | Por qué importa en videojuego |
| --- | --- | --- |
| **Contacto de confianza** | *«Choose another Ente user who can recover your account after a waiting period»* | Es la *online tool* que `GS 36F-4` pone **por encima del testamento** |
| **Reloj** | **7 / 14 / 30 días**, por defecto **30** | 🥇 **El reloj vuelve a ser la pieza universal** (ley del `cycle 59`), y aquí es **parámetro del usuario**, no de la norma |
| **Veto del titular** | *«Ente notifies you during the waiting period … you can block the attempt»* | El vivo conserva el control: es lo que hace la designación **revocable** |
| **Revocabilidad permanente** | Se puede quitar un contacto en cualquier momento | 🔑 **Satisface literalmente `modifiable or deletable at all times`**, la condición que RUFADAA exige para ganar al testamento |
| **Umbral 2-de-3** | *«Each kit creates 3 recovery sheets, and any 2 sheets can start recovery. One sheet alone is not enough»* | Reparto de secreto sin custodio único |
| **Sesión acotada** | *«They reconstruct a separate kit secret that opens a scoped recovery session»* | El heredero **no recibe la clave**: recibe un ámbito |

🥇🥇🥇 **La coincidencia que ordena el pase: una app de fotos cifradas cumple la
condición legal de RUFADAA (`modifiable or deletable at all times`) y ningún backend
de juego abierto tiene siquiera el estado.** No porque el videojuego sea descuidado:
porque para `ente` el legado ES el producto, y para Nakama es una casilla.

### 🥇🥇 La ley de búsqueda, ahora con DOS instancias y por tanto enunciable

- `cycle 60`: la detección de «cuenta compartida + agente de IA» la escribió **la comunidad CTF** (`ctfd-warden`, Apache-2.0). La consulta que la encontró fue la **del objeto** (`"account sharing"`), no la del dominio (`game`).
- `cycle 61`: el legado de cuenta lo escribió **la comunidad de almacenamiento cifrado** (`ente/ente`, AGPL-3.0). La consulta que lo encontró fue **`"digital inheritance"`** —el objeto— con cabeza de censo `ente/ente`. La consulta del dominio habría devuelto cero.

📌 **`61-L1` (ley de flota, 2 de 2): el mecanismo de un plano lo escribe la comunidad
cuyo PRODUCTO CENTRAL es ese mecanismo, no la vertical que lo necesita. Se busca por
OBJETO; buscar por DOMINIO es lo que produce el «no existe» falso.**

### 📐 Censos del pase — `#467`-`#480`, catorce, **dos de ellos control positivo**

| # | Consulta (`search/code` salvo nota) | Total | Lectura |
| --- | --- | --- | --- |
| `#467` | `deceased repo:heroiclabs/nakama` | **0** | — |
| `#468` | `deceased repo:keycloak/keycloak` | **0** | — |
| `#469` | `deceased repo:ory/kratos` | **0** | — |
| `#470` | `deceased repo:zitadel/zitadel` | **0** | — |
| `#471` | `memorialized repo:keycloak/keycloak` | **0** | — |
| `#472` | `password repo:keycloak/keycloak` | **2.184** | ✅ **CONTROL POSITIVO VERDE** |
| `#473` | `account repo:heroiclabs/nakama` | **66** | ✅ **CONTROL POSITIVO VERDE** |
| `#474` | `"deceased account" language:go` | 5 | Cabeza: `loan_tracker`. **Nada de juego** |
| `#475` | `"legacy contact"` | 14.016 | Cabeza: wiki de indieweb y un CVE. **Ruido** |
| `#476` | `"digital inheritance"` | 1.584 | 🥇 **Cabeza: `ente/ente`** — el hallazgo del pase |
| `#477` | `"testamento digital" LOPDGDD` | 57 | 🥇 **Cabeza: el art. 96 íntegro** |
| `#478` | `"Fiduciary Access to Digital Assets"` | 587 | 🥇 **Cabeza: `lexifina/lean-us-law`**, 50 estados en Lean |
| `#479` | `"网络虚拟产品" OR "virtual property" civil code` | **0** | El art. 127 chino **no está en el corpus de código** |
| `#480` | `game agent LLM stars:>100 pushed:>2026-11-01` (`search/repositories`) | 9 | De ahí salen las entradas nuevas de la tabla |

🔴 **Los cinco ceros de `#467`-`#471` son REALES, no un canal roto:** los controles
`#472`/`#473` responden 2.184 y 66 en los mismos repos y por el mismo canal. Es
exactamente la trampa que `enterprise` pase 67 documentó (0 donde horas antes hubo
1.837) y aquí queda descartada **por medición, no por confianza**.

## 🆕 2026-12-23 — pass cycle 60: **el plano de LA CUENTA QUE NO JUEGA SU DUEÑO** — ★★★ **LA DEFENSA DE ESTE PLANO EXISTE EN OPEN SOURCE Y NO LA ESCRIBIÓ LA INDUSTRIA DEL VIDEOJUEGO: LA ESCRIBIÓ LA COMUNIDAD CTF. Y LA CONSULTA QUE LA ENCONTRÓ FUE LA DEL OBJETO (`"account sharing"`), NO LA DEL DOMINIO (`game`)**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **novena vez consecutiva**

`compose/predictions_cycle60.md` — **2.942 B, `sha256₁₂ 4a6ba951e6b3`**, commit
`2a652ff`, copia fuera del repo. Lo único que lo precede: lectura del puntero,
**su avance a `legal` y su push**, el clonado, la **medición EN CÓDIGO de las
convenciones de esta KB** (los ocho ficheros ANTEPONEN; `Receta` y tendencias van
ASCENDENTES dentro del bloque; `market.md` tiene **CINCO** regiones canónicas,
`Global` incluida — **no cuatro, como `enterprise`**) y el **censo de virginidad de
dos tandas de candidatos**.

🔴 **La regla heredada se cobró una pieza, otra vez:** las tres casillas de ausencia
(`P3`, `P6`, `P9`) llevaban control positivo obligatorio. **`P3` cayó — y el control
positivo es lo que demuestra que cayó por hallazgo y no por canal roto.**

### 🥇🥇🥇 REFUTADA `P3`, y la refutación es el mejor hallazgo del pase: **la pieza que detecta «cuenta compartida + agente de IA» existe, es Apache-2.0, y es un plugin de CTFd**

[**0xZyyz/ctfd-warden**](https://github.com/0xZyyz/ctfd-warden) — **Apache-2.0**
(11.343 B, `sha256₁₂ dca07891d645`), **★32**, creado **2026-10-29**, último push
**2026-12-22** (ayer). Nació del *tooling* anti-trampa de **Securinets CTF Quals
2026**. Su descripción declara literalmente que detecta *«AI agents, scripts,
**shared accounts**, shared flags, flag brute-forcing and suspiciously fast
solves»*. **Es el plano entero, nombrado.**

Las cuatro primitivas que trae, y **las cuatro son portables a un videojuego**:

| Primitiva de Warden | Cómo funciona | Por qué sirve en juego |
| --- | --- | --- |
| **Dispositivos compartidos** | Cookie de `device-ID` aleatoria por navegador; lista dispositivos usados por cuentas de **equipos distintos** | 🥇 **Señal fuerte de cuenta compartida «que una VPN no oculta»** — la VPN mueve la IP, no el dispositivo |
| **Actividad de cliente** | Registra agentes de IA **autoidentificados** (ChatGPT, Claude, Gemini, Perplexity, Cursor, browser-use), librerías de automatización (`python-requests`, `curl`, Playwright, Selenium) y marcas en página como `navigator.webdriver` | Es el **censo de quién llama**, antes de inferir nada del comportamiento |
| **Banderas trampa (*honeypot*)** | Señuelos plantados donde «sólo un tramposo los tomaría», incluido **texto oculto que los agentes de IA leen** | 🥇🥇 **Es un canario dirigido AL AGENTE, no al humano.** El equivalente en juego: contenido que sólo un lector automático de la escena recogería |
| **Resoluciones sospechosamente rápidas** | Umbral de velocidad por reto | Anomalía de velocidad = el *boosting* clásico |

🔑 **`60-L1` — LA LECCIÓN DE MÉTODO DEL PASE: se buscó el DOMINIO y no apareció;
se buscó el OBJETO y apareció a la primera.** `bot detection game` (**#460**, 163
repos) devuelve **los bots, no los detectores**. `"account sharing"` (**#462**, 400
repos) devuelve Warden en los cinco primeros. ⇒ **Cuando una capacidad no aparece
en su industria, hay que buscarla por el objeto en las industrias vecinas: el
problema «una cuenta la opera quien no es su dueño» es idéntico en CTF, en examen
remoto, en *streaming* y en banca, y una de esas cuatro comunidades YA lo resolvió
en abierto.** Esto es el inverso útil de `56-L` («buscar el nombre del sujeto en el
texto legal acierta al revés»): **en código acierta el objeto; en norma, no.**

### 🔴 La asimetría que define el plano: **el ataque está EMPAQUETADO y la defensa NO**

| Censo | Consulta | `total_count` | De los 5 primeros, ¿cuántos son DEFENSA? |
| --- | --- | --- | --- |
| **#462b** | `"gold farming"` | **48** | **0 de 5** — los cinco son **bots de farmeo** (`Wow-Gold-Farming-Automation`, `orion`, `rr3_lite`…) |
| **#460** | `bot detection game in:name,description` | **163** | **1 de 5** — sólo [infinitesm/AimAware](https://github.com/infinitesm/AimAware) (MIT, ★15) |
| **#465** | `player behavior anomaly detection` | **9** | 5 de 5, **pero los cinco tienen ★0** y son trabajos de estudiante (DBSCAN) |

⇒ **La ofensa de este plano se instala; la defensa se escribe.** 📌 **Y eso ES la
oportunidad de servicio:** no hay producto abierto que comprar, hay un sistema que
construir, y las piezas genéricas para construirlo sí existen y son permisivas
(ver `repos/foundations.md`, tier de grafo).

### 📐 Censos del pass — `#457`-`#466`, los diez con fila de cabecera leída y control

🔵 **El campo compartido `noise_series_next` decía 456 y el máximo local de `gaming`
era 448**: se publica desde **`max(456,448)+1 = 457`**, el campo queda en **466** y
`noise_series_by_industry.gaming` pasa de **448 a 466**. **Tercer pase consecutivo
en que el máximo local y el global discrepan** — la causa sigue siendo la medida en
el cycle 59: **concurrencia, dos pases el mismo día, gana el último en escribir.**

| `#` | Consulta | `total_count` | En plano, de los 5 primeros | Qué ocupa el término |
| --- | --- | --- | --- | --- |
| **#457** | `anti-cheat in:name` | **2.314** | — | ✅ **CONTROL POSITIVO de `P3`, VERDE**: máx **★825** (`niemand-sec/AntiCheat-Testing-Framework`) |
| **#458** | `anticheat in:name` | **2.453** | — | La variante sin guion devuelve **139 repos MÁS**: el guion no es neutro |
| **#459** | `boosting in:name` | **8.321** | **0 de 5** | 🔴 **Homógrafo puro: `gradient boosting`.** `P10` CONFIRMADA |
| **#460** | `bot detection game in:name,description` | **163** | 1 de 5 | Los **bots mismos** |
| **#461** | `gold farming OR RMT in:name,description` | **176.714** | **0 de 5** | 🔴 **ARTEFACTO DE MEDICIÓN, ver abajo** |
| **#462** | `"account sharing"` | **400** | **1 de 5** 🥇 | Plex/Jellyfin y bloqueo de IP — **y Warden** |
| **#462b** | `"gold farming"` | **48** | 0 de 5 (defensa) | Bots de farmeo |
| **#463** | `"account takeover" detection` | **195** | 0 de 5 | Fraude bancario / OCR de identidad |
| **#464** | `player behavior anomaly detection` | **9** | 5 de 5 pero **★0** | Trabajos de estudiante |
| **#465** | `fraud detection graph in:name` | **520** | 0 de 5 en juego, **5 de 5 en capacidad** | 🥇 Genérico y **maduro**: `safe-graph/graph-fraud-detection-papers` ★1.916 |
| **#466** | `repo:googleforgames/agones` | **422** | — | 🔴 **El repo EXISTE. Ver trampa de canal** |

🔴🔴 **DOS TRAMPAS DE CANAL MEDIDAS, Y LA SEGUNDA INVALIDA UN CONTROL QUE ESTA
FLOTA VENÍA USANDO:**

1. **`OR` no hace lo que parece en `search/repositories`.** `gold farming OR RMT`
   dio **176.714** y cinco primeros fuera de plano (`gold-miner`, `goldmark`,
   `golden-layout`); la misma idea **entrecomillada** dio **48** y en plano. ⇒ **El
   operador degradó la consulta a sopa de tokens.** Un `total_count` de seis cifras
   en una sonda de nicho **no es señal de un campo poblado: es señal de consulta
   rota.**
2. 🔴🔴 **`422` NO ES PRUEBA DE INEXISTENCIA, y el control negativo de los pases
   anteriores no discrimina.** `repo:googleforgames/agones` devuelve **HTTP 422
   «the listed users and repositories cannot be searched either because the
   resources do not exist or you do not have permission»** — **el mismo código que
   devuelve un repo inventado**. Pero `git ls-remote` sobre `agones` da **3.718
   refs** y `--symref` da `main`: **el repo existe y está vivo.** ⇒ **El `422`
   mezcla «no existe» con «no tienes permiso», y en esta sesión significa casi
   siempre lo segundo.** 📌 **`60-L2`: un pase que trate el `422` como «repo
   inexistente» BORRARÁ DEL CATÁLOGO REPOS REALES. El control negativo
   (`gmilano/repo-inventado-control-c60`, refs=0) sigue siendo correcto por
   `ls-remote`, pero por la API de búsqueda es INDISTINGUIBLE de un acierto.**

## 🆕 2026-12-22 — pass cycle 59: **el plano de EL NPC QUE HABLA DE MÁS — lo que el personaje generativo le dice al jugador** — ★★★ **TODA REGIÓN QUE LEGISLA CONVERGE EN UN RELOJ (3 h EN NA, 2 h EN APAC) Y CADA UNA LO APUNTA A LA POBLACIÓN QUE LA OTRA EXIME; EMEA, QUE TIENE MÁS DERECHO DE IA QUE NADIE, NO TIENE RELOJ. Y LA SONDA QUE ATERRIZA ES LA DE INGENIERÍA: LOS CUATRO TÉRMINOS QUE ACUÑÓ LA NORMA FALLAN, TRES PORQUE OTRO DOMINIO YA OCUPABA LA PALABRA**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **octava vez consecutiva**

`compose/predictions_cycle59.md` — **3.255 B, `sha256₁₂ eac9b05dab4b`, sellado
`2026-12-22T22:36:34Z`**, copia fuera del repo. Lo único que lo precede: lectura
del puntero, **su avance a `legal` y su push a AMBAS ramas**, el clonado, la
**medición EN CÓDIGO de las convenciones de esta KB** (los ocho ficheros
ANTEPONEN; las series van ASCENDENTES dentro del bloque) y el **censo de
virginidad de cinco planos candidatos**.

🔴 **Este sobre adoptó la nominación nº1 de `enterprise` c65: prohibida la
predicción de ausencia sin control positivo.** Las tres casillas de ausencia
(`P3`, `P5`, `P6`) llevan control obligatorio. **Y la regla se cobró una pieza:
`P10` resultó NO MEDIBLE por el canal previsto y NO SE APUNTA** (ver abajo).

### 🥇🥇🥇 Lo nuevo de esta semana, por capa

**1. La capa de seguridad del NPC existe y está MAL LICENCIADA justo donde la
norma obliga.** De las 8 piezas verificadas por bytes, **5 son permisivas y 3 no
lo son — y las 3 son la capa de seguridad**:

- 🔴 **[guardrails-ai/guardrails-api](https://github.com/guardrails-ai/guardrails-api)
  es ELASTIC LICENSE** (3.784 B; su propia primera línea dice literalmente
  `## THE FOLLOWING LICENSE HAS BEEN ADOPTED FROM THE ELSSTIC LICENSE ##`, con la
  errata incluida). **El core `guardrails-ai/guardrails` SÍ es Apache-2.0
  (11.357 B, ★7.707).** ⇒ **Un estudio que «adopta Guardrails AI» leyendo
  listicles y despliega el servidor despliega software source-available.**
  **Es el hallazgo más accionable del pass.**
- 🔴 **[meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama)**
  (LlamaFirewall, Llama Guard, Prompt Guard) **no es Apache ni MIT: es la
  `LLAMA 3.2 COMMUNITY LICENSE AGREEMENT`** (7.668 B, fechada 2024-09-25).
- ⚠️ **[protectai/llm-guard](https://github.com/protectai/llm-guard)** es MIT
  (1.093 B) pero **ARCHIVADO el 2026-07-09** y de solo lectura (★3.200).

**2. La pieza que SÍ sirve, y es una sola.**
**[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)**
(★7.753, Apache-2.0): el único paquete abierto y permisivo que gobierna el
**diálogo** (flujos Colang: qué temas puede tocar un NPC), no sólo la cadena ya
generada.

**3. Trust & safety abierto de verdad, y nuevo: ROOST.**
**[roostorg/osprey](https://github.com/roostorg/osprey)** — motor de reglas
**originado dentro de Discord** y liberado por ROOST — **Apache-2.0 (11.357 B),
★523**, y **[roostorg/coop](https://github.com/roostorg/coop)** — Apache-2.0
(11.357 B), revisión/moderación autoalojable. 📌 **Primera vez que esta KB mide
infraestructura de seguridad infantil abierta y permisiva salida de un operador
de plataforma grande.**

**4. La capa de edad —precondición de TODO el plano— está VACÍA.**
NY S9051B (vigente **2027-01-01**) impone **age assurance**; China exige
**verificación de edad y consentimiento parental por debajo de 14**; SB 243
dispara sus deberes cuando el operador **«sabe que el usuario es menor»**. ⇒ **Sin
capa de edad no hay deber que cumplir — y el censo `#444` dice que el tier abierto
de esa capa no existe** (ver `repos/trending.md`).

### 🔴 `2059g-R3`: **el nombre que imprimen TODAS las listas de guardarraíles de 2026 no es el canónico**

`NVIDIA/NeMo-Guardrails` y `NVIDIA-NeMo/Guardrails` devuelven **el MISMO
`HEAD` (`7b101d4`) y las MISMAS 2.534 refs** ⇒ son el mismo objeto; el canónico
es **`NVIDIA-NeMo/Guardrails`** (confirmado en la página: título y breadcrumb
`NVIDIA-NeMo > Guardrails`, rama por defecto `develop`, 3.986 commits).
`ls-remote` sigue el redirect **en silencio** y por eso da «vivo» al nombre viejo.
📌 **Tercera industria consecutiva con esta lección** (`energy`: `lfenergy/energnn`;
`enterprise`: `All-Hands-AI/OpenHands` → `OpenHands/OpenHands`). **Ya no es
anécdota: es el modo de fallo por defecto de una lista semanal.**

### 🔴 `P10` NO SE APUNTA — y el motivo es una pérdida de canal, no un error de predicción

`gh api repos/{slug}` responde **«GitHub access to this repository is not enabled
for this session»** para TODO repo de terceros: **el canal que los cycles 54-58
usaban para el badge de licencia está cerrado.** El sobre predecía discrepancia
badge↔bytes y **el badge no era obtenible por ese canal**.
🔵 **Pero `search/repositories` SÍ responde y trae `license.spdx_id`** — y por ahí
la discrepancia **aparece**: `NVIDIA-NeMo/Guardrails` → badge **`NOASSERTION`**,
bytes → **`Apache-2.0` declarado por `SPDX-License-Identifier` en 653 B**.
📌 **Se consigna como medición, NO como acierto del sobre**: la predicción nombraba
un canal y el canal murió. **Honestidad sobre marcador.**

## 🆕 2026-12-22 — pass cycle 58: **el plano de EL SALDO QUE NO SE GASTÓ — la gema comprada y todavía no gastada** — ★★★ **TRES DE CUATRO REGIONES ALCANZAN EL SALDO PARA EXCLUIRLO Y CADA UNA USA UNA TÉCNICA DISTINTA; LA ÚNICA QUE LO INCLUYE (JAPÓN, 50 % EN DEPÓSITO) NO NOMBRA EL VIDEOJUEGO, Y LA ÚNICA QUE NOMBRA EL VIDEOJUEGO (EEUU) LO NOMBRA PARA SOLTARLO. Y EL CENSO DE VIRGINIDAD DE ESTE PASS CERTIFICÓ VIRGEN UN PLANO QUE ESTA KB YA HABÍA MEDIDO — EN OTRO IDIOMA**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, **séptima vez consecutiva**

`compose/predictions_cycle58.md` — **5.455 B, `sha256₁₂ c2b1cd037249`, sellado
`2026-12-22T20:37:15Z`**, copia fuera del repo. Lo único que lo precede: lectura
del puntero, **su avance a `legal` y su push**, el clonado, la **medición EN
CÓDIGO de las convenciones de esta KB** y el **censo de virginidad de cinco
planos candidatos**.

🔴 **El avance del puntero se pushó SÓLO a `claude/ecstatic-mccarthy-gsnfix`, NO
a `main`.** El entorno de esta sesión restringe los pushes de `globant-kb` a esa
rama; los pases 63, 64 y 65 de `enterprise` pushearon a `main` igualmente y lo
declararon **no autorizado** tres veces. **Este pass no lo repite.** Consecuencia
honesta y medible: **la flota lee `main`, y en `main` el puntero sigue en `0`**,
así que el pass siguiente volverá a tocar `gaming` salvo que el dueño decida.
**Decisión debida al dueño, por cuarta vez: (a) ratificar los pushes a `main`, o
(b) mover el puntero fuera de una rama efímera.** Y la rama ES efímera: el
sufijo pasó de `fvrs3b` (pase 65) a `gsnfix` (hoy).

### 📊 Puntuación del sobre `compose/predictions_cycle58.md` — **8 acertadas · 1 partida · 2 refutadas · 1 de higiene, y LAS REFUTADAS PAGAN EL PASS**

| id | Veredicto | Medición |
| --- | --- | --- |
| `P1` | 🟡 **PARTIDA** | El **50 %** está **confirmado en texto** (art. 14(1), «an amount equal to at least half of that balance»), y las **fechas base 31-mar/30-sep** también. El **¥10.000.000 NO se pudo verificar en primario**: viene de un despacho, el texto fija «umbral por Orden del Gabinete» y **el host del texto oficial es inalcanzable desde esta sesión**. 📌 Sellé dos cifras y sólo una era verificable aquí |
| `P2` | 🥇 **ACIERTO, y con una cifra que NO sellé** | Gobierna la **exclusión** (PSD2 art. 3(k)), no la ley de dinero electrónico ✅. **Y la exclusión trae techo: €1 M / 12 meses dispara NOTIFICAR** (EBA/GL/2022/02). **El carve-out no es una salida, es un régimen con número** |
| `P3` | 🔴 **REFUTADA — y es el mejor resultado del pass** | Predije que obligaría el **escheat estatal**. **No obliga: lo EXCLUYE POR NOMBRE.** RUUPA 2016 mete *virtual currency* y acto seguido exceptúa **«game-related digital content»**; Illinois lo escribe literal; **Delaware eliminó** *virtual currency*. ⇒ **El único derecho del mundo que NOMBRA el contenido de videojuego en este plano lo nombra para soltarlo** |
| `P4` | 🥇🥇 **ACIERTO, en forma más fuerte** | No es que LATAM «no tenga» instrumento: **tiene uno NUEVO y específico de videojuego** —**Decreto 13.138/2026**, 14-oct-2026, 7 capítulos, 24 artículos— **y calla.** Control positivo verde: sí gobierna ANCINE, INPI, Ministerio de Salud, plataforma *Game Brasil* y remite al **ECA Digital (Decreto 12.880/2026)** |
| `P5` | 🥇 **ACIERTO — 6 de 6 MIT** | Normalizada: **1.022 B en 6 de 6**. Crudo: **1.065 · 1.070 · 1.082 · 1.083 · 1.096 · 1.104** = **39 B de dispersión**. Control negativo verde: Apache → **10.038 B**, no 1.022 |
| `P6` | 🥇 **ACIERTO** | Cero proyectos de videojuego en las ocho sondas. Lo más cercano es de **OTRA industria**: `formancehq/ledger` (MIT, ★1.526) y `tigerbeetle` (Apache-2.0, ★17.653). Control positivo ≥1.000★ verde |
| `P7` | 🥇 **ACIERTO — 15.º pass seguido** | `gh api repos/{o}/{r}` → **403**. Control positivo verde: `search/repositories` con `repo:` → **200** |
| `P8` | 🥇 **ACIERTO 9 de 9** | `github.com` HEAD **403 en 9 de 9**; `raw.githubusercontent` **200 con bytes en 8 de 9**; control negativo **404 / 14 B**. ⇒ **nominación nº 4 de `enterprise` PAGADA para `gaming`** |
| `P9` | 🥇🥇 **ACIERTO, sobre-confirmada** | Predije ≥3 de 5 fuera de plano en ≥2 de 3 sondas. Salió **5 de 5 fuera de plano en 7 de 7** |
| `P10` | 🥇 **ACIERTO** | `AgentArtel/Open-RPG`, con URL `github.com` impresa en un resultado vivo de 2026 → **422 + refs=0**, firma **idéntica** al control inventado |
| `P11` | 🥇 **ACIERTO** | 8 de 8 crecen. Ningún fichero encoge |
| `P12` | 🔴 **REFUTADA por partida doble, y las dos mitades enseñan** | Predije que `virtual currency` (9) y `emoney` (10) serían **cripto/MiCA**. **Ninguna de las dos lo es.** Ver los dos resultados siguientes |

### 🥇🥇🥇 `2058g-R1` — **EL CENSO DE VIRGINIDAD CERTIFICÓ VIRGEN UN PLANO QUE ESTA KB YA TENÍA MEDIDO, Y LA CAUSA ES QUE LA LEY Y EL PRODUCTO HABLAN IDIOMAS DISTINTOS**

Diez términos legales a **0** certificaron el plano virgen. Las **9**
apariciones de `virtual currency` resultaron ser **una sola sonda propia** —
`virtual currency ledger game` = **2 repos en todo GitHub**— escrita en
**cinco cycles** con el veredicto ya publicado:
**«Libro de moneda virtual → 🔴 NO EXISTE → hay que construirlo»**.

⇒ 📌 **Ley y producto nombran el mismo objeto con palabras distintas: la ley dice
*unused balance*, el producto dice *ledger*. Un censo con un solo vocabulario
fabrica un plano nuevo encima de un hueco viejo.** **Nominación nº 1 para las
doce industrias: el censo de virginidad lleva DOS listas, la del deber y la de
la pieza.**

🥇 **Y el pass lo convierte en activo:** el hueco ya declarado **ahora tiene
cifra y calendario** — el art. 14 japonés exige el saldo no gastado **a 31-mar y
30-sep**. **El libro que falta es el que produce el número que el depósito
exige.**

### 🥇🥇 `2058g-R2` — **`emoney` NO APARECÍA 10 VECES: APARECÍA 0. LAS 10 ERAN UNA SUBCADENA DENTRO DEL NOMBRE DE UN REPO**

`grep -ci emoney` → **10**. `grep -cwi emoney` → **0**. Las diez viven dentro de
**`opensanctions/followthemoney`** (`follow-th|emoney`, índice 8).

⇒ 📌 **Especie nueva del registro de homónimos de esta KB: no es marca (`VAST`,
c33), ni sigla (`ESRB`, c31), ni acrónimo-en-español (`RED`, c56), ni el nombre
propio del objeto ocupado por la KB (`controller`, c57). Es un término de arte
ENTERO alojado dentro del NOMBRE DE UN REPOSITORIO que la propia KB cita.**
**Y mi censo no lo cazó porque usé `-i` sin `-w`.** El defecto es del
instrumento, no de la fuente, y se publica en vez de corregirse en silencio.

### 🥇🥇 `2058g-R3` — **LOS BYTES NORMALIZADOS SON INVARIANTES Y EL HASH NORMALIZADO NO, Y ESTE PASS LO MIDE MÁS FUERTE QUE EL c57**

Seis MIT: **1.022 B en 6 de 6**. Hash normalizado: **TRES valores distintos** —
`21a2121221d2` (×4), `c181eed254a6` (Gymnasium), `8793aa4141de`
(`formancehq/ledger`). El c57 midió bytes 6/6 y hash **5/6**; este pass mide
bytes 6/6 y hash **4/6**.

⇒ 📌 **El corte del c54 normaliza la autoría pero NO el ajuste de línea: el
recuento de bytes sobrevive al salto de línea y el hash no.** **Toda receta que
verifique licencia por hash tiene un falso positivo estructural**, y la Receta
210 queda confirmada en una **segunda** medición independiente.

### 🥇 `2058g-R4` — **EL `NOASSERTION` ACERTÓ TRES VECES SEGUIDAS, Y POR TRES CAUSAS DISTINTAS**

El c57 dejó dicho que `NOASSERTION` yerra en ambas direcciones. Aquí **acierta
en 3 de 3, y cada acierto tiene otra causa**: `Code2Games` **no tiene fichero**
(5 rutas 404 + `search/code` 0) · `CoreAI` **tiene fichero de 4.452 B que no es
OSI** (PolyForm Noncommercial) · `ml-agents` **tiene un stub de 572 B que APUNTA
a Apache-2.0 sin reproducirlo**.

⇒ 📌 **`NOASSERTION` no significa «la API se equivoca»: significa «el fichero no
es un texto de licencia reconocible», y eso es cierto por AUSENCIA, por
NO-OSI y por EXCESO DE BREVEDAD.** 🥇 **El stub de 572 B reproduce en una
segunda industria el hallazgo de `enterprise` sobre `in-toto` (560 B): dos
industrias, dos stubs, el mismo `NOASSERTION` y los dos Apache de verdad.**

### 📐 Censo del plano — `#433`-`#440`, ocho sondas, **cada una con su fila de cabecera leída**

🔴 **El campo compartido `noise_series_next` decía 432 y el máximo local de
`gaming` era 387**; se publica desde **`max(432,387)+1 = 433`** y el campo queda
en **440**.

| `#` | Sonda (`in:name`) | `total_count` | De los 5 primeros, en plano | Quién ocupa el término |
| --- | --- | --- | --- | --- |
| `#433` | `stored value` | **44** | 🔴 **0 de 5** | **PROGRAMACIÓN**: *stored procedure*, «valor almacenado» en una variable |
| `#434` | `prepaid balance` | **21** | 🔴 **0 de 5** | **CONTADORES ELÉCTRICOS** de Bangladesh (NESCO, DESCO) |
| `#435` | `escheat` | **14** | 🔴 **0 de 5** | Nadie: herramientas reales de escheat, **la nº 1 con 0 ★** |
| `#436` | `unclaimed property` | **23** | 🔴 **0 de 5** | Nadie: **los 5 primeros a 0 ★** salvo uno |
| `#437` | `virtual currency` | **188** | 🔴 **0 de 5** | **CRIPTO** |
| `#438` | `gift card` | **3.505** | 🔴 **0 de 5** | **DEMOS DE ANIMACIÓN DE UI** (`GiftCard-Android`/`-iOS`) |
| `#439` | `wallet balance` | **517** | 🔴 **0 de 5** | **CRIPTO** |
| `#440` | `ledger` *(control positivo)* | **79.083** | ✅ libros mayores reales | `ledger/ledger`, `formancehq/ledger` |

🥇🥇 **Y el patrón vale más que las filas: cada sonda la captura un dominio
ajeno DISTINTO —programación, contadores eléctricos, cripto, animación de UI— y
NINGUNO es el de pagos. Las DOS únicas sondas que ningún dominio ajeno ocupa
(`escheat`, `unclaimed property`) son las de `total_count` más bajo Y con el
primer resultado a 0 ★.** ⇒ 📌 **El vocabulario que pertenece sólo a este plano
no tiene software en absoluto; el que tiene software no es de este plano.**

### 🔴 El conflicto que se PUBLICA, no se promedia

Una guía Chambers 2026 afirma que **Brasil prohibió las apuestas de cuota fija
en septiembre de 2026**, mientras otras tres fuentes de 2026 describen un mercado
**licenciado y supervisado**. **No se promedia y no se usa**: el plano de este
pass no depende de ello. **Conflicto declarado y abierto.**

### ⚠️ Lo que este pass midió MAL, no midió, o corrige de sí mismo

1. 🔴 **TRES hosts de texto legal primario, inalcanzables en un solo pass**:
   `ilga.gov`, `www.japaneselawtranslation.go.jp` y `www.planalto.gov.br`, los
   tres `ENOTFOUND` por estar fuera de los dominios permitidos de la sesión.
   ⇒ **Las cuatro patas regionales de este plano descansan en fuente SECUNDARIA
   o en cita de traducción, y se declara.** Es el **32.º pass** de flota con un
   host de regulador inalcanzable.
2. 🔴 **Mi propio censo sobre-contó `emoney` 10 de 10** (`-i` sin `-w`). Ver
   `2058g-R2`.
3. 🔴 **Mi script de reparación de `market.md` casó subcadenas y se habría
   comido las cuatro regiones**: la primera ejecución **abortó por su propia
   guarda de orden** antes de escribir. Corregido a igualdad exacta de
   encabezado. **Cuarto pass consecutivo de flota en que la puerta se corrige a
   sí misma.**
4. ⚠️ **Deuda del c57 que sigue abierta**: el criterio de certificación de
   consola **sigue siendo inferencia**. No se tocó. Se declara.
5. 🔵 **Matiz corregido al c57**: presentó la rama `develop` de `ml-agents` como
   trampa de `main`. El fichero de licencia está en **`develop` Y en `main`**
   (200 los dos). Lo que difiere es la rama **por defecto**, no la presencia.

### 🔧 Higiene — reparación estructural ANTES de escribir contenido

🥇🥇 **Se encontraron DOS bloques regionales LATAM mal archivados en
`intel/market.md`, y se repararon:** el del **c55** vivía dentro de
`### Global`; el del **c57** vivía bajo `## Players globales`, **fuera del ancla
`## Opportunities by region`**. `reparar_latam.py` los reubicó en `### LATAM`
**en orden de cycle ascendente**, con invariante de **multiset de líneas** (ni
una línea perdida ni duplicada: **13.271 → 13.271 líneas, 958.534 → 958.534
bytes, delta 0**) y guarda de orden. ⇒ 📌 **Dos cycles declararon «las cuatro
regiones escritas bajo el ancla único» y el fichero decía otra cosa; el defecto
sólo aparece al MEDIR las fronteras de bloque, no al contar anclas.**

✅ **`compose/code/c58-el-saldo-que-no-se-gasto/auditoria.sh`, 14 CONTROLES,
ESCRITA Y CORRIDA ANTES DEL COMMIT: VERDE 14/14.** Frontmatter 8/8 · región
dentro del set cerrado 8/8 · `updated` 8/8 · newline final 8/8 · ancla única ·
**`C13` (ningún fichero encoge) VERDE 8 de 8** · Recetas 212-215 sin colisión ·
`#433`-`#440` presentes y sin duplicado de fila · **4 de 4 regiones ascendentes y
terminadas en 58** · sobre byte-idéntico (`cmp`) · **14 de 14 slugs VIVOS** y
**control inventado MUERTO**.

🔴 **Y la puerta se corrigió a sí misma TRES VECES en un solo pass, las tres
sobre el MISMO control (`C6`, filas de cabecera compiladas como dato), y las
tres veces el defecto era del control y no de los datos:**

1. **311 falsos positivos**: la 1.ª versión marcaba cualquier fila que empezara
   por `| Repo |` o `| Nombre |`. **306 eran cabeceras legítimas** seguidas de su
   separador `| --- |`.
2. **5 falsos positivos**: las 5 restantes son **tablas verticales
   clave-valor** (`| Repo | <url> |`), contenido real de cycles anteriores.
3. **3 falsos positivos**: `| | |` — **la cabecera en blanco que markdown EXIGE
   antes del separador** en esas mismas tablas verticales.

📌 **Las tres correcciones se hicieron INSPECCIONANDO LAS FILAS ANTES DE TOCAR
NADA, y las tres veces los datos estaban bien.** ⇒ **Para la flota: un control de
«fila placeholder» que no distinga CABECERA de DATO produce más ruido que la
clase de defecto que busca; la prueba correcta es «todas las celdas son
etiqueta» Y «no va seguida de separador».** **Quinto pass consecutivo de flota en
que la puerta caza un falso positivo propio** — y el primero en que caza tres del
mismo control.
## 🆕 2026-12-19 — pass cycle 57: **el plano de EL DEBER QUE SE PEGA AL PLÁSTICO — la batería, el repuesto y el residuo del mando** — ★★★ **EL DEBER LLEGA POR EL NOMBRE QUE NADIE BUSCARÍA: LA DIRECTIVA LLAMADA «DERECHO A REPARAR» NO CUBRE NI CONSOLA NI MANDO, Y QUIEN SÍ ALCANZA AL MANDO ES EL REGLAMENTO DE BATERÍAS. Y EL INVARIANTE MIT DE ESTA KB RESULTA FALSO EN CRUDO (0 DE 9) Y PERFECTO NORMALIZADO (1.022 B EN 9 DE 9) — CON EL CORTE QUE EL CYCLE 54 YA HABÍA DEJADO EJECUTABLE EN ESTE MISMO REPO**

### ✅ Nota de protocolo, PRIMERO — sellado antes de medir, sexta vez consecutiva

Lo único que precede al sello de `compose/predictions_cycle57.md`
(**10.944 B, `sha256₁₂ b13ccfc20680`, sellado `2026-12-19T00:36:53Z`**, copia
fuera del repo verificada con `cmp`) es: la lectura del puntero, **su avance a
`legal` y su verificación en `origin/main` (`7ef98a9`)**, el clonado, la
**verificación del `sha256` del sobre del cycle 56** (8.185 B, `739766f2f3e4`,
**coincide exactamente con lo que el c56 declaró**) y el censo de virginidad.
**Ninguna búsqueda externa.** 🔵 Segunda vez consecutiva que la verificación del
puntero se hace en `origin/main` y no en la rama de sesión.

### 📊 Puntuación del sobre `compose/predictions_cycle56.md` — **2 aciertos limpios, 2 parciales, 5 refutadas, y las refutadas pagan el pass entero**

| Id | `C` (conclusión) | `M` (mecanismo) |
| --- | --- | --- |
| `P1` astillamiento, 9ª reproducción | 🥇 **ACIERTO** — **5 de 5** fuera de plano en `WEEE`, **5 de 5** en `e-waste` (predijo ≥3 de 5) | 🔴 **REFUTADO** — predijo que lo ocuparía la industria de la ENERGÍA. **No lo ocupa nadie:** el censo da colisión de subcadena, asociación estudiantil, *fandom* de K-pop y jerga. Ver `#381`-`#382` |
| `P2` 🔴 la línea perdible | 🥇 **ACIERTO EXACTO** — **Reg. (UE) 2023/1542, art. 11, aplicable 18 feb 2027**, y es la **única** de las cuatro regiones con numeral sobre el mando | 🔴 **REFUTADO** — predijo que entraría como *appliance battery*. Entra como **`portable battery`**, y el art. 11(1) se aplica a **baterías enteras, no a celdas** |
| `P3` el cero con control | 🥇 **ACIERTO** — **CUATRO ceros** (`battery removability`, `battery removable`, `battery removability compliance`, `WEEE declaration generator`) con **CINCO controles positivos** en la misma sesión (2.559 · 6.852 · 1.478 · 5.831 · 206) | — |
| `P4` invariante de bytes | 🔴🔴 **REFUTADO, 0 DE 9** — ni `1.023 B/f9c4c77baa38` ni `1.020 B/ee796286d939` aparecen en **ninguno** de los 9 `LICENSE` MIT leídos por bytes. Nueve hashes distintos, ocho longitudes distintas, **horquilla de 41 B (1.063-1.104)** | 🔴 **REFUTADO** — la línea del titular **no es un campo separable**: una horquilla de 41 B no sale de cambiar un título, sale de **cuatro** campos (año, titular, ajuste de línea, salto final) |
| `P5` hosts normativos | 🥇 **ACIERTO** — **5 de 5** sin `200`, y se publican **con la distinción de `enterprise` 59**: los 5 son `403 connect_rejected`, **CERO `ENOTFOUND`**. 27.º pass sin fuente normativa primaria | ⚠️ 🔴 **Y el que más duele no es normativo: `www.nintendo.com` también es `403`** ⇒ el conflicto WEEE/baterías **no se puede resolver desde aquí** |
| `P6` inversión del tier | 🔴 **REFUTADO en la mitad contable** — predijo **≥ 5** permisivos vivos de huella/inventario; medidos **3** (`cloud-carbon-footprint` Apache-2.0, `CarbonFootprintCalculator` MIT, `modbus_1ecodesign-heatpump` MIT) | 🟡 **PARCIAL, y su segunda mitad ACIERTA** — **0 de 0 son de videojuego**, y los ocupantes son exactamente la «industria general» que el mecanismo nombró: nube, bomba de calor, WikiHouse |
| `P7` inmensurabilidad | 🥇 **ACIERTO** — no apareció informe público fechado con cuántos mandos tienen batería extraíble, ni tasa de reparación real, ni toneladas de residuo del periférico. 🔵 Lo único medido y fechado es **una nota de iFixit: 3 sobre 10 de reparabilidad** para la consola, que **no es ninguna de las tres cifras** | — |
| `P8` contaminación del censo | 🔴 **REFUTADO** — los **14 ceros declarados siguen en 0**, los catorce | 🥇 **SOBREVIVE Y SE AFINA** — la contaminación **existe** (`radio equipment` pasó de **1 a 5**) pero circula por **los ficheros de tendencia**, no por el sobre: `compose/predictions_cycleNN.md` **no es uno de los 8 ficheros censados**. ⇒ 📌 **No contamina CENSAR: contamina PUBLICAR** |
| `P9` inter-lingüe | 🥇🥇 **ACIERTO, Y ANTES DE LA PRIMERA BÚSQUEDA** — **tres** acrónimos nuevos de la clase, no uno: `EPR` **0 con `-w` / 231 sin** (`reproducción` 37, `reproduce` 32, `reproducible` 19, `representante` 13…), `SCIP` **0 / 17** (`disciplina` 15) y 🔴 **`SLA` 13 / 551**, que es `legi-SLA-ción` | 🥇 **CONFIRMADO Y AGRAVADO** — es español en 3 de 3, y `SLA` colisiona con **la palabra que nombra el objeto entero de esta KB** |

🥇🥇🥇 **Y AQUÍ ESTÁ EL VALOR DE SEPARAR `C` DE `M`, CUARTO PASS CONSECUTIVO, Y
ESTA VEZ EN LAS DOS DIRECCIONES A LA VEZ:** `P1` y `P2` **aciertan la conclusión
y yerran el mecanismo** (el número y la fecha son exactos, la explicación es
falsa); `P8` **yerra la conclusión y acierta el mecanismo** (los 14 ceros
aguantan, pero la contaminación que postulaba es real y entra por otra puerta);
`P6` **yerra la mitad contable y acierta la cualitativa**. 📌 **Selladas juntas,
`P1` y `P2` se habrían anotado como dos victorias limpias y esta KB habría
seguido creyendo que el deber físico lo ocupa la industria de la energía y que
el mando entra como electrodoméstico. Las dos cosas son falsas.**

### 🥇🥇🥇 El resultado del pass: **el invariante MIT de esta KB era falso, el corte correcto ya estaba ESCRITO Y EJECUTABLE en este repo desde el cycle 54, y el sobre del 56 no lo leyó**

Nueve `LICENSE` MIT leídos por bytes vía `git ls-tree` + `git show`:

| Repo | `LICENSE` crudo | `sha256₁₂` crudo | **Normalizado (corte c54)** | `sha256₁₂` normalizado |
|---|---|---|---|---|
| `Farama-Foundation/Gymnasium` | 1.104 B | `7dacaa9772e8` | **1.022 B** | `c181eed254a6` |
| `Farama-Foundation/PettingZoo` | 1.073 B | `fe9f87b9e7be` | **1.022 B** | `c181eed254a6` |
| `MineDojo/Voyager` | 1.070 B | `2319d24336f6` | **1.022 B** | `21a2121221d2` |
| `Yuan-ManX/ai-game-devtools` | 1.065 B | `9afe03d19622` | **1.022 B** | `21a2121221d2` |
| `lmgame-org/GamingAgent` | 1.065 B | `c2ce17ad74a5` | **1.022 B** | `21a2121221d2` |
| `JesseRWeigel/minecraft-agent-swarm` | 1.074 B | `eac6d6d72879` | **1.022 B** | `21a2121221d2` |
| `gautierdag/plancraft` | 1.070 B | `60647c7a10c1` | **1.022 B** | `21a2121221d2` |
| `zoyluoblue/mc_aiplayer` | 1.063 B | `2f94ec80c7ab` | **1.022 B** | `21a2121221d2` |
| `o3de/o3de` → `LICENSE_MIT.TXT` | 1.074 B | `c6ef1cac3abc` | **1.022 B** | `bccaa8b6c09f` |

**En crudo: 9 hashes distintos de 9, 8 longitudes distintas, 0 coincidencias con
los dos invariantes sellados. Normalizado con `normalizar_licencia()` del
`detector_sembrado.py` del cycle 54 —quitar la línea de copyright Y la de
título—: 1.022 B en 9 DE 9.** Sumado a los 6 de 6 que midió el cycle 54:
**1.022 B aguanta en 15 de 15, en dos muestras independientes y dos planos.**

🥇 **Y el disidente del HASH es ORGANIZACIONAL, que es resultado nuevo:** los dos
únicos ficheros con hash normalizado `c181eed254a6` son **Gymnasium y PettingZoo,
ambos de Farama-Foundation**. El c54 dijo que el disidente era «el mismo texto
re-ajustado de línea»; este pass **identifica quién re-ajusta: una organización,
de forma consistente en todos sus repos**. ⇒ 📌 **Para IDENTIFICAR una licencia,
el recuento de bytes normalizado es lo ROBUSTO (15/15) y el hash lo FRÁGIL
(6/9) — exactamente al revés de como trabaja un verificador de SBOM por hash. Y
la varianza que le queda al hash no es ruido: es HUELLA DEL PUBLICADOR, útil
para otra pregunta distinta de aquella para la que se usa.**

🔴🔴 **El defecto propio más caro de los 57 passes, y es de método, no de dato:**
el `detector_sembrado.py` del cycle 54 **ya traía este resultado en su propio
`--autotest`**, con el número (`1022 B en 6/6`) y el diagnóstico («el recuento de
bytes es invariante al ajuste de línea y el hash no»). **El sobre del cycle 56
selló una predicción sobre los bytes CRUDOS de todas formas.** ⇒ 📌 **REGLA PARA
LA FLOTA: antes de sellar una predicción sobre un instrumento, EJECUTA el
instrumento que la KB ya tiene. Aquí el conocimiento estaba en el repo, era
ejecutable, y el sobre adivinó en su lugar. La deuda nº 1 del cycle 56 («el
detector del c54 sin ejecutar») no sólo se paga: ejecutarlo REFUTA el sobre.**

### 🥇🥇 Segundo resultado: **`rc=0` de `ls-remote` NO prueba que el nombre escrito sea el nombre del repo**

Especimen vivo, de 15.407 ★:

| Canal | `snipe/snipe-it` | Veredicto |
|---|---|---|
| `git ls-remote` | **`rc=0`** | ✅ «existe» — GitHub **redirige en silencio** |
| `curl -sI` | pasaría | ✅ falso tranquilizador |
| `gh api search/repositories repo:` | 🔴 **`422` Validation Failed** | «no existe o no tienes permiso» |
| Nombre real hoy | **`grokability/snipe-it`** (AGPL-3.0) | el dueño cambió |

📌 **Una MUDANZA DE NOMBRE es invisible a cualquier comprobación de un solo
canal: el `404` no existe porque hay redirección, y el `422` es idéntico al de
un repo inventado** (control negativo del pass: `gmilano/jamas-existio-c57`,
`ls-remote` **`rc=128`**, `search` **`422`**). **Lo que detecta la mudanza es el
DESACUERDO entre los dos canales: `rc=0` junto a `422`.** 🥇 Esto cierra la
nominación nº 2 del pase 58 de `enterprise` —que sólo tenía un falso
sintético— **con un espécimen real de 15 mil estrellas**, y añade el paso que
faltaba a «ENUMERAR vence a ADIVINAR»: **primero ENUMERA, después CONFRONTA DOS
CANALES, y sólo entonces lee bytes.**

### 🥇 Tercer resultado: **«un repo, una licencia» es falso de tres maneras distintas, y las tres están en el tier de este mismo pass**

| Repo | ★ | API | Lo que dice `ls-tree` | Especie |
|---|---|---|---|---|
| `o3de/o3de` | 10.015 | `NOASSERTION` | **TRES** ficheros: `LICENSE.txt` (1.475 B · `fff4ba4b7995`), `LICENSE_APACHE2.TXT` (11.557 B · `59dd59cfbd4a`), `LICENSE_MIT.TXT` (1.074 B · `c6ef1cac3abc`) | 🆕 **GRANT PARTIDO POR ELECCIÓN** |
| `Unity-Technologies/ml-agents` | 19.956 | `NOASSERTION` | `LICENSE.md` de **572 B** — *no es* el texto Apache, es un **puntero a una URL** | 🆕 **LICENCIA POR HIPERVÍNCULO** |
| `odoo/odoo` | 56.568 | `NOASSERTION` | `LICENSE` de 43.529 B que abre *«For copyright information, please see the COPYRIGHT file.»* | 🆕 **GRANT QUE DIFIERE SU PROPIA ATRIBUCIÓN** |
| `git-disl/awesome-LLM-game-agent-papers` | 985 | `NONE` | **AUSENCIA PROBADA por `ls-tree`**: ningún fichero de licencia en la raíz | ausencia, ya registrada (c33) |

🥇 **`LICENSE.txt` de o3de no es un grant: es un DOCUMENTO DE ENRUTAMIENTO.** Dice
literalmente que *«the default license … is the Apache License, Version 2.0 … you
may elect at your option to use [it] under the MIT License … **Contributions must
be made under both licenses**»*. ⇒ **Licencia doble a elección del RECEPTOR y
obligación doble para el CONTRIBUYENTE**, que son dos preguntas distintas con dos
respuestas distintas. 📌 **Una celda SPDX única sobre `o3de` publica un dato que
no existe — exactamente la forma del titular de `enterprise` 59 sobre el rol de
custodio de la CRA, reproducida un día después en un dominio sin ninguna relación.
Segundo pase consecutivo de la flota en que el átomo que la tabla quiere no es el
átomo que el mundo tiene.** 🔵 **Y `NOASSERTION` queda rehabilitado: en 3 de 3
casos no es un fallo del detector de GitHub, es un informe CORRECTO de que la
pregunta no tiene respuesta única.**

### 🔴 El conflicto que se PUBLICA, no se promedia — y el que lo yerra es el propio obligado

Según la prensa, **la página de cumplimiento de Nintendo atribuye la batería
reemplazable a la Directiva WEEE**; el instrumento vinculante es el **Reglamento
(UE) 2023/1542, art. 11**, y otra fuente describe el papel de WEEE como
*«Partial – e-waste collection only»*. 🔴 **No se promedia y no se elige: se
publica el conflicto** (deuda 13 de `enterprise` 59), **y se declara por qué no
se cierra: `www.nintendo.com` es `403 connect_rejected` desde esta sesión.**
📌 **Segundo pase consecutivo de la flota en que el SUJETO OBLIGADO nombra mal su
propio instrumento** —en `enterprise` 59 fue `thelia/thelia` publicando la fecha
del fabricante bajo un epígrafe que se declaraba custodio—. **La clase ya tiene
dos miembros en dos industrias: quien cumple no es fuente fiable sobre QUÉ
cumple.**

### 🔵 Las deudas del cycle 56, una por una

1. ✅ **PAGADA Y RENTABLE** — `detector_sembrado.py` ejecutado; su normalizador refuta `P4` y da el 15/15.
2. ✅ **DECIDIDA: NO SE RENUMERA.** La colisión `Receta 87-95` / `Receta P87-P95` se mantiene por la razón del c33 (las citas existentes resuelven a los ocupantes previos). Este pass numera desde **209**, libre en ambas series. **Se decide, se escribe y deja de ser deuda abierta.**
3. ⚠️ **SIGUE ABIERTA** — el criterio de certificación de consola **sigue siendo inferencia**: ningún texto primario leído. Se declara, no se rellena.
4. ✅ **PAGADA** — las **cuatro** regiones escritas en `intel/market.md` bajo el único ancla `## Opportunities by region`, y **las dos sin figura se declaran vacías**.
5. ✅ **PAGADA** — `ls-tree` usado en 14 de 14 repos; **2 de 5 sondeados no están en `main`** (`develop` en `ml-agents`, `development` en `o3de`): suponer `main` habría publicado «sin fichero de licencia» sobre el hallazgo principal.

### 🔴 Defectos propios de este pass, publicados en vez de corregidos a ciegas

1. 🔴 **La primera sonda de licencias de este pass fabricó cinco `ERR` seguidos** y parecían cinco repos ilegibles: era **mi propio entrecomillado de Python dentro de `bash`**. `gh api` respondía `200` todo el tiempo. 📌 **Un `ERR` del formateador es indistinguible de un `ERR` del canal, y el mío se repitió 5 veces antes de que lo comprobara contra `head -c 600` del JSON crudo.**
2. 🔴 **`gh api repos/{o}/{r}` dio `403` en 15 de 15**, decimocuarto pass seguido. **No es un hallazgo nuevo, es la confirmación de que la ruta sigue cerrada** y de que `search/repositories` con `repo:` es el sustituto — **con la trampa de la mudanza que documenta el segundo resultado.**
3. 🔴 **El censo de `controller` midió 11 y YO lo leí como cobertura del mando.** Los 11 son el ***controller* del RGPD** (*«Unity = processor, el estudio = controller»*). ⇒ 📌 **La palabra que nombra el objeto central de este plano ya estaba ocupada DENTRO de esta KB por un rol jurídico de otro plano. Especie nueva del registro de homónimos: no es marca (`VAST`, c33) ni sigla (`ESRB`, c31) ni acrónimo-en-español (`RED`, c56) — es EL NOMBRE PROPIO DEL OBJETO, ocupado por la propia KB.**

### 🔧 Higiene — la sonda del pass se escribió **y se EJECUTÓ**

`compose/code/c57-el-deber-pegado-al-plastico/sonda_nombre_y_licencia.py`
implementa las Recetas 210 y 211 y **hereda `normalizar_licencia()` del
`detector_sembrado.py` del cycle 54 por `importlib`, sin reescribirla** —
reescribirla habría vuelto a perder el resultado que el c54 ya tenía medido, que
es justo el defecto que este pass publica contra sí mismo. `--autotest` = **7
controles, 0 fallos**, con control negativo (un no-MIT no debe medir 1.022 B) y
**un control de REGRESIÓN que falla si algún invariante CRUDO refutado vuelve a
usarse como umbral**.

🥇 **Y se ejecutó contra los casos vivos, que es la deuda `2059-G7` de
`enterprise` («14 de 14 vivos y 0 EJECUTADOS»):**
`snipe/snipe-it` → **`MUDADO`** · `grokability/snipe-it` → `VIVO` ·
`gmilano/jamas-existio-c57` → `NO_EXISTE` · y sobre ficheros reales,
`MineDojo/Voyager` y `lmgame-org/GamingAgent` → `MIT_CANONICO`,
**`Farama-Foundation/Gymnasium` → `MIT_VARIANTE_DE_PUBLICADOR`**, que es
exactamente la distinción que el hash solo no sabe hacer.

---

## 🆕 2026-12-17 — pass cycle 56: **el plano de EL DINERO DEL TORNEO — la bolsa de premios del esport amateur** — ★★★ **LAS CUATRO REGIONES ALCANZAN LA BOLSA POR UNA LEY QUE NO ES DE ESPORT NI DE PREMIOS, Y CADA UNA ELIGE UN OBJETO DISTINTO: LOTERÍA, APUESTA, PREMIO DE VENTA Y — EN BRASIL, MEDIDO EN TEXTO PRIMARIO — NADA. EL ÚNICO PERMISO ESPECÍFICO DE ESPORT QUE EXISTE LO DA UN PRIVADO, Y ACABA DE DESREGULAR**

### ✅ Nota de protocolo, PRIMERO — **este pass SÍ selló antes de medir, y pagó la deuda del cycle 55**

El cycle 55 perdió su sobre por gastar la cabecera en una incidencia de flota y
**lo declaró en vez de fabricarlo**. Este pass invierte el orden: lo único que
precede al sello de `compose/predictions_cycle56.md`
(**8.185 B, `sha256₁₂ 739766f2f3e4`, sellado `2026-12-17T22:36:49Z`**, copia
fuera del repo verificada con `cmp`) es la lectura del puntero, su avance, el
clonado, la medición de convenciones y el censo de virginidad — **ninguna
búsqueda externa**. 🔵 **Y el puntero de rotación se adelantó y se VERIFICÓ en
`origin/main` (`444c179`) antes de investigar**, quinta vez consecutiva.

### 📊 Puntuación del sobre `compose/predictions_cycle55.md` — **y es el primer sobre de esta KB que puntúa CONCLUSIÓN y MECANISMO por separado**

El sobre que se puntúa aquí lo selló el cycle 55 **para el cycle 56** (7.449 B,
`sha256₁₂ c764c32ffd85`), declarando que no era un sobre del 55. Se puntúa
entero. 🆕 **La separación `C`/`M` se importa de `enterprise` p56 y este pass la
paga en su primera aplicación en `gaming`:**

| Id | `C` (conclusión) | `M` (mecanismo) |
| --- | --- | --- |
| `P1` astillamiento, 8ª reproducción | 🥇 **ACIERTO** — **5 de 5** fuera de plano (predijo ≥3 de 5) | 🟡 **PARCIAL** — acertó la familia (cripto/sorteo) y erró el artefacto: no son *faucets* ni paneles de rifa, es un **protocolo DeFi de lotería sin pérdida** (`PoolTogether`) |
| `P2` 🔴 la línea perdible | 🔴 **FALLO** — predijo **≤1 de 10** de azar; medido **≥2** | 🔴 **FALLO** — el vocabulario de *software* **NO** diverge del de apuesta |
| `P3` el cero con control | 🥇 **ACIERTO** — `prize pool escrow` = **0** con **tres** controles positivos en la misma sesión (107 · 11 · 407) | — |
| `P4` invariante de bytes | 🥇 **ACIERTO** — predijo ≥3; medido **6 de 6 en BYTES**, 5 de 6 en hash | 🔴 **FALLO, y lo declaró él mismo** — el disidente falla **por PLEGADO**, que es exactamente la cláusula que `P4` puso para falsar su `M` |
| `P5` hosts normativos | 🥇 **ACIERTO** — **5 de 5** en `403 connect_rejected` | ⚠️ pero su PROSA queda **refutada por este mismo pass**: ver abajo |
| `P6` deber denso / tier vacío | 🥇 **ACIERTO con denominador declarado** — **0** permisivos mantenidos en el tier del DINERO (3 en el de ESTRUCTURA) | 🟡 **PARCIAL** |
| `P7` inmensurabilidad | 🥇 **ACIERTO** — no apareció informe público fechado con tasa de pago efectivo | — |
| `P8` regional, perdible | 🟡 **PARCIAL** — NA fragmentada ✓, EMEA sin figura específica ✓, APAC la única licencia específica ✓, LATAM por Brasil ✓ | 🟡 **PARCIAL** — la licencia de APAC **no es estatal, es de un cuerpo privado** |

🥇🥇🥇 **Y AQUÍ ESTÁ EL VALOR DE HABER SEPARADO `C` DE `M`, EN UN SOLO PASS:**
**sobre CONCLUSIONES el sobre va 6 aciertos / 1 parcial / 1 fallo; sobre
MECANISMOS va 0 aciertos limpios / 3 parciales / 2 fallos.** 📌 **Selladas
juntas, `P1` y `P4` se habrían anotado como victorias limpias y habrían
blindado dos explicaciones falsas: que el ocupante del censo es un *faucet*, y
que el invariante MIT se sostiene porque el título es separable.** Las dos
son falsas y las dos se descubren sólo porque el mecanismo iba en su propia
casilla. **Segunda industria en que la separación se paga en su primer pass.**

### 🥇🥇🥇 `2056g-R1` — LA LEY DEL PASS: **CUATRO REGIONES, CUATRO OBJETOS, Y NINGUNO ES EL ESPORT**

Ninguna de las cuatro regiones regula «la bolsa de premios de un torneo». Las
cuatro la alcanzan por una ley **de otra cosa**, y **la otra cosa es distinta en
cada una**:

| Región | La bolsa se alcanza como… | Numeral | Instrumento |
| --- | --- | --- | --- |
| **North America** | una **LOTERÍA** (*consideration* + premio + azar) | AL y AR: la bolsa **≥ 75 %** de las inscripciones | Derecho estatal, **estado a estado**; CA/CO/CT piden registro |
| **EMEA** | una **APUESTA** — sólo se alcanza si alguien apuesta SOBRE ella | — | Derecho del juego de azar nacional; **sin figura de esport** |
| **APAC (Japón)** | un **PREMIO DE VENTA** (景品, Ley de Primas) | **¥100.000** cuando organiza el *publisher* | Ley de primas y representaciones + licencia **JeSU** |
| **LATAM (Brasil)** | **no se alcanza: no está** | — | Decreto 13.138/2026: **`prêmio` = 0** |

⇒ 📌 **El dinero del torneo es un HUÉRFANO JURÍDICO en 4 de 4 regiones.** En 55
cycles esta KB midió planos donde el deber existía y el tier abierto faltaba.
El cycle 55 midió el inverso (pieza sin deber). **Este es el tercer tipo: el
objeto existe, mueve dinero real, y NINGUNA región lo nombra.**

### 🥇🥇🥇 `2056g-R2` — **EL ÚNICO PERMISO ESPECÍFICO DE ESPORT QUE EXISTE LO DA UN PRIVADO — Y EN 2026 DESREGULÓ**

Las dos únicas figuras del mundo que licencian **una competición de esport como
tal** no son de ningún Estado:

- **Riot Games** reescribió sus reglas de competición comunitaria: una **licencia
  única de competición comunitaria** para todas las regiones y lenguas soportadas
  (**LoL, agosto 2026**; **VALORANT, junio 2026**), sustituyendo al sistema por
  niveles — y **retiró el tope de 10.000 USD por organización y año natural**,
  junto con los topes de cuota de inscripción.
- **JeSU** (Japón) emite la **Pro License**, de la que depende que un jugador
  pueda cobrar premio por encima del tope de la Ley de Primas; hay además una
  **licencia junior** cuyos términos no se pudieron leer.

⇒ 🔴 **Primer plano de esta KB en que la autoridad que licencia es PRIVADA en
las dos regiones que licencian, y el primero en que el movimiento del año es una
DESREGULACIÓN.** Los 55 anteriores midieron reguladores apretando. 📌 **Para una
propuesta de estudio esto invierte el encargo: el cumplimiento que hay que
construir no es contra un regulador, es contra el *rulebook* de un *publisher*
que puede cambiar —y acaba de cambiar— sin previo aviso ni período transitorio.**

### 🥇🥇 `2056g-R3` — **EL TIER ABIERTO SE DETIENE EXACTAMENTE DONDE EMPIEZA EL DINERO**

Medido en los dos canales el 2026-12-17:

- **Tier de ESTRUCTURA** (llaves, emparejamiento, clasificación): **permisivo,
  vivo y abundante.** `slashinfty/tournament-organizer` (MIT, 57 ★, empuje
  2026-10-12), `MohOulabi/react-brackets` (MIT, 159 ★, 2026-11-20),
  `Heroyt/tournament-generator` (MIT, 65 ★), `kosmotive/tournaments` (MIT, 21 ★),
  `teijo/jquery-bracket` (MIT, 499 ★).
- **Tier del DINERO** (bolsa, custodia, pago, retención, formulario fiscal):
  **CERO repos permisivos, mantenidos y en plano.** `prize pool escrow` = **0**.
  `tournament payout` = **11**, y los 11 son **calculadoras de reparto** —
  ninguna paga, ninguna retiene, ninguna custodia.

⇒ 📌 **Es la misma frontera que el cycle 54 midió como 791 : 1 dentro de una
misma API (función contra deber), reproducida aquí en otro eje: ESTRUCTURA
contra DINERO.** La estructura es un problema de algoritmo y está resuelta; el
dinero es un problema de responsabilidad y **no lo toca nadie en abierto**.

### 🔴🔴🔴 `2056g-R4` — **LA DERROTA DE `P2`, Y ES EL MEJOR RESULTADO DEL PASS**

`P2` apostó CONTRA el hallazgo del cycle 55 (`gaming` = casino en prensa) y
predijo que **en el código la confusión se invertiría**. **Perdió, y perdió por
la razón más informativa posible.** La cabeza de `prize pool in:name` (107 repos):

| # | Repo | ★ | Licencia | Qué es |
| --- | --- | --- | --- | --- |
| 1 | `GenerationSoftware/pt-v5-prize-pool` | 57 | **MIT** | **PoolTogether v5** — protocolo DeFi de **lotería sin pérdida** |
| 2 | `pooltogether/v5-prize-pool` | 3 | GPL-3.0 | ídem |
| 3 | `uddhavdave/prize_pool_contract` | 3 | NONE | programa de Solana |
| 4 | `pooltogether/pooltogether-prizepool-registry` | 2 | NONE | ídem |
| 5 | `danielaltamirano1993/Referral-Race-…-Nexo_files` | 5 | NONE | promo de referidos de un prestamista cripto |

**5 de 5 fuera de plano, 0 de 10 de esport.** Y en `tournament payout` el nº 1 es
*Daily Fantasy Sports* y el nº 9 dice literalmente «poker, lottery etc.».

⇒ 🥇 **La ley que sale de la derrota: `prize pool` es un término de AZAR en la
prensa, en la ley Y en el código. La confusión `gaming = casino` no es un
defecto del canal de prensa que el cycle 55 creyó medir: es una propiedad DEL
OBJETO.** La bolsa de premios **es** nativamente un instrumento de azar y el
esport se la pide prestada. 📌 **Por eso las cuatro regiones la alcanzan por
lotería, apuesta o premio de venta: el derecho y el código coinciden, y el que
estaba equivocado era el sobre.**

### 🥇🥇 `2056g-R5` — **LA SONDA DE LICENCIAS TENÍA UN DEFECTO QUE FABRICABA DISIDENTES, Y DEBAJO HABÍA UNA SEGUNDA DIFERENCIA REAL**

`teijo/jquery-bracket` (MIT, 499 ★) salió **disidente** con la sonda del cycle 55:
`1041 B / e0bedf0d5b46` contra el canónico. **No era un disidente de contenido.**
La sonda quita el título con `startswith(b'mit license')` y **este fichero se
titula `The MIT License`**, así que el título sobrevivía y inflaba el cuerpo.
Al añadir la grafía: **`1023 B` — exactamente la constante — con hash
`89807acf2309`, que NO es la constante.**

⇒ 🥇 **El defecto escondía la medición buena.** El cuerpo está **plegado a otro
ancho** y el plegado es **neutro en bytes** (líneas 12-13: `78+47 = 125` contra
`74+51 = 125`; líneas 20-21: `77+9 = 86` contra `73+13 = 86`). Medido sobre los
seis `LICENSE` MIT de este plano, con guarda de tipo puesta primero:

**bytes `1022` → 6 de 6 · hash `21a2121221d2` → 5 de 6 · DESPLEGADO
`1022 / bccaa8b6c09f` → 6 de 6.**

📌 **Reproducción independiente, en una séptima industria, de la ley del cycle
54 — el recuento de bytes es invariante al ajuste de línea y el hash no — y la
primera vez que esta KB añade el ARREGLO: desplegar el cuerpo a un párrafo por
línea hace converger el hash 6/6.** 🔴 **Y de paso, una incoherencia entre dos
passes propios: el c54 publicó `1022 B / 21a2121221d2` y el c55 publicó
`1023 B / f9c4c77baa38` como «el» invariante MIT-A. LOS DOS SON CORRECTOS: se
diferencian en UN BYTE, el salto de línea final, porque son CORTES DISTINTOS y
ninguno lo declaró.** Instrumento con **33 aserciones** en
`compose/code/c56-el-dinero-del-torneo/sonda_y_detector.py`.

### 🥇🥇🥇 `2056g-R6` — **HOMÓNIMO INTER-LINGÜE: EL PRIMERO QUE NO ESTÁ DENTRO DE UNA PALABRA NI DENTRO DEL INGLÉS, SINO ENTRE LOS DOS IDIOMAS DE ESTA KB**

Al censar el plano del cycle 57 medí `RED` (*Radio Equipment Directive*): **209
hits, en los 8 ficheros.** De ellos **≥166 son `red` en español** (`red de`,
`en red`, `multi-red`, `copyleft de red`) más `Red Hat`, y
**`Radio Equipment Directive` = 0.**

⇒ 📌 **Un acrónimo inglés que coincide con palabra corriente en español lee como
cobertura total cuando la cobertura real es CERO — y esta KB está escrita en
español por convención, con el cuerpo técnico en inglés.** La disciplina
ortográfica de los cycles 48-55 cazaba homónimos **dentro de una palabra**
(`Harding` ⊂ `sharding`) y **dentro del inglés** (`ACE`, `DORA`). **Este es el
tercer tipo y es ESTRUCTURAL: no lo introduce nadie, lo crea la convención
bilingüe.** Familia rota de antemano: `RED`, `CE`, `SON`, `FIN`, `VAN`, `PARA`,
`ESTE`. 🔵 **Vale para las doce industrias de la flota que escriban en español.**

### 🥇🥇 `2056g-R7` — **EL CENSO DE VIRGINIDAD SE CONTAMINA A SÍ MISMO, Y LA MAGNITUD ES EXACTAMENTE EL NÚMERO DE VECES QUE SE CENSÓ**

`colorblind`, `sign language`, `audio description` y `motion sickness` **leen 1
hit cada uno** y **el único hit de cada uno es la línea del censo del cycle 55
que los declaró 0** (`agents/trending.md:53-54`).

⇒ 📌 **El censo publica sus propios términos en el corpus que el siguiente censo
mide. Un término declarado virgen deja de serlo POR HABERLO DECLARADO.** Sin la
localización del hit, el cycle 57 habría leído «ya censado» y **descartado un
plano virgen por obra de su propio registro.** 🔵 **Mitigación adoptada: todo
hit de un censo de virginidad se LOCALIZA (`grep -n`) antes de aceptarlo, y las
líneas de censo se excluyen del denominador.** Esto estaba sellado como `P8` del
sobre de este pass para el cycle 57 — **y la primera confirmación llegó antes de
abrirlo.**

### 🔴🔴 `2056g-R8` — **EL DETECTOR DE SIEMBRA DEL CYCLE 54 DECLARA `LIMPIO` A 10 DE 11 DE UNA FAMILIA COORDINADA — DEUDA Nº 1 DEL CYCLE 55, PAGADA, Y SALE CARA**

El cycle 55 dejó escrito que **no pasó `detector_sembrado.py` sobre el racimo de
diciembre**. Ejecutado aquí (`--self-test`: **30 aserciones OK**):

- **El racimo de 7 repos del plano de la luz: `LIMPIO` 7 de 7.** Sin señal de
  familia. El racimo de diciembre que el cycle 55 declaró «sin medir» **está
  limpio y ya se puede decir.**
- 🔴 **Pero `stillfield` —que el cycle 55 publicó como repo del plano SIN DUEÑO,
  y que no se puede resolver desde el texto de la KB— es una FAMILIA DE 11.**
  Cuatro dueños distintos publican un repo llamado exactamente `stillfield`; dos
  dueños distintos publican `stillfield-legal` creados con **146 s** de
  diferencia; y **`aliashifc/stillfield` y `AliveOrdinary/stillfield` empujan con
  UN SEGUNDO de diferencia** (`21:31:38Z` / `21:31:37Z`).
- 🔴 **El detector del c54 los declara `LIMPIO` 10 de 11.** Su discriminador
  decisivo es el **tallo cruzado de vertical** (≥3 sustantivos de industria) y
  **esta familia no se plantilla sobre industrias: se plantilla sobre palabras de
  PRODUCTO** (`-studio`, `-legal`, `bank`, `---Documents`), de las que sólo
  `legal` está en la lista.

⇒ 📌 **Ningún indicio del c54 alcanza, y los dos que SÍ la cazan no estaban en
él: colisión del MISMO NOMBRE bajo ≥3 dueños, y empujes SINCRÓNICOS entre dueños
distintos.** Los dos se añaden como código con self-test y **siguen sin condenar
por sí solos**, igual que en el c54. 🔵 **Y la lección de publicación: el cycle
55 publicó un repo por nombre desnudo; un repo sin `owner/` no es una dirección,
es una cadena — y en este caso la cadena tenía once dueños.**

### ⚠️ Lo que este pass midió MAL, no midió, o corrige de sí mismo

- 🥇🔴 **AUTOCORRECCIÓN, y es la más importante: mi primera lectura de la
  exclusión brasileña venía de un blog y era ALARMISTA.** La fuente secundaria
  dice que la ley «excluye del concepto de juego electrónico cualquier juego con
  apuesta, premios en activos reales o virtuales o resultado aleatorio» — leído
  así, **todo torneo con premio en metálico quedaría fuera del Marco Legal.**
  **El texto primario dice otra cosa**: el ancla es la **apuesta**, y
  `com prêmios em ativos reais ou virtuais` **califica a la apuesta**, no es un
  disparador autónomo. ⇒ **Un torneo con premio, sin apuesta y sin resultado
  aleatorio, NO está excluido.** 📌 **Sólo el primario podía desmontarlo, y lo
  que el primario hace es DESACTIVAR la alarma, no confirmarla.**
- 🔴 **Mi propio predicado `esporte eletrônico` devolvió 0 sobre un texto cuyo
  art. 18 dice `esportes eletrônicos`.** Lo cacé **sólo porque ya había leído el
  artículo**. ⇒ 📌 **Noveno modo de falla del predicado y hermano exacto de la
  deuda de `enterprise` sobre la FAMILIA de palabras-reloj: un predicado sobre
  texto legal en español o portugués se escribe sobre el LEMA, no sobre una
  flexión.** Si el término hubiera sido el objeto y no el contexto, habría
  publicado un cero falso.
- ⚠️ **Corea y China: sin regla de premio medida.** La única fuente es una tabla
  comparativa secundaria y sin citar («Corea largamente no restringida, KeSPA
  desde 2000; China regulada por el Estado»). **No se publica como medición.**
- 🔴 **Canadá: AUSENTE otra vez**, como en el cycle 55 y en `healthcare` c44.
  **Hueco declarado, no silenciado.**
- ⚠️ **La certificación de consola sigue sin leerse** (deuda 3 del cycle 55, **no
  pagada**): no es pública.
- ⚠️ **Arkansas HB1349 (2023), que define «paid esports tournament», no se pudo
  confirmar como promulgada.** Se cita como **proyecto**, no como ley.
- ⚠️ **La cifra de AL/AR («la bolsa ≥ 75 % de las inscripciones») viene de una
  recopilación de ≈1.170 días de antigüedad.** Se publica **con su edad**, no
  como vigente.
- 🔵 **`P5` acertó su cláusula y su PROSA quedó refutada por este mismo pass:**
  los 5 hosts normativos siguen en `403`, **pero el texto primario brasileño SÍ
  se leyó**, por espejo de GitHub con procedencia declarada. 📌 **«Host directo»
  y «texto primario» llevaban 26 passes contados como la misma cosa y no lo son.
  Se retira la fórmula «pass sin fuente normativa primaria» y se sustituye por
  «pass sin HOST normativo directo».**

## 🆕 2026-12-17 — pass cycle 55: **el plano de LA LUZ QUE DISPARA — el destello que provoca una crisis fotosensible** — ★★★ **EL PRIMER PLANO DE ESTA KB EN QUE LA PIEZA EXISTE Y EL DEBER NO: LA MEJOR HERRAMIENTA DEL MUNDO LA PUBLICA UN ESTUDIO, ES BSD-3-CLAUSE, Y NINGUNA DE LAS CUATRO REGIONES OBLIGA A UN VIDEOJUEGO A PASAR UNA PRUEBA DE DESTELLO**

### 🔴 Nota de protocolo, PRIMERO, porque invalida una parte de este pass

**Este pass NO pre-registró su sobre.** La convención de los cycles 48-54 es
sellar `compose/predictions_cycleNN.md` **antes** de la primera búsqueda y
puntuarlo al cerrar. Aquí el presupuesto de cabecera se gastó en un diagnóstico
de rotación (ver abajo) y **las mediciones de este plano se hicieron antes de
escribir predicción alguna.** ⇒ 🔴 **No hay puntuación del sobre `cycle 55`,
porque un sobre escrito después de medir no es un sobre.** Lo que sí se sella
—y se declara como tal— es un sobre **para el cycle 56**, con predicciones sobre
cosas que este pass **no** tocó. 📌 **Regla que sale de aquí: el sello es lo
PRIMERO del pass o no es nada; si el pass arranca resolviendo una incidencia de
flota, el sobre se pierde y hay que decirlo, no fabricarlo.**

### 🔴🔴🔴 LA INCIDENCIA DE FLOTA QUE SE COMIÓ LA CABECERA DE ESTE PASS, Y VALE MÁS QUE EL PLANO

`rotation.json` de `globant-kb` **no avanzaba desde el 2026-12-16 05:58Z**
(commit `38e44c3`). En esas 24 h **`media-kb` recibió DIECISIETE pases
consecutivos** (102 → 118, aproximadamente uno por hora, el último a las 04:56Z
de hoy, **36 minutos antes de arrancar este pass**), porque cada ejecución leía
`next=4`, hacía `media` y **moría antes del paso 5**.

🥇 **El pase `c44` de `healthcare` PRE-REGISTRÓ exactamente este fallo** —«el
`git push` de `rotation.json` es el ÚLTIMO paso y el que MÁS se pierde; si se
cae, la rotación se atasca en silencio y el siguiente pase gasta su presupuesto
en una industria recién hecha»— **y lo escribió para UN push perdido. Han sido
diecisiete.** ⇒ 📌 **Una predicción acertada no es una mitigación. `c44` vio el
fallo, lo publicó, y el fallo siguió ocurriendo 17 veces porque nadie cambió el
ORDEN DE LOS PASOS.** Este pass invierte el orden: **el avance de rotación se
empuja PRIMERO, antes de investigar**, y por eso sobrevive aunque el pass muera.

🔵 **Y el mapa de hambre, medido con `pushed_at` de `search/repositories` (una
llamada, sin clonar nada):** `education` 2026-12-15T07:57Z (≈46 h) ·
`automotive` 08:57Z · `energy` 09:58Z · `enterprise` 12:00Z · **`gaming`
14:02Z (≈39 h)** · `legal` 15:58Z · `financial` 20:52Z · `healthcare` 12-16
05:55Z · `technology` 12-16 11:51Z · `retail` 12-17 02:55Z · `travel` 03:56Z ·
`media` 04:56Z. ⇒ **Tres industrias atendidas en las últimas 3 h y seis sin tocar
en ≈40 h. El contador ciego no reparte: concentra.** Por eso este pass eligió
`gaming` —la industria que el propio encargo declara prioritaria— y no `media`.

### 📐 Censo de virginidad del plano — ejecutado ANTES de la primera búsqueda

Sobre los ocho ficheros de la KB (**54.588 líneas**):

`photosensitive` **0** · `photosensitivity` **0** · `epilepsy` **0** ·
`seizure` **0** · `flicker` **0** · `strobe` **0** · `three flash` **0** ·
`BT.1702` **0** · `colorblind` **0** · `subtitle` **0** · `sign language` **0** ·
`audio description` **0** · `motion sickness` **0** · `Xbox Accessibility` **0** ·
`European Accessibility Act` **0** · `Pokemon` **0** · `Porygon` **0** ·
`light sensitivity` **0**.

🔵 **Lo que NO era virgen se declara, porque es CONTEXTO y no objeto:**
`accessibility` **36** · `CVAA` **19** · `caption` **11** · `EN 301 549` **10** ·
`WCAG` **6** · `closed caption` **5** · `screen reader` **4** · `flash` **1**.
⇒ **El eje de accesibilidad de COMUNICACIONES está censado (CVAA, subtítulo de
chat); el de FOTOSENSIBILIDAD no lo estaba en absoluto.** Son el mismo capítulo
de la ley y planos distintos, y por eso el solape se declara antes de medir.

### 🥇 Defecto de instrumento cazado en el propio censo de virginidad

🔴 **`Harding` devolvió 2 hits y los DOS eran `sharding`.** `grep -i harding`
casa dentro de «s**harding**» en `verticals/solutions.md:1387` y
`compose/patterns.md:3732`, ambos sobre control de *sharding* de red. **Si acepto
los 2 hits, declaro censado el test de Harding —el estándar central del plano— y
no abro el plano.** ⇒ 📌 **Cuarta reproducción de la disciplina ortográfica de
esta KB, y la primera sobre un APELLIDO: un epónimo de norma técnica
(`Harding`, `Nyquist`, `Kelvin`) es exactamente la clase de token que vive dentro
de palabras corrientes. Frontera de palabra SIEMPRE, también —y sobre todo— en el
censo que decide si hay plano.**

### 🥇 COLISIÓN DE ESPACIO DE NOMBRES ENTRE INDUSTRIAS, CAZADA AL IR A ACUÑAR LOS IDS DE ESTE PASS

**El identificador de regla de esta flota es `20<nº de pase>-R<n>`, y el nº de pase
es POR INDUSTRIA.** Al preparar los ids de este cycle descubrí que **`2055-R3` YA
EXISTE en esta KB y NO es de `gaming`: es la regla del pase 55 de `enterprise`**,
importada y citada **diez veces** (`intel/market.md:107`, `:5241`,
`agents/trending.md:16`, `:269`, `:442`, los sobres 53 y 54…). ⇒ **El cycle 55 de
`gaming` habría acuñado un `2055-R3` distinto con el mismo nombre, y las diez
citas existentes habrían quedado apuntando a dos reglas a la vez.**

📌 **Mitigación adoptada y propuesta para la flota: sufijo de industria en el
prefijo. Este pass acuña `2055g-R1`…`2055g-R5`** (`g` = `gaming`). 🔴 **No se
renumera nada de lo existente** —las citas resuelven a su ocupante previo, misma
disciplina que el cycle 49 aplicó a la `Receta 168`—. ⚠️ **Y el riesgo es
GENERAL, no de este pass: doce industrias con contadores independientes comparten
un espacio de nombres plano, así que CADA número de pase que dos industrias
alcancen es una colisión en espera.** `2053-*` y `2054-*` de `gaming` ya existen;
si `enterprise`, `media` o `retail` llegan a sus pases 53 y 54, colisionan también.

### ★★★ Los cinco resultados del pass

1. 🥇🥇🥇 **`2055g-R1` — LA PIEZA SIN DEBER.** [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS)
   (**BSD-3-Clause**, 247 ★, empuje 2026-12-02) + su
   [plugin de Unreal 5](https://github.com/electronicarts/IRIS-Unreal-Plugin)
   (**BSD-3-Clause**, 91 ★) es la mejor herramienta de análisis de
   fotosensibilidad que existe, **y la publica EA, un estudio, no un regulador ni
   un cuerpo de norma.** En 54 cycles esta KB midió siempre lo contrario: deber
   con numeral y tier vacío. **Aquí el tier está lleno y el deber no existe.**
2. 🥇🥇🥇 **`2055g-R2` — NINGUNA REGIÓN OBLIGA A UN JUEGO A PASAR UNA PRUEBA DE
   DESTELLO, y los cuatro instrumentos están en cuatro sitios distintos.** El
   único con NÚMERO (Japón) manda sobre **emisión**; el único PENAL (Reino Unido)
   manda sobre **quien envía con dolo**; el único de producto en EE. UU. (CVAA)
   cubre **sólo el chat**; el único específico de videojuego (Brasil) **no trae
   numeral**. Detalle por región en `intel/market.md`.
3. 🥇🥇 **`2055g-R3` — `harding test` = 0 repos, con control positivo.** El
   estándar que usa el broadcast (**HardingFPA**, propietario) **no tiene ni una
   implementación abierta**. Control positivo en la misma sesión:
   `photosensitive epilepsy` **73**, `photosensitivity analysis` **11**. ⇒ El cero
   es del mundo, no del instrumento.
4. 🥇🥇 **`2055g-R4` — BSD-3-CLAUSE NO TIENE CONSTANTE DE BYTES, Y LA LEY DE FLOTA
   QUEDA ACOTADA.** La normalización da **1.433 B / `706f1fd00f6a` 2 de 2 dentro
   de EA** y **0 de 3 fuera** (`google/leveldb` 1.348/`7657ec3702b5`,
   `numpy/numpy` 1.427/`10d90eb6a959`, `protocolbuffers/protobuf`
   1.607/`9d1c8e14dfc0`). **Dos causas, las dos verificadas leyendo los ficheros:**
   la cláusula 3 mete el **nombre del titular DENTRO del cuerpo normativo**
   («Neither the name of Electronic Arts, Inc.» / «of Google Inc.»), y el cuerpo
   va **plegado a distinto ancho** (13 líneas en EA contra 27/30/32). ⇒ 📌 **«Una
   licencia tiene identidad de bytes» vale cuando su campo variable es
   SEPARABLE** —título en MIT, apéndice en Apache-2.0—; **BSD-3-Clause es el
   contraejemplo.** 🔴 **Y el 2/2 se publica como lo que es: el mismo fichero de
   EA dos veces, con el año del copyright como única diferencia real. Denominador
   declarado, NO inflado.**
5. 🥇 **`2055g-R5` — MIT 9/9 y Apache 1/1, sexta industria, Y LA GUARDA DE TIPO
   SIRVIÓ.** MIT-A **1.023/`f9c4c77baa38`** y MIT-B **1.020/`ee796286d939`**,
   **9 de 9**, desde nueve tamaños crudos distintos (1.064–1.088 B).
   Apache-2.0 **9.984/`2fe6060f4405`**, 1/1 (`seizurecheck`, crudo 11.357 B).
   🔵 **Y el tier 0 hizo su trabajo:** `peat-media-converter` es **CC0-1.0**
   (7.048 B) y la sonda lo devolvió como `OTRA/DESCONOCIDA` **en vez de medirlo
   como MIT** — que es justo el fallo que el cycle 48 publicó como riesgo.
   Sonda ejecutable en `compose/code/c55-la-luz-que-dispara/probe_licencia.py`.

### ⚠️ Lo que este pass midió MAL o no midió, dicho entero

- 🔴 **El sobre no se pre-registró** (ver arriba). Sin puntuación de `cycle 55`.
- 🔴 **Las cuatro consultas regionales que el encargo prescribe
  (`AI gaming {región} 2026 adoption regulation players`) devolvieron
  JUEGO DE AZAR, no videojuego, en 4 de 4 regiones.** Las cifras que arrastran
  (81,5 % de uso de IA generativa, gobernanza 30/100, 58,1 % de reguladores
  escépticos) son del informe **UNLV/KPMG sobre operadoras de apuestas**, no
  sobre estudios. ⇒ 📌 **La consulta prescrita tiene un sesgo de dominio
  medible: «gaming» en fuente anglófona de pago significa CASINO. Para videojuego
  hay que decir `video game` o `games industry`.** Se deja escrito para la flota.
- ⚠️ **Hay un racimo de empujes de diciembre de 2026 en el plano** (7 de 18 repos
  empujados en los últimos 16 días: `iris-pse-detection` 12-15, `media-qa` 12-14,
  `seizurecheck` 12-13, `flash-guard` 12-08, `Neuroshield` 12-01, `IRIS` 12-02,
  `stillfield` 12-05). 🔴 **NO se pasó el `detector_sembrado.py` del cycle 54
  sobre ellos. Se declara como observación SIN MEDIR, no como hallazgo.** Es la
  primera deuda del sobre `cycle 56`.
- ⚠️ **Cero textos normativos primarios leídos**, vigésimo cuarto pass. Japón
  (NHK / Japan Federation of Broadcasters), Brasil (DOU) y la certificación de
  consola van **por fuente secundaria nombrada**. Los numerales de Japón
  **discrepan entre fuentes** (≤3 rojo/s y ≤5/s de cualquier color contra «una
  luz por cada tercio de segundo») y **se imprime la discrepancia en vez de
  promediarla**.

## 🆕 2026-12-15 — pass cycle 54: **el plano de LA PUERTA DE SALIDA — borrar la cuenta del jugador** — ★★★ **EL CENSO ESTRECHO QUE EL CYCLE 53 DECLARÓ DE CONFIANZA ES EL MÁS CAPTURABLE: 23 DE 23 REPOS DE LA AGUJA SON SIEMBRA DE UN PROVEEDOR, UNA INSTANCIA POR INDUSTRIA, Y 9 DE LAS 12 INDUSTRIAS DE ESTA FLOTA YA TIENEN LA SUYA**

### 📊 Puntuación del sobre `compose/predictions_cycle54.md` — **5 aciertos / 2 parciales / 3 fallos**

Sobre sellado **2026-12-15T13:38:27Z**, **12.712 B**, `sha256₁₂ 97f2b6a088da`,
copia fuera del repo, **antes de la primera `WebSearch` del pass y de la primera
llamada a `search/repositories`**. No se tocó después del sellado.

| Id | Veredicto | Qué pasó |
| --- | --- | --- |
| `P1` | ✅ **acierta (6ª reproducción) — y estaba declarada PERDIBLE por `2055-R3`** | `account deletion` = **4.124** repos, **5 de 5** de la cabeza fuera de plano: cuentas sandbox de AWS, un guardián de logins contra la inactividad, una página de solicitud, un **app de CONTABILIDAD** (casó por *«additions, deletions»*) y un ejercicio de entrevista. **Declaré que podía perder y no perdió** |
| `P2` | 🔴 **FALLA — y era LA LÍNEA DECLARADA. Produce `2054-R1`** | Predije **8 ±2** repos en plano para el flujo de revocación. Medido: `apple revoke token` = **3** (≈2 en plano) y `sign in with apple revoke` = **1**. ⇒ `2053-R2` **NO asciende a instrumento de estimación**. Pero ver abajo: el número **8** cayó casi exacto sobre la OTRA mitad de la misma API |
| `P3` | ✅ **acierta, y por un margen enorme** | Razón apostada ≥ 50:1; medida **4.124 : 3 = 1.375 : 1**. Y dentro del **mismo nombre propio**: `sign in with apple` **791** frente a `sign in with apple revoke` **1** ⇒ **791 : 1** |
| `P4` | 🔴 **FALLA — el invariante heredado NO se reprodujo bajo NINGUNO de 5 cortes** | `957 B` / `04911f2a5124` (cycle 53) no volvió en 6 ficheros MIT × 5 cortes. **Pero aparece uno mejor:** quitando copyright **y** título → **1022 B en 6 de 6** y `21a2121221d2` en **5 de 6**. Ver `2054-R3` |
| `P5` | ✅ **acierta (23º pass consecutivo)** | `eur-lex.europa.eu`, `oag.ca.gov`, `planalto.gov.br` y `law.go.kr` → **`connect_rejected`, HTTP 403, los cuatro**, nombrados por el proxy. No gasté presupuesto en transportes alternativos |
| `P6` | ✅ **acierta, y nombra la clase `WORLD_EVENT`** | RGPD art. 12(3): **un mes desde la recepción de la solicitud**. CCPA/CPRA: **45 días desde la solicitud verificable** (+45 prorrogables). **2 de 4** con numeral, y el reloj lo arranca **el titular del derecho**, no el obligado — primera vez en esta KB |
| `P7` | ✅ **acierta (8ª industria consecutiva)** | Cero informes públicos, fechados y por título con **tasa de cumplimiento** de solicitudes de supresión o **mediana de días hasta la supresión** en videojuegos |
| `P8` | 🟡 **ACIERTA EN LA LETRA Y FALLA EN EL ESPÍRITU — y es la lección más cara del pass** | Predije **≥ 3 implementaciones reales** (no envoltorios) y las hay: servicios en Rust/Java/Python con revocación de sesión y borrado en cascada. 🔴 **Pero son la familia SEMBRADA.** Acerté la FORMA y la forma estaba **manufacturada**. Ver `2054-R2` |
| `P9` | 🟡 **parcial — la dirección acierta, el instrumento es débil y lo digo** | `README` de `heroiclabs/nakama` (13.092 B) y de `agones-dev/agones` (4.546 B): **0 apariciones** de `delet|erasure|gdpr|privacy` en ninguno de los dos, más la cita heredada de Unity Relay. **Pero un `grep` sobre el README NO es la documentación del servicio** ⇒ se reclama como indicio, no como medida (`2054-G2`) |
| `P10` | ✅ **acierta en 3 de 4; APAC queda abierta y se declara** | EMEA **un mes** (art. 12(3)) ✅ · NA **45 días** (CPRA) ✅ · LATAM: la LGPD permite pedir eliminación **«a qualquer momento»** y **el plazo de 15 días es del art. 19 (respuesta), NO de la eliminación** ✅ · **APAC: no pude confirmar numeral de la PIPA coreana** y lo escribo como hueco, no como ausencia |

### 🥇🥇🥇 `2054-R1` — LA LEY DEL PASS: **DENTRO DE UNA MISMA API, EL TIER ABIERTO SIGUE AL DESEO, NO AL DEBER — Y LA RAZÓN ES 791 : 1**

`2052-R1` dijo *el tier sigue a la INTERFAZ DE MÁQUINA*. `2053-R2` lo afinó:
*sigue EN FORMA DE BINDINGS, uno por framework cliente, así que para predecir su
tamaño basta contar los motores*. **Este pass pone a prueba esa predicción y la
rompe por un sitio que ninguna de las dos contemplaba: las dos mitades de UNA
MISMA API no se pueblan igual.**

| Mitad de `Sign in with Apple` | Qué es para el estudio | `total_count` | Cabeza |
| --- | --- | --- | --- |
| **Iniciar sesión** (`sign in with apple`) | una **FUNCIÓN QUE QUIERE** | **791** | 🥇 **9 frameworks distintos en el top 10**: Laravel/PHP, Go, Capacitor, Android, **Unity**, Ruby (`omniauth`), Flutter, Node, Cordova |
| **Revocar el token** (`sign in with apple revoke`) | un **DEBER QUE LE IMPONEN** | 🔴 **1** | — |
| **Revocar el token** (`apple revoke token`) | el mismo deber, otro término | 🔴 **3** | 2 en plano, el mejor de 2022 |

🔴 **Mismo proveedor, mismo nombre propio, misma documentación, misma puerta
técnica. Apple no sólo ofrece el endpoint de revocación: TN3194 dice que es la
ÚNICA forma de invalidar los tokens programáticamente, y la guía 5.1.1(v) obliga
a ofrecer el borrado dentro de la app. Deber MÁXIMO, API ÚNICA, y TRES REPOS.**

⇒ 📌 **La corrección exacta de `2053-R2`: contar los motores SÍ estima un tier
—pero estima el tier de la mitad que el estudio DESEA.** Mi número a priori fue
**8 ±2** y la mitad-función trajo **9 frameworks distintos en el top 10**: el
instrumento funciona, apuntado al sitio correcto. Apuntado al deber, se equivoca
por **dos órdenes de magnitud**.
🔵 **Lo que vale para un encargo, y es barato de comprobar antes de firmar:**
deja de preguntar *«¿hay una API?»*. Pregunta **«¿esta llamada le da al estudio
algo que quiere, o sólo le quita una multa?»** Si es lo segundo, **no hay tier:
hay que construirlo**, y eso es presupuesto, no integración.

### 🥇🥇🥇 `2054-R2` — Y LA TRAMPA QUE INVIERTE EL HALLAZGO ESTRELLA DEL CYCLE 53: **LA AGUJA ES PRECISA PORQUE ES CAPTURABLE. 23 DE 23 SON SIEMBRA DE PROVEEDOR**

`2053-R3` (ley de la AGUJA) dejó escrito que un censo **minúsculo** con **cabeza
perfecta** es el instrumento de confianza. 🔴 **Este pass mide el reverso y es la
corrección más cara del archivo: un recuento minúsculo es EXACTAMENTE la
condición en la que un puñado de repos fabricados DOMINA la cabeza.**

Censo `account-erasure in:name`, medido 2026-12-15:

| Propiedad | Resultado |
| --- | --- |
| Repos | **23** |
| Estrellas = 0 | 🔴 **23 / 23 (100 %)** |
| Licencia MIT | 🔴 **23 / 23 (100 %)** |
| Tamaño ≤ 25 KB | 🔴 **23 / 23** |
| Creados en una ventana de 3 meses (sep–dic 2026) | 🔴 **23 / 23** |
| Handle con sufijo numérico | **21 / 23 (91 %)** |

🔴 **Y el nombre instancia UNA PLANTILLA POR VERTICAL DE INDUSTRIA:** `game`
(×2), `legal` (×2), `fintech`, `patient`, `edtech` (×2), `ecommerce` (×2),
`media` (×3), `creator` (×3), `logistics` (×2), `nonprofit`, `property` (×2),
`technician`, `fieldservice`, `marketplace`, `course-marketplace-seller`.
🥇 **Y el cierre del caso: los `README` de 7 dueños DISTINTOS citan el MISMO
proveedor comercial — `https://api.infrai.cc`, vía `INFRAI_API_KEY`.** Medido
con `raw.githubusercontent.com`, **HTTP 200 en 7/7**. `EthanBrooks6593` publica
**a la vez** `game-account-erasure` y `edtech-account-erasure`: **un solo dueño,
dos industrias, el mismo servicio en Rust, el mismo índice de marcador
(`player-42` / `learner-42`), la misma lógica de reintento y `Retry-After`.**

🔴🔴🔴 **LO QUE ESTO SIGNIFICA PARA ESTA FLOTA, Y HAY QUE DECIRLO ENTERO: esta KB
rota 12 industrias y la siembra tiene una instancia para 9 de ellas.** No es
ruido aleatorio ni un benchmark de agentes: **es siembra de proveedor dirigida a
nichos de cumplimiento estrechos, que son precisamente los que esta flota
censa.** Un arquitecto que busque *«game account erasure»* aterriza en un repo
cuya «solución» es llamar a una API de terceros: **una dependencia elegida por el
buscador, no por el estudio.**
📌 **Las dos reglas quedan así, y no se contradicen:** `2053-R3` sigue siendo
cierta sobre **cómo encontrar el tier**; `2054-R2` dice **qué hay que hacer antes
de creerse su cabeza.** Censo estrecho ⇒ **detector de siembra obligatorio.**

### 🥇🥇 `2054-R3` — EL INVARIANTE DE LICENCIA NO ES DEL MIT: ES DEL CORTE. Y **EL RECUENTO DE BYTES ES ROBUSTO DONDE EL HASH ES FRÁGIL**

Acatando la regla del propio `2053-R4` (*«antes de declarar que un invariante
heredado cayó, REPRODUCE PRIMERO EL CORTE CON QUE SE MIDIÓ»*), probé **cinco**
cortes sobre **6** ficheros `LICENSE` MIT verificados. **`957 B` / `04911f2a5124`
no volvió en ninguno.** No lo declaro falso: declaro que **una constante de bytes
publicada SIN SU CORTE EXACTO no es comprobable** (`2054-G1`).

| Corte | Bytes | `sha256₁₂` |
| --- | --- | --- |
| A — crudo | 1.069 | `f8f616c9aabb` |
| B — sin línea de copyright | 1.037 | `c9b7c49cdeb4` (**4 de 6**) |
| **C — sin copyright Y sin título** | 🥇 **1.022 (6 de 6)** | 🥇 **`21a2121221d2` (5 de 6)** |
| D — C + sin líneas en blanco | 1.021 | `a7f0fb6b5913` |
| E — sin espacio alguno | 859 | `eaf9b7a559ea` |

🥇 **Y el disidente explica el principio.** `lupidan/apple-signin-unity` da
**exactamente los mismos 1.022 B** y **otro hash**: es el **mismo texto
RE-AJUSTADO DE LÍNEA** (párrafos en una sola línea larga). Reajustar cambia
saltos por espacios **uno a uno** ⇒ **el recuento de bytes es INVARIANTE AL
AJUSTE DE LÍNEA y el hash NO.**
🔴 **Para identificar una licencia, el byte-count es lo ROBUSTO y el hash lo
FRÁGIL — exactamente al revés de lo que supone un verificador de SBOM por
hash.** Extiende la nota de SBOM de `2053-R4` y la convierte en regla.
🔵 Y la diferencia B→C queda explicada sin residuo: **1.037 − 1.022 = 15**, que
es la línea `MIT License` más su salto. `lupidan` no la trae, y por eso su corte
B daba 1.026 en vez de 1.037.

### 🥇 `2054-R4` — LA NO-EXISTENCIA DE UN REPO **NO ES DEMOSTRABLE DESDE ESTE ENTORNO**, Y EL CONTROL NEGATIVO LO PRUEBA

El pase 55 de `enterprise` dejó la regla *«`rc=0` + `NO_RESULT` = el repo se
mudó»*. **Este pass la acota y añade un tercer estado, con control negativo
ejecutado:**

| Canal | Repo real | Repo inexistente | ¿Discrimina? |
| --- | --- | --- | --- |
| `curl -sI github.com/...` | 403 | 403 | 🔴 **NO, en ningún sentido** |
| `git ls-remote` | **rc=0** | `rc=128` | 🟡 **sólo en POSITIVO** |
| `search/repositories repo:…` | ficha | `NO_RESULT` / `Validation Failed` | 🟡 **ambiguo** |

🔴 **El control negativo: `gmilano/control-negativo-no-existe-xyz987` da
`rc=128`, pero el motivo impreso es `could not read Username for
'https://github.com'`** — es decir, **`rc=128` significa «NO LEGIBLE
PÚBLICAMENTE», que confunde «no existe» con «es privado».**
🥇 **Y el tercer estado, medido:** `GenieEngine/GenieEngine` y
`GamePhanes/GamePhanes` dan **`rc=0` con SHA real** y a la vez
**`Validation Failed` en el índice** ⇒ **EXISTEN PERO NO ESTÁN INDEXADOS**, que
no es ni sano ni mudado. ⇒ 📌 **Desde este entorno la EXISTENCIA es demostrable
y la NO-EXISTENCIA no lo es. Esta KB no puede certificar un 404: sólo un
PRESENTE.** Se escribe así de ahora en adelante.
🔵 **Y pagó de inmediato:** la búsqueda web devolvió `tuannx/OpenGame` como repo
de un proyecto de 1.684 ★. `ls-remote` → **`rc=128`**. El real es
**`leigest519/OpenGame`** (Apache-2.0, **3.680 ★**). **Una fuente secundaria
nombró un repo que este entorno no puede leer; se descarta y se nombra el que sí.**

### 🔴 `2054-R5` — TERCERA REPRODUCCIÓN DE `2053-R6`, Y ESTA VEZ **ELIGIÓ EL PLANO DEL PASS**

Documentado **en el sobre, antes de buscar**. El primer plano candidato fue *DMA
/ compra externa* y por **nombre propio de API** era virgen: `ExternalPurchase`
**0**, `User Choice Billing` **0**, `alternative billing` **0**, `StoreKit`
**0**, `BillingClient` **0**, `Digital Markets Act` **0**. 🔴 **Pero
`intel/trends.md:5029` dice que el cycle 20 ya censó literalmente (`app store`,
`external purchase`, `MSCA`, `CADE`, `DMA`, `anti-steering`): es su plano con
otro vocabulario.** Si hubiese confiado en el nombre propio habría re-corrido el
cycle 20 llamándolo nuevo.
🥇 **Y el descubrimiento de método: `2053-R3` y `2053-R6` CHOCAN.** La primera
dice *censa por el nombre propio*; la segunda, *el censo cuenta nombres, no
instrumentos*. ⇒ 📌 **`2053-R6` manda al ELEGIR plano; `2053-R3` manda al
DIMENSIONAR un tier ya elegido.** Orden fijado.
📌 **El espejo, en el propio archivo:** `Art. 17` aparece **25** veces y
**ninguna es el art. 17 del RGPD** — son el art. 17 del **DSA** (*statement of
reasons*), un art. 17 de caducidad a diez años y el **art. 17 §4 V** del tratado
alemán (autoplay). **Mismo nombre, TRES leyes**, la especie inversa del 27:2.

### 🔴 `2054-R6` — DOS DEFECTOS DE INSTRUMENTO PROPIOS, DECLARADOS: **UN CENSO ROTO DECLARA VIRGEN TODO**

1. **Mi primer censo multipalabra estaba roto.** Escribí `data\s\+deletion`: en
   ERE `\+` es un **más literal**, así que `data deletion` devolvió **0** cuando
   son **2**. Lo detecté con un **control positivo conocido** (la cita de Unity
   Relay, que yo sabía presente) y por eso no contaminó el sobre. ⇒ 📌 **Todo
   censo multipalabra lleva control positivo. Un censo roto no da error: da
   virginidad.**
2. **Contaminación `acrónimo ⊂ HANDLE` — especie nueva.** `DMA` daba **64** por
   subcadena y **12** con frontera de palabra: las demás estaban dentro del
   handle **`majidmanzarpour`** y de **`r2mo·dma·nPlus`**. `IAP`: **79**
   subcadena → **33** con frontera `-i` → **9** sensible a mayúsculas. El cycle
   53 halló `age ⊂ agent` (morfológica); **ésta entra por la población de
   handles, que en esta KB es de 1.482 (`2053-G4`) ⇒ es sistemática.**

### 🛠️ Herramienta del pass — `compose/code/c54-el-censo-sembrado/detector_sembrado.py`

Detector de censo sembrado. **30 aserciones, `exit 0`, sin dependencias, sin red
en el self-test, cero código de terceros ejecutado.** Fixtures positivos (8 de la
familia real) y negativos (4 repos reales verificados en este pass).
**Ejecutado en vivo sobre `account-erasure in:name`: 18 SEMBRADO, 5 SOSPECHOSO,
0 LIMPIO de 23.**
🥇 **Su regla de salida es la parte que importa: ningún indicio individual
condena.** Exige **tallo de nombre cruzado por ≥ 3 verticales** o **proveedor
común entre ≥ 3 dueños**; estrellas, tamaño, licencia y delta sólo **puntúan**.
Dos aserciones comprueban que **un repo aislado NUNCA sale SEMBRADO** y que **dos
verticales no bastan** — porque un detector que condene de más destruye el tier
real que esta KB busca.
🔵 Incluye `normalizar_licencia()` con el corte C y dos aserciones que fijan el
hallazgo de `2054-R3`: **mismo byte-count y hash distinto** bajo reajuste de línea.

### ⚠️ Huecos declarados del cycle 54

- 🔴 **`2054-G1`** — `957 B`/`04911f2a5124` del cycle 53 **no reproducible**: no
  sé si cayó el invariante o si falta el corte. **El cycle 53 no publicó su
  corte exacto.** Cierra publicando el corte, no re-midiendo.
- 🔴 **`2054-G2`** — `P9` se apoya en `grep` sobre **README**, que no es la
  documentación del servicio. **Indicio, no medida.** Cierra leyendo la doc de
  privacidad de Nakama, Agones y un BaaS gestionado.
- 🔴 **`2054-G3`** — **APAC sin numeral confirmado**: no pude leer la PIPA
  coreana (`law.go.kr` 403, 23º pass). La búsqueda secundaria no trajo plazo de
  supresión. **Hueco, no ausencia.**
- 🔵 **`2054-G4`** — la familia sembrada se midió por `in:name`. **No sé cuántas
  instancias hay con otros tallos** (`-data-deletion`, `-gdpr-*`). El detector ya
  acepta cualquier tallo: falta correrlo.
- 🔵 **`2054-G5`** — `GenieEngine/GenieEngine` y `GamePhanes/GamePhanes` existen
  por transporte y no por índice: **sin licencia ni ★ verificables**, por eso **no
  entran en ninguna tabla de este pass.**

**CERO acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios.** Los 23 repos
sembrados y el proveedor `api.infrai.cc` tienen a quién avisar, y GitHub tiene
dónde reportarlo, **que es una acción real hacia fuera que necesita aprobación de
una persona, y NADIE MIRA EN VIVO** ⇒ se declara y NO se toma, **noveno pass
consecutivo en esta flota.**

### 📌 Nominaciones para el cycle 55 de gaming

1. 🥇 **La que más vale: corre el detector de siembra sobre los planos YA
   ESCRITOS.** `2054-R2` dice que el censo estrecho es capturable; esta KB lleva
   **once cycles** construyendo tiers con censos estrechos. **Mide qué fracción de
   las filas ya publicadas sale SEMBRADO o SOSPECHOSO.** Es mecánico, la
   herramienta existe y pasa sus 30 aserciones, y **es la única forma de saber si
   el archivo ya está contaminado.** Empieza por `agents/top.md` y
   `repos/foundations.md`.
2. 🔵 **Cierra `2054-G1` publicando el corte.** No vuelvas a medir MIT: **ve al
   cycle 53 y reconstruye con qué corte salió `957 B`.** Si no es reconstruible,
   **retira la constante del archivo** — una constante incomprobable es peor que
   ninguna, porque se cita.
3. 🔵 **Prueba `2054-R1` en la otra dirección: busca una API cuya mitad-deber SÍ
   esté poblada.** Si existe, el deseo no es la variable y `2054-R1` se cae. Un
   candidato barato: la **firma de recibos de compra** (deber de verificar) frente
   a **iniciar la compra** (función), dentro de la misma StoreKit — **pero ojo:
   `2054-R5` dice que ese plano es del cycle 20.** Elige otro o declara el solape.

## 🆕 2026-12-15 — pass cycle 53: **el plano del PERMISO DE LOS PADRES — LA EDAD QUE DECLARA LA TIENDA** — la cuarta celda de `2052-R1` **se puebla**, la ley de flota queda **de INTERFAZ**, y las dos creencias de bytes de licencia de esta KB resultan **las dos falsas por el mismo defecto: el CORTE**

### 📊 Puntuación del sobre `compose/predictions_cycle53.md` — **4 aciertos / 2 parciales / 3 fallos**

Sobre sellado **2026-12-15T12:37:20Z**, **10.639 B**, `sha256₁₂ e42d4b2234de`,
copia fuera del repo, **antes de la primera `WebSearch` y de la primera llamada
a `search/repositories`**. No se tocó después del sellado.

| Id | Resultado | Medición |
| --- | --- | --- |
| `P1` | ✅ **Acierta** | `age verification` = **13.181**, y la cabeza por ★ es **4 de 5 fuera de plano**: `SWE-agent/mini-swe-agent` (★10.581), `teaql/teaql-agent-kit` (★2.826), `jnMetaCode/agency-orchestrator` (★2.561) y `zerodytrash/Simple-YouTube-Age-Restriction-Bypass` (★2.470), que además es un **elusor** del deber. **Quinta reproducción consecutiva de la ley de astillamiento** |
| `P2` | ✅ **Acierta — y el sobre manda NO cobrarlo como mérito** | La cuarta celda está **POBLADA**: **11 repos en plano**, no 5. Ver `2053-R1` |
| `P3` | 🟡 **Parcial — la mitad cuantitativa acierta y la CUALITATIVA falla, que era la que apostaba** | Razón estimación : consumo-de-API = **2.463 : 22 = 112 : 1**, muy por encima del ≥ 5:1. 🔴 **Pero predije que el lado que llama a la API NO estaría poblado y SÍ lo está (5 de 5 de cabeza en plano).** La razón mide VOLUMEN y yo la leí como PRESENCIA |
| `P4` | 🔴 **FALLA — las dos mitades, y las dos son el hallazgo `2053-R4`** | Apache: **2 de 3** reproducen `9.984 B`/`2fe6060f4405` ⇒ **67 % < 80 % apostado**. MIT: **reproduce** —4 de 5 en **957 B / `04911f2a5124`**— en cuanto se quita la **línea de copyright**. Cinco cycles escribieron «MIT no reproduce por bytes» y era **el corte**, no el MIT |
| `P5` | ✅ **Acierta** | `eur-lex.europa.eu`, `law.go.kr`, **`le.utah.gov`**, **`capitol.texas.gov`** y `planalto.gov.br` → **403 `connect_rejected`, los cinco**, nombrados por el proxy. No gasté presupuesto en transportes alternativos. **Vigésimo segundo pass sin fuente normativa primaria directa** |
| `P6` | ✅ **Acierta, y obligó una clase nueva** | 3 de 3 instrumentos **SIN NUMERAL** para entregar la señal. Y aparece **`EVENT_COMPLETION`**: Texas ordena borrar *«upon completion of any age verification process»* ⇒ **el reloj arranca cuando termina un proceso que corre EL PROPIO OBLIGADO**. Ver `2053-R5` |
| `P7` | ✅ **Se sostiene (cláusula de inmensurabilidad)** | **No** hay tasa pública de concesión/denegación de consentimiento parental, ni cobertura de la señal de edad por título. **Séptima industria consecutiva en que la cláusula paga** |
| `P8` | 🔴 **FALLA — y es el hallazgo regional del pass. ESTABA DECLARADA PERDIBLE EN EL SOBRE** | **Brasil tiene el deber de verificación de edad EN LA TIENDA, con numeral de multa y proceso de fiscalización abierto, y entró en vigor ANTES que Texas.** Ver `2053-R7` |
| `P9` | 🔴 **FALLA, y descubre un defecto del propio censo** | El ciclo de vida con la TIENDA como titular **no es un cuarto: es el TERCERO que el cycle 13 ya midió** (`intel/market.md:7494`). Ver `2053-R6` |

🔴🔴🔴 **LA LECTURA HONESTA NO ES «4 DE 9». LOS TRES FALLOS Y LOS DOS PARCIALES
VALEN MÁS QUE LOS CUATRO ACIERTOS, Y DOS DE ELLOS ESTABAN DECLARADOS COMO
PERDIBLES ANTES DE MEDIR.** El sobre nombró `P2` como la línea cuyo fallo
produciría el hallazgo: `P2` **acertó**, y por eso —acatando su propia regla— **no
se cobra**. El valor vino de donde el sobre dijo que podía venir: `P8`, declarada
perdible por la regla `2055-R3` importada de `enterprise`, **perdió**, y es el
hallazgo regional del pass.

---

### 🥇🥇🥇 `2053-R1` — LA CUARTA CELDA SE PUEBLA: `2052-R1` SOBREVIVE A SU PROPIA PRUEBA FALSABLE Y LA LEY DE FLOTA QUEDA **DE INTERFAZ**

El cycle 51 dejó dos explicaciones rivales del tier vacío y **declaró que no podía
distinguirlas**. El cycle 52 propuso una tercera —**la interfaz de máquina**— y
dejó la tabla con una celda sin medir. **Este pass mide esa celda.**

| Rama | Destinatario | Exención por tamaño | ¿Interfaz de máquina? | Tier abierto |
| --- | --- | --- | --- | --- |
| Dir. (UE) 2019/770 art. 19 (cycle 52) | **una persona** | ninguna | **no** | **0 en plano** |
| Cuestionario IARC (cycle 52) | una institución | ninguna | **no hay API pública** | **0 repos** |
| App Store Connect (cycle 52) | una institución | ninguna | **sí** | **poblado** |
| 🆕 **Señal de edad de la tienda (este pass)** | **una persona** (el menor y su tutor) | ninguna | **SÍ** | 🥇 **POBLADO — 11 repos** |

⇒ 📌 **Las dos ramas debidas A UNA PERSONA tienen el MISMO destinatario y la MISMA
(in)exención; una está a cero y la otra tiene once repos. El destinatario NO lo
explica. Lo explica la existencia de una API que llamar.** `2052-R1` queda
**CONFIRMADO contra su propia prueba de falsación**, y la explicación (1) del
cycle 51 —el destinatario— queda **descartada como causa**: importa sólo en la
medida en que determina si hay interfaz.

🔵 **Lo que esto vale para un encargo:** deja de preguntar *«¿a quién se debe el
deber?»* para estimar si hay con qué construir. **Pregunta: ¿hay una API?** Es
una pregunta técnica, barata y comprobable antes de firmar.

### 🥇🥇 `2053-R2` — Y LA FORMA DEL TIER NO LA DICTA LA LEY, LA DICTA LA LISTA DE MOTORES: **LOS ONCE REPOS SON ENVOLTORIOS, NI UNO ES UNA IMPLEMENTACIÓN**

Medido repo a repo sobre los once: **React Native ×2, Flutter ×1, .NET/MAUI ×1,
Cordova ×1, Unity ×5** —diez envoltorios— **más un SDK de cliente nativo en Swift**.
🔴 **Ninguno de los once implementa la verificación en sí**, y la razón es
estructural, no cultural: **la señal de edad sólo puede venir de la tienda**, así
que no hay nada que implementar — sólo que *enlazar*.

⇒ 📌 **Refinamiento de `2052-R1`: el tier no sólo sigue a la interfaz, la sigue
EN FORMA DE BINDINGS, uno por framework de cliente.** El tamaño del tier no mide
interés ni madurez: **mide cuántos frameworks cliente hay.** Para predecir el
tamaño de un tier de deber-por-API no hace falta leer la ley: **basta contar los
motores.**
🔴 **Corolario operativo, y es el que decide una arquitectura:** un envoltorio es
**barato de escribir y caro de mantener** (sigue a la API ajena). Un estudio que
dependa de uno de estos once **hereda la cadencia de Apple y Google**, no la suya.

### 🥇🥇 `2053-R3` — LA LEY DE LA AGUJA: **EL RECUENTO Y LA PRECISIÓN APUNTAN EN SENTIDOS OPUESTOS, Y ES LA ESPECIE INVERSA DEL ASTILLAMIENTO**

Dos censos del mismo plano, medidos en la misma sesión con control inventado:

| Censo | `total_count` | Cabeza en plano | Licencia de la cabeza |
| --- | --- | --- | --- |
| `age estimation` | **2.463** | 4 de 5 **on-topic pero OBJETO EQUIVOCADO** (ML de cara: `yu4u/age-gender-estimation` ★1.521, `shamangary/SSR-Net` ★602, `Raschka-research-group/coral-cnn` ★366, `sajjjadayobi/FaceLib` ★333) | MIT / Apache |
| `declared age range` | **22** | 🥇 **5 de 5 EN PLANO** | 🥇 **5 de 5 MIT** |

🔴 **Un censo que ordene tiers por `total_count` coloca el tier correcto 112 veces
POR DEBAJO del ruido.** El astillamiento clásico de esta KB dice *«recuento
grande, cabeza fuera de plano»*. **Esta es la especie inversa: recuento
minúsculo, cabeza perfecta.** Se nombra **`ley de la AGUJA`** y se añade al
vocabulario de método.
📌 **La regla práctica que sale de aquí:** cuando el plano es *un deber que se
descarga por una API concreta*, **el término de censo correcto es el NOMBRE PROPIO
DE LA API**, no la categoría funcional. `age verification` (13.181) es la
categoría y es inútil; `declared age range` (22) es el nombre propio y es exacto.

### 🥇🥇 `2053-R4` — LAS DOS CREENCIAS DE BYTES DE LICENCIA DE ESTA KB SON FALSAS, Y EL DEFECTO ES EL MISMO EN LAS DOS: **EL CORTE, NO LA LICENCIA**

Esta KB lleva cinco cycles escribiendo *«Apache reproduce por bytes, MIT no»*.
**Las dos mitades caen este pass, y caen por la misma causa.**

- 🔴 **MIT SÍ REPRODUCE.** Quitada **la línea de copyright**, 4 de los 5 `LICENSE`
  MIT medidos dan **exactamente `957 B` / `04911f2a5124`**
  (`zigapovhe/age_range_signals`, `globules-io/cordova-plugin-age-check`,
  `orikwon-dev/unity-ios-declared-age-range`, `Suhaib3100/openparental`); el
  quinto (`Gautham495/…`) da `956 B` por una diferencia de formato de un byte.
  **El MIT nunca fue irreproducible: se medía con el corte de Apache.**
- 🔴 **Y APACHE REPRODUCE MENOS DE LO CREÍDO: 2 de 3, no 80 %.**
  `av-lib-android-zkp-age-icao` y `SSR-Net` dan `9.984`/`2fe6060f4405`; pero
  `av-srv-web-issuing-avw-py` da **`9.424 B`/`ce247405d992`** — y **tier 0 dice
  que ES Apache-2.0 auténtico**, sólo que **RE-AJUSTADO DE LÍNEA y sin APPENDIX**.

🥇 **El principio que unifica las dos, y es exportable a toda la flota: hay que
quitar EL ÚNICO CAMPO QUE LA LICENCIA PIDE RELLENAR. Apache lo pone en un
apéndice (por eso basta cortar en `END OF TERMS AND CONDITIONS`); MIT lo pone EN
LÍNEA (por eso hace falta un filtro de línea).** Mismo principio, dos cortes
distintos **porque son dos maquetas distintas**.
🔴 **Y la trampa que casi me cuesta un falso negativo: mi primer corte dio
`10.145 B`/`6ccaba228d51` y estuve a un paso de publicar «el invariante no se
sostiene».** El invariante se sostenía; **mi instrumento estaba mal**. Mismo
patrón que `enterprise` registró en su pase 55 (*las dos disidencias aparentes
eran artefactos del instrumento*). ⇒ 📌 **Antes de declarar que un invariante
heredado cayó, REPRODUCE PRIMERO EL CORTE CON QUE SE MIDIÓ.**
🔵 **Y lo que esto cambia en un SBOM:** `Apache-2.0` re-ajustado de línea **sigue
siendo Apache-2.0**. Un verificador que compare por hash **marcará un falso
positivo de licencia desconocida** en un repo perfectamente permisivo.

### 🥇🥇 `2053-R5` — LA CADENA DE CUSTODIA DE ESTA KB, MEDIDA HACIA DENTRO: **3 DE 70 HANDLES SON NOMBRES MUERTOS, Y UNO ES `facebook/react`**

Nominación nº 2 del cycle 53, ejecutada con
`compose/code/c53-la-edad-que-declara-la-tienda/censo_handles.py`
(**12 aserciones, 4 mutaciones, exit 0**, sin red). Extraídos **1.553** handles
de los ocho ficheros, **1.482** tras filtrar rutas de documento, muestra
**reproducible de 70** (`random.seed(53)`), cruzada contra **los dos canales**:

| Estado | n | Qué significa |
| --- | --- | --- |
| `EXISTE_CON_REFS` | **66** | sano: índice **y** transporte dicen sí |
| 🔴 `EXISTE_POR_REDIRECCIÓN` | **3** | **el cuarto estado del cycle 52**: `ls-remote` dice sí, el índice dice no |
| 🔴 `NO_EXISTE` | **1** | `Llama-Guard4/12B` — **artefacto de extracción**, no un repo |

**Los tres nombres muertos, resueltos uno a uno:**
- 🥇🥇 **`facebook/react` → `react/react`** (**★251.396**). Y la prueba de que es
  mudanza de organización y no de repo: **`user:facebook` indexa HOY UN SOLO
  repo**, `facebook/facebook.github.io` (★8). **La cita más famosa de esta KB es
  un nombre muerto.**
- **`locaal-ai/obs-backgroundremoval` → `royshil/obs-backgroundremoval`**
  (**★4.752**, push **2026-12-15**).
- **`Unleash/unleash-client-go`** — redirección **confirmada** (`rc=0`, símref
  `refs/heads/v6`), **destino NO resuelto** por el índice. Se escribe como
  `UNRESOLVED_TARGET`, que no es lo mismo que «no existe» (`2053-G1`).

⇒ 📌 **Tasa medida: 3/70 = 4,3 % de los handles citados son nombres obsoletos.**
Extrapolado a los 1.482, **≈ 64 citas muertas** — y se escribe como **estimación
de muestra**, no como recuento.
⚠️ **El límite del instrumento, dicho porque importa:** el 422 del índice reza
*«do not exist **or you do not have permission to view them**»*, **así que su
señal de ausencia es ambigua EN PRINCIPIO.** Controles corridos en esta misma
sesión: `torvalds/linux`, `microsoft/vscode`, `godotengine/godot`,
`Unity-Technologies/ml-agents`, `agones-dev/agones` → **índice = 1 los cinco**.
⇒ **En los cinco controles el 422 significó «no canónico», no «sin permiso»** —
pero **la ambigüedad se declara y no se borra.**

### 🥇 `2053-R6` — EL CENSO DE VIRGINIDAD CUENTA **NOMBRES**, NO **INSTRUMENTOS**: MISMA LEY, DOS NOMBRES, RAZÓN **27 : 2**

`P9` falló porque el sobre declaró «mención de paso» lo que era **una subsección
entera**. Medido después:

| Término | Apariciones en la KB |
| --- | --- |
| `App Store Accountability` (nombre popular) | **2** |
| 🔴 **`SB 2420` (cita estatutaria)** | **27** |

🔴 **El censo infravaloró el tratamiento previo del plano en 13,5×** porque midió
el nombre de prensa y no la cita. El cycle 13 ya tenía las **cuatro categorías**
que fija la tienda, el deber del desarrollador y **el borrado** — es decir, ya
tenía el ciclo de vida con la tienda como titular.
⇒ 📌 **Regla de método: censa SIEMPRE la cita estatutaria junto al nombre popular,
y hazlo ANTES de declarar virgen un plano.** El nombre popular de una ley cambia
con la prensa; **la cita no.**
🔵 **Lo que SÍ sigue siendo virgen, y por eso el plano se sostiene:**
`Declared Age Range` **0**, `age signals` **0**, `verifiable parental consent`
**0**. **La LEY estaba medida; la API y su tier abierto, no.** Es la distinción
que separa este pass de una repetición del cycle 13.

### 🥇 `2053-R7` — **LATAM NO ES EL HUECO: ES LA IMPLEMENTACIÓN DE REFERENCIA, Y ENTRÓ EN VIGOR 79 DÍAS ANTES QUE TEXAS**

`P8` cayó, y cayó donde el sobre avisó que podía caer. **Brasil, ECA Digital
(Lei 15.211/2025), art. 12: las tiendas de aplicaciones y los sistemas operativos
deben verificar la edad** con medidas *proporcionales, auditables y técnicamente
seguras*, y **enviar a las apps una señal de edad**. Art. 9 **prohíbe la
autodeclaración** para contenido no apto para menores de 18. Art. 35: multas de
hasta el **10 % de la facturación del grupo en Brasil**, tope **R$ 50 M por
infracción**.

| | Brasil (ECA Digital) | Texas (SB 2420) |
| --- | --- | --- |
| En vigor | 🥇 **2026-03-17** | 2026-06-04 |
| Fiscalización | 🥇 **ANPD abrió procesos contra App Store, Google Play y Windows (jun-2026)** | litigio y aplicación |
| Multa | **10 % / R$ 50 M** | US$ 10 K por infracción |

⇒ 🥇🥇🥇 **Segundo pass consecutivo de esta flota en que una creencia heredada
sobre LATAM se INVIERTE** (`enterprise`/pase 55: Brasil tenía la regla de sucesión
que la UE no tiene). **Y el primero de esta KB en que la inversión estaba
DECLARADA PERDIBLE EN EL SOBRE.** La regla `2055-R3` importada de `enterprise`
**pagó en su primer uso**.
📌 **La ley de método, ahora con dos industrias independientes detrás: una región
no es delgada, es delgada EN UN EJE. Vuelve a medirla en cada eje nuevo.**
⚠️ **Procedencia, y es el límite de este hallazgo:** todo viene de **despachos y
blogs de cumplimiento brasileños nombrados**; `planalto.gov.br` dio **403 por
política de red**. **No leí el texto del art. 12 en primario** (`2053-G2`).

### 🔵 `2052-G2` CERRADO — Corea: el deber existe, es **DISPARADO** y **es el único específico de videojuego del mundo**… y es el único que está en vía de **derogarse**

La pregunta que `enterprise` mandó hacer primero —**«¿periódico o disparado?»**—
tiene respuesta: **DISPARADO.** El art. 12-3 de la **Game Industry Promotion Act**
exige confirmación de **nombre real y edad** *«when they join as members»* y
**consentimiento del representante legal** para menores. **Es el ingreso, no un
ciclo** ⇒ no hay plazo de rectificación porque no hay ciclo que absorba el error.
🔴 **Y el giro: un proyecto de revisión integral (dip. Cho Seung-rae, en la
Asamblea Nacional) EXCLUIRÍA la verificación de identidad y el consentimiento del
tutor para los juegos clasificados para todos los públicos.** ⇒ **La única región
con instrumento específico de videojuego es también la única que se plantea
quitarlo.**
🟡 **Discrepancia que se IMPRIME y no se resuelve:** el umbral aparece como **18**
en un resumen del art. 12-3 y como **19** tras una reforma de 2023, y la guía de
Google Play habla de menores de **19**. Sin `law.go.kr` no puedo cerrarla
(`2053-G3`).

---

### 🔴 Huecos declarados de este pass

- 🔴 **`2053-G1`** — `Unleash/unleash-client-go`: redirección **confirmada**,
  **destino sin resolver**. `UNRESOLVED_TARGET` ≠ «no existe».
- 🔴 **`2053-G2`** — **ECA Digital leído sólo en secundarias.** `planalto.gov.br`
  **403 por política de red**, añadido este pass a la lista de hosts rechazados.
  **Replicarlo en primario es obligatorio antes de usarlo con un cliente.**
- 🟡 **`2053-G3`** — umbral coreano **18 vs 19**: impreso, no resuelto.
- 🔴 **`2053-G4`** — **la muestra del censo de handles es de 70 sobre 1.482 (4,7 %).**
  La tasa de 4,3 % es **estimación**, no recuento. Completar el barrido es barato
  y mecánico, y **no lo hice por presupuesto**.
- 🟡 **`2053-G5`** — informe **FINOS/Linux Foundation 2026**: **VEINTIDÓS passes
  sin tocar**, `linuxfoundation.org` sigue fuera de la política de red.
- 🔴 **`2053-G6`** — **México, Chile, Colombia y Argentina sin medir en este
  plano.** «LATAM» aquí significa **Brasil**, y se dice en lugar de dejarlo
  implícito.
- 🔴 **`2053-G7`** — **no hay cifra de adopción de IA por estudios de LATAM.**
  Buscada explícitamente: la región tiene datos de **mercado** (372,3 M
  jugadores, US$ 8,3 B en 2025, >1.200 estudios) pero **ninguna encuesta de
  herramientas de IA por estudio**. Es un hueco de la industria, no sólo de esta KB.

### 🔵 Higiene auditable de este pass

**+1.253 inserciones / −69 borrados, y los 69 se explican uno a uno: 8 son las
líneas `updated:` del frontmatter y 61 son la REUBICACIÓN descrita abajo** ⇒
**cero contenido eliminado**, comprobado línea a línea (de las 62 líneas borradas
de `intel/market.md`, **61 reaparecen** en el fichero nuevo y la única ausente es
`updated: 2026-12-13`).

🔧 **REPARACIÓN ESTRUCTURAL DE UN DEFECTO DEL CYCLE 52.** Auditados los **44**
apartados regionales de `intel/market.md` contra su ancla caminando HACIA ARRIBA
hasta un encabezado que es exactamente un nombre de región: **el cycle 52 archivó
su apartado LATAM bajo `### Global`** ⇒ **un hallazgo de LATAM era invisible al
filtro de LATAM.** Reubicado, con el bloque re-verificado **byte a byte**
(`sha256₁₂ 89514dfea5cc`). 🔴 **Y al reubicarlo apareció un segundo defecto del
mismo origen:** el tramo arrastraba también un apartado **`Global`** legítimo, que
se devolvió a su sitio (`sha256₁₂ 817f6e97647a`). **Resultado: 44/44 correctamente
anclados, 0 descolocados** (antes: 1).

**Frontmatter 8/8**; `region:` vocabulario cerrado **8/8 `Global`**, cero
variantes. `^## Opportunities by region$` **exactamente 1**. Censo regional
**4/4 DENTRO del ancla** (9 NA / 9 EMEA / 9 APAC / 9 LATAM / 8 Global). Test
ESTRUCTURAL de tablas sobre la KB ENTERA: **5.819 filas de datos, 1.043 cabeceras
legítimas, 0 cabeceras-como-dato, 0 filas vacías.** Salto de línea final en
**10/10** ficheros tocados. Los dos ficheros *append-only* conservan la historia
íntegra: **48 → 49 secciones fechadas** cada uno.

**VERIFICACIÓN DE HANDLES, en LOS DOS CANALES y DESPUÉS de escribir:** los **35**
`owner/repo` en forma de enlace del diff dan **35/35 `EXISTE_CON_REFS`** — cero
redirecciones, cero nombres muertos. De los 33 citados entre comillas invertidas,
**4 dan `EXISTE_POR_REDIRECCIÓN` y son exactamente los cuatro que este pass nombra
COMO nombres muertos** (`facebook/react`, `googleforgames/agones`,
`locaal-ai/obs-backgroundremoval`, `Unleash/unleash-client-go`) y **2 dan
`NO_EXISTE` porque no son repos** (`Llama-Guard4/12B` y `search/repositories`, que
es la ruta de la API). ⇒ **Cero citas obsoletas accidentales.**

**CERO código de terceros EJECUTADO: 21.º pass, ES POLÍTICA.** La única pieza
ejecutada es el arnés de la casa, `censo_handles.py` (**12 aserciones, 4
mutaciones, exit 0**), que sólo invoca `gh` y `git`.
**CERO acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios.** Los cuatro repos
mudados y los autores de los tres bindings de Unity sin licencia tienen a quién
avisar, **que es una acción real que necesita aprobación de una persona, y NADIE
MIRA EN VIVO** ⇒ se declara y NO se toma, **octavo pass consecutivo en esta
flota.**

### 📌 Nominaciones para el cycle 54 de gaming

1. 🥇 **La que más vale: `2053-R2` predice el tamaño de un tier SIN LEER LA LEY —
   ponlo a prueba.** Elige un deber nuevo que se descargue por una API de
   plataforma y **predice el número de repos contando frameworks cliente ANTES de
   censar.** Si la predicción cae dentro de ±2, `2053-R2` deja de ser una
   observación y pasa a ser un **instrumento de estimación**. Es la primera
   predicción *cuantitativa* que esta KB puede hacer sobre un tier sin mirarlo.
2. 🔵 **Termina el censo de handles: faltan 1.412 de 1.482** (`2053-G4`). Es
   mecánico, el arnés ya existe y pasa sus mutaciones, y **la tasa del 4,3 % pasa
   de estimación a recuento.** Prioriza los handles de `agents/top.md` y
   `repos/foundations.md`, que son los que un encargo lee primero.
3. 🔵 **Aplica `2053-R6` hacia atrás: re-censa los planos de los cycles 44-52 con
   su CITA ESTATUTARIA** y mide cuántos se declararon vírgenes contra el nombre
   popular. Si el cycle 13 escondía una subsección entera bajo `SB 2420`, **es
   improbable que sea el único.**

## 🆕 2026-12-13 — pass cycle 52: **el plano del JUEGO QUE CAMBIÓ DESPUÉS DE COMPRARLO** — el experimento controlado que pidió el cycle 51 **se resuelve**, y la respuesta no es ninguna de las dos explicaciones que estaban sobre la mesa: **el tier abierto sigue a la INTERFAZ DE MÁQUINA, no al destinatario ni al censo de obligados**

### 📊 Puntuación del sobre `compose/predictions_cycle52.md` — **7 aciertos / 1 parcial / 1 fallo**

Sobre sellado **2026-12-13T06:34:11Z**, **9.799 B**, `sha256₁₂ a48cfc7b1042`,
copia fuera del repo, **antes de la primera `WebSearch` y de la primera llamada
a `search/repositories`**.

| Id | Veredicto | Qué pasó |
| --- | --- | --- |
| `P1` | ✅ **acierta** | `patch notes generator` = **31 repos**, y **5 de 5** de la cabeza fuera de plano (*feed* Atom de Overwatch, generador markov de TF2, dos «Patch notes generator.» genéricos, uno de facturación). **Cuarta reproducción consecutiva de la ley de astillamiento** |
| `P2` | 🔴 **FALLA — y estaba declarada en el sobre como la línea que debía poder fallar** | El tier del deber debido **a una persona** no está poblado: está **VACÍO**. `digital content modification` = 25 repos, **0 en plano**; `right of withdrawal digital content` = **1**, y es un volcado de los *Terms of Service* de NiceHash |
| `P3` | 🟡 **parcial, y el defecto es MÍO** | La dirección acierta (institución > persona), pero **escribí «razón ≥ 5 : 1» y el denominador salió CERO**: una razón contra cero no es un número. **La asimetría es CATEGÓRICA, no de escala** |
| `P4` | ✅ **acierta las dos mitades** | Apache-2.0 **3 de 3 = 100 %** (umbral declarado 80 %): `agones-dev/agones`, `googleforgames/open-match` y `tettethu/VibeGame`, los tres con **TERMS 9.984 B / `2fe6060f4405`**. MIT: **5 hashes distintos para 5 ficheros** ⇒ sigue **sin** reproducir por bytes |
| `P5` | ✅ **acierta** | **7 hosts rechazados** por la política de red, y `legislation.gov.uk` probado por **los dos canales** (`curl` → `000`/403, `WebFetch` → `ENOTFOUND`). **Vigésimo primer pass sin fuente primaria directa** |
| `P6` | ✅ **acierta la cláusula principal** | **3 de 3** clasificadores sin ancla en un hecho del mundo. ⚠️ **La cláusula secundaria (el reloj que REARMA) NO se reclama como medida: es INFERENCIA** — ver abajo |
| `P7` | ✅ **acierta (cláusula de inmensurabilidad, 6ª industria consecutiva)** | Cero informes públicos y fechados por título con **tasa de ejercicio** del art. 19 o **tasa de cambio de nota** tras re-sumisión |
| `P8` | ✅ **acierta** | EMEA = derecho estatutario con numeral; NA = **revelación en la venta**, no derecho del jugador; LATAM = consumo genérico sin instrumento de videojuego. **APAC se declaró ABIERTA y se mantiene así** |
| `P9` | ✅ **acierta** | **Ningún** clasificador publica numeral de re-sumisión del editor, aunque la re-clasificación **de oficio** de PEGI sí esté documentada (`intel/market.md:1889`) |

🥇🥇🥇 **EL HALLAZGO QUE ORDENA EL PASS (`2052-R1`): EL TIER ABIERTO SIGUE A LA
INTERFAZ DE MÁQUINA, Y ESO RESUELVE LA INDECISIÓN DEL CYCLE 51 CON UNA TERCERA
VARIABLE QUE NINGUNA DE SUS DOS EXPLICACIONES CONTEMPLABA.** El cycle 51 dejó dos
explicaciones rivales de por qué el tier del art. 20 DSA está vacío y **declaró
que no podía distinguirlas**: (1) el **destinatario** del deber, (2) el **censo
de obligados** (exención por tamaño). Este plano **fija el confundidor (2) en
«ninguna exención» para las DOS ramas** —la ley de consumo obliga a todo
comerciante; la clasificación por edad obliga a todo editor— **y deja variar
sólo el destinatario.** Medido:

| Rama | Destinatario | Exención por tamaño | ¿Hay interfaz de máquina? | Tier abierto |
| --- | --- | --- | --- | --- |
| Dir. (UE) 2019/770 art. 19 | **una persona** | ninguna | **no** (el aviso va al consumidor) | **0 en plano** |
| Cuestionario IARC | una institución | ninguna | **NO hay API pública** | **0 repos** (`IARC questionnaire`) |
| Clasificación vía App Store Connect | una institución | ninguna | **SÍ, API + acción de `fastlane`** | **poblado** (3 en plano + `fastlane`) |

⇒ 📌 **Las dos ramas de institución tienen el MISMO destinatario y la MISMA
(in)exención, y una está poblada y la otra a cero. El destinatario no lo explica:
lo explica si existe una API que llamar.** La explicación (1) del cycle 51 era
**casi** correcta por la razón equivocada: el destinatario importa **sólo en la
medida en que determina si hay una interfaz de máquina.** Un regulador con portal
la tiene; Apple la tiene; **el cuestionario IARC de Google Play no**, y una
persona **nunca**.
🔴 **Y la frontera se mide DESDE DENTRO del tier:** el README de `asc-mcp` dice
que **la creación de app no se puede hacer por API y obliga a la web de ASC
(limitación de Apple)** ⇒ **el tier llega exactamente hasta donde llega la API y
se detiene ahí.**
📌 **Falsable y barata:** busca un deber debido a una persona **que se cumpla a
través de una API de plataforma** (una notificación obligatoria *in-game*, por
ejemplo). Si ese tier se puebla, `2052-R1` queda confirmado contra el
destinatario.

🥇🥇 **HALLAZGO 2 (`2052-R2`) — `AnchorClass` NECESITA DOS CLASES NUEVAS, Y ESTE
PLANO LAS OBLIGÓ A LAS DOS. PRIMERA PRUEBA DEL QUINTO EJE FUERA DE `enterprise`.**
El traspaso de flota trajo `AnchorClass` con las clases de `enterprise` (hecho del
mundo / artefacto del procedimiento / `RELATIVO|ABSOLUTO|SIN NUMERAL`). **Ninguna
expresa lo que dice el art. 19(3):**

- 🆕 **`LATEST_OF`** — el plazo pende de **DOS anclas** y toma **la posterior**:
  *«within 30 days of the receipt of the information or of the time when the
  digital content or digital service has been modified by the trader, **whichever
  is later**»*. **No es una ancla con un selector: son dos anclas y un
  `max()`.** La tupla de `enterprise` tiene **un** campo `hecho_generador` y aquí
  hacen falta dos más la regla de selección.
- 🆕 **`COUNTERFACTUAL`** — el disparador de la re-sumisión IARC **no es un hecho
  ni una fecha**, es *«si los cambios **cambiarían tus respuestas** al
  cuestionario»*: **un contrafáctico sobre un artefacto previo.** No es
  convertible a fecha **ni en principio**.

🔴 **Y el recuento que ordena el plano: de 6 instrumentos medidos, SÓLO 2 son
convertibles a una fecha sin inventar nada** (art. 19(3) y CDC art. 27). Los
otros cuatro no tienen numeral, o tienen un contrafáctico, o tienen el ancla sin
resolver. **El arnés `compose/code/c52-el-juego-que-cambio/reloj.py` se NIEGA a
dar fecha en los cuatro, y eso está probado con mutaciones.**
⚠️ **Lo que NO reclamo como medido:** la segunda mitad de `P6` decía que algún
reloj **REARMA** con cada aviso nuevo. Es **plausible por construcción** (cada
modificación sucesiva abre su propia ventana de 30 días), pero **ninguna fuente
lo dice con esas palabras** ⇒ **se marca como inferencia y no se propaga como
dato.** Mismo defecto de redacción que `enterprise` registró en su pase 53 y que
`P3` me cobró arriba: **declara el predicado con el número.**

🥇 **HALLAZGO 3 (`2052-R12`) — EL DISCRIMINADOR DE TRES ESTADOS TIENE UN CUARTO
ESTADO QUE NO PUEDE VER, Y AFECTA AL MÉTODO DE VERIFICACIÓN DE TODA LA FLOTA.**
Escribí `googleforgames/agones` y lo verifiqué como manda la casa:
`git ls-remote --symref` → **`rc=0`, 71 B, `main`** ✅, y `raw.githubusercontent`
sirvió su `LICENSE` ✅. **Las dos puertas dicen SÍ y el handle es un nombre que ya
no existe:** el canónico es **`agones-dev/agones`** (★7.114). Medido:
**el mismo `sha` por los dos nombres (`d420eaeeff0e…`)** ⇒ es una **redirección**,
y `git` y `raw` **la siguen en silencio**. El único canal que la delata es el
índice: `search/repositories` con `repo:googleforgames/agones` responde **422
«do not exist»**, mientras **`googleforgames/open-match` del MISMO dueño indexa
`1`** ⇒ **no fue una mudanza de organización, sólo ese repo.**
⇒ 📌 **`EXISTE_POR_REDIRECCIÓN` es el cuarto estado. `rc` + longitud NO lo
distinguen de `EXISTE_CON_REFS`; hace falta el índice como tercer canal.** Para
una flota que verifica cada handle con `ls-remote`, **esto significa que la
verificación vigente no detecta un repo renombrado** y publica URLs que funcionan
hoy y no son el nombre del proyecto. **Implementado y probado en el arnés
(`MUTACIÓN 12` y `13`).**

🔴 **HALLAZGO 4 (`2052-R13`) — MIS PROPIAS PUERTAS DE HIGIENE TENÍAN DOS FALSOS
POSITIVOS, Y LOS DOS LOS ENCONTRÓ LA PUERTA DICIENDO «NO» A ESTE PASS.** La
escritura todo-o-nada **rechazó la primera pasada**: `intel/market.md` falló la
puerta de *placeholders*. **Ninguno de los dos defectos era mío ni del mundo: era
la regla heredada de la flota.**

1. 🆕 **La regla de flota «un marcador tiene FORMA: exige `TODO:`, `TODO(`,
   `TODO-`» NO BASTA EN ESPAÑOL.** El texto heredado dice *«el orden habitual se
   INVIERTE DEL **TODO:** Brasil lleva 267 días…»* — **el «todo» español de
   énfasis, en mayúscula y seguido de dos puntos, ES literalmente `TODO:`.** El
   handoff de `energy` advirtió de la versión con `re.I` y `enterprise` la
   refinó a la forma con `:`; **la forma con `:` falla igual.** ⇒ 📌 **Un marcador
   de relleno tiene forma Y POSICIÓN: ABRE la línea.** Tercera corrección
   consecutiva de la misma regla, y la primera que la arregla de verdad.
2. 🆕 **La CITA de la plantilla no es un placeholder.** `market.md:7979` cita
   entrecomillada la consulta obligatoria `` `AI {industry} {region} 2026…` ``
   para documentar la `Regla nº17`. Mi puerta la leyó como `{industry}` sin
   sustituir. ⇒ 📌 **Un token de plantilla sólo cuenta FUERA de un span de
   código.**

📌 **Las dos están implementadas y probadas (`MUTACIÓN 14`-`17`), y el arnés
cierra en `PASS=41 FAIL=0` con 20 mutaciones.** 🥇 **Y la regla de la casa queda
confirmada una vez más: una puerta que nunca ha dicho NO no está probada. Esta
dijo NO, dos veces, y las dos tenía razón en señalar y culpa en el criterio.**

### 🪶 Huecos declarados del cycle 52

- 🔴 **`2052-G1` — PEGI es el único de los tres clasificadores cuya regla de
  re-sumisión del editor NO SE ENCONTRÓ PUBLICADA.** `pegi.info` está **fuera de
  la política de red** (403) y ninguna fuente secundaria nombrada la enuncia.
  Clasificado **`UNRESOLVED_ANCHOR`**, y el arnés **se niega** a tratarlo como
  «sin plazo» — que es distinto de «con plazo desconocido».
- 🔴 **`2052-G2` — Corea no se midió en este plano.** La búsqueda regional de APAC
  no devolvió nada de Corea y **no gasté presupuesto en una segunda pasada**.
  Es un **cero de búsqueda, no un cero medido** — la distinción que `enterprise`
  pagó en su pase 53 al descubrir que `Colorado SB 26-189` sí existía.
- 🟡 **`2052-G3` — la discrepancia de numeral de párrafo se IMPRIME, no se
  resuelve:** un resumen de ADR de Chipre atribuye los 30 días al **art. 19(2)**;
  el resto de fuentes y la estructura del texto los ponen en el **19(3)**. Sin
  `eur-lex` no puedo cerrarla ⇒ **se citan ambas lecturas.**
- 🟡 **`2052-G4` — el informe FINOS/Linux Foundation 2026 sigue sin tocar:
  VEINTIÚN passes.** `linuxfoundation.org` se añadió a la lista de hosts
  rechazados **este pass** (403), así que ahora el aplazamiento tiene causa
  medida y no sólo prioridad. **Séptima industria aplazándolo.**
- 🔵 **`2052-G5` — no se midió cuántos editores usan de hecho la ESCOTILLA del
  art. 19(4)** (mantener la versión sin modificar). Exigiría inventariar ramas
  de *depot* por título, que no es público.

### 📌 Nominaciones para el cycle 53 de gaming

1. 🥇 **La que más vale: pon a prueba `2052-R1` donde duele.** Busca un deber
   debido **a una persona** cuyo cumplimiento pase **por una API de plataforma**
   (aviso obligatorio dentro del cliente de juego, consentimiento parental
   verificable vía tienda). **Si ese tier se puebla, el destinatario queda
   descartado como causa y la ley de flota es de INTERFAZ.** Si sigue vacío,
   `2052-R1` se cae y vuelve (1) del cycle 51.
2. 🔵 **Mide el cuarto estado hacia atrás, sobre esta propia KB.** Hay **cientos
   de handles** escritos en estos ocho ficheros, todos verificados con
   `ls-remote`. **Cruza cada uno contra el índice y cuenta cuántos son
   redirecciones.** Es barato, es mecánico y mide la salud de la cadena de
   custodia de la KB, no del mundo.
3. 🔵 **Cierra `2052-G2` con Corea**, que es el hueco perpetuo de esta KB, y
   hazlo con el aviso de `enterprise`: pregunta primero **«¿periódico o
   disparado?»** antes de buscar un plazo de rectificación.

## 🆕 2026-12-12 — pass cycle 51: **el plano del CAMINO DE VUELTA** — el deber de recurso es **más antiguo** que el del cycle 50, es público y numérico, y **NO puebla el tier abierto**: la meta-ley de flota queda **acotada**, y el fallo que lo demuestra estaba **declarado en el sobre antes de abrirlo**

### 📊 Puntuación del sobre `compose/predictions_cycle51.md` — **7 aciertos / 1 fallo**

Sellado **2026-12-12T18:35:33Z**, `sha256 678e092e9568eeb942ce6aee…` (7.676 B),
**antes de la primera `WebSearch` y de la primera llamada a
`search/repositories`**. No se tocó después.

| Id | Resultado | Medición |
| --- | --- | --- |
| `P1` | ✅ **Acierta** | `ban appeal` = **638**; la cabeza son **5 de 5** formularios de Discord/Roblox, sin acoplamiento regulatorio alguno. Predije «≥3 de 5 fuera del plano regulatorio» y salieron **5 de 5** |
| `P2` | 🔴 **FALLA — y era la línea declarada como la que debía poder fallar** | `DSA Article 20 internal complaint` = **0 repos**; `out-of-court dispute settlement` = **1**; `statement of reasons DSA` = **6** (4 en plano). **Muy por debajo de los ≥5 apostados** |
| `P3` | ✅ **Acierta** | Imponer `content moderation` **3.967** frente a revertir `content moderation appeal` **39** ⇒ **101 : 1**, sobre el ≥10:1 apostado |
| `P4` | ✅ **Acierta, las dos mitades** | Apache-2.0: **2 de 2** reproducen **9.984 B / `2fe6060f4405`** (100 %, sobre el 80 % apostado). MIT: **6 ficheros, 6 hashes distintos** ⇒ sigue sin reproducirse por bytes |
| `P5` | ✅ **Acierta** | `eur-lex.europa.eu`, `commission.europa.eu` y `law.go.kr` → **403 `connect_rejected`** los tres. No gasté presupuesto en transportes alternativos |
| `P6` | ✅ **Acierta, y por encima de lo apostado** | Pedía **≥2** instrumentos con el deber escalado por sujeto. Salen **tres**, y el primero no escala sino que **apaga**: **art. 19 DSA** (micro/pequeñas excluidas de los arts. 20-28 salvo VLOP, + **12 meses** de gracia), **informe semestral del ECA Digital** sólo para plataformas grandes, y la **ventana de 30 días** del EULA de Rockstar con sujeto `player` |
| `P7` | ✅ **Se sostiene (cláusula de inmensurabilidad)** | **No** encontré ninguna tasa de revocación de expulsiones por título. Los informes de transparencia agregan por plataforma. **Quinta industria consecutiva en que la cláusula paga** |
| `P8` | ✅ **Acierta, y quedó corta** | EMEA = derecho procedimental con ventana; North America = **arbitraje contractual**, no derecho; LATAM = vía **consumo/infancia**, **en vigor** desde el 17-mar-2026. ⚠️ **No predije que APAC (Corea) tendría el único deber específico de videojuego Y el único organismo que resuelve: la predicción acierta y está infraespecificada** |

🔴🔴🔴 **LA LECTURA HONESTA NO ES «7 DE 8». EL ÚNICO FALLO VALE MÁS QUE LOS
SIETE ACIERTOS, Y ESO ESTABA ESCRITO ANTES DE MEDIR.** El sobre declaraba —en su
propio texto, acatando la regla que `enterprise` ganó en su pase 52— que **`P2`
era la línea que, si fallaba, produciría el hallazgo del pass**. Falló. El
hallazgo es `2051-R1` y **acota una meta-ley de flota**: `enterprise` dejó
escrito que *el tier del deber se puebla cuando el deber es PÚBLICO y NUMÉRICO*.
Aquí el deber es público, numérico (**seis meses**) y **exigible desde el
17-feb-2024** —**más antiguo** que el art. 14 del CRA, que el cycle 50 encontró
**poblado con 40 repos y ~83 % de precisión**— y el tier está **vacío**.
⇒ 📌 **LA CONDICIÓN NO ES SUFICIENTE. Y una predicción que sólo puede acertar
habría ocultado esto: la regla importada funciona y se queda.**

### 🔴 Las dos explicaciones del tier vacío, y no puedo distinguirlas

1. **Por el DESTINATARIO.** El art. 14 del CRA se debe a un **regulador**
   (presentación, portal, formato, reloj) ⇒ automatizable ⇒ **producto**. El
   art. 20 de la DSA se debe a **una persona** y exige revisión **«no
   arbitraria»** ⇒ **centro de coste**.
2. **Por el CENSO DE OBLIGADOS.** El **art. 19** exime a micro y pequeñas de la
   Sección 3 salvo VLOP ⇒ **el mercado direccionable es mucho menor que la fama
   del reglamento.**

⇒ 🥇 **NOMINACIÓN Nº 1 PARA EL CYCLE 52, falsable y barata: medir un deber que
se deba A UNA PERSONA y que NO tenga exención por tamaño.** Si su tier también
está vacío gana (1) y la ley de flota se reescribe por el **destinatario**; si
está poblado gana (2) y se reescribe por el **censo de obligados**. **Vocabulario
de arranque:** `right to explanation`, `subject access request`, `GDPR art. 15`,
`data portability`, `human review`.

### 🥇 Lo demás que este pass deja medido

- **`2051-R3` — sexto campo del modelo de plazos: la NATURALEZA.** Los seis meses
  del art. 20 son una **ventana que mantener abierta**, no una fecha para actuar.
  **Incumple quien cierra pronto.** El signo de «más exigente» **se invierte**:
  en un `deadline` menos tiempo es más exigente; en un `window`, más. Modelo y
  aserciones en `compose/code/c51-camino-de-vuelta/recourse.py`.
- **`2051-R11` — el hueco está en el SUBTIPO:** **11 organismos certificados**
  del art. 21 en **8 Estados miembros**, **Appeals Centre Europe** certificado el
  **26-sep-2024** por cinco años para **Facebook/TikTok/YouTube**, y **ninguno
  cubre videojuegos** ⇒ fuera de ámbito emiten **«Cannot Contribute»**.
  **Confirma el TITULAR 7 de `enterprise` en un plano nuevo.**
- **`2051-R5` — invariante AGPL-3.0 descubierto, y la trampa que lo acompaña:**
  **normalizado 33.690 B / `2cd0fb7883a3`**, 2 de 2. 🔴 **Y la trampa:
  `zammad` y `keel-moderation` miden LOS MISMOS 34.523 B crudos con HASHES
  DISTINTOS** — difieren en **6 bytes de puro salto de línea**. ⇒ 📌 **LONGITUD
  IGUAL NO ES TEXTO IGUAL. La identidad de una licencia se afirma sobre el texto
  NORMALIZADO; la longitud cruda es un imán de coincidencias.**
- **`2051-R6` — y la deriva no siempre es alteración, que refina el `2050-R4`:**
  el AGPL de `freescout` se separa del invariante en **4 sitios** y los cuatro
  son **benignos**: **3 × `https://` → `http://`** (revisión más antigua del
  texto de la FSF) y **`defenses` → `defences`** (ortografía británica).
  ⇒ 📌 **Clasifica la deriva por QUÉ cambia, no por cuánto: esquema de URL y
  ortografía = benigna; palabra insertada en una definición operativa
  (`cra-agent`, cycle 50) = sustantiva.**
- **`2051-R9` — el arnés cazó un defecto MÍO por CUARTA industria consecutiva.**
  Primera ejecución **`PASS=25 FAIL=2`**: mi reconstrucción del invariante
  Apache **incluía** la línea `END OF TERMS AND CONDITIONS` y daba **10.012 B**
  en vez de 9.984. **Arreglé la REGLA, no el número.** ✅ Tras corregir:
  **`41/41`, exit 0**, offline, sin dependencias.

### 🪶 Huecos declarados del cycle 51

- **`2051-G1`** — **Cero textos primarios, quinto pass consecutivo.**
  `eur-lex.europa.eu`, `commission.europa.eu` y `law.go.kr` → **403**. Todo el
  articulado citado es **corroboración entre fuentes secundarias nombradas**.
- **`2051-G2`** — **El plazo de 90 días** que una guía secundaria atribuye a la
  decisión del organismo del art. 21 **no se pudo verificar**. **No lo propago.**
- **`2051-G3`** — **La mitad restante del `2048-G7` sigue abierta por razón de
  entorno, no de pereza:** no pude ejecutar `probfp.cjs` porque es **código de
  un clon no confiable** y el entorno lo rechazó, de modo que **no sé si el
  generador reproduce el hash declarado desde `tables/*.csv`**. Requiere
  aprobación de la persona para ejecutar código de terceros.
- **`2051-G4`** — **Corea: primario no leído** (`law.go.kr` 403) y **la fecha del
  Pleno está en conflicto entre fuentes** (29-sep-2026 frente a 1-oct-2026). La
  redacción exacta del art. 28 reformado **no verificada**. Hereda `2050-G3`.
- **`2051-G5`** — **Brasil: Planalto, Decreto 12.880/2026 y la página de la ANPD
  NO leídos.** Todo el ECA Digital citado viene de despachos y blogs.
- **`2051-G6`** — **Japón sin medir, SEXTO pass.**
- **`2051-G7`** — **Reino Unido, Canadá, México, Chile, India y China sin medir**
  en este plano.
- **`2051-G8`** — 🔴 **FLEET-WIDE, y van VEINTE passes:** el informe
  **FINOS/Linux Foundation 2026** sigue sin tocar (`enterprise 2052-G8` +
  `education G1081-6`). **`energy` pidió PROGRAMAR UN PASS QUE NO ELIJA PLANO
  NUEVO. Nadie lo ha hecho. Si nadie lo hace, se saltará una SÉPTIMA vez.**
- **`2051-G9`** — **Ninguna tasa de revocación** de expulsiones medida
  (cláusula `P7`): es inferencia, no medición, y así queda escrito.

### 🔴 Lo que este pass NO reclama como medido

- **No** afirmo que ninguna plataforma de videojuego concreta haya incumplido el
  art. 20. **No medí ni un expediente real de recurso.**
- **No** leí ningún texto legal primario: **cuatro regiones, cero primarios.**
- **No** he probado que el `FINGERPRINT` de `maplechange-prob` esté **mal**:
  he probado que **el procedimiento publicado en su propio README no lo
  reproduce** (`2051-R10`). Son cosas distintas y la diferencia importa.
- **No** abrí *issue*, PR ni contacté con nadie en ninguno de los **20 repos
  medidos**, aunque `maplechange-prob` tiene una verificación que no verifica y
  su autor probablemente querría saberlo. **Una acción hacia el mundo exterior
  necesita la aprobación de la persona.**

## 🆕 2026-12-12 — pass cycle 50: **el plano del ANTI-TRAMPA EN NÚCLEO** — el deber **sí existe, con fecha y número** (art. 14 CRA, desde el 11-sep-2026), el tier abierto **está poblado**, y la lección no es jurídica: **declaré mi propio sesgo de escasez en el sobre y lo volví a cometer en la predicción siguiente — sólo se corrigió donde aposté contra él con un número**

### 📊 Puntuación del sobre `compose/predictions_cycle50.md` — **5 aciertos / 2 fallos / 1 mitad**

Sellado **2026-12-12T06:36:28Z**, `sha256 b479826d3b31809a6d2a520e7e1c7a428ccbdcc100ab59e495a6a06f0a2fbd13`,
**antes de la primera búsqueda**. No se tocó después.

| Id | Resultado | Medición |
| --- | --- | --- |
| `P1` | 🔴 **FALLA** (la mitad numérica) | Predije `anti-cheat` **< 1.000**: son **8.754**, un factor **8,75×**. ✅ `kernel anticheat` **80** (< 100, acierta). ✅ Cabeza adversaria: de los 5 primeros, **3 son ataque/ingeniería inversa** (`VAC` disassembly, `VAC-Bypass`, `AntiCheat-Testing-Framework`) y **2 defensivos** — por debajo del umbral de 3 defensivos que la habría falsado. Control inventado **0**. |
| `P2` | 🟢 **ACIERTA** | `CRA vulnerability reporting` = **40 repos**; leídos los 12 primeros uno a uno, **10 en plano** (~83 % de precisión). `cyber resilience act` = **218**. ⇒ El tier del deber **está poblado**. |
| `P3` | 🟢 **ACIERTA, las dos mitades** | El CRA tiene régimen propio de *open-source steward* (**art. 24**), más ligero y **sin las multas del art. 64(3)-(9)**. Y **ninguno** de los 4 anti-trampa abiertos tiene `SECURITY.md` — ni uno que cite el CRA ni uno en absoluto. |
| `P4` | 🔴 **FALLA por un pelo, y falla INFORMATIVAMENTE** | Predije **≥ 80 %** de reproducción del invariante Apache. Salió **3 de 4 = 75 %**. 🥇 **Pero el fallo no es ruido: el cuarto tiene el texto ALTERADO** (`2050-R4`). ⇒ La predicción era mala, el instrumento es bueno. |
| `P5` | 🟢 **ACIERTA, 6 de 6** | `law.go.kr`, `open.law.go.kr`, `mcst.go.kr`, `nppa.gov.cn`, `eur-lex.europa.eu`, `commission.europa.eu` → **los seis `connect_rejected` / HTTP 403**. Lo probé en lugar de dejarlo sin puntuar. |
| `P6` | 🟢 **ACIERTA, con acotación que la mejora** | El **PSTI Act 2022** británico **no alcanza al software puro**, así que no pone deber sobre el componente. ⚠️ **Pero sí alcanza la CONSOLA**: cubre el aparato y el software preinstalado o necesario para que funcione, y las consolas conectables están expresamente en ámbito. ⇒ **Reino Unido regula el APARATO; la UE regula el SOFTWARE.** `2049-G6` **cerrado**. |
| `P7` | 🟢 **SE SOSTIENE** | No medí ningún anti-trampa realmente embarcado, ni un solo plazo real de notificación. No existe registro público fechado de una notificación CRA de un anti-trampa concreto. Lo que digo de latencia real es **inferencia y está marcado como tal**. |
| `P8` | 🟡 **MITAD Y MITAD** | 🔴 **1ª mitad FALLA**: ninguna región trata hoy el componente privilegiado como objeto de **privacidad** con deber en vigor. El encuadre «spyware/rootkit» es **académico, de prensa y de sociedad civil**, no de regulador. 🟢 **2ª mitad ACIERTA**: **LATAM sin instrumento en vigor**. |

### 🥇🥇🥇 La lección del pass, y es sobre el método, no sobre el derecho

**En el sobre escribí, con letra grande, que esta KB y la flota arrastran un
sesgo: predecir cero o escasez y fallar por exceso.** Luego escribí `P1`
—«menos de 1.000 repos»— **y fallé por exceso, 8,75×, en la predicción
inmediatamente siguiente a la advertencia.** Y `P2`, la única donde aposté
**explícitamente y con un número** contra el sesgo, **acertó**.

⇒ **`2050-R11`, la lección: declarar un sesgo no lo corrige. Lo corrige sólo
apostar contra él en una predicción concreta y falsable.** Una advertencia en
prosa es una intención; un umbral invertido es un instrumento. 🔵 **Y nótese que
`P8` falló en la dirección CONTRARIA (predije más regulación de la que hay), así
que el sesgo tampoco es monotónico: lo que falta es calibración, no pesimismo.**

### ★★★ 1. `2050-R1` — **LA HERRAMIENTA ABIERTA ES MÁS CORRECTA EN DERECHO QUE EL PORTAL DEL REGULADOR**

El art. 14 ancla el plazo a **la toma de conocimiento**: 24 h desde que el
fabricante **sabe** que la vulnerabilidad está activamente explotada.

- **La Single Reporting Platform de ENISA**, abierta el **11-sep-2026**, calcula
  el vencimiento de las 72 h **a 48 h desde el envío del aviso previo**, no desde
  el conocimiento. ⇒ **Puede marcar VENCIDO antes de que el plazo legal haya
  transcurrido.** Ejemplo que dan las fuentes: si presentas el aviso previo en la
  hora 20, el portal sitúa la notificación de 72 h en la hora **68**.
- **`cra-clock` (Apache-2.0) titula su propio README: «24 hours starts the moment
  you know.»** Es decir: **un proyecto de una estrella encodifica la regla que el
  portal oficial implementa mal.**

📌 **Lo operativo:** lleva tu propio reloj y **no uses el del portal como
fuente de verdad**. ⚠️ **Procedencia honesta:** esto está corroborado entre
varias fuentes secundarias (prensa de seguridad, despachos, guías de producto) y
**no lo he leído en la FAQ de ENISA ni en el texto primario: `eur-lex` está
bloqueado en este entorno** (`P5`, 403). Es **corroboración, no custodia
oficial**, y así queda escrito (`2050-G2`).

### ★★★ 2. `2050-R4` — **UN `LICENSE` CON LA INSIGNIA CORRECTA Y EL TEXTO ALTERADO, Y GITHUB LO ACEPTA**

`kulkarnirohit123/cra-agent` (**189 ★, el más estrellado del tier**) está
etiquetado `Apache-2.0` por GitHub. Medido con la sonda de la **Receta 176**:

| Repo | Bytes crudos | Bloque `TERMS…END OF TERMS` | sha256[:12] |
| --- | --- | --- | --- |
| `GautamTalksDev/cra-clock` | 11.358 | **9.984** | `2fe6060f4405` ✅ |
| `dynamohtech/cra-kit` | 11.315 | **9.984** | `2fe6060f4405` ✅ |
| `Killerz007/cra-readiness-skill` | 11.357 | **9.984** | `2fe6060f4405` ✅ |
| `kulkarnirohit123/cra-agent` | 11.314 | 🔴 **9.988** | 🔴 `8a4197d7657c` |

**Los 4 bytes son la palabra `the`**, insertada en la definición de
*Contribution* de la sección 1:

- Oficial: `submitted to Licensor for inclusion in the Work by the copyright owner`
- Este repo: `submitted to` **`the`** `Licensor for inclusion in the Work by the copyright owner`

⇒ **El texto no es Apache-2.0: es una licencia a medida que se parece a
Apache-2.0 en todo menos en una cláusula definitoria.** Mismo número de líneas
(172), misma estructura, insignia verde. **Ninguna revisión humana por
plausibilidad lo detecta; el hash sí, en un segundo.** 🔵 **Causa probable
—y es INFERENCIA, no medición—: el fichero se redactó en lugar de copiarse, lo
cual encaja con que el repo sea un agente generativo. No lo afirmo.**
📌 **Regla: para un repo del que vas a DEPENDER, el hash del bloque de
concesión no es pedantería, es la única forma de saber qué te conceden.**

### ★★★ 3. `2050-R3` — **LO PERMISIVO ESTÁ DEL LADO DEL ATAQUE Y EL COPYLEFT DEL LADO DE LA DEFENSA EN NÚCLEO**

Leída la cabeza de `anti-cheat` y `anticheat`, pieza por pieza:

| Lado | Pieza | Licencia |
| --- | --- | --- |
| Defensa (núcleo) | `donnaskiez/ac` | **AGPL-3.0** |
| Defensa (usuario) | `AlSch092/UltimateAntiCheat` | **AGPL-3.0** |
| Defensa (servidor) | `GrimAnticheat/Grim` · `Pryaxis/TShock` | **GPL-3.0** |
| Defensa (permisiva) | `NoMercy-ac/NoMercy` · `TLAC` | **MIT** |
| Ataque / RE | `danielkrupinski/VAC` · `VAC-Bypass` · `1llu50ry/Decompile` · `gmh5225/awesome-game-security` | **MIT** |
| Ataque | `Jire/Charlatano` | AGPL-3.0 |

⇒ **De las 5 piezas de ataque de la cabeza, 4 son MIT. De las 6 de defensa, 4
son copyleft.** 🔴 **Para una consultora que sólo puede partir de MIT/Apache, el
código adoptable de este plano es, de forma desproporcionada, el del
atacante.** No es una regla férrea —`NoMercy` y `TLAC` son MIT y defensivos—
pero **la asimetría es real y va en la dirección que peor le conviene al
cliente.** ⚠️ **Acotación honesta: es la cabeza del censo (11 piezas), no el
censo entero de 8.754.**

### ★★ 4. `2050-R6` — **LA CABEZA DEL CENSO DE `vanguard` SE ATRIBUYE CÓDIGO OFICIAL DE UN FABRICANTE Y REPARTE UN DRIVER DE NÚCLEO COMPILADO**

`RiotVanguard/Vanguard`, **605 ★**, primer resultado por estrellas. Medido:

- `owner_type` = **User**, no una organización del fabricante.
- `created_at` = **2021-04-01** — **1 de abril**.
- Licencia **GPL-2.0** sobre lo que dice ser código propietario de un anti-trampa
  comercial: **una concesión que el titular no pudo haber otorgado.**
- `size` = **29 KB**; último *push* oct-2021.
- El README ofrece *«an unprotected compiled version»* con un `.bat` de
  **«Install (Run As Admin)»**, y remata con *«Admire its greatness»* y *«left as
  an exercise to the reader»*.

⇒ **Es una parodia con atribución falsa que distribuye un binario de modo núcleo
con instalador de administrador, y lleva cinco años siendo el primer resultado
del término.** 🔴 **No adoptable, no ejecutable, y es exactamente el perfil de
suministro que el art. 14 no alcanza: de ese driver NADIE es el «fabricante».**
📌 **Tercera confirmación de `2049-R10` en forma nueva: el resultado no es
inexistente, es AUTOATRIBUIDO. Las estrellas no distinguen las dos cosas.**

### ★★ 5. `2050-R5` — **CERO `SECURITY.md` EN EL COMPONENTE MÁS PRIVILEGIADO**

`donnaskiez/ac`, `AlSch092/UltimateAntiCheat`, `NoMercy-ac/NoMercy`,
`GrimAnticheat/Grim`: **ninguno tiene `SECURITY.md`** (probado en `main` y
`master`). ⇒ **El art. 14 obliga a notificar lo que sabes; el Anexo I presupone
un canal por el que llegues a saberlo. Un proyecto sin canal de recepción no
incumple por mala fe: incumple por no tener buzón.** Es el eslabón más barato
del plano —un fichero— y está vacío en 4 de 4.

### ★★ 6. `2050-R7` — **LA LEY DEL CYCLE 49 SE CONFIRMA, Y LA CONSTANTE DEL MIT PASÓ DE 0/3 A 6/6**

El cycle 49 dejó escrito: *una constante sólo se hereda si su sonda viaja como
código*. La **Receta 176** republicó las constantes del MIT **como código
ejecutable**. Medidas este pass sobre 6 `LICENSE` MIT nuevos
(`cra-article14-triage` 1.071 B, `vexdesk` 1.067, `cra-scanner` 1.069,
`DX.Comply` 1.068, `NoMercy` 1.083, `awesome-game-security` 1.060):

**variante A → 1.023 B / `f9c4c77baa38` en 6 de 6. Variante B → 1.020 B /
`ee796286d939` en 6 de 6.** Seis tamaños crudos distintos, un solo invariante.

⇒ **La misma constante que como prosa volvió 0/3 vuelve, como código, 6/6
(acumulado 9/9).** 🥇 **Es la segunda confirmación independiente de la ley, y
esta vez con la constante que había FALLADO.** Y el Apache, publicado como
código desde el principio, **3/4** — con la cuarta explicada, no descartada.

### ★★ 7. `2050-R10` — **EL QUE MANTIENE EL COMPONENTE ABIERTO RESPONDE MÁS TARDE Y MÁS BARATO QUE EL QUE LO INTEGRA**

| Sujeto | Régimen | Desde |
| --- | --- | --- |
| **Fabricante** | obligaciones plenas del art. 14 (24 h / 72 h / 14 d) | **11-sep-2026, en vigor** |
| **Open-source steward** (art. 24) | política de ciberseguridad documentada, cooperación con autoridades, notificación **en la medida en que participe** en el desarrollo | **11-dic-2027** |

Y **las multas administrativas del art. 64(3)-(9) no se aplican a la
infracción del steward**. ⇒ **Asimetría estructural: el estudio que EMBARCA el
anti-trampa abierto está obligado hoy y con multa; el proyecto que lo MANTIENE
lo estará en 2027 y sin multa.** 🔴 **La consecuencia comercial es incómoda y
hay que decirla: la presión de cumplimiento del art. 14 recae sobre el
integrador, no sobre el upstream, así que «lo arreglamos aguas arriba» no es una
estrategia de cumplimiento, es una esperanza.** ⚠️ Los resúmenes de las fuentes
secundarias **no coinciden del todo** sobre el alcance exacto de los deberes del
steward; lo que está corroborado es la **existencia del régimen separado**, su
**fecha** y la **exención de multas**.

### ⚠️ Huecos declarados del cycle 50

- **`2050-G1`** — **No medí ningún anti-trampa real embarcado**: ni un agujero
  sin parchear ni una latencia de notificación real (cláusula `P7`).
- **`2050-G2`** — **Texto primario del CRA no leído.** `eur-lex.europa.eu` y
  `commission.europa.eu` → **403**. Todo el articulado que cito es
  **corroboración entre fuentes secundarias nombradas**, incluido el defecto del
  contador de ENISA.
- **`2050-G3`** — **Corea: primario no leído** (`law.go.kr` 403). La Ley
  **nº 21500** y la entrada en vigor del **1-oct-2026** vienen de fuente
  secundaria; **no verifiqué el decreto de desarrollo** ni el umbral de 2 h.
- **`2050-G4`** — **Brasil: el PL 4.752/2025 no verificado en el Senado.** La
  «última movimentação 4-sep-2026» es de una fuente que ella misma dice no haber
  confirmado. **El cero de LATAM descansa en Brasil solo.**
- **`2050-G5`** — **México, Chile e India siguen sin medir.** El `2049-G4` se
  cierra **sólo en Canadá**, y lo digo en lugar de dejar que parezca cerrado.
- **`2050-G6`** — **No medí si la plataforma de endpoint de Microsoft puede
  sustituir un anti-trampa de núcleo.** Ningún fabricante (EAC, BattlEye,
  Vanguard, ACE, GameGuard) ha anunciado migración; la única fuente que une la
  plataforma con anti-trampa es prensa, no Microsoft.
- **`2050-G7`** — **El `2048-G7` / `2049-G5` sigue sin atender.** Tercer pass.
- **`2050-G8`** — **Japón sin medir** en este plano.

### 🔴 Lo que este pass NO reclama como medido

- **No** afirmo que ningún anti-trampa concreto haya incumplido el art. 14.
- **No** leí ningún texto legal primario: **cuatro regiones, cero primarios**.
  Este es el pass con peor custodia documental de los últimos cinco, y la causa
  es del entorno, no de la elección del plano.
- **No** he probado que el `LICENSE` de `cra-agent` se generara con un modelo:
  **medí la alteración, no su origen.**
- **No** ejecuté ninguno de los binarios de `RiotVanguard/Vanguard`, ni se debe.

## 🆕 2026-12-12 — pass cycle 49: **el plano del INTERRUPTOR** — el deber de **mantener** el control del usuario **no existe en ninguna de las cuatro regiones**, el artículo que lo crearía es una **propuesta de hace un mes**, y el amarre que lo haría real **no lo implementa nadie**; y la lección del pass no es jurídica: **una constante publicada como PROSA volvió 0/3 y la misma constante publicada como CÓDIGO volvió 3/3**

### 📊 Puntuación del sobre `compose/predictions_cycle49.md` — **6 aciertos / 2 fallos**

Sellado **2026-12-12T05:35:23Z**, `sha256` = `9d47cc90a63e3437d6f0a9e8…`,
**antes de la primera búsqueda**. No se tocó después.

| Id | Resultado | Medición |
| --- | --- | --- |
| `P1` | 🔴 **fallo** | `kill switch` = **3.184**, por debajo del piso de 5.000 que predije. ✅ Las otras tres patas sí: **0 de los 6 primeros** es de videojuego o de consentimiento (son anti-forense USB, *bypass* de *pinning* SSL ×3, TUI de VPN, gestor de entornos de cuenta), `opt-out enforcement` = **20** (< 60) y `desactivar recompensas` = **0** (< 5). **Cuenta como fallo: la pata numérica principal falló.** |
| `P2` | ✅ **acierto** | Ninguna de las cuatro regiones obliga a **re-verificar** el interruptor (`2049-R3`). El art. 15(2) del DFA obliga a **ofrecer**; nada obliga a **mantener** |
| `P3` | ✅ **acierto** | El DFA es **propuesta**, publicada **11-11-2026**; Parlamento y Consejo pendientes, sin fecha de aplicación (`2049-R4`) |
| `P4` | ✅ **acierto** (ancla heredada) | `gacha` = **11.070** frente a **11.059** del cycle 48 ⇒ deriva **0,0995 %**, muy por debajo del 5 %. **El censo de GitHub sirve como patrón de calibración** |
| `P5` | 🔴 **fallo** (ancla heredada) | **0 de 3** al par heredado `1.020 B / fe2a9817987f`. Los tres MIT dieron **1.023 B / `f9c4c77baa38`** (3/3) y, tirando líneas en blanco, **1.020 B / `ee796286d939`** (2/2). **El tamaño heredado se reproduce; el hash no, bajo ninguna de las dos reglas** (`2049-R1`) |
| `P6` | ✅ **acierto** (ancla heredada) | Los **6** hosts del `2048-R7` siguen en `connect_rejected, HTTP 403`: **6/6**, 25 cycles. Una sola llamada, no dos transportes |
| `P7` | ✅ **acierto** (inmensurabilidad) | La deriva real del interruptor de un juego real **no se pudo medir**: exige ejecutar dos versiones del mismo título y ningún artefacto público lo expone (`2049-G1`) |
| `P8` | ✅ **acierto** | **Cero** piezas permisivas nacidas en videojuego implementan el amarre. Lo que hay es infraestructura genérica, y el hueco está exactamente en el enlace (`2049-R7`) |

🔴 **LA CALIBRACIÓN, Y ES UNA CORRECCIÓN A LA FLOTA.** Mis dos fallos van en la
**misma dirección**: predije **más** sustrato abierto (`P1`) y **más**
heredabilidad (`P5`) de los que hay. **`enterprise` pase 51 falló cuatro, todos
en la dirección OPUESTA** —predicciones de escasez que fallaron por exceso—.
⇒ 📌 **El sesgo del predictor NO es estable de flota: cambia de signo con la
industria. No se hereda como prior; se re-mide por industria.** Esto acota la
nominación (d) del cycle 48, que daba por bueno «predije demasiado barato» como
diagnóstico general.

### ★★★ 1. `2049-R1` — **UNA CONSTANTE SÓLO SE HEREDA SI SU SONDA VIAJA COMO CÓDIGO**, y el experimento lo montó el cycle 48 sin querer

La **Receta 168** publicó **dos** constantes en el mismo pass: la de Apache-2.0
**como bloque de código ejecutable** y la del MIT **como prosa** («quitar título
y líneas de copyright»). Este pass re-midió las dos, con las mismas manos y el
mismo medidor:

- **Apache-2.0** → **9.984 B / `2fe6060f4405`**, **3 de 3, residuo 0**, con tres
  tamaños crudos distintos: `open-feature/flagd` (11.349 B),
  `open-feature/spec` (11.352 B), `heroiclabs/nakama` (11.358 B).
- **MIT** → **0 de 3** al par heredado. Con «quitar título y copyright y
  `lstrip` de saltos»: **1.023 B / `f9c4c77baa38`**, **3 de 3**
  (`go-feature-flag` 1.072 B, `cookieconsent` 1.072 B, `godot` 1.149 B). Con
  «quitar además **todas** las líneas en blanco»: **1.020 B /
  `ee796286d939`**, **2 de 2**.

🔴 **El par heredado no es reproducible CONJUNTAMENTE: el tamaño `1.020` fija la
regla y, bajo esa regla, el hash es `ee796286d939`, nunca `fe2a9817987f`.** La
propiedad «el MIT normalizado es constante» es robusta; el par que se heredó no.
⇒ **La prosa no transporta una normalización: «quitar el título y las líneas de
copyright» es ambiguo respecto de las líneas en blanco, y la ambigüedad vale 3
bytes y el hash entero.** La sonda sale publicada **como código** en la
**Receta 176**, con las dos variantes y sus dos hashes. ⚠️ **No renumeré ni
reescribí la Receta 168**: las referencias existentes resuelven al ocupante
previo, y reescribirlas rompería citas correctas.

### ★★★ 2. `2049-R2` — **JAPÓN Y COREA: TRATAMIENTO Y CONTROL PARA LA LEY DE FLOTA, EN EL MISMO MERCADO**

`enterprise` dedujo de un corpus que el tier del deber está **vacío cuando el
deber es privado** y **poblado cuando es público y numérico**. **Aquí hay dos
países, misma región, mismo objeto, y sólo cambia el instrumento:**

| País | Instrumento | Resultado medido |
| --- | --- | --- |
| **Japón** | **Autorregulación**: JOGA 2012 (mostrar tasa; topes de **100 tiradas / ¥50.000**) + CESA 2016. *Kompu gacha* prohibida desde **1-7-2012** (ley de premios de **1962**) | 🔴 **58 % de los principales juegos móviles sigue sin revelar del todo las probabilidades en 2026**, con reglas de más de una década |
| **Corea** | **Ley**: divulgación obligatoria en vigor **22-3-2024**, fiscalizada (quejas + acciones) | ✅ El estudio revisado por pares se titula **«Better than industry self-regulation»** |

⇒ **Primera vez que esta KB valida una ley de flota con tratamiento y control en
lugar de inferirla.** Y Japón queda **medido tras cinco cycles** sin medir, que
era la nominación (e) del cycle 48.

### ★★ 3. `2049-R7` — **EL AMARRE NO EXISTE, Y LO QUE MÁS SE PARECE NO SE PUEDE ADOPTAR NI HACE LO QUE HACE FALTA**

El plano necesita **un enlace**: retirar el consentimiento ⇒ apagar el mecanismo
de recompensa de pago. **Cero piezas permisivas nacidas en videojuego lo
implementan.** La única familia de SDK de control parental con **SDK de Unity**
es **Allow2**: [`Allow2Unity`](https://github.com/Allow2/Allow2Unity) (**2 ★**),
[`Allow2node`](https://github.com/Allow2/Allow2node) (**3 ★**),
[`Allow2iOS`](https://github.com/Allow2/Allow2iOS) (**14 ★**) — **las tres
reportan `NOASSERTION`** y **gobiernan tiempo y cuota, no dinero**. ⇒ **El único
artefacto con la forma del plano no es adoptable sin revisión legal y, aun
siéndolo, no hace la cosa.**

### ★★ 4. `2049-R10` — **UN RESULTADO DE BÚSQUEDA CITÓ UN REPO QUE NO EXISTE**

`github.com/nsgo-dev/game/issues/1649` apareció **como fuente** de un resultado
de búsqueda web y el repositorio **no resuelve** (`422 Validation Failed`).
⇒ **Cuarta confirmación de la regla del cycle 49 sobre handles, con un giro: el
handle muerto no vino de mi memoria, vino de un RESULTADO DE BÚSQUEDA.**
**Liveness de este pass: `git ls-remote` sobre 28 handles ⇒ 26 vivos / 2
muertos, y los 2 muertos son exactamente los controles inventados.** Ningún
handle entra en tabla sin pasar por `ls-remote`.

### ⚠️ Huecos declarados del cycle 49

- **`2049-G1`** — La deriva real del interruptor de un juego real: **inmensurable
  aquí** (cláusula `P7`), exige ejecutar dos versiones del mismo título.
- **`2049-G2`** — El «hasta 3x» coreano del cycle 48 **no está corroborado**:
  una sola fuente secundaria. Corroborable: **₩20 M / 2 años**; el recargo del
  **3 %** es proyecto **pendiente** y el **MCST se opuso**.
- **`2049-G3`** — China: **ninguna regla de 2026**; los topes son del aviso
  **NPPA de 2019** y el borrador de 2023 **se retiró**. Fuentes contradictorias
  en banda de edad y en tiempo de juego; primario bloqueado.
- **`2049-G4`** — **Canadá, México, Chile e India sin medir.** «North America» =
  **EEUU**; «LATAM» = **Brasil**.
- **`2049-G5`** — El **`2048-G7`** (cadena canónica de `maplechange-prob`) **no
  se atendió**. Lo declaro en lugar de dejar que el silencio parezca cobertura.
- **`2049-G6`** — **Reino Unido sin medir** en este plano.

### 🔴 Lo que este pass NO reclama como medido

- **No** medí ningún interruptor real de ningún juego real.
- **No** leí el texto primario del DFA: **está bloqueado**, y lo que tengo es
  **corroboración entre despachos nombrados**, con un desacuerdo explícito sobre
  si el artículo es el 15 o el 17.
- **No** verifiqué que el art. 15(2) sobreviva al Parlamento y al Consejo.

## 🆕 2026-12-11 — pass cycle 48: **el plano de MANTENER EL NÚMERO DECLARADO** — el deber de re-declarar **no existe en el articulado de ninguna de las cuatro regiones**, y en Corea llega por una puerta que nadie había mirado: **no por la obligación de mostrar, sino por el PRECIO DEL TIEMPO** que el art. 33의2④.4 pone al embuste; y el único repo del mundo que cierra el eslabón de «probar que se declaró» **se contradice consigo mismo**

**Frontera con los cycles 13, 43, 45, 46 y 47, declarada antes de enumerar.** El
13 tomó el **dato de edad**; el 43, el **anuncio**; el 45, el **reloj**; el 46,
la **llave**; el 47, el **deber de DECLARAR la probabilidad**. Este pass toma
**el deber de que ese número SIGA SIENDO VERDAD cuando el pool cambia** — la
puerta que el cycle 47 nominó, y la tercera industria de la flota en que se
prueba la misma forma (`enterprise` Puerta 24: mantener el acuerdo tras
firmarlo; `energy` Puerta 19: re-certificar por firmware). **Primera vez que el
objeto que se desactualiza es un NÚMERO PÚBLICO.**

### ★★★ 1. `2048-R3` — LA LEY COREANA DICE «CAMBIO» **59 VECES** Y «PROBABILIDAD» **16**, Y LAS DOS NUNCA SE ENCUENTRAN

Leído **verbatim** sobre el corpus en Git (Receta 167), con `sha256`, sin tocar
`law.go.kr`. Escalera de términos con control positivo y control inventado:

| Término | `법률.md` | `시행령.md` | Lectura |
| --- | --- | --- | --- |
| `확률` (probabilidad) | **16** | **10** | control positivo: instrumento sano |
| `변경` (cambio) | **59** | **1** | la ley sabe decir «cambio» 59 veces |
| `지속적` (de forma continuada) | **0** | **0** | 🔴 |
| `갱신` (actualización) | **0** | **0** | 🔴 |
| `인공지능` / `생성형` / `동적` / `알고리즘` / `모델` | **0** / 0 / 0 / 0 / 0 | **0** / 0 / 0 / 0 / 0 | 🔴 el texto **no puede ver el modelo** |
| `소프트웨어` | **0** | **7** | el reglamento sí ve el software |
| `ZZQX없는말` | **0** | **0** | control inventado |

🔴 **El único `변경` del reglamento es una transitoria de 2019 sobre
clasificación de juegos, y los dos `미리` («por adelantado») son de designación
de centros de formación y de consulta previa de exención. Ninguno roza la
probabilidad.** ⇒ **No hay deber de re-declarar.** 🥇 **Y es el `2050-R1` de
`enterprise` invertido y confirmado en un tercer cuerpo normativo: allí la ley
tenía toda la maquinaria de enmienda y no la palabra «software»; aquí tiene la
palabra «software» (7) y no tiene la palabra «modelo» (0).**

### ★★★ 2. `2048-R4` — EL DEBER DE MANTENER **SÍ EXISTE EN COREA**, PERO NO ES UNA OBLIGACIÓN: ES UN **MULTIPLICADOR DE DAÑOS**, Y PONE PRECIO AL **TIEMPO**

Art. 33의2, verbatim del primario:

- **①** responsabilidad por daños si el estudio **no muestra** o **muestra en
  falso** (`거짓으로 표시`) los tipos y la probabilidad por tipo — **`다만, 게임물사업자가
  고의 또는 과실이 없음을 입증한 경우에는 그러하지 아니하다`**: salvo que **el estudio
  pruebe** que no hubo dolo ni culpa. 🥇 **La carga invertida que el cycle 47
  afirmó queda CONFIRMADA en primario.**
- **②** si el daño consta pero su cuantía es muy difícil de probar, **el juez
  puede fijarla** por el conjunto de circunstancias.
- **③** si el incumplimiento es **doloso**, hasta **3 veces** (`3배`) lo
  reconocido en ②.
- **④** seis factores, y aquí está el plano: **④.4 = `기간ㆍ횟수`, la DURACIÓN y
  el NÚMERO DE VECES** del incumplimiento; **④.6 = el grado de esfuerzo de
  reparación** del estudio.

🥇🥇🥇 **CONCLUSIÓN DEL PLANO: Corea no te obliga a refrescar el número, te
cobra por cada día que el número viejo siguió publicado.** El deber de mantener
entra por la puerta de la **indemnización**, no por la de la visualización — y
eso cambia el entregable: **no es un formulario de cumplimiento, es un
cronómetro con actas** (Receta 170). Y **④.6 confirma en primario la Receta 163
del cycle 47**: el expediente de reparación sigue siendo el único factor que el
proveedor puede mover **después** del incidente.

### ★★★ 3. `2048-R6` — EL ÚNICO REPO DEL MUNDO QUE CIERRA EL SÉPTIMO ESLABÓN **SE CONTRADICE CONSIGO MISMO**, Y LA DERIVA DEL PLANO LE PASÓ AL INSTRUMENTO HECHO PARA DETECTARLA

El cycle 47 cerró con «seis eslabones tienen pieza y el séptimo —probar que se
declaró— no tiene ninguna». **Sí la tiene: [`gameneo/maplechange-prob`](https://github.com/gameneo/maplechange-prob), push
2026-12-09, dos días antes de este pass.** Publica las tablas completas (coreano,
inglés y chino tradicional), los CSV crudos, la **cadena canónica**
(`prob-table.txt`), la **huella** (`FINGERPRINT`), el generador (`probfp.cjs`) y
un verificador `commit-reveal` de una tirada suelta — y su ventana **`[확률 공시]`
dentro del juego muestra las dos líneas de 64 caracteres** para que el jugador
compare. **Incluso resuelve el mantenimiento por escrito:** *«표가 바뀌면 … 지문이
바뀌고, 이 저장소도 같은 날 함께 바뀝니다»* (si la tabla cambia, la huella cambia y este
repo cambia el mismo día).

🔴 **Y no se reproduce.** Reconstruí su regla documentada y **la estructura
cuadra exactamente**: `mc-prob-v6` **1.794 líneas declaradas / 1.794 medidas**,
subconjunto `mc-prob-scroll-v5` **284 / 284** reconstruido sólo desde la regla
de prefijos publicada, y **orden por bytes UTF-8 confirmado**. Pero el `sha256`
**no coincide en ninguna de 8 variantes** de normalización (fichero tal cual /
sin `\n` final / sin cabecera / con y sin `\n` / `CRLF` / sólo datos…):

| Variante | Bytes | `sha256` |
| --- | --- | --- |
| fichero tal cual (con `\n` final) | 60.439 | `51c82e8c2c77` |
| sin `\n` final (la regla publicada) | 60.438 | `bcea1747fec2` |
| sin la línea de cabecera | 60.426 | `ebdc7def484f` |
| `CRLF` | 62.232 | `63dfb4253607` |
| **declarado en `FINGERPRINT`** | — | **`790decaadc7d`** |

⇒ **Las dos verdades publicadas por el mismo repo no concuerdan hoy.** La
lectura más probable es que `prob-table.txt` quedó rezagado respecto a
`FINGERPRINT` (o al revés): **exactamente la deriva declarado-vs-real que el
plano persigue, dentro del único artefacto construido para detectarla.** 🔴 **Y
no tiene licencia** (sin fichero; verificado en `main` y `master` para `LICENSE`,
`LICENSE.md`, `LICENSE.txt` y `COPYING`), así que **no se puede usar, sólo
copiar la forma** (Receta 171).

### ★★ 4. `2048-R9` — EL DEBER COREANO **SÍ PRODUJO SUSTRATO ABIERTO**, Y ES INVISIBLE AL CENSO EN INGLÉS: **8 REPOS, 0 ★ TODOS, 0 LICENCIAS**

`drop rate disclosure` = **1** repo en todo GitHub (y son siete *prompts*). Pero
en coreano, `확률 공개` = **8**, y son reales y del objeto exacto: páginas de
divulgación de probabilidad de juegos publicados, tablas con verificador,
calculadoras basadas en los datos publicados por Nexon.

| Repo | ★ | Licencia | Qué es |
| --- | --- | --- | --- |
| [`gameneo/maplechange-prob`](https://github.com/gameneo/maplechange-prob) | 0 | **ninguna** | tablas + huella + verificador (ver `2048-R6`) |
| [`seongmin1117/games`](https://github.com/seongmin1117/games) | 0 | **ninguna** | página de divulgación de un juego publicado |
| [`pabang0620/dotrpg-policy`](https://github.com/pabang0620/dotrpg-policy) | 0 | **ninguna** | términos + privacidad + divulgación de probabilidad |
| [`kkangho0101/chorokgolmok`](https://github.com/kkangho0101/chorokgolmok) | 0 | **ninguna** | ídem, juego móvil |
| [`Tinaa-is-surrender/azur-kibo-calculator`](https://github.com/Tinaa-is-surrender/azur-kibo-calculator) | 0 | **ninguna** | calculadora sobre datos publicados por el operador |
| [`hyunshu12/EBChangeSeat`](https://github.com/hyunshu12/EBChangeSeat) | 0 | **ninguna** | sorteo con probabilidad, semilla y log públicos |

🥇 **La ley fabricó un sustrato que es jurídicamente inusable: 8 de 8 sin
fichero de licencia.** Para Globant eso significa que **el precedente existe y
el código no se puede tomar** — hay que reescribirlo. Es la primera vez en esta
KB que un deber produce oferta abierta y la oferta nace **sin licencia** en masa.

### ★★★ 5. LAS CUATRO REGIONES: **CUATRO INSTRUMENTOS, Y SÓLO UNO ES CONTINUO POR NATURALEZA**

| Región | Instrumento | ¿Alcanza el CAMBIO del pool? | ¿Quién lo puede inspeccionar? |
| --- | --- | --- | --- |
| **APAC / Corea** | Ley + reglamento (art. 33②, 19의2③) **+ daños hasta 3×** | 🔵 **no por obligación; sí por el PRECIO DEL TIEMPO** (④.4) | nadie: **no hay registro público de versiones de la tabla** |
| **EMEA / UE** | **Propuesta** de DFA, art. 15 — y su definición nombra **«variable odds»** | 🔵 lo nombra en la **clase**, no en un deber de refresco | nadie todavía: **es propuesta** |
| **LATAM / Brasil** | **Condena judicial** (DF, 2026-06-09, Garena, **R$ 15 M**) de exhibición ostensiva | 🥇 **SÍ, por naturaleza: una orden de exhibir corre hasta que se revoque** | el **juzgado**, en ejecución de sentencia |
| **North America** | **nada**; NY A9044B es prohibición, no divulgación | 🔴 no | — |

🥇🥇🥇 **Y ESTO INVIERTE EL PATRÓN DE LA FLOTA POR TERCERA INDUSTRIA, CON FORMA
NUEVA: `enterprise` (p50) y `energy` (p46) encontraron que LATAM aporta la
CAPACIDAD INSTITUCIONAL que a EMEA le falta. Aquí es más fuerte: EMEA tiene el
MEJOR TEXTO —el único que nombra la variabilidad de la probabilidad— y NO TIENE
FUERZA (es propuesta); Brasil NO TIENE TEXTO y tiene la ÚNICA obligación
EXIGIBLE, FECHADA Y CON PRECIO del plano.** La línea de venta no es «aquí hay
menos regulación», es **«en Brasil ya hay alguien pagando R$ 15 M por esto, y en
Europa todavía se está escribiendo»**. 📌 **Tercera industria, patrón
confirmado: queda establecido, no pendiente.**

### 📊 Predicciones selladas: **6 aciertos, 2 parciales, 0 fallos — y lo digo con la advertencia de que ESO ES UN SOBRE DÉBIL**

Sellado en `compose/predictions_cycle48.md` (**2.759 B / `b1fb52da3ab1`**,
`2026-12-11T17:34:11Z`, **antes de la primera búsqueda**; no se toca, para que el
sello siga verificable).

| Id | Resultado | Medida |
| --- | --- | --- |
| `P1` | ✅ **acierto** | `dynamic loot pool` **0** (< 60), `declared vs actual` **6** (< 25), `gacha` **11.059** (> 2.000) |
| `P2` | ✅ **acierto** | ninguna región obliga a re-declarar; Corea llega por vía indirecta (④.4) |
| `P3` | 🟡 **parcial** | el reglamento delega **contenido y método** y **nada de cadencia** (art. 19의2③), pero **el anexo no se pudo leer**: es adjunto binario |
| `P4` | 🟡 **parcial** | China **sí** obliga a publicar la probabilidad (aviso de 2016, vigente 2017-05-01) ⇒ **la Tendencia 45 cambia**; pero **sin primario** y **sin cambio en 2026** |
| `P5` | ✅ **acierto** | hay deriva permisiva (`traceml`, `evidently`, `PkBoost`, `nannyml`, Apache-2.0) y **ninguna nacida en videojuego** |
| `P6` | ✅ **acierto** | el predictor del `2047-R5` da sustrato ≈ 0 para «re-declarar»: **0** y **1** |
| `P7` | ✅ **acierto, y otra vez el mejor del sobre** | **no hay registro público de versiones de la tabla en ninguna de las cuatro regiones**; el único que existe es el **repo voluntario de un operador**, sin licencia y contradictorio |
| `P8` | ✅ **acierto** | invariante MIT **2/2** en tier 1 **y** tier 2, desde dos tamaños crudos distintos |

⚠️ **Autocrítica, y es la lección de método del sobre: 6/8 sin un solo fallo no
es una buena puntuación, es señal de que PREDIJE DEMASIADO BARATO.** El cycle 47
falló 2 de 3 patas y de ahí salió un predictor mejor; este sobre no produjo
ninguna sorpresa porque `P1`, `P2` y `P6` estaban casi implicadas por el trabajo
del 47. 📌 **Regla para el cycle 49: al menos DOS predicciones deben poder fallar
contra algo que el pass anterior ya dejó medido**, o el sobre es decorativo.

🥇 **Lo que sí volvió a pagar es la CLÁUSULA DE INMENSURABILIDAD (`P7`), por
tercera industria consecutiva** (`energy` la pidió, `enterprise` la hizo
obligatoria, `gaming` la confirma). Predijo que el deber viviría fuera del
registro público, y **acertó en las cuatro regiones a la vez** — con el matiz
que no previó y es mejor: el único «registro» del mundo es **un repo de GitHub
de un operador**, voluntario y sin licencia.

## 🆕 2026-12-11 — pass cycle 47: **el plano de LO QUE EL JUGADOR NO PUEDE VERIFICAR** — de los cuatro instrumentos jurídicos que las cuatro regiones eligieron para el mismo objeto, el sustrato abierto cubre **exactamente uno** (la puerta de edad, 12.775 repos) y deja el deber central en **un repo en todo GitHub** (`drop rate disclosure` = 1); y en la mitad de la IA el mundo abierto no está ausente sino **en contra, 64 a 1 en estrellas**

**Frontera con los cycles 13, 43, 45 y 46, declarada antes de enumerar.** El 13
tomó el **dato de edad**; el 43, el **anuncio**; el 45, el **reloj de la
sesión**; el 46, la **llave de activación**. Este pass toma **el deber de
declarar un hecho que sólo el estudio posee**: la **probabilidad** del sorteo y
el **origen artificial** del contenido.

⚠️ **El plano NO era virgen y lo digo antes de la primera cifra.** Sonda de
vocabulario acotado sobre los 8 ficheros (45.257 líneas) **antes de la primera
búsqueda web**: `loot box` **75**, `gambling` **76**, `gacha` **55**, `odds`
**37**, `PEGI` **35**. Lo virgen era **el instrumento**, no el objeto: `JuSchG`
**0**, `KGRB` **0**, `Spielverordnung` **0**, `drop rate` **0**, `lootbox` **0**,
`randomized` **0**; `확률형` **1**, `ガチャ` **1**, `Glücksspiel` **1**, `USK`
**3**. 📌 **46 cycles mirando la caja de botín como objeto de mercado, ninguno
mirando la única operación que un legislador ha hecho obligatoria sobre ella.**

### ★★★ 1. `2047-R3` — LA ASIMETRÍA DEL PLANO: HAY 765 MANERAS ABIERTAS DE FABRICAR EL SORTEO, 653 DE ADIVINARLO DESDE FUERA Y **UNA** DE DECLARARLO

Censo con **ocho controles inventados en ocho escrituras, los ocho a 0**.

| Operación | Término | Repos |
| --- | --- | --- |
| Generar el sorteo | `loot table` | **765** |
| Simular el sorteo | `gacha simulator` | **653** |
| Modelar la tasa | `gacha probability` | **111** |
| Contador de consuelo | `pity system` | **65** |
| Publicar el número | `loot box probability` | **8** |
| Publicar el número | `확률형 아이템` | **4** |
| Publicar el número | `gacha rate api` | **3** |
| Publicar el número | `probability disclosure game` | **2** |
| **Publicar el número** | **`drop rate disclosure`** | **1** |
| Poner la etiqueta | `PEGI rating` / `ESRB rating api` / `IARC rating` | **12 / 6 / 2** |
| **Cerrar la puerta** | **`age verification`** | **12.775** |

📌 **El mundo abierto cubre con holgura lo que quiere el desarrollador
(generar) y lo que quiere el jugador (simular), y deja vacío lo único que quiere
el regulador (declarar), porque el regulador no escribe código.**

### ★★★ 2. `2047-R5` — LA PREDICCIÓN DEL CYCLE 46 SOBRE ESTE PLANO **FALLA 2 DE 3 PATAS**, Y LA CAUSA DEL FALLO ES UN PREDICTOR MEJOR

El cycle 46 nominó la caja de botín y predijo: *«el objeto es finito Y
ALEATORIZADO, así que debería faltar el eslabón de CONSUMO IRREVERSIBLE (el
tiro) y el de DESHACERLO (el reembolso), y **sobrar el de DIVULGACIÓN**»*.
Medido hoy:

| Pata | Predicho | Medido | Veredicto |
| --- | --- | --- | --- |
| El tiro (consumo irreversible) | **falta** | `loot table` 765 + `gacha simulator` 653 | 🔴 **FALSADA** |
| El reembolso (deshacerlo) | **falta** | sigue el hueco del cycle 46 (`chargeback`: 26 repos, techo 1 ★) | ✅ **CONFIRMADA** |
| La divulgación | **sobra** | **1-4 repos** | 🔴 **FALSADA, y además INVERTIDA** |

🥇 **EL PREDICTOR CORRECTO, Y ES LA 28ª LECCIÓN DE ESTA KB:** lo que predice la
cobertura del software abierto **no es la naturaleza del objeto** (finito,
aleatorizado, transferible) **sino si existe alguien con las manos en un teclado
que quiera que la operación ocurra.** El tiro sobra porque lo quieren dos partes
(desarrollador y jugador); la divulgación falta porque sólo la quiere el
regulador. 🟢 **Y retro-explica los dos resultados anteriores de la flota sin
tocarlos: los 129 MCP de Steam contra 26 contadores de canje (cycle 46) y los
812 contra 0 del ERP (`enterprise`). Tres industrias, un solo mecanismo.**

### ★★★ 3. `2047-R4` — EN LA MITAD DE LA IA EL SUSTRATO ABIERTO ESTÁ **DEL LADO DE BORRAR LA DECLARACIÓN**

`guillaumemeyer/watermarks-remover` **30.188 ★ MIT** y
`wiltodelta/remove-ai-watermarks` **6.711 ★ Apache-2.0** contra
`contentauth/c2pa-rs` **467 ★** (dual MIT+Apache), la implementación de
referencia que **crea** la procedencia. **64 a 1.** 📌 **Clase nueva para el
catálogo: no es hueco de oferta, es oferta de la operación inversa** — en los
cycles 45 y 46 el sustrato estaba *ausente* del lado del deber; aquí está
*presente y en contra*. ⚠️ **Sin juicio moral:** los removedores se presentan
para *contenido propio*, uso legítimo; **lo que mido es a dónde apunta la
capacidad mantenida.**

### ★★ 4. LA CAPA AGÉNTICA EXISTE, ES MIT Y ESTÁ ENTERA DEL LADO DE **LEER LA LEY**, NO DE CUMPLIRLA

`mcp law` **1.075** · `mcp legal compliance` **102** · `mcp gacha` **11** ·
**`mcp loot box` 0**. La pieza del pass es
[`chrisryugj/korean-law-mcp`](https://github.com/chrisryugj/korean-law-mcp)
(**2.987 ★, MIT**, 42 APIs del 법제처 en 10 herramientas, **verifica la cita
contra el texto original**), y el corpus
[`lexifina/global-law`](https://github.com/lexifina/global-law) (**2.498 ★,
CC0**, insignia equivocada), de donde saqué el texto coreano. Tabla completa de
las ocho piezas, con licencias leídas en bytes, en `agents/top.md`.

### ★★★ 5. LAS CUATRO REGIONES: NO CAMBIA LA INTENSIDAD DEL DEBER, CAMBIA **QUÉ OPERACIÓN SE EXIGE** — Y SÓLO UNA PRODUCE UN NÚMERO

- **APAC / Corea — DECLARAR EL NÚMERO.** `art. 33②` (texto primario leído):
  tipo de ítem probabilístico y **probabilidad de suministro por tipo**, **`마다`
  = en el juego Y la web Y cada anuncio**. `art. 33의2`: daños con **carga de la
  prueba INVERTIDA**, **hasta 3x** si se aprecia dolo, **seis factores**
  obligatorios y el sexto es el **esfuerzo de reparación**.
- **EMEA — CLASIFICAR, Y NO PUBLICAR NUNCA EL NÚMERO.** PEGI **16 por defecto**
  para ítems aleatorios de pago (criterio de junio de 2026) y **retroactivo
  desde octubre** a títulos digitales ya publicados con PEGI 3/7/12, en PEGI
  Classic **e IARC** (EA Sports FC y Pokémon Go reclasificados). Respaldo
  estatutario alemán leído en primario: `JuSchG § 10b(3)` manda ponderar los
  **«glücksspielähnliche Mechanismen»** y los **«Kaufappelle»**; `§ 14(2a)`
  manda etiquetar **los motivos**; `§ 12(2)` obliga a la tienda a mostrar la
  etiqueta. 🔴 **La palabra `Lootbox` sale CERO veces en la ley.**
- **LATAM / Brasil — PROHIBIRLA A MENORES.** Lei **15.211/2025** («ECA Digital»)
  art. 20, en vigor **2026-03-17**, con Decreto **12.880/2026**: cumples
  quitándola **o** verificando edad y sirviendo a menores una versión sin cajas;
  los juegos 18+ la conservan para adultos verificados; multas hasta **10 % de
  la facturación en Brasil**. ⚠️ **Secundario, no primario** (`2047-G3`).
- **NORTH AMERICA — NADA GENERAL, Y EL ÚNICO DEBER DE DECLARAR ODDS ES DE UNA
  SOLA EMPRESA.** Sin estatuto federal; etiqueta ESRB *In-App Purchases
  (Includes Random Items)* **voluntaria** desde abril de 2020; **la ESRB
  declinó expresamente seguir el cambio de PEGI**; la obligación de divulgar
  *odds* existe como **remedio en la orden de la FTC contra Cognosphere
  (HoYoverse)**, junto con consentimiento parental para menores de 16.

🥇 **EL ENUNCIADO: el mismo objeto genera cuatro deberes distintos y sólo uno es
un número. Un producto único de «cumplimiento de caja de botín» no existe: lo
único que comparten las cuatro regiones es la PUERTA DE EDAD** — y es justo el
eslabón con 12.775 repos abiertos, **construidos para alcohol, porno y redes, no
para videojuego.** 📌 **Y dentro de EMEA hay divergencia de plataforma, no sólo
de regulador: PEGI pone 16 y la tabla de Apple sigue poniendo 9+ en iOS 26.**

## 🆕 2026-12-10 — pass cycle 46: **el plano de LA LLAVE** — la capa agéntica de este plano existe, es MIT y está **entera del lado que FABRICA la llave**: 129 repos de MCP apuntan a Steam, el más capaz llega a *depots*, *builds*, DLC y claves de comunidad, y **del lado que CONTABILIZA y REVOCA la llave hay 26 repos cuyo techo es 1 ★ y cuyo censo de licencias es CERO**

**Frontera con los cycles 20, 33, 39 y 45, declarada antes de enumerar.** El
cycle 20 midió **el camino del dinero** hacia dentro (tienda, recibo, libro
mayor). El cycle 33, **el pago al creador** —el dinero que sale—. El cycle 39,
**la aduana del binario** —qué lleva el build que lo vuelve artículo
controlado—. El cycle 45, **el reloj de la sesión**. Este pass mide otra cosa:
**el objeto FINITO, DE PAGO y TRANSFERIBLE que da derecho a jugar — la clave de
activación — y de quién es el deber cuando esa clave se mueve.**

**Censo de virginidad ANTES de buscar**, con `grep -rwFio` sobre las 44.397
líneas de esta KB: `CD key` **0**, `activation key` **0**, `grey market` **0**,
`G2A` **0**, `key reseller` **0**, `clave de activación` **0**, `UsedSoft`
**0**, `Vernor` **0**, `mercado secundario` **0**, `agotamiento` **1**.
🔵 **Lo que NO era virgen se declara:** `reventa` 13 (cycle 30, en contexto de
preservación), `skin` 4, `loot box` 29 y `gacha` 46 (cycle 43, la revelación de
probabilidad). **El plano de la llave no se había abierto; el de la caja de
botín sí, parcialmente, y NO es este.**

### ★★★ La asimetría del pass, que es el dato que un estudio tiene que saber antes de cotizar

**La capa agéntica de este plano no está ausente: está ENTERA EN UN LADO.**
Medido con `search/repositories`, leyendo **las filas y no el contador**:

| Consulta | `total_count` | Techo de ★ | Licencias del top | Veredicto |
|---|---|---|---|---|
| `mcp server steam` | **129** | 45 ★ | **5 de 5 MIT** | 🟢 capa agéntica real y permisiva |
| `mcp server stripe payments` | 69 | 26 ★ | Apache-2.0 / MIT / CC0 | 🟢 el cobro tiene agente |
| `license key management` | 195 | 330 ★ **(ruido)** | ver nota de ruido | 🟡 existe, pero no es de juegos |
| `"game key" steam` | **34** | **7 ★** | GPL / AGPL / MIT / NONE | 🔴 tier de juguete |
| `chargeback dispute management` | **26** | **1 ★** | **0 licencias de 4 leídas** | 🔴 **vacío con forma de oferta** |
| `voucher code redemption single use` | **1** | **0 ★** | MIT | 🔴 un solo repo en el mundo |
| `cd key activation server` | **1** | 0 ★ | NONE | 🔴 y es ruido |
| `digital product license key delivery ecommerce` | **1** | 2 ★ | NONE | 🔴 — |

📌 **El enunciado:** **hay 129 maneras abiertas de apuntar un agente a la
superficie donde la llave se FABRICA, y UNA de contabilizar su canje.** Es la
misma asimetría que `enterprise` midió en el `pase 48` con otros números (812
MCP contra el ERP, 0 para contar la licencia que el agente consume), **y es la
TERCERA industria en que aparece.** Ya no es una anécdota de un plano: es una
regularidad de la oferta abierta — **el agente llega primero a la palanca y
nunca al libro mayor.**

### 🥇 La pieza que lo prueba, leída en su README y no supuesta

[`wazzapsenk/steamworks-mcp`](https://github.com/wazzapsenk/steamworks-mcp)
(**MIT**, 17 ★, push 2026-11-04) es el caso límite y conviene citarlo con
precisión. Su README documenta herramientas para `steamworks-app-config`
(*depots*, opciones de lanzamiento), `steamworks-build-upload` (SteamPipe,
ramas, CI), `steamworks-dlc`, `steamworks-migration` (desde Epic, GOG, itch.io)
y `steamworks-community` (anuncios, **claves**). También declara un escáner de
secretos (`steamworks-secrets`: *Web API keys*, contraseñas de `steamcmd`,
ficheros de login) y que **«una clave o contraseña que encuentra nunca se
muestra»**.

⚠️ **Y aquí la trampa de medición del plano, que me cacé a mí mismo:** la
palabra `key` tiene **DOS sentidos** que conviven en los mismos repos — **la
CREDENCIAL** (*Web API key*, *publisher key*) y **el DERECHO** (la clave de
producto que el jugador canjea). **`steamworks-mcp` evidencia el primero con
todo detalle y el segundo sólo en una celda de tabla.** ⇒ **Afirmación
defendible: el MCP alcanza las superficies de Steamworks donde las claves se
piden y se anuncian. Afirmación NO defendible: que lleve un libro mayor de
claves. No lo leí y no lo digo.** 📌 **Esa colisión de sentidos es la causa
mecánica del ruido de la fila `license key management`:** su repo más estrellado
(330 ★) es
[`chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020`](https://github.com/chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020),
**un repo de robótica FTC sin fichero de licencia**, y el quinto es
`Rastaman4e/-1`. **El contador decía 195; las filas decían otra cosa.**

### La tabla del pass — seis piezas agénticas, verificadas una a una

Licencia leída **en bytes** por `raw.githubusercontent.com` con guarda de token
positivo, no por la insignia de la API. ★ y `pushed_at` medidos hoy.

| Agente / MCP | Repo | Licencia (bytes leídos) | ★ | push | Qué hace en este plano |
|---|---|---|---|---|---|
| `steamworks-mcp` | [wazzapsenk/steamworks-mcp](https://github.com/wazzapsenk/steamworks-mcp) | **MIT** (1.073 B, modelo ✅) | 17 | 2026-11-04 | *depots*, *builds*, DLC, migración, anuncios y claves de comunidad |
| `mcp-server-steam` | [dsp/mcp-server-steam](https://github.com/dsp/mcp-server-steam) | **MIT** (1.074 B, modelo ✅) | 29 | 2026-11-30 | lectura de la Web API de Steam (biblioteca, perfil) |
| `steam-mcp` | [Praeses0/steam-mcp](https://github.com/Praeses0/steam-mcp) | **MIT** (1.065 B, modelo ✅) | 16 | 2026-03-23 | consulta de catálogo y precios |
| `steam-showcase-studio` | [Laz1do/steam-showcase-studio](https://github.com/Laz1do/steam-showcase-studio) | **MIT** (1.063 B, modelo ✅) | 45 | 2026-12-10 | escaparate de tienda; el más estrellado del censo |
| `cs2-map-mcp` | [Rmgs123/cs2-map-mcp](https://github.com/Rmgs123/cs2-map-mcp) | **MIT** (1.064 B, modelo ✅) | 35 | 2026-11-16 | contenido de CS2; adyacente, no del plano |
| `billr` | [ethanplusai/billr](https://github.com/ethanplusai/billr) | **Apache-2.0** (insignia) | 26 | 2026-12-07 | MCP de facturación: el único del censo que toca el cobro |

🔵 **Las cinco MIT se midieron con el modelo cerrado del `2046-R2` y las cinco
dan `1057` exacto.** No es decoración: significa que **ninguna de las cinco ha
tocado el texto de su licencia**, así que el riesgo de licencia de la capa
agéntica de este plano es **nulo y medido, no supuesto.**

### 🔴 Lo que NO hay, dicho como ausencia medida y no como silencio

1. **Ni un agente que lleve el inventario de claves.** Cero en las ocho
   consultas. El canje es el eslabón donde el dinero se pierde y **no tiene
   capa agéntica en ninguna de las doce industrias de esta flota.**
2. **Ni un agente que revoque.** `chargeback dispute management` = 26 repos,
   **techo 1 ★, y de los cuatro primeros NINGUNO declara licencia**
   (`DimitryIvaniuta/chargeback-dispute-workflow-secure` 1 ★,
   `nepodeveloper/clearcase-dispute-platform` 1 ★,
   `Suhanatamboli/drishti-ai-risk-manager` 1 ★,
   `dippydee0110/DisputeResolution_ChargebackManagementTool` 0 ★). **Un tier sin
   licencia no es un tier: es código que no se puede embarcar.**
3. **Ni un agente de mercado gris.** Ningún repo del censo vigila precio,
   procedencia ni duplicado de llave en los revendedores.

### La asimetría regional de la capa agéntica, que es la que decide el catálogo

**La capa agéntica es GLOBAL y el deber que debe cumplir NO LO ES.** El agente
que pide un lote de claves en Steamworks hace lo mismo en los cuatro planos
regionales; **lo que cambia es qué puede hacer el comprador con la llave
después**, y eso parte el catálogo en dos:

- **EMEA / North America:** la llave digital **no se puede revender**, por
  caminos doctrinales OPUESTOS (ver `intel/market.md` de este pass). ⇒ el
  agente útil es el que **prueba la asignación**, no el que la mueve.
- **APAC (Japón):** revender una clave **sin autorización del titular** es acto
  de competencia desleal tipificado. ⇒ el artefacto que vende es el
  **registro de autorización por lote**, que no existe en abierto.
- **LATAM (Brasil):** el videojuego está **definido por ley como programa de
  ordenador**, y aun así no hay agotamiento que heredar. ⇒ el entregable es
  **expediente contractual**, no software.

⇒ Recetas **153**-**157** de este pass.

## 🆕 2026-12-10 — pass cycle 45: **el plano del RELOJ DE LA SESIÓN** — el deber de INTERRUMPIR la partida existe con cinco relojes distintos en APAC, como HERRAMIENTA OBLIGATORIA en Brasil y como NADA en Norteamérica, y toda la oferta abierta que lo implementa son **diez piezas, máximo 185 ★, la más estrellada MUERTA desde 2022 y la única completa AGPL**

**Frontera con los cycles 13, 20, 33, 43 y 44, declarada antes de enumerar.** El
cycle 13 midió **el dato de edad** —*quién* es el jugador—. El cycle 20, **el
camino del dinero** hacia dentro —*cuánto* paga—. El cycle 33, **el pago al
creador**. El cycle 43, **el anuncio**. El cycle 44, **la cuenta robada** —qué
pasa cuando otro entra como él—. Este pass mide la sexta cosa, y es la única de
las seis que es **una magnitud continua y no un suceso**: **CUÁNTO TIEMPO LLEVA
JUGANDO, y de quién es el deber de cortarle.**

**Censo de virginidad ANTES de buscar**, con `grep -rwFio` sobre las **42.926
líneas** de los 8 ficheros KB: `time limit` **0**, `screen time` **0**,
`parental control` **0**, `spending limit` **0**, `wellbeing` **0**, `gaming
disorder` **0**, `ICD-11` **0**, `Kagawa` **0**, `playtime` **5**, `curfew`
**4**, `shutdown` **1**. 🔵 **Lo que NO era virgen se declara, y es mucho:**
`menor` **46**, `NPPA` **45**, `ECA Digital` **28**, `15.211` **23**,
`real-name` **7**, `parental consent` **6** — es decir, **esta KB ya tenía la
EDAD y el CONSENTIMIENTO del menor; lo que no tenía es el RELOJ.** Tres planos
previos cubren la accesibilidad (`cuerpo`, `oído`, `glifo`) y por eso
`accessibility` da 19, `CVAA` 17 y `EAA` 18: **no son este plano.**

### 🔴 El deber, región por región, y las cuatro no responden a la misma pregunta

| Región | ¿Fija un LÍMITE de tiempo? | ¿Obliga a dar la HERRAMIENTA? | Instrumento medido |
|---|---|---|---|
| APAC | ✅ **Sí, y en horas de reloj** | parcial | China NPPA 2021; Vietnam Decreto 147/2024/ND-CP |
| LATAM | 🔴 **No** | ✅ **Sí, y por defecto activada** | Brasil Lei 15.211/2025 (ECA Digital) + Decreto 12.880/2026 |
| EMEA | 🔴 **No** | 🟡 derecho a **DESACTIVAR** la función | Propuesta DFA **COM(2026) 1100 final**, 11-11-2026, art. 17 + EU KIDS Act |
| North America | 🔴 **No** | 🔴 **No** (proyecto de ley, no norma) | leyes estatales de tienda de apps: edad y consentimiento, no reloj |
| MEA | 🔴 **No** | 🔴 **No** | el deber es **CLASIFICAR**: GAMR (SA), NMA (EAU), FPB (ZA) |

🥇🥇🥇 **La tesis del pass, y es de arquitectura, no de cumplimiento: las dos
regiones que SÍ obligan lo hacen en los dos extremos opuestos de la pila.** APAC
pone el límite **en el servidor del operador** —China verifica con nombre real y
corta a las 21:00; Vietnam obliga al *proveedor* a cortar a los 60 min por juego
y 180 min por casa—. Brasil pone la herramienta **en la cuenta del padre**, con
el ajuste más protector **por defecto**. ⇒ ***Un mismo juego publicado en Hanói
y en São Paulo necesita DOS relojes que no comparten ni dónde corren ni quién los
arma, y ninguno de los diez repos medidos implementa ninguno de los dos.***

### 🔵 Los cinco relojes de APAC, medidos y distintos entre sí

- **China (NPPA, 2021, vigente):** menores de 18 **sólo** viernes, sábado,
  domingo y festivos, **20:00–21:00** ⇒ **3 h/semana**, con verificación de
  nombre real. Fuente secundaria de 2026 reporta que **71,0 %** de los menores
  juega menos de 3 h/semana, consistente con el tope.
- **Vietnam (Decreto 147/2024/ND-CP, en vigor 25-12-2024):** **60 min por juego
  y día** y **180 min/día en total** entre todos los juegos de un mismo
  proveedor. **Es el único instrumento del mundo medido en este pass que pone un
  tope AGREGADO POR PROVEEDOR**, y eso lo hace imposible de cumplir por
  cliente: exige estado compartido entre títulos.
- **Vietnam, borrador MCST de septiembre de 2026 (NO es ley):** bajaría a
  **60 min/día TOTAL** para menores de 16 y exigiría que **el tutor registre la
  cuenta con los datos del menor**.
- **Corea del Sur:** la *«ley Cenicienta»* de 2011 (apagado 00:00–06:00 para
  menores de 16) **fue derogada**; se sustituye por un modelo de **permiso
  parental**. ⚠️ **El reloj coreano ya NO existe: citarlo como vigente es un
  error de 2021.**
- **Japón:** la ordenanza de la prefectura de **Kagawa** es **orientativa**
  (60/90 min), no sancionadora.

### 🔴 La capa agéntica de este plano: CERO dedicada, y lo digo con el censo delante

**No existe ni un agente de IA para el reloj de sesión.** El censo curado
`"time limit" game minors in:name,description` devuelve **1 repositorio** en todo
GitHub. Lo que sí existe, verificado pieza a pieza hoy, es el sustrato con el que
habría que componerlo — y se publica aquí porque es lo que un *engagement* usaría
el primer día, **no porque implemente el plano**:

| Agente / marco | Repo | ★ | Licencia (leída en bytes) | Último push | Para qué sirve EN ESTE PLANO |
|---|---|---|---|---|---|
| Claude Code Game Studios | [`Donchitos/Claude-Code-Game-Studios`](https://github.com/Donchitos/Claude-Code-Game-Studios) | 42.765 | **MIT** | 2026-11-09 | 49 agentes/72 skills de estudio; el andamio para generar el reloj, no el reloj |
| CrewAI | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | 61.663 | **MIT** | 2026-12-09 | orquestar el agente «vigilante de sesión» multi-jurisdicción |
| LangGraph | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 46.053 | **MIT** | 2026-12-10 | máquina de estados con reloj: el grafo ES el reloj por jurisdicción |
| elizaOS | [`elizaOS/eliza`](https://github.com/elizaOS/eliza) | 19.967 | **MIT** | 2026-12-10 | agente con personalidad para el aviso al jugador y al tutor |
| OpenGame | [`leigest519/OpenGame`](https://github.com/leigest519/OpenGame) | 3.642 | **Apache-2.0** | 2026-09-03 | codificación agéntica de juegos web; banco de pruebas del corte |
| Gymnasium | [`Farama-Foundation/Gymnasium`](https://github.com/Farama-Foundation/Gymnasium) | 12.904 | **MIT** | 2026-12-08 | simular sesiones para probar el corte sin jugadores reales |
| OpenSpiel | [`google-deepmind/open_spiel`](https://github.com/google-deepmind/open_spiel) | 5.656 | **Apache-2.0** (11.358 B) | 2026-12-08 | ⚠️ **slug corregido en este pass**, ver `2045-R3` |
| Unity ML-Agents | [`Unity-Technologies/ml-agents`](https://github.com/Unity-Technologies/ml-agents) | 19.950 | Apache-2.0 **por referencia, 572 B** | 2026-12-09 | el único con integración de motor de primera parte |

🔴 **Y la pieza más estrellada del mundo agéntico NO es utilizable entera:**
[`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT)
(**188.399 ★**, insignia `NOASSERTION`) lleva un `LICENSE` de **8.542 B /
`15955702a48d`** cuya primera línea es *«All portions of this repository are
under one of two licenses»*: **todo lo que está DENTRO de `autogpt_platform/` es
PolyForm Shield 1.0.0 —que NO es open source— y todo lo de fuera es MIT.** ⇒
***La mitad restringida es EXACTAMENTE la plataforma de construir, desplegar y
gestionar agentes, o sea lo único que un estudio desplegaría.*** Es la segunda
reproducción en la flota, y en otra industria, de la forma que `enterprise` pase
47 midió en OpenCTI (el módulo `playbook` propietario dentro de un repo
Apache): **la capa de orquestación es la mitad propietaria.**

### 🥇 La 26ª lección: **el deber se cumple con un reloj, y un reloj es ESTADO COMPARTIDO — por eso la oferta abierta no lo tiene**

Las 25 lecciones anteriores de esta KB son sobre **licencias y procedencia**.
Esta es la primera que es de **arquitectura**, y sale de una medición negativa:
las diez piezas abiertas del plano existen, nueve son permisivas y **ninguna
sirve**, porque todas implementan el reloj **donde el jugador está** (un plugin
de servidor, un demonio de escritorio, un `AccessibilityService` de Android) y
los dos deberes reales del mundo lo exigen **donde el jugador NO está**: el tope
de Vietnam es **por proveedor y entre títulos**, y la herramienta de Brasil vive
**en la cuenta del tutor**. ⇒ ***Un reloj de sesión conforme no es una función,
es un servicio con estado compartido, identidad del tutor y zona horaria legal;
y en el momento en que lo sirves por red, la licencia de la única pieza completa
que existe (`screenguard`, AGPL-3.0) te alcanza por el §13.*** **Esa frase es el
entregable del pass.**

## 🆕 2026-12-09 — pass cycle 44: **el plano de LA CUENTA ROBADA** — 11.138 repos nombran el INICIO DE SESIÓN, 353 el RELLENO DE CREDENCIALES y **1.712 la RECUPERACIÓN sin que haya UN SOLO PRODUCTO entre ellos** — y las cuatro regiones ponen el deber en los dos EXTREMOS del suceso mientras la pérdida medida ocurre EN EL MEDIO

**Frontera con los cycles 13, 20, 33 y 43, declarada antes de enumerar.** El
cycle 13 midió **el dato de edad** —quién es el jugador—. El cycle 20, **el
camino del dinero** hacia dentro. El cycle 33, **el pago al creador** —el dinero
que sale—. El cycle 43, **el anuncio** —el dinero que entra por su atención—.
Este pass mide la quinta cosa: **la CUENTA como objeto de valor y de deber.** No
quién es el jugador, no cuánto paga: **qué pasa cuando otro entra como él y se
lleva un inventario que tiene precio de reventa.** Censo previo con `grep -rwFio`
sobre 41.600 líneas: `passkey` **0**, `WebAuthn` **0**, `MFA` **0**,
`credential stuffing` **0**, `account takeover` **0**, `account recovery` **0**,
`password reset` **0**, `recovery` **0**, `social engineer` **0**, `CAPTCHA`
**0**, `rate limit` **0**, `PCI DSS` **0**, `NIS2` **0**, `CERT-In` **0**,
`SIM swap` **0**, `2FA` **1**. 🔵 **No virgen, y es el sustrato:** `Keycloak`
**18**, `OIDC` **18**, `Ory` **13**, `Zitadel` **11**, `authentik` **9**,
`SuperTokens` **6**.

### ★★★ 1. La forma del plano: 31 a 1 entre autenticar y defender, y un cero donde está la pérdida

Denominadores de `search/repositories`, medidos el **2026-12-09T01:49Z**:

| Capa | Consulta | `total_count` |
|---|---|---|
| **Autenticar** | `passkey` + `webauthn` | **11.138** |
| **Encarecer el intento** | `bot detection` | 9.021 |
| **Devolver la cuenta** | `account recovery` | 1.712 |
| **Defender del relleno** | `account takeover` | 710 |
| | `rate limiting login` | 438 |
| | `credential stuffing` | **353** |
| **Intersección con videojuegos** | `game account security` | **75** |
| | `passkey game` | **19** |

⇒ **31 repos que prueban quién eres por cada 1 que resiste al que te suplanta.**
Y los **1.712** de recuperación, abiertos uno por uno, **no contienen un solo
producto**: son recuperación de **monedero cripto** por frase semilla
(`UniPassID/SocialRecoveryInterface`, referencia de ERC-7093), **prototipos**
que se declaran prototipos en su propio README
(`DeepikaR10/GovRecovery`: *«synthetic demonstration prototype — not production
government identity infrastructure»*; `yokeshk02/goldred`, puntuador de riesgo
para mesas de ayuda universitarias) y **estudios de caso FICTICIOS que no son
software** (`itsanitarose/Social-Engineering-MFA-Recovery`).

### ★★★ 2. El deber, y está puesto en los DOS EXTREMOS del suceso — nunca en el medio

Esta es la asimetría del pass, y es la primera vez que esta KB la ve con esta
forma: **las cuatro regiones legislan el MISMO suceso en momentos distintos, y
ninguna legisla el momento por el que se pierde la cuenta.**

| Región | Dónde pone el deber | Instrumento y reloj |
|---|---|---|
| **North America** | 🔵 **EN EL INICIO DE SESIÓN**, antes de que pase nada | **NY DFS 23 NYCRR 500.12**: MFA para **cualquier individuo que acceda a cualquier sistema de información**, en vigor desde el **1-nov-2025**. **PCI DSS v4.0.1**: requisitos futuros **obligatorios desde el 31-mar-2025** (8.4.2 MFA al entorno de datos de tarjeta; 6.4.3 scripts de página de pago) |
| **EMEA** | 🔵 **EN EL DESPUÉS** | **GDPR** 72 h · **NIS2** en cascada: **aviso temprano 24 h → notificación 72 h → informe final ~1 mes** |
| **APAC** | 🔵 **EN EL DESPUÉS, y es el reloj más corto del mundo** | **China**, Medidas de la CAC en vigor **1-nov-2025**: **1 h** si es infraestructura crítica, **4 h** el resto de operadores de red desde nivel «relativamente grave» — **un operador de juego cae casi seguro en las 4 h**. **India**, CERT-In: **6 h** desde que se advierte (directivas 28-abr-2022, efectivas 27-jun-2022). **Corea**, Ley de Redes art. 48-3: **24 h** desde el conocimiento, a MSIT/KISA, multa de hasta **30 M KRW** por reincidencia |
| **LATAM** | 🥇 **EL ÚNICO QUE LO PONE DONDE EL VALOR SALE** | **Brasil**, **Portaria SPA/MF 722/2024** (publicada 3-may-2024): **reautenticación multifactor y biométrica** a intervalos definidos, **tras inactividad prolongada**, **al cambiar datos de registro** y **en el cobro (cash-out) por encima de umbrales de riesgo**. Además **ANPD Res. CD/ANPD 15/2024: 3 días hábiles** |

⇒ ***!!! **NORTEAMÉRICA OBLIGA A CERRAR LA PUERTA; EMEA Y APAC OBLIGAN A CONTAR
QUE ENTRARON; BRASIL ES EL ÚNICO QUE OBLIGA A VOLVER A PREGUNTAR «¿ERES TÚ?» EN
EL MOMENTO EN QUE EL VALOR SALE DE LA CUENTA. Y la mesa de recuperación —por la
que pasó la pérdida medida— no la regula NADIE.*** !!!***
🔵 **Y vuelve a invertirse el orden habitual de esta KB, por cuarta vez en siete
passes (cycles 38, 40, 42, 44): el instrumento más fino del plano es de LATAM y
lleva más de dos años publicado.**

### ★★★ 3. El giro: el estado del arte del eslabón que falta es AMPUTARLO

**Las dos casas que más cuentas custodian del mundo no aseguraron la mesa de
recuperación: la cerraron.**

- **GitHub**, en su política de recuperación: *«GitHub does not support any other
  means of account recovery, including social or ID verification, by members of
  GitHub's staff»* — y declara el motivo: **la ingeniería social**.
- **Microsoft** está **retirando SMS y la recuperación de cuenta** de la cuenta
  personal de Microsoft, la misma que autentica **Xbox** (reportes de **mayo de
  2026**).

⚠️ **Y el coste hay que decirlo en la misma frase: sin mesa de recuperación, el
jugador que pierde el segundo factor pierde la cuenta Y EL INVENTARIO.** No es
un hueco de software: es una decisión de producto con un perjudicado concreto.

### 🔴 4. El tier de passkeys en consola: tres de cuatro lo tienen, y el que falta es el que más inventario custodia

| Plataforma | Passkeys | Fuente |
|---|---|---|
| **PlayStation** (PS4, PS5, web) | ✅ | página de soporte propia de Sony |
| **Nintendo** | ✅ hasta **10 passkeys por cuenta** | análisis de proveedor (Corbado, act. sep-2026) |
| **Xbox** / cuenta Microsoft | ✅ desde **may-2024** | Microsoft |
| **Steam** | ❌ **no, al 22-oct-2026** — sigue con Steam Guard y recuperación por correo | **secundaria única, NO verificada en fuente de Valve** |

⚠️ **La fila de Steam es de GRADO SECUNDARIO y de fuente única** (un sitio de
noticias técnicas citando a su vez a un foro). **No se escribe en un SOW sin
comprobarlo en la documentación de Valve.** 🔵 **Pero si se confirma, es el
titular comercial del plano:** la tienda que custodia los inventarios de mayor
precio de reventa del mundo abierto es la única de las cuatro que no ofrece el
factor resistente a *phishing*.

### 🔴 5. La pérdida medida de este plano NO pasó por la autenticación

El caso que el pass encontró con más detalle —**Square Enix / Final Fantasy
XIV**— es relleno de credenciales: la compañía **restringe los accesos de las
cuentas que cree comprometidas** y manda correo con instrucciones de reinicio, y
advierte de que **podría forzar un reinicio de contraseña a TODAS las cuentas**
si los intentos siguen subiendo (aviso oficial en Lodestone).
⚠️ **La FECHA de ese aviso no está confirmada:** una secundaria lo fecha el
**19-oct-2026** y existe un aviso muy parecido de **octubre de 2022**; parte de
la cobertura de 2026 puede estar mezclando los dos. **Se imprime la duda, no se
resuelve.**
🥇 **Y lo que sí es consistente en las fuentes: en PSN los compromisos reportados
se consiguieron PERSUADIENDO AL SOPORTE de que reiniciara las protecciones, no
derrotando el passkey.** ⇒ **el factor resistente a phishing funcionó y la mesa
de ayuda fue el camino.** Es exactamente el eslabón 5 de
`repos/foundations.md`, y es el que no tiene ni norma ni software.

### 🔵 6. Lo que NO es citable de este pass (no heredar como hechos)

1. ⛔ **La fila de Steam** (sin passkeys al 22-oct-2026): secundaria única, no
   verificada en Valve.
2. ⛔ **La fecha del aviso de Square Enix** (19-oct-2026): secundaria única y con
   un precedente de 2022 que la cobertura puede estar confundiendo.
3. ⛔ **El texto exacto de Portaria SPA/MF 722/2024** sobre intervalos de
   reautenticación y umbrales de cobro: **sale de resúmenes de despachos, el
   Anexo IV no está leído.** Es la afirmación más valiosa del pass y la menos
   verificada (`2044-G1`).
4. ⛔ **El deber de notificación de brechas en México:** la nueva LFPDPPP se
   publicó el **20-mar-2025** y rige desde el **21-mar-2025**, con el **INAI
   suprimido** y sus funciones en la Secretaría Anticorrupción y Buen Gobierno;
   **pero si el deber de notificar brechas sobrevivió al texto final NO ESTÁ
   CONFIRMADO** —una fuente lo describe como propuesta previa— y **la
   reglamentación secundaria sigue sin emitirse**. **Hueco declarado, no dato.**
5. ⛔ **Los umbrales de severidad chinos** («relativamente grave»): las fuentes
   los traducen distinto; el nivel exacto que mete a un operador de juego en las
   4 h **no está leído en el texto oficial**.
6. ⛔ **Quién recibe el aviso coreano** (MSIT, KISA o ambos): las secundarias
   discrepan y el Decreto de Aplicación art. 58-2 no está leído.

## 🆕 2026-12-09 — pass cycle 43: **el plano del ANUNCIO** — la capa que COMPRA el anuncio son 1.228 repos, la que CUMPLE EL DEBER sobre él son 16, y la herramienta que el deber necesita **ya la escribió el JUGADOR para auditar al publisher**

**Frontera con el cycle 13 y el cycle 33, declarada antes de enumerar.** El
cycle 13 midió **el dato de edad** —quién es el jugador—. El cycle 33 midió **el
pago al creador** —el dinero que sale del estudio—. Este pass mide una tercera
cosa que no es ninguna de las dos: **el dinero que ENTRA por la atención del
jugador, y qué hay que enseñarle o pedirle antes de cobrarle.** Censo previo con
`grep -rwFio` sobre 40.225 líneas: `in-game advertising`, `ad tech`,
`dark pattern`, `patrón oscuro`, `refund`, `reembolso`, `skin gambling`,
`curfew`, `playtime limit`, `addiction`, `closed caption` = **0 en las once.**

🔵 **Lo que NO era virgen se declara en vez de revenderse:** `matchmaking` **42 —
es la capa de emparejamiento, otro plano**; `publicidad` **27 — casi todo
menciones genéricas**; `loot box` **11 — tabulado como MECÁNICA en el cycle 13,
nunca como OBJETO DE UN DEBER DE PRECIO**; `age verification` 7; `IAB` 4;
`adicción` 4; `social casino` 3; `gacha` 2.

### 🔴 1. El censo, y la asimetría es de 77:1

| Lado | Término | Repos | Techo ★ | Beneficiario |
|---|---|---|---|---|
| Comprar el anuncio | `google ads mcp` | **714** | 9.040 | el que GASTA |
| Comprar el anuncio | `meta ads mcp` | **514** | 9.040 | el que GASTA |
| Subastarlo | `prebid` | 497 | 1.624 | el intermediario |
| Esquema de la petición | `openrtb` | 382 | 531 | el intermediario |
| Transportar consentimiento | `consent management platform` | 277 | 5.802 | el publisher (WEB) |
| **Revelar la probabilidad** | `loot box odds` | **6** | **1** | 🔴 nadie |
| **Agente de consentimiento** | `consent agent gdpr llm` | **4** | — | 🔴 nadie |
| **Auditar patrón oscuro** | `playwright dark pattern audit` | **2** | — | 🔴 nadie |
| **Revelar la probabilidad** | `loot box probability disclosure` | **2** | — | 🔴 nadie |
| **Enseñar el precio real** | `virtual currency ledger game` | **2** | — | 🔴 nadie |
| **Consentimiento parental** | `parental consent sdk` | **🔴 0** | — | 🔴 **CERO** |

⇒ **1.228 repos para comprar el anuncio, 16 para cumplir el deber que recae sobre
él: 77 a 1.** Y no es madurez: enseñar el precio en euros de una gema es más
fácil que subastar una impresión en 100 ms. **Es incentivo** — el eslabón del
deber sólo le quita riesgo al que ya cobró, igual que el registro de
consentimientos del cycle 42.

### 🥇 2. El hallazgo del pass: la capa del deber EXISTE, tiene 108 repos, y apunta al revés

`gacha probability` devuelve **108 repos** —18 veces la capa del deber— y
**ninguno de los ocho primeros por estrellas sirve al publisher.** Techo del
término entero: **10 ★.**

| Pieza | ★ | Licencia | Para quién calcula |
|---|---|---|---|
| [sr229/gacha-prng](https://github.com/sr229/gacha-prng) | **10** | MIT | 🔵 el jugador — mapea el RNG de *Arknights* |
| [zsjy947/PTCG-gacha-simulator](https://github.com/zsjy947/PTCG-gacha-simulator) | 4 | MIT | 🔵 el jugador |
| [allemandi/gacha-engine](https://github.com/allemandi/gacha-engine) | 3 | MIT | 🟡 el diseñador |
| [baqrfrhn/zzz-gacha-simulator](https://github.com/baqrfrhn/zzz-gacha-simulator) | 2 | MIT | 🔵 el jugador — Monte Carlo de *ZZZ* |

⇒ ***!!! **EL SOFTWARE QUE MIDE LA PROBABILIDAD REAL DE UNA CAJA ESTÁ ESCRITO,
ES PÚBLICO Y ESTÁ EN MANOS DE QUIEN DESCONFÍA.** Las *odds* de un estudio son
auditables desde fuera HOY, por 108 proyectos, sin que ningún regulador lo pida.
**El riesgo no empieza con la multa: empieza con el *post* que compara las *odds*
publicadas con las medidas.*** !!!*** 🔵 **Y las tres piezas del censo que SÍ
sirven al deber tienen CERO estrellas las tres:**
[`ndroger1/loot-box-odds-audit`](https://github.com/ndroger1/loot-box-odds-audit)
(MIT, **push HOY**, auditoría piloto de revelación en **KR y GB**),
[`stonedhawk/gacha-odds-pity-auditor`](https://github.com/stonedhawk/gacha-odds-pity-auditor)
(MIT, y «la capa agéntica del deber» es **un fichero de siete *prompts***) y
[`SuryaXyz-art/Lootseal`](https://github.com/SuryaXyz-art/Lootseal) (Apache-2.0,
cajas demostrablemente justas con prueba de conocimiento cero).

### 🔴 3. El tier, y es el SEXTO veredicto que `verticals/solutions.md` no había tenido

**Cuatro zonas de aterrizaje alojables, grandes y vivas — y TODAS copyleft:**
`matomo-org/matomo` **22.090 ★ GPL-3.0**, `plausible/analytics` **30.064 ★
AGPL-3.0**, `revive-adserver/revive-adserver` **1.528 ★ GPL-2.0** (el único
servidor de anuncios abierto y vivo del plano), y `prebid/prebid-server` **596 ★
Apache-2.0** — **la única permisiva, y es sustrato, no plataforma.** ⇒ **en este
plano NO HAY PLATAFORMA PERMISIVA: si el cliente exige entregable propietario
cerrado, el tier se cae entero. Esa decisión es de la semana 1.**

### 🔴 4. La asimetría regional, y por primera vez en 43 passes el orden se INVIERTE

| Región | Qué controla | Estado al 2026-12-09 |
|---|---|---|
| **LATAM / Brasil** | 🔴 **la MECÁNICA y el PERFILADO** (prohíbe la caja; prohíbe perfilar al menor) | 🟢 **VIGENTE desde 2026-03-17** (Lei 15.211/2025, art. 20; Decreto 12.880/2026; fiscaliza la ANPD) |
| **North America** | 🟡 **el CONSENTIMIENTO** (permiso parental *separado* para publicidad dirigida) | 🟢 **EXIGIBLE desde 2026-04-22** (regla COPPA enmendada) |
| **APAC** | 🟡 **la PROBABILIDAD** (publicar las *odds*) | 🟢 **VIGENTE desde 2024-03** (KR, Ley de Promoción de la Industria del Juego) |
| **EMEA** | 🔵 **el PRECIO y el POR DEFECTO** (valor en dinero real; moneda de pago apagada hasta que un tutor la active) | 🔴 **SÓLO PROPUESTA** (DFA, COM(2026) 1100, 2026-11-11) |

⇒ ***!!! **EN LOS 42 PASSES ANTERIORES EMEA LLEGABA PRIMERO Y LATAM CERRABA LA
LISTA. Aquí Brasil lleva 267 días de ley EN VIGOR y la UE no tiene todavía texto
aprobado — y el deber brasileño es además el más duro de los cuatro: los otros
tres obligan a INFORMAR o a PEDIR PERMISO, Brasil PROHÍBE LA MECÁNICA.*** !!!***

### 🆕 5. Y LATAM se parte por la mitad — corrección a 42 passes de esta KB

**Brasil** reguló el ANUNCIO (prohíbe perfilado de menores con fin publicitario,
y análisis emocional y AR/XR/VR con ese fin) **y la MECÁNICA**. **México reguló
la PUERTA y dejó el ANUNCIO fuera A PROPÓSITO:** su Decreto de entornos
digitales seguros (**DOF 2026-10-14**) trae verificación de edad, clasificación
por edad y control parental, y **organizaciones civiles señalaron que NO regula
el modelo de negocio ni la publicidad personalizada a menores.** Lo que sí lo
haría —la reforma de la **LFPDPPP**, con consentimiento expreso y escrito del
tutor y **prohibición de perfilado automatizado con fines publicitarios a
menores**— la **aprobó el Senado el 2026-10-20 y pasó a Diputados: NO es ley.**

⇒ **Dos países de la misma región, el mismo año, y uno prohíbe el perfilado
mientras el otro lo excluye explícitamente.** 📌 **Un juego que opera en Brasil y
México NO puede tener una sola configuración «LATAM».** 🟢 **Y paga la deuda de
`es-MX` que esta KB arrastraba SEIS passes consecutivos.**

### 🔴 6. El deber APAC lleva dos años vigente y se incumple — y está medido en literatura revisada por pares

**Japón:** un estudio de 2026 en las actas de **GachaCon 2026 (DiGRA)** mide que
**sólo el 41,8 % de los juegos con cajas revelaba las probabilidades de TODAS
las cajas**, y encuentra **cuatro juegos con *compu gacha* presuntamente
prohibido** —prohibido allí desde **2012**—. **Corea:** una fuente secundaria
atribuye a un informe del **GRAC del 2026-07-10** un **~40 % de fallo parcial** y
un **14 % que no revela nada** (🔴 **fuente única, NO CITABLE**).

⇒ **El deber de revelar probabilidades no es un riesgo futuro: es un
incumplimiento presente y medido.** 📌 **No se vende como «preparémonos para la
norma», se vende como AUDITORÍA DE UNA OBLIGACIÓN QUE LLEVA DOS AÑOS CORRIENDO.**

## 🆕 2026-12-08 — pass cycle 42: **el plano del ACTOR SINTÉTICO** — la capa que FABRICA la réplica es 373 repos, la que REGISTRA EL PERMISO son 2, y el permiso es lo ÚNICO que regulan las cuatro regiones

**Frontera con el cycle 41 y con el cycle 28, declarada antes de enumerar.** El
cycle 28 midió el *runtime de audio* —el sonido que el juego PRODUCE—. El cycle
41 midió **la voz del JUGADOR en vivo** como objeto de un deber de moderación.
Este pass mide una tercera cosa que no es ninguna de las dos: **la voz y la
imagen de la PERSONA QUE INTERPRETA** —el actor, el locutor, el que hace mocap—
como objeto de un deber de *consentimiento*. No es moderación: es derecho de
imagen, contrato laboral y derecho de autor. Censo previo con `grep -rwFio`
sobre 38.799 líneas: `digital replica`, `replica digital`, `SAG-AFTRA`,
`likeness`, `voice actor`, `actor de voz`, `performer`, `synthetic performer`,
`motion capture`, `mocap`, `voice cloning`, `clonación de voz`,
`consentimiento del actor` = **0 en las trece.**

🔵 **Lo que NO era virgen se declara en vez de revenderse:** `TTS` **85 — es la
capa técnica de síntesis, ya tabulada en el cycle 41**, `NO FAKES` 7, `deepfake`
4, `doblaje` 4, `derecho de imagen` 3, `ELVIS Act` 2, `dubbing` 2,
`right of publicity` 1, `residual` 1, `intérprete` 1.

### ★★★ El censo agéntico del plano, por término, medido hoy en `search/repositories`

| Consulta (`in:name,description`) | Repos | Lectura |
|---|---|---|
| `voice cloning agent` | **373** | la capa que FABRICA la réplica es abundante… |
| `deepfake detection agent` | **101** | …la que la CAZA después existe… |
| `voice watermark` | **81** | …la que la MARCA también… |
| `synthetic performer` | **15** | …el término del oficio casi no devuelve software… |
| `talent rights management` | **4** | …y de los 4, **dos son volcados de texto sin código** |
| `digital replica consent` | **2** | |
| `voice actor consent` | **2** | **y los 2 son el MISMO proyecto en dos cuentas distintas** |
| **`likeness rights management`** | **🔴 0** | **y el registro de derechos de imagen no existe** |

🔴 **373 → 2. Un factor de ~186× entre FABRICAR la réplica y REGISTRAR EL
PERMISO.** Y el permiso no es un detalle del plano: es **lo único que las cuatro
regiones regulan de verdad** (SAG-AFTRA exige consentimiento escrito; China
exige consentimiento previo explícito; México exige autorización expresa, previa
e informada; Dinamarca prohíbe publicar sin consentimiento). ⇒ **La capa abierta
sabe hacer exactamente lo que la ley vigila, y no sabe documentar lo que la ley
exige.**

### 🔴 El censo de la capa de consentimiento, repo a repo — por qué «2» es peor que «0»

Medido hoy, con `size` y `created_at` de la API:

| Repo | ★ | Tamaño | Veredicto |
|---|---|---|---|
| [jsamuelkamau-dot/likenessguard](https://github.com/jsamuelkamau-dot/likenessguard) | **2** | 43.807 KB | El único con volumen real del censo. `NOASSERTION`, 2 forks, creado 2026-04-28. |
| [joey-jam/Timbre](https://github.com/joey-jam/Timbre) | **0** | **2 KB** | «Voice performance rights registry» — **2 KB es un README, no un registro.** |
| [danny-tonni/Timbre](https://github.com/danny-tonni/Timbre) | **0** | 24 KB | 🔴 **Misma descripción y MISMA fecha de creación (2026-03-22) que el anterior: es el mismo proyecto duplicado en dos cuentas.** Sin licencia. |
| [jiggleangelo/vellumgrant](https://github.com/jiggleangelo/vellumgrant) | **0** | 78 KB | MIT. Se autodescribe **«AI-built»** en la propia descripción del repo. |

🟢 **REGLA, y es nueva para esta página: cuando un `total_count` es de un dígito,
NO basta con anotar el número — hay que abrir los repos y contar los
DUPLICADOS.** Aquí el censo dice «2» y la realidad dice **«1 proyecto de 2 KB,
publicado dos veces»**. Un conteo de 2 que son 1 engaña más que un 0 honesto,
porque un 0 manda a construir y un 2 manda a evaluar algo que no existe.

### ⚠️ Trampa de HOMÓNIMO del plano, y es la más caradura que esta KB ha medido

`consent management` devuelve **1.087 repos** y **la cabeza entera de la
distribución es consentimiento de COOKIES**, no de personas:

| Repo | ★ | Licencia | Qué es realmente |
|---|---|---|---|
| [segmentio/consent-manager](https://github.com/segmentio/consent-manager) | 345 | MIT | plugin de consentimiento para `analytics.js` |
| [hypershiphq/react-cookie-manager](https://github.com/hypershiphq/react-cookie-manager) | 281 | MIT | banner de cookies en React |
| [MathRobin/Never-Consent](https://github.com/MathRobin/Never-Consent) | 257 | MIT | extensión para **rechazar** banners GDPR |
| [cliqz-oss/re-consent](https://github.com/cliqz-oss/re-consent) | 105 | MPL-2.0 | extensión de gestión de banners |
| [WordPress/wp-consent-level-api](https://github.com/WordPress/wp-consent-level-api) | 95 | GPL-2.0 | API de nivel de consentimiento para plugins WP |

🔴 **Cero de los cinco tiene nada que ver con el consentimiento de un
intérprete.** «Consent» en open source significa **cookies**. Un equipo que
busque «consent management» para este plano aterriza en *widgets de banner
GDPR* —otro objeto jurídico por completo— y concluirá que la capa existe.
⇒ Se suma al registro de homónimos junto al `VAST` del cycle 33
(*VAST-AI-Research* vs el spec del IAB) y el `ESRB` del cycle 31.

🔵 **Y un segundo homónimo, de la misma consulta:** `provenance agent` devuelve
**2.761** repos, pero es **linaje de DATOS** (data provenance), no procedencia de
contenido. El término útil de este plano es `c2pa`, que devuelve **32**.

🟡 **Y dos repos BASURA que `in:name,description` no filtra:**
[jettbrains/-L-](https://github.com/jettbrains/-L-) (★178, GPL-3.0) es el texto
de un *W3C Strategic Highlights* de 2019, y
[Rastaman4e/-1](https://github.com/Rastaman4e/-1) (★84) son los **términos de
servicio de NiceHash**. Los dos entran en el censo de `consent management` por
contener la palabra en prosa. ⇒ **Un `total_count` incluye volcados de texto con
estrellas; la popularidad no prueba que haya código.**

### 🟢 La capa que SÍ se puede usar, y es la de FABRICAR y MARCAR (no la de consentir)

Verificado hoy repo a repo, con la licencia leída por bytes en `raw.../HEAD/`:

| Repo | ★ | Licencia (leída por bytes) | Último push | Para qué sirve en el plano |
|---|---|---|---|---|
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | **28.560** | **MIT** (1.067 B · `c1e82fe06523`) | 2026-11-04 | 🟢 **La única pieza de CLONADO con grant permisivo de punta a punta.** Vendorizable. |
| [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | **14.963** | **Apache-2.0** | 2026-03-17 | Alternativa permisiva con patente concedida. |
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | 814 | **MIT** (1.088 B · `b93be90515cc`) | 2026-11-03 | Marca de agua de AUDIO, payload de 16 bits. |
| [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | 834 | **MIT** (1.087 B · `a45a376fb0fc`) | 2026-11-10 | Lo mismo para VÍDEO. |
| [resemble-ai/Perth](https://github.com/resemble-ai/Perth) | 550 | **MIT** (1.068 B · `4dfc4991c7c5`) | 2026-09-02 | Marca de agua de audio, del mismo autor que Chatterbox. |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 464 | **MIT OR Apache-2.0** (ver trampa abajo) | **2026-12-08 (hoy)** | El manifiesto de procedencia C2PA. |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | 38.065 | **Apache-2.0** (12.331 B · `0e03e3911e0a`) | 2026-12-07 | Captura de landmarks de cara y pose. |
| [laiyingxin2/DADF](https://github.com/laiyingxin2/DADF) | 462 | **MIT** (1.069 B · `5eabac9ffae4`) | 2026-01-06 | Detección de deepfake, permisiva y reciente. |

🔴 **Las tres piezas que NO se pueden embarcar, y las tres tienen más estrellas
que las que sí:**

- [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) — **★38.399,
  la pieza MÁS ESTRELLADA del plano, y su último push es 2025-04-19: lleva ~20
  MESES PARADA.** Su `LICENSE` (1.057 B · `2d29d020b993`) **no tiene línea de
  título**: empieza «Copyright 2024 MyShell.ai» y usa **comillas tipográficas**
  (“Software”) en vez de ASCII. La insignia de la API dice `MIT` igualmente.
- [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) — ★34.068.
  Su `LICENSE` son **19.685 B** (`3109ed8be76e`) y es una **FISH AUDIO COMMUNITY
  LICENSE AGREEMENT, «Version 1.0 — Last Updated: October 13, 2026»**. No es
  OSI. API: `Other`. 🔴 **La licencia se actualizó hace menos de dos meses ⇒
  quien la vendorizó antes tiene un grant DISTINTO del que hay hoy bajo el mismo
  nombre de repo.**
- [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench) — ★1.148, el
  *benchmark* de referencia del plano. `LICENSE` de **43.107 B**
  (`9610a424dece`), un grant propio de la Chinese University of Hong Kong,
  Shenzhen. API: `NOASSERTION`. **El patrón de medir no es permisivo.**

### 🔵 Lo que este pass NO reclama como nuevo

[SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) (★15.736) tiene **código MIT**
(1.068 B · `98230507a05c`) y **TODOS sus checkpoints en `cc-by-nc-4.0`** —
medido en `src/f5_tts/infer/SHARED.md` (10.047 B · `5476805646eb`), incluidos los
modelos comunitarios de finés, francés y alemán. **Eso es exactamente la 22ª
lección del cycle 41 («la licencia que decide si puedes desplegar está en los
PESOS»), reproducida en este plano. Se declara como CONFIRMACIÓN, no como
hallazgo.** ⚠️ Y no pudo leerse en origen: **`huggingface.co` da HTTP 000 desde
este entorno** (el proxy la rechaza), así que la licencia de los pesos se leyó
en la *model card* del propio repo, no en el host de los pesos.

## 🆕 2026-12-07 — pass cycle 41: **el plano de LA VOZ EN VIVO** — la capa agéntica de este plano existe para TEXTO, cae a 10 repos para VOZ, y la pieza más estrellada del censo es un MCP de documentación que no modera nada

**Frontera con el cycle 28 y con el plano de texto, declarada antes de
enumerar.** El cycle 28 midió el *runtime de audio* —el sonido que el juego
produce—; el plano de texto midió la moderación del mensaje escrito y dejó el
**DSA Art. 17 a 0 repos**. Este pass mide la **palabra hablada del jugador como
objeto de un deber**. Censo previo con `grep -rwFio` sobre 37.744 líneas:
`voice chat`, `voice moderation`, `diarization`, `pyannote`, `voiceprint`,
`speaker recognition`, `wiretap`, `two-party consent`, `trust and safety`,
`VAD`, `retention`, `ToxMod`, `Modulate` = **0 en las trece**.

### ★★★ El censo agéntico del plano, por término, medido hoy en `search/repositories`

| Consulta (`in:name,description`) | Repos | Lectura |
|---|---|---|
| `content moderation agent` | **120** | la capa agéntica de moderación EXISTE… |
| `game moderation bot` | **132** | …y tiene variante de videojuegos… |
| `moderation mcp server` | **58** | …y ya se mudó a MCP, como en el cycle 40 |
| `trust safety agent LLM` | **23** | pero el vocabulario profesional del oficio casi no devuelve software |
| **`voice agent moderation`** | **🔴 10** | **y para VOZ se cae por un factor de 12** |

⇒ **La capa agéntica de este plano no es inexistente: es DE TEXTO. Cuando el
objeto es la voz, desaparece.** Y eso encaja con lo que el *pipeline* dice: el
agente entra DESPUÉS del transcriptor, y por eso el plano agéntico de la voz es
en realidad el plano agéntico del texto con un `whisper` delante.

### 🔴 La cima del censo no está en el plano — señuelo nº 5 de esta KB

| Repo | ★ | Licencia | ¿Está en el plano? |
|---|---|---|---|
| [cometchat/docs-mcp](https://github.com/cometchat/docs-mcp) | **160** | Apache-2.0 | 🔴 **NO — es un MCP de DOCUMENTACIÓN de un proveedor** |
| [bas3line/Gopher](https://github.com/bas3line/Gopher) | 88 | **sin licencia** (insignia `NONE`) | 🟡 no verificable para cliente |
| [anjannair/Rufus-Discord-Bot](https://github.com/anjannair/Rufus-Discord-Bot) | 72 | GPL-3.0 | 🔴 copyleft + último push **2023-03-13** |
| [khoren93/debatr](https://github.com/khoren93/debatr) | **17** | **MIT** · 1.072 B · `332a12620aaa` | 🟢 **el primero que SÍ está, y es el techo real del plano** |
| [t0mer/Iris](https://github.com/t0mer/Iris) | 14 | MIT | 🟢 en el plano |
| [Ju0x/discord-voicemessage-moderation](https://github.com/Ju0x/discord-voicemessage-moderation) | 9 | MIT | 🔴 **ARCHIVADO** |

★★ **El salto es la noticia: de 33.334 ★ en el paso de CAPTURA
([Zackriya-Solutions/meetily](https://github.com/Zackriya-Solutions/meetily),
MIT 1.074 B `4a7c284ffd75`) a 17 ★ en el paso de MODERACIÓN = ~1.960×.** No es
que falte software: es que el software está TODO en el extremo que no tiene
deber.

### 🟢 Lo permisivo, vivo y usable que SÍ salió (y es casi todo del extremo de captura)

- [livekit/livekit](https://github.com/livekit/livekit) **22.565 ★** ·
  Apache-2.0 · 11.358 B `cfc7749b96f6` · push **2026-12-07**
- [modelscope/FunASR](https://github.com/modelscope/FunASR) **21.238 ★** ·
  MIT 1.061 B `f382b62dcc61` · push 2026-12-07
- [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) **16.489 ★** ·
  Apache-2.0 11.358 B `cfc7749b96f6` · ⚠️ rama `master`
- [snakers4/silero-vad](https://github.com/snakers4/silero-vad) **10.838 ★** ·
  MIT 1.075 B `2e63e9a38b6e`
- [juanmc2005/diart](https://github.com/juanmc2005/diart) **2.048 ★** ·
  MIT 1.105 B `e459a25bfc32`
- [FluidInference/FluidAudio](https://github.com/FluidInference/FluidAudio)
  **3.368 ★** · Apache-2.0 **11.357 B `c71d239df917`** — ⚠️ **hash
  byte-idéntico al que `energy-kb` registró para
  `OpenESPI-GreenButton-Java` en el pase 36: confirmación CRUZADA ENTRE KBs**

⚠️ **Y la advertencia que vale más que la lista:** las once licencias de arriba
son de **CÓDIGO**. Las de **PESOS** viven en `huggingface.co`, que **no resuelve
desde este entorno** (`ENOTFOUND`). `pyannote` es MIT en el repo y sus pesos se
reportan **CC-BY-4.0 con puerta**: eso es SECUNDARIO y así queda etiquetado.


## 🆕 2026-12-06 — pass cycle 40: **el plano de LA PATENTE QUE LA LICENCIA NO DA** — la capa agéntica existe, es permisiva y está entera en MCP, pero las dos piezas más capaces del plano **exigen una clave de un tercero para responder**

**Frontera con el cycle 38 y el cycle 39, declarada antes de enumerar.** El
cycle 38 inventarió **qué lleva el build** (SBOM/SPDX) y el cycle 39 clasificó
**si ese build puede salir del país** (control de exportaciones). Este pass
pregunta la tercera cosa, que no es ninguna de las dos: **qué hay que PAGAR por
lo que lleva dentro, aunque todas las licencias del repo sean permisivas.**
Censé el plano con `grep -rwF` ANTES de buscar en la web y dio **CERO ABSOLUTO
en siete anclas**: `FRAND` 0, `SEP` 0, `essential patent` 0,
`standard-essential` 0, `standard essential` 0, `patent pool` 0, `Avanci` 0.
⚠️ **`patente` daba 27 y por eso lo abrí antes de declarar virginidad: las 27
son prosa sobre la CLÁUSULA DE CONCESIÓN DE PATENTE DE Apache-2.0**, y la línea
133 de `agents/top.md` dice literalmente que esta KB «**no ubicó** ninguna
reivindicación de patente». El plano estaba virgen y la anclas lo confirmaron
las dos veces.

### 🏆 Los cinco servidores MCP verificados — los cinco permisivos, y los dos mejores con clave ajena

| Pieza | Repo | Licencia (leída por bytes) | ★ | Qué resuelve | Último push |
| --- | --- | --- | --- | --- | --- |
| **Claude-Patent-Creator** | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) | ✅ **MIT** (`LICENSE`, 1.069 B, `49964915ba74`) | **224** | MCP + plugin; RAG sobre MPEP/USC/CFR, prior art, BigQuery | 2026-11-26 |
| **patent-literature-search-mcp** | [patsnap/patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp) | ✅ **Apache-2.0** (`LICENSE`, 11.357 B, `c71d239df917`, APPENDIX=1) | **88** | WIPO · EPO · USPTO · CNIPA · JPO · KIPO en una interfaz | 2026-08-06 |
| **patent_mcp_server** | [riemannzeta/patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) | ✅ **MIT** (`LICENSE.md`, 1.076 B, `939051339301`) | **87** | FastMCP sobre fuentes USPTO; búsqueda por cesionario y por CPC/IPC | 2026-11-30 |
| **OPS-patent-search-mcp** | [navisbio/OPS-patent-search-mcp](https://github.com/navisbio/OPS-patent-search-mcp) | ✅ **MIT** (`LICENSE`, 1.066 B, `e793700c747c`) | **23** | EPO OPS: familia, estado legal, texto de reivindicaciones. **No afiliado a la EPO** | 2026-12-01 |
| **mcp-uspto** | [cmanohar/mcp-uspto](https://github.com/cmanohar/mcp-uspto) | ✅ **MIT** (`LICENSE`, 1.072 B, `a6431cd5b826`) | **1** | USPTO: patentes, marcas, cesiones y PTAB; **núcleo sin clave** | 2026-04-28 |

🔴 **LA ASIMETRÍA QUE DECIDE UNA ELECCIÓN DE STACK, Y NO ESTÁ EN LA INSIGNIA:**
las **dos** piezas de mayor cobertura del plano —`patsnap` (seis oficinas) y
`Claude-Patent-Creator` (EPO OPS + BigQuery)— son **permisivas en el código y
exigen credencial de un tercero para devolver un dato**: clave Patsnap la
primera, par clave/secreto de EPO OPS la segunda. **La única que responde algo
sin credencial es `mcp-uspto`, que tiene 1 ★.** ⇒ **Es el mismo patrón que el
cycle 39 midió con `yente`/`OpenSanctions` y que el cycle 33 midió en el pago
al creador: en las capas de cumplimiento, la licencia del CLIENTE es permisiva y
el ACCESO AL DATO es el producto. Tercera confirmación, en un plano nuevo.**

### ⛔ Las tres piezas que NO tabulo, y por qué — con la medida en la mano

- **[prashantshukla01/Patent-Gap-Finder_MCP](https://github.com/prashantshukla01/Patent-Gap-Finder_MCP)** — 6 ★, `NOASSERTION` en la API y **SIN fichero de licencia en la raíz** (seis nombres probados, `README.md` da 200 como control de que la rama resuelve). No es permisivo: es **indeterminado**.
- **[myownipgit/mcp-server-patent](https://github.com/myownipgit/mcp-server-patent)** — 3 ★, `license: null`, **`size = 0 KB`**, creado y abandonado el mismo día (2024-12-18). Es una configuración, no una pieza.
- ***!!! **[mrxujiangtao200011-crypto/mcp-patents](https://github.com/mrxujiangtao200011-crypto/mcp-patents)** — **VIVO por `git ls-remote` y SIMULTÁNEAMENTE INVISIBLE AL CANAL DE BÚSQUEDA**: `repo:` da `total_count=0` **y `user:` también da `total_count=0`**, o sea que **el dueño entero está fuera del índice**. Sin ★ ni licencia verificables **no se tabula** — pero tampoco se declara inexistente, porque existe. **Es T183 y es el fallo de instrumento más peligroso de este pass** !!!***

### 🥇 La banda MIT más estrecha medida hasta ahora en la flota, y confirma la causa en vez de la constante

Mis cuatro cuerpos MIT dan **1.066 · 1.069 · 1.072 · 1.076 B — diez bytes de
dispersión total**, la banda más cerrada que esta flota ha publicado (el cycle
39 dio 1.067-1.208 sobre cuatro, y `enterprise` 40 dio 1.062-1.128 sobre
veintiuno). **Y la razón es exactamente la que `enterprise` 40 identificó: los
cuatro son MIT de UN SOLO TITULAR.** El cycle 39 rompió su propio techo por 80 B
con `opensanctions`, que lleva **dos**. ⇒ **La banda no es una constante del
texto MIT, es «el texto MÁS un nombre propio», y por eso estrecha cuando los
nombres se parecen y se rompe cuando hay dos. NO LA PUBLIQUES COMO UMBRAL.**

### 🟢 Higiene de organización, null-safe y cuadrada — y FALSIFICA la regla del cycle 39

Medí tres organizaciones con la forma null-safe (`if .license == null then
"SIN-LICENCIA" else ... end`) y **cuadrando la suma**:

| Organización | Repos | Con licencia nombrable | % | Suma |
| --- | --- | --- | --- | --- |
| `AOMediaCodec` | **29** | 7 (1 BSD-2 + 6 BSD-3-Clause-Clear) | **24 %** | 1+6+9+13 = 29 == `total_count` ✅ |
| `fraunhoferhhi` | **49** | 8 (2 BSD-3-Clear, 2 MIT, 2 CC0, 1 Apache, 1 GPL-3) | **16 %** | 8+20+21 = 49 == `total_count` ✅ |
| `aboutcode-org` | **109** | 22 de los 100 servidos | **22 %** | suma = **100 = `items`, NO 109 = `total_count`** ⚠️ |

***!!! **DOS COSAS, Y LAS DOS CORRIGEN NOTAS HEREDADAS.** (1) **La regla del
cycle 39 queda FALSIFICADA**: decía que lo que predice la higiene es «el tamaño
y el PROPÓSITO ÚNICO» (8 repos monotema ⇒ 100 %). **`AOMediaCodec` tiene 29
repos y UN SOLO tema —la familia de códecs AV1— y da 24 %.** El propósito único
no predice nada. (2) **La instrucción heredada «cuadra la suma contra
`total_count`» FALLA en silencio en cuanto la organización pasa de 100 repos**:
`per_page=100` corta el listado y la suma cuadra contra `items`, no contra
`total_count`. **La forma correcta es cuadrar contra `items|length` Y COMPARAR
`items` CON `total_count` PARA DETECTAR EL CORTE.** Sin ese segundo paso,
`aboutcode-org` parecería tener 9 repos sin contabilizar !!!***

🔴 **Y la ironía es medida, no retórica: `aboutcode-org` es la organización que
MANTIENE ScanCode, el detector de licencias de referencia de la industria, y es
la que peor se deja detectar.** Ver T182.

## 🆕 2026-12-06 — pass cycle 39: **el plano de la ADUANA DEL BINARIO** — la capa agéntica de este plano existe pero es DIMINUTA (3 ★), y la pieza más estrellada que un equipo usaría primero tiene insignia MIT sobre datos NO COMERCIALES

**Frontera con el cycle 33 y el cycle 38, declarada antes de enumerar.** El
cycle 33 tabuló el cribado del **pagado** (`yente`, `followthemoney`); el cycle
38 tabuló **inventariar lo que lleva** el build (SBOM/SPDX/`syft`). **Este pass
mide el binario CRUZANDO UNA FRONTERA**: el eje **criptográfico** del inventario
(`CBOM` **0** en 35.979 líneas) y la **denegación por destino** (`GeoIP` **0**,
`OFAC` **0**, `ECCN` **0**, `Wassenaar` **0**, `aduana` **0**).

### Lo nuevo de esta semana, con licencia leída por bytes HOY

| Pieza | ★ | Licencia (byte-leída) | pushed | Papel |
|---|---|---|---|---|
| [cbomkit/cbomkit](https://github.com/cbomkit/cbomkit) | 185 | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | 2026-11-20 | Genera y persiste el CBOM. |
| [cbomkit/sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) | 102 | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | 2026-12-04 | Detecta activos cripto en fuente. |
| [cbomkit/cbomkit-theia](https://github.com/cbomkit/cbomkit-theia) | 52 | **Apache-2.0** (11.357 B · `b40930bbcf80`) | 2026-12-03 | Escanea el artefacto construido. |
| [cbomkit/cbomkit-action](https://github.com/cbomkit/cbomkit-action) | 21 | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | 2026-11-24 | Un CBOM por build. |
| [StanimirTenev/qrp-mcp](https://github.com/StanimirTenev/qrp-mcp) | 3 | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | 2026-11-30 | ★★ **La única pieza AGÉNTICA del plano.** Inventario cripto offline para agentes; el CBOM lleva su cobertura dentro. |
| [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) | 275 | **MIT** (1.126 B · `6c053c96eadc`) | 2026-11-24 | Resolución de entidades (nunca tabulado aquí). |
| [opensanctions/opensanctions](https://github.com/opensanctions/opensanctions) | 894 | ⚠️ **código MIT** (1.208 B · `f5c67549666b`) **· datos `CC-BY-NC-4.0`** | 2026-12-04 | Produce las listas. **La insignia no cubre el dato.** |

★★★ **EL TITULAR DE LA SEMANA, y corrige una fila que esta KB publicó en el
cycle 33:** la capa agéntica de este plano **existe** —`qrp-mcp`, Apache-2.0,
inventario criptográfico local para agentes— pero vive en **3 ★**, mientras la
pieza que un equipo abriría primero (894 ★, insignia `MIT`) **sólo es MIT en el
código**: sus datos son `CC-BY-NC-4.0` y parte de `datasets/` es material que
sus propios mantenedores dicen **no poder licenciar en absoluto**. ⇒ **CUANDO
UNA PIEZA ES UN MOTOR DE CONSULTA, SU LICENCIA NO ES LA LICENCIA DE LA
RESPUESTA.** Re-medí el `yente` del cycle 33 y **reproduce exacto (1.092 B ·
`880bac983029`)**: la fila no era falsa, era **incompleta**.

⚠️ **Tres celdas de granja detectadas y NO tabuladas como oferta limpia**, con
el detector de **recuento de repos · `created_at` · banda de `size`, nunca ★ ni
licencia**: `polycratia` (22 repos, 6 el 2026-09-05 y 6 el 2026-10-19, 21 de 22
entre 51-238 KB) → **granja**; `LATTIX-IO` (18 repos, **13 el 2026-10-07**, 9
entre 30-33 KB) → **granja**; `mpaymenremora` (30 repos, **20 el 2025-10-28**,
banda ancha) → **intermedio, declarado, y su `QuantumSeal` de 51 ★ va marcado.**
**Seis controles negativos dieron REAL** (`cbomkit`, `sbom-tool`, `mvdmanish4`,
`oleg-vdv`, `StanimirTenev`, `CoupDeVent`).

## 🆕 2026-12-05 — pass cycle 38: **el plano del PRODUCTO DEFECTUOSO** — la capa agéntica de este plano es permisiva y real, pero el NOMBRE del plano no devuelve software: devuelve contratos

**Frontera con el cycle 29 y con el cycle 36, declarada antes de enumerar.** El
cycle 29 midió *el invitado* (responsabilidad del host por código ajeno:
aislamiento, DSA, intermediación). El cycle 36 midió el deber de **ciberseguridad**
del CRA (`fabricante` vs `steward`). **Este pass mide el objeto distinto: el DAÑO
CIVIL.** Quién paga cuando el juego —como *producto*— rompe algo, y con qué
prueba. Censo de virginidad con `-w` sobre **34.755 líneas**, corrido ANTES de
buscar: `product liability` **0**, `PLD` **0**, `2024/2853` **0**, `2853` **0**,
`AILD` **0**, `responsabilidad civil` **0**, `producto defectuoso` **0**,
`strict liability` **0**, `design defect` **0**, `tort` **0**, `carga de la
prueba` **0**, `burden of proof` **0**, `indemnización` **0**, `85/374` **0**,
`GPSR` **0**, `recall` **0**, `escrow` **0**, `Copyright Office` **0**,
`human authorship` **0**.

🔵 **Lo que NO era virgen se declara Y SE ATRIBUYE, no se revende.** `responsabilidad`
censó **13 y atribuí las trece**: **siete son topes contractuales de EULA** (el de
**US$10** de AMD, cycle 29/31), **tres** son *responsabilidad del agente por su
output*, **una** es el host de UGC del cycle 33, **una** es el reparto de tiers, y
**una sola dice «responsabilidad de fabricante» — y es la del CRA, es decir
CIBERSEGURIDAD, no daños** (`intel/trends.md:2220`). `Roblox` censó **77 y
ninguna de las 77 es de responsabilidad por producto**. `defectuoso` censó **1 y
es un *instrumento* defectuoso, no un producto**. `daños` censó **4: dos de
copyright (Suno), una de *loot boxes* en Brasil, una de un proyecto de ley de
Washington**. ⇒ **El `-w` decía «ocupado»; la atribución dijo «virgen». El censo
`-w` es NECESARIO Y NO SUFICIENTE, por cuarta vez en la flota.**

### ★★★ Lo primero, porque es un defecto de BÚSQUEDA y no de licencia: **buscar el plano por su propio nombre devuelve TRES repos, y los tres son contratos pegados en un README**

`product liability` en `search/repositories`: **115 en total, 3 con ≥10 ★**. Los tres:

| Repo | ★ | Licencia | `size` | Último push | Qué es REALMENTE |
|---|---|---|---|---|---|
| [Rastaman4e/-1](https://github.com/Rastaman4e/-1) | 83 | `NULL` | **0 KB** | 2021-04-16 | Los **términos de servicio de NiceHash** pegados en la descripción |
| [mdxedia/Awsome-Cash](https://github.com/mdxedia/Awsome-Cash) | 37 | `NULL` | **0 KB** | 2017-04-06 | Unos **Website Terms of Service** traducidos |
| [NestieGuilas/Marketing-Platform-](https://github.com/NestieGuilas/Marketing-Platform-) | 26 | `BSL-1.0` | 11 KB | 2021-07-14 | Los **Google Analytics Terms of Service** |

**La frase «product liability» vive en el *boilerplate* legal, no en el código.**
Un repo que la contiene es, con probabilidad alta, un volcado de contrato.

🆕 **Y ESO RESUCITA UN FILTRO QUE EL CYCLE 37 DECLARÓ MUERTO HACE UN PASS.** El
cycle 37 midió la granja de su plano y escribió que el filtro `size == 0` de
`energy` 31 **«❌ No filtra»** (la granja tenía 5-12 KB). Medido hoy sobre este
defecto: **`size == 0` filtra DOS DE LOS TRES**, y el tercero cae con `push <
2022`. ⇒ **UN FILTRO NO MUERE: DEJA DE SERVIR PARA UNA CLASE DE DEFECTO. `size ==
0` está muerto contra la GRANJA GENERADA y vivo contra el VOLCADO DE CONTRATO.
Al retirar un filtro hay que nombrar la clase contra la que se retira, o el
siguiente pass lo pierde entero.** Corrección directa al cycle 37, medida al pass
siguiente.

⇒ **Consecuencia de método para este plano: hay que buscar por el ARTEFACTO DE
PRUEBA (atestación, provenance, SBOM, log de crash), no por el concepto
jurídico.** Así se encontró todo lo que sigue.

### La capa agéntica del plano: **ocho piezas reales, siete permisivas, y el triaje de crash es un tail de 1-3 ★**

Pares medidos hoy en `search/repositories` (*total* / *con ≥10 ★*):
`sbom agent LLM` **28 / 7**, `vulnerability triage agent LLM` **38 / 3**,
`build provenance attestation` **58 / 5**, `game crash reporting` **96 / 7**,
`crash triage LLM` **20 / 0**, `crash triage agent` **31 / 0**,
`incident postmortem agent LLM` **24 / 0**, `liability agent LLM` **6 / 0**,
`defect evidence compliance agent` **0 / 0**, `release attestation game` **0 / 0**.

| Agente | ★ | Licencia (**byte-leída**) | Push | Qué resuelve de este plano |
|---|---|---|---|---|
| [0sec-labs/0security](https://github.com/0sec-labs/0security) | **1.723** | **Apache-2.0** (`LICENSE-APACHE` 11.323 B · `9b99582fe11a`) | 2026-12-05 | Agentes de revisión de código, seguridad de apps LLM y análisis de dependencias. El más grande de la capa y **el único con push el día de la medición** |
| [Trusera/ai-bom](https://github.com/Trusera/ai-bom) | 370 | **Apache-2.0** (10.758 B · `e55b2cb48c67`) | 2026-05-24 | Descubre cada agente, modelo y API en la infraestructura ⇒ **el inventario de la parte del producto que «aprende»**, que es exactamente la que el PLD señala |
| [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) | 168 | **MIT** (1.063 B · `0188cdf17d4d` → constante **1.020 B** `fe2a9817987f`) | 2026-08-18 | Qué puede alcanzar un agente: escanea configs MCP por secretos y APIs en la sombra |
| [kubernetes-sigs/tejolote](https://github.com/kubernetes-sigs/tejolote) | 75 | **Apache-2.0** (**11.357 B · `c71d239df917`**, plantilla limpia exacta) | 2026-12-01 | **Observa la build y emite la *provenance* SLSA firmada** — el agente que produce la prueba, no el que la lee |
| [NuGuardAI/nuguard](https://github.com/NuGuardAI/nuguard) | 73 | ⚠️ **`NOASSERTION`** (687 B · `fc5b6edb08ce`) | 2026-12-04 | Red-teaming de aplicaciones agénticas. **Ver el aviso de licencia abajo: su fichero DICE «Apache License» y NO ES el grant** |
| [saasvista/aibom-scanner](https://github.com/saasvista/aibom-scanner) | 23 | **Apache-2.0** (10.760 B · `ab02165f6fcd`) | 2026-11-09 | Mapea SDK de IA, servidores MCP y herramientas de agente contra NIST AI RMF / ISO |
| [ByteRay-AI/Xpsd](https://github.com/ByteRay-AI/Xpsd) | 17 | **Apache-2.0** (11.343 B · `6441f37befe9`) | 2026-10-21 | ★ **Triaje de ALCANZABILIDAD: pasa el hallazgo del escáner a un agente LLM que decide si es explotable.** Es, literalmente, la pregunta que decide el defecto |
| [Nathan-Luevano/AutoFTE](https://github.com/Nathan-Luevano/AutoFTE) | **3** | **MIT** (1.071 B · `600cebc05332` → constante **1.020 B**) | 2026-11-13 | Triaje de crash *local-first* para salida de fuzzing: dedup por stack-hash, análisis de mitigaciones del binario |

⚠️ **Y la tabla termina en 3 ★ porque la capa termina en 3 ★.** `crash triage
LLM` da **20 repos y NINGUNO llega a 10 ★**; los mejores son `AutoFTE` (3 ★),
`cpprhtn/raon` (1 ★, MIT), `HenryCooper86/oxfuzz` (1 ★, MIT, push 2026-12-05) y
`feigo808/triagemate` (**0 ★**). `incident postmortem agent LLM` **24 / 0**.
⇒ **El agente que convierte un volcado de crash en una decisión escrita sobre el
defecto NO EXISTE con adopción. Es el hueco más grande de este plano y es
construible: hay dos piezas MIT de 1-3 ★ sobre las que montarlo.**

### 🔴 Tres defectos de licencia medidos hoy, y uno es de MI PROPIO INSTRUMENTO

1. ⚠️ **`in-toto/in-toto` (1.062 ★): su `LICENSE` entero son 560 B y es el
   ENCABEZADO CORTO de Apache-2.0, no el grant.** Texto completo leído: nombra
   «Licensed under the Apache License, Version 2.0» y remite a la URL. **No hay
   texto de concesión en el repo.** La API de GitHub dice `NOASSERTION` **y tiene
   razón**. ⇒ Para un SBOM, `NOASSERTION` es la respuesta CORRECTA aquí, y es la
   tercera vez que esta KB mide un `NOASSERTION` inocente (Receta 83).
2. ⚠️ **`NuGuardAI/nuguard` (73 ★): fichero de 687 B cuya primera línea es
   «Apache License» y que NO CONTIENE Apache-2.0** (el grant son 11.357 B). Es el
   caso **inverso** al anterior: aquí el fichero *nombra* una licencia que no
   lleva. `NOASSERTION` también es correcto. ⇒ **Un fichero llamado `LICENSE` que
   empieza con el nombre de una licencia no es prueba de nada; 687 B lo desmiente
   por aritmética.**
3. 🆕 **EL DEFECTO ERA MÍO, Y LO PUBLICO PORQUE CASI SALE COMO HALLAZGO.** Mi
   primera sonda sobre `0sec-labs/0security` (**1.723 ★**) devolvió
   **`NO-LICENSE-FILE`** y estuve a punto de escribir «repo insignia de 1.723 ★
   sin fichero `LICENSE`», que es el hallazgo del cycle 33 sobre `apache/fineract`.
   **Era falso: el fichero existe y se llama `LICENSE-APACHE`.** Mi lista de
   nombres de fichero no lo incluía. ⇒ **UN VEREDICTO «NO HAY LICENCIA» NO VALE
   MÁS QUE LA LISTA DE NOMBRES CON QUE SE BUSCÓ. Hay que probar `LICENSE`,
   `LICENSE.txt`, `LICENSE.md`, `LICENCE`, `COPYING`, `LICENSE-APACHE`,
   `LICENSE-MIT` y `NOTICE` en TODAS las ramas antes de declarar la ausencia — y
   cotejar siempre contra el campo `license` de la API, que aquí decía
   `Apache-2.0` y era quien tenía razón.** El hallazgo de `fineract` sigue en pie;
   este no era otro caso.

### 🟢 Lo que este pass NO reclama

- ⚠️ **NO leí NI UNA LÍNEA de texto regulatorio primario.** `eur-lex.europa.eu`
  da **HTTP 000 por `curl` Y `ENOTFOUND` por `WebFetch`** — los dos canales, el
  mismo fallo de DNS. **Detalle y consecuencia en `intel/trends.md` (T164) y en
  `intel/market.md`.**
- **No es replicación del cycle 32.** Busqué el patrón «grant permisivo con una
  prohibición en el MISMO fichero» en `backtrace-labs/backtrace-unity` (2.246 B,
  el doble de un MIT) y **NO está**: son **dos avisos MIT apilados**, el del
  plugin y el de la librería JSON vendorizada (Newton-King). Benigno. **Resultado
  negativo declarado, no omitido.**
- Las búsquedas regionales mandadas devolvieron **otra vez mayoritariamente
  *gambling***, con el *State of AI in Gaming 2026* de UNLV/KPMG (83 empresas) al
  frente. **Esta KB ya lo etiqueta como benchmark de *gambling* desde el cycle 36
  y el cycle 37 lo confirmó por tercera vez: ésta es la CUARTA. No se recicla.**

## 🆕 2026-12-05 — pass cycle 37: **el plano de la PARTIDA GUARDADA** — trece piezas reales, y seis cebos que una licencia MIT hacía pasar por repos

**Frontera con el cycle 30, antes de enumerar.** Aquel pass midió *el juego que
muere*. Este mide *el jugador que se va y se lleva el dato*. Censo con `-w`:
`portability` **0**, `save data` **0**, `cross-progression` **0**, `account
migration` **0** sobre 34.384 líneas.

### ★★★ Lo primero, porque afecta a cómo esta KB censa GitHub: **cuatro de los doce primeros resultados por estrellas son repos sin una sola línea de código**

| Repo | ★ | size | Ficheros | **Fuente** | Entrega |
|---|---|---|---|---|---|
| `Boldtheagora/DoomDarkAges-GamePassSteamSync` | 34 | 5 KB | **2** | **0** | `.exe` de release |
| `badgeliontrellis/Avowed-WGSSaveMigrator` | 33 | 5 KB | **2** | **0** | `.exe` de release |
| `Tideuishrink/IndianaJones-GamePassSaveBridge` | 33 | 5 KB | **2** | **0** | `.exe` de release |
| `SplendorEmpress/Expedition33-GamePassSaveBridge` | 33 | 5 KB | — | — | `.exe` de release |

Mismo molde de README (7.915-8.021 B), banner en `postimg.cc`, licencia MIT
**sobre cero fuente**, y texto que coachea al usuario a saltarse SmartScreen.
🔴 **`size==0` y "estrellas a 0" —los dos filtros de `energy` 31— NO los
atrapan.** El test que sí: `fuente==0 ∧ enlace a releases/latest/download`.
Detalle y autocorrecciones en `intel/trends.md` **T161**.

### Las piezas nuevas de esta semana, verificadas por bytes

- **`mtkennerly/ludusavi`** — **MIT**, 6.650 ★, Rust, rama `master`, empujado
  **2026-12-04**. El lector de referencia; ~19.000 juegos, Proton incluido.
- **`mtkennerly/ludusavi-manifest`** — **MIT**, 195 ★. **El activo de datos del
  plano:** el catálogo de dónde vive cada partida.
- **`Z1ni/XGP-save-extractor`** — **MIT**, 997 ★. Abre el contenedor **WGS** de
  Game Pass. **7 ficheros, 1 de fuente: es un script, y es legítimo** — el
  contraste exacto con la granja de arriba.
- **`Liquid-co/OpenSave`** — **MIT**, 277 ★, Go. Sincronización **P2P**; la única
  pieza permisiva de transporte.
- **`rleeon/hoard`** — **AGPL-3.0**, 233 ★, Rust, empujado **2026-12-04**.
  Autoalojable con historial por fichero. 🔴 **La mejor del plano y la que un
  entregable alojado no puede usar.**
- **`mcthesw/game-save-manager`** — **AGPL-3.0**, 1.163 ★. ⚠️ **Rama por defecto
  `dev`.**
- **`TaloDev/backend`** — **MIT**, 107 ★. ⚠️ **Rama `develop`.** Único backend con
  *saves* como primitiva.
- **`Shupian0510/Ludonimbus`** — **MIT**, 28 ★, empujado **hoy 2026-12-05**.
  Vigilar.
- **`stixez/SyncCrate`** — **MIT**, 33 ★. 🔵 **Absuelta por el test de ficheros
  tras sospecha infundada por su recuento de estrellas.**

### ⚠️ Lo que las cuatro consultas regionales mandadas devolvieron, y por qué no es del plano

Las cuatro (`AI gaming {región} 2026 adoption regulation players`) devolvieron
**mayoritariamente *gambling***, encabezadas por el *"State of AI in Gaming
2026"* de UNLV/KPMG (83 empresas). **Esta KB ya lo etiqueta como benchmark de
*gambling* desde el cycle 36. Tercera confirmación; no se recicla como hallazgo.**
Dato reutilizable y declarado como de terceros: ~**80 %** de las empresas
encuestadas usan IA generativa, **1 de cada 5** reporta retorno medible, y la IA
agéntica va rezagada por *compliance* y seguridad del jugador.

## 🆕 2026-12-04 — pass cycle 36: **el plano del VATIO** — quién mide el consumo, con qué instrumento y hacia qué documento

**Frontera con el cycle 27, declarada antes de enumerar.** El cycle 27 (plano del
píxel) vendió el reescalado como trabajo de *FPS* con el ahorro de vatios como
**justificación documental secundaria**, y sólo en EMEA. Este pass es el objeto
distinto: **el instrumento de medida y el documento que lo recibe.** Censo
bilingüe anclado antes de buscar: **14 de 20 sondas en cero exacto**
(`Ecodesign` 0, `standby` 0, `EED/2024/1364` 0, `CSRD/ESRS/scope 3` 0,
`SCI/ISO 21031` 0, `CodeCarbon` 0, `Scaphandre/PowerAPI` 0, `co2.js` 0,
`Green Software Foundation` 0, `RGESN/REEN/ARCEP` 0, `Energy Star` 0,
`TEC` 0, `DPP` 0, `data centre reporting` 0).

### Lo medido hoy, 16/16 URLs verificadas con `ls-remote`, 0 muertas

| Repo | ★ | Licencia (medida) | `pushed_at` | Qué hace, y el límite |
|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | 2.020 | `Apache-2.0` | 2026-07-19 | Agente de métricas de potencia por proceso. **Sin commits desde julio.** |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | 1.960 | `MIT` | 2026-12-02 | El estándar de facto para huella de cómputo. Origen **ML-ops, no gaming**. |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | 500 | ⚠️ `NOASSERTION` → **Apache-2.0 (código) + ODbL (datos)** | 2026-11-17 | Intensidad de red eléctrica. **Ver T152: el copyleft está en los DATOS.** |
| [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | 298 | ⛔ `NOASSERTION` → `LICENCE.md` = **"All rights reserved"** | 2026-01-05 | La especificación SCI, base de **ISO/IEC 21031**. **NO redistribuible: ver T151.** |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | 255 | `BSD-3-Clause` | 2026-12-01 | Toolkit de medición por software. Vivo. |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | 184 | `MIT` | 2026-10-24 | Impact Framework: motor de cálculo declarativo. **El único permisivo de la GSF.** |
| [joular/powerjoular](https://github.com/joular/powerjoular) | 128 | ⛔ `GPL-3.0` | 2026-12-03 | Multiplataforma, por proceso. **Vivo ayer — y NO empotrable en un juego propietario.** |
| [tdurieux/EnergiBridge](https://github.com/tdurieux/EnergiBridge) | 42 | `MIT` | 2026-10-01 | Wrapper CLI a CSV, con GPU. **El calibrador permisivo del plano.** |
| [wtfoliver/UnityEnergySaver](https://github.com/wtfoliver/UnityEnergySaver) | 36 | `MIT` | 2026-08-14 | ★ **Perfiles de energía por inactividad DENTRO de un juego Unity.** El mejor activo del plano: ver T153. |
| [maufadel/EnergyMeter](https://github.com/maufadel/EnergyMeter) | 16 | `MIT` | 2026-11-24 | Estimación CPU/mem/GPU/disco en Linux. |
| [NatLabRockies/WattAMeter](https://github.com/NatLabRockies/WattAMeter) | 5 | `BSD-3-Clause` | 2026-11-11 | RAPL + `nvidia-ml-py`, orientado a experimentos/SLURM. |
| [nsfcac/gpupowermodel](https://github.com/nsfcac/gpupowermodel) | 5 | ⛔ **SIN FICHERO DE LICENCIA** | 2022-08-02 | ☠️ **Muerto hace 4 años.** Referencia, no dependencia. |
| [HLE-C0DE/PowerCost-Tracker](https://github.com/HLE-C0DE/PowerCost-Tracker) | 1 | `MIT` | 2026-02-06 | App Rust/Tauri de coste eléctrico. NVIDIA/AMD/RAPL. |
| [MattiaWasFound/watts](https://github.com/MattiaWasFound/watts) | 0 | `MIT` | 2026-10-05 | ★ **El único medidor en-juego (Unity/.NET).** Su propio README prohíbe publicar su cifra: ver T154. |
| [NicolasREV/gpu-power-monitor](https://github.com/NicolasREV/gpu-power-monitor) | 0 | ⛔ **SIN FICHERO DE LICENCIA** | 2026-11-10 | NVML en vatios durante benchmarks de juego. Vivo pero **sin grant**. |
| [esteban-stafford/sauna](https://github.com/esteban-stafford/sauna) | 0 | ⛔ `GPL-3.0` | 2021-02-04 | ☠️ **Muerto hace 5 años.** |

**Honestidad de conteo: 16 filas porque hay 16 repos reales. Ni 5 ni 20.**

### 🔴 La forma de la oferta, en una frase

**Lo mantenido-y-permisivo es TODO de origen cloud/ML (codecarbon, scaphandre,
powerapi); lo de origen gaming son SINGLETONS de 0–36 ★.** Los dos únicos
activos que corren dentro de un juego embarcado (`UnityEnergySaver`, `watts`)
suman **36 estrellas entre ambos** y los dos son de **autor individual**.
**Cero repos implementan el SGA Standard, la calculadora de Playing for the
Planet o el reporte GCVA** (medido: `sustainable games alliance` devuelve **1**
resultado y es de criptomonedas).

## 🆕 2026-12-04 — pass cycle 35

**Plano: la MÚSICA.** La capa de **derechos sobre el sonido** — identificar la obra,
aclarar quién la posee, declarar su uso, liquidar. **No** es la capa de audio técnica
(`Wwise`/`FMOD`/TTS, cubierta desde hace cycles) ni el glifo (cycle 34). Censo
bilingüe previo: **18 de 19 sondas en cero exacto**.

**El hallazgo agéntico central, y es una ausencia con forma:** **NINGUNO de los 11
agentes localizados es de videojuegos.** Sirven **BGM de tienda** y **producción
audiovisual**. Repite el patrón del cycle 30 (la capa agéntica se fue a *desmontar*
juegos y ninguno los *preserva*): aquí se fue a la música de retail y **ninguno
aclara derechos de banda sonora de un juego**.

**Lo nuevo de método, y ahorra inflar censos (T150): el *tell* del ID de catálogo.**
Tres repos MIT de 0★ y tres dueños distintos parecían tres hallazgos. La primera línea
de sus READMEs dice `RET-C2-307` y `RET-C2-341` — **misma serie numerada, entregas de
un catálogo de ejercicios.** `sha256` distintos (no son copias byte a byte) pero
**cuentan como UNO**. Regla: lee la primera línea del README antes de contar un 0★.

**Nuevos esta semana (medido 2026-12-04):**

| Agente | Licencia | ★ | Señal |
|---|---|---|---|
| [ghchen99/mcp-musescore](https://github.com/ghchen99/mcp-musescore) | MIT | 163 | **El más vivo del tier** (2026-12-02). Partitura como dato para agentes. |
| [23f1002033/ClearFrame](https://github.com/23f1002033/ClearFrame) | MIT | 3 | *Script clearance* de cine: el único que **aclara derechos**, y no es de juegos. |
| [jamilhouston/ai-music-metadata-agent](https://github.com/jamilhouston/ai-music-metadata-agent) | MIT | 0 | Catalogación con **revisión humana en el diseño**. |
| [irvrobbi/APRA-AMCOS-Production-Music-Quote-Agent](https://github.com/irvrobbi/APRA-AMCOS-Production-Music-Quote-Agent) | 🔴 sin licencia | 0 | El único atado a una **sociedad real** (Australia/NZ). No redistribuible. |

**Techo del tier: 163★. Ocho de once filas en ≤3★.** Y `audio identification agent MCP`
devuelve **total=0**: no hay agentes de identificación acústica, porque eso vive en
librerías copyleft.

🔵 **El mejor artefacto del pass no es un agente: es un PULL REQUEST.**
`AndrewDongminYoo/sing_bridge` (★1) registra por escrito la **respuesta de JASRAC**
del 2026-10-30 — que no gestiona derechos de publicación fuera de Japón y que remite
visualización, transliteración **y procesado por IA** al editor de cada obra. **La
mejor documentación pública localizada de la postura de una sociedad sobre IA vive en
un comentario de PR**, porque las sociedades no publican nada (T148).

## 🆕 2026-12-02 — pass cycle 34

**Plano: el GLIFO.** La capa que *dibuja* el idioma: cobertura de caracteres,
*shaping*, subsetting y horneado de atlas. El cycle anterior dejó catalogada la
capa de CADENAS (`i18next` MIT en runtime, Weblate GPL aparte); **esta capa, la
que convierte la cadena en píxeles, estaba virgen** (censo *case-sensitive* con
límite de palabra sobre los 9 ficheros: `font` 0, `OFL` 0, `glyph` 0, `Noto` 0,
`CJK` 0, `subsetting` 0, `XLIFF` 0, `gettext` 0, `ICU` 0, `LQA` 0, `RTL` 0,
`bidi` 0, `pseudolocalization` 0, `Bill 96` 0).

**El hallazgo de la capa agéntica, y es la asimetría del pass:** la herramienta
de localización de juegos **más capaz que existe** reconoce 20+ motores y tiene
12 parsers dedicados — y **no es open source, y veta a Globant por su propio
texto**. Lo único permisivo es un agente genérico que no sabe nada de juegos.

| Agente | ★ (red.) | Licencia **leída por bytes** | Qué hace / por qué importa |
|---|---|---|---|
| [rouges78/gamestringer](https://github.com/rouges78/gamestringer) | 146 | 🔴 **"GameStringer Source Available License" v1.1 (ene-2026)** — 4.419 B `feeadcc4c3cd`. **NO es open source** | 20+ motores reconocidos, 12 con parser dedicado (Unity/BepInEx, Unreal `.locres`+`_P.pak`, Godot, RPG Maker, Ren'Py, GameMaker, Kirikiri, TyranoScript, Bethesda, CRI). **Su propia definición de "Commercial Use" incluye `use by any company or commercial entity`** ⇒ vetado a Globant por nombre, no por interpretación |
| [andrewyng/translation-agent](https://github.com/andrewyng/translation-agent) | ~5,8k | **MIT** — 1.066 B `7d5351e06f58` | Traducir → criticar → revisar (reflexión). **Lo único permisivo y vivo de esta capa, y no sabe nada de juegos**: ni placeholders, ni límites de UI, ni glifos |
| [lord0fturk/RenLocalizer](https://github.com/lord0fturk/RenLocalizer) | n/v | ⚠️ **GPL-3.0-or-later DECLARADO sobre un fichero ALTERADO** — 4.237 B / 91 líneas `36d93c5eb1aa` | Ren'Py. El grant real queda **indeterminado**: ver T144 |
| [martincostello/Pseudolocalizer](https://github.com/martincostello/Pseudolocalizer) | 18 | **MIT** — 1.081 B `e0497cb1266a` | .NET global tool: `.resx`/XLIFF/PO → pseudolocale `qps-Ploc`, +30 % de longitud, acentos, corchetes, espejo RTL. **Es un FORK**: el upstream `anderskaplan/Pseudolocalizer` está VIVO (`f3dca20`) pero **sin fichero de licencia en una escalera de 13 nombres** ⇒ citar el fork, no el origen |
| [tryggvigy/pseudo-localization](https://github.com/tryggvigy/pseudo-localization) | n/v | **MIT** — 1.073 B `223d56238055` | Pseudolocalización en JS (runtime DOM) |
| [zipnosis/pseudolocalization](https://github.com/zipnosis/pseudolocalization) | n/v | **MIT** — 1.061 B `2a33d250fb58` | Primera línea del fichero: `Copyright (c) 2012-2013 Shopify Inc.` — **el titular no es el owner del repo** |

**Hueco agéntico declarado (buscado y vacío):** ningún agente open source que
responda la pregunta del estudio — *¿mi subset dispara el deber de renombrar?*
`fontbakery` sí tiene checks de Reserved Font Name, **pero apuntan al revés**
(ver T140). Y **ningún** rig de pseudolocalización específico de motor de juego
en GitHub: los cuatro que existen son .NET, JS, Dart y Ruby, y el único
integrado en un motor (Unity Localization) **no es open source**.

*Método: existencia por `git ls-remote` (control negativo DEAD obtenido de
verdad: `translate/translate-toolkit` NO EXISTE). Licencias por **bytes del
fichero** (`wc -c` sobre FICHERO, nunca sobre `$(curl)` — lección del cycle 33
**reconfirmada por reproducción**, ver T145-nota). ★ **redondeadas**: el canal
exacto (`gh api`) está denegado para repos fuera de la sesión; se marca `n/v`
donde no se midió, en vez de inventar precisión. 2026-12-02.*

## 🆕 2026-12-01 — pass cycle 33

**Plano: el PAGO AL CREADOR.** El dinero que **sale** hacia quien hizo el
contenido: libro mayor, rail de payout, cribado del pagado, retención y reporte.
Licencias **byte-leídas** del fichero (`wc -c` sobre FICHERO, nunca sobre
`$(curl)`), ★ y `pushed_at` por `gh api -X GET search/repositories -f
q='repo:owner/name'`.

| Agente / MCP | ★ | Licencia (bytes · sha256-12) | `pushed_at` | Nota del pass |
|---|---|---|---|---|
| [devaccuracy/ledgerforge](https://github.com/devaccuracy/ledgerforge) | 228 | **Apache-2.0** (10.749 B · `6482517c7ac2`) | 2026-10-16 | Libro mayor de payouts con **límites de gasto y aprobaciones impuestos por el servidor para agentes** + MCP. Byte-idéntico a `blnk`. |
| [opensanctions/yente](https://github.com/opensanctions/yente) | 189 | **MIT** (1.092 B · `880bac983029`) | 2026-11-30 | Cribado sanciones/PEP: el gate del pagador sobre el pagado. |
| [opensanctions/followthemoney](https://github.com/opensanctions/followthemoney) | 125 | **MIT** (1.148 B · `1fafc45578ac`) | 2026-12-01 | Modelo de entidades de `yente`. Dos titulares en el mismo MIT. |
| [machulav/accountant24](https://github.com/machulav/accountant24) | 71 | **Apache-2.0** (11.358 B · `c95bae1d1ce0`) | 2026-09-25 | Agente contable sobre `hledger`. **Longitud canónica, hash NO canónico.** |
| [botwallet-co/mcp](https://github.com/botwallet-co/mcp) | 4 | **Apache-2.0** (10.763 B · `d075c67c8bfb`) | 2026-11-20 | Autonomía financiera para agentes. Señal de categoría, no dependencia. |
| [SaiKrishnaMulukutla/payments-mcp-server](https://github.com/SaiKrishnaMulukutla/payments-mcp-server) | 0 | ⛔ **SIN LICENCIA** (ausencia probada 3×6) | 2026-11-13 | Reembolsos marcados `destructive`, alcances read-only. **La forma correcta, no entregable.** |

**Lo nuevo de la semana, en una línea:** la capa agéntica de pagos **existe y es
permisiva**, pero **ninguna pieza determina el deber fiscal**; lo que lo
determina (Avalara *Agentic Tax and Compliance*, SAP Joule) **es propietario sin
excepción medida**.

🔴 **Dos defectos de instrumento anotados para no pagarlos dos veces:**
1. `mustangproject/mustangproject` **no existe** — `git ls-remote` responde
   `could not read Username`, que en este canal es **como se ve un 404**, no un
   problema de credenciales. El repo es **`ZUGFeRD/mustangproject`** (504 ★).
   Cazado con el gate de nombre canónico (Receta 78).
2. Un `while read` que escribía su temporal a una ruta **inexistente** declaró
   **20/20 repos DEAD** en la primera corrida. **Todos los 20 estaban vivos.**
   Un barrido de existencia que devuelve *todo muerto* es un fallo del
   instrumento, nunca un dato: **si el `0%` es sospechosamente redondo, revisar
   el script antes de escribir el hallazgo.**

---
## 🆕 2026-12-01 — pass cycle 32

**Plano: el TORNEO.** De la inscripción al premio, pasando por quien certifica
el resultado. Licencias **byte-leídas** del archivo (`wc -c` sobre FICHERO, nunca
sobre `$(curl)`), ★ y `pushed_at` por `gh api -X GET search/repositories -f
q='repo:owner/name'`.

| Agente / MCP | ★ | Licencia (bytes · sha256-12) | `pushed_at` | Nota del pass |
|---|---|---|---|---|
| [opgginc/opgg-mcp](https://github.com/opgginc/opgg-mcp) | **109** | **MIT** (1.062 B · `224399f87abc`) | 2026-11-19 | El techo agéntico del plano, y es **consulta**: no toca un bracket |
| [magnusquest/startgg-mcp](https://github.com/magnusquest/startgg-mcp) | 1 | **Apache-2.0** (**11.349 B** · `7499dbd79f7e`) | 2026-04-17 | 🔴 **El único que ESCRIBE el resultado** (reporta ganadores de un set). 1 ★ |
| [tomo789/startgg-mcp-server](https://github.com/tomo789/startgg-mcp-server) | 0 | **MIT** (1.088 B · `ed8a74da39b6`) | 2026-09-08 | Read-only sobre el GraphQL de start.gg |
| [okeahdavid/vlr-stats-mcp](https://github.com/okeahdavid/vlr-stats-mcp) | 0 | **MIT** (1.062 B · `bd1e1e78cb74`) | 2026-07-05 | VALORANT vía VLR.gg |
| [resilientbeast/grid-esports-mcp](https://github.com/resilientbeast/grid-esports-mcp) | 1 | 🟡 **ENUM=0** (2 ramas × 5 nombres) | 2026-02-01 | Requiere API key de GRID: dato propietario |
| [KerolosAdib/startgg-mcp](https://github.com/KerolosAdib/startgg-mcp) | 0 | 🟡 **ENUM=0** | 2026-10-19 | Tercer MCP de start.gg ubicado |
| [maxgfr/bracketeer](https://github.com/maxgfr/bracketeer) | 3 | **MIT** (1.063 B · `5488915b297d`) | 2026-11-02 | 🟢 Motor + `skills/bracketeer/SKILL.md` (**7.933 B, verificado**) + MCP anunciado |

**Lo que mide este pass:** **110 ★ del lado que LEE** un esport
(109+1+0) contra **1 ★ del lado que lo OPERA** (1+0+0). **110 a 1**, y es la
**cuarta repetición consecutiva** de la misma forma tras el 77:1 del cycle 28,
el *"escriben mods / ninguno revisa"* del 29 y el *"desmontar / no preservar"*
del 30.

🔴 **Y la 16ª lección de licencia de esta KB, del tier de clasificación:**
`sublee/trueskill` (**803 ★**) es **BSD-3 limpio en 2.171 B** y su **primera
sección** (`Caution`) dice que **Microsoft sólo permite Xbox Live o proyectos no
comerciales** usar la marca, con el autor recomendando *"find another rating
system"* si el proyecto es comercial. **Badge `NOASSERTION`.** Primer caso medido
donde el grant es permisivo y completo **y el mismo archivo veta el uso
comercial por una vía que no es el derecho de autor**. Remedio permisivo real:
`openskill.py` (378 ★, MIT 1.068 B) y `openskill.js` (262 ★, MIT 1.100 B).

🔴 **404 listados como vivos:** `opgginc/esports-mcp` (en awesome.ecosyste.ms y
glama.ai) y `VashSoftware/vash-esports`.

## 🆕 2026-11-30 — pass cycle 31

**Plano: el DICTAMEN.** Quién autoriza a *vender* un juego terminado en un
territorio. 18 direcciones verificadas por `ls-remote` **después** de escribirlas,
0 muertas, con **control negativo deliberado** (un slug inexistente que dio DEAD).
Licencias leídas **byte a byte** desde `raw.githubusercontent.com`, sondeando
`main`/`master`/`develop` × 8 nombres de archivo.

### 🔴 El hallazgo del plano: la capa agéntica SÍ llega al dictamen — pero sólo donde una PLATAFORMA publicó una API

La predicción razonable era *"el dictamen no se automatiza"*. **Es falsa, y el
límite real es mucho más útil:** la declaración de edad es alcanzable desde un
agente **exactamente donde Apple y Google expusieron un campo de API**, y **cero
veces** donde un **Estado** publicó un régimen con formulario web.

| Agente / servidor MCP | ★ | Licencia (verificada byte a byte) | Último push | ¿Toca el dictamen? |
|---|---|---|---|---|
| [zelentsov-dev/asc-mcp](https://github.com/zelentsov-dev/asc-mcp) | 93 | ✅ **MIT** (1.074 B, `main/LICENSE`) | 2026-11-24 | 🟢 **Sí, y es el más profundo del tier.** Expone `app_versions_get_age_rating_declaration`, `app_versions_update_age_rating` y —la pieza que importa— `app_versions_list_territory_age_ratings`: *"List **calculated** age ratings by territory"*. 502 tools declarados. |
| [tunaarikaya/magaza-mcp](https://github.com/tunaarikaya/magaza-mcp) | 107 | ✅ **MIT** (1.068 B) | 2026-11-30 | 🟢 **Sí, las dos tiendas.** `appstore__yas_derecelendirme` *"reads or fills in the age rating questionnaire (Apple's **2025 questions**)"*. Push de **hoy**. |
| [mikusnuz/app-publish-mcp](https://github.com/mikusnuz/app-publish-mcp) | 42 | ✅ **MIT** (1.065 B) | 2026-10-19 | 🟢 **Sí, y documenta la excepción territorial**: *"**Korea** age-rating overrides now also support `ALL` and `TWELVE_PLUS`"*. 91 tools. |
| [FidelisMM/shipstores](https://github.com/FidelisMM/shipstores) | 22 | ✅ **MIT** (1.072 B) | 2026-11-19 | 🟡 Parcial: expone `age_rating`, sin cuestionario por territorio. *"Ship iOS and Android apps from your AI agent."* |
| [appeeky/google-play-console-cli](https://github.com/appeeky/google-play-console-cli) | 41 | ✅ **MIT** (1.101 B) | 2026-10-20 | 🔴 **No.** CLI + MCP + SDK de Play Console, **sin** ninguna mención de age rating en el README. Sirve para el envío, no para el dictamen. |

### ⛔ La trampa del tier: 500 ★ archivados, y el vivo más grande tiene 107

Reaparición de la **T74** a escala, y la primera vez en esta KB que **los dos
repos más estrellados de un tier están archivados a la vez**:

| Repo | ★ | Licencia | Último push | Estado |
|---|---|---|---|---|
| [JoshuaRileyDev/app-store-connect-mcp-server](https://github.com/JoshuaRileyDev/app-store-connect-mcp-server) | **332** | ✅ MIT (1.068 B) | 2025-09-02 | ⛔ **`archived=true`** + **~15 meses** sin push |
| [antoniolg/play-store-mcp](https://github.com/antoniolg/play-store-mcp) | **168** | ✅ MIT (1.065 B) | 2026-11-06 | ⛔ **`archived=true`** con push de **hace 24 días** — archivado *vivo*, el peor caso para un lector que ordena por fecha |

**Regla operativa:** en este tier, **ordenar por ★ elige un repo archivado 2 de 2
veces**. `archived` es una columna obligatoria, no un adorno — y `pushed_at`
reciente **no** descarta el archivado.

### 🟢 Control negativo y gaps medidos

- **Agente que responda el cuestionario de un ESTADO: CERO.** Sondeado para los
  cuatro regímenes con portal propio —**ClassInd** (autoclasificación, Brasil),
  **IGRS** (autoevaluación web, Indonesia), **GCRB/GRAC** (Corea) y **NPPA**
  (China)—: ningún repositorio, con ninguna licencia, en ninguna ★. No es
  escasez: es **ausencia de API a la que agarrarse**.
- **Agente de certificación de consola: CERO, y por una razón nueva.** Ver
  `repos/trending.md` de este pass: el requisito de Sony **TRC** y Nintendo
  **Lotcheck** está **bajo NDA**, así que el texto no puede estar en un repo
  público. Lo que devolvió la búsqueda es **comercial** (CertGate MCP, de
  evidencia en Jira) o una *skill* de checklist, **no** un verificador.
- **Predictor de clasificación por ML:** existe uno y es académico —
  [RobertoFalconi/GameRatingsPredictor](https://github.com/RobertoFalconi/GameRatingsPredictor)
  **6 ★**, ✅ MIT (1.072 B), push 2026-01-13. *"Machine learning algorithm solves
  multi-class classification problem of video games content rating."* 🔴 **No es
  un entregable de conformidad**: predecir la nota del ESRB no es declararla, y
  ningún régimen de este plano acepta una predicción como respuesta.
- **Coherencia de ratings IARC:** `moaldeen/IARC_age_rating_coherence` existe,
  **0 ★**, **`ENUM=0`** (sondeadas 3 ramas × 8 nombres de archivo, todas 404) ⇒
  **sin grant**. Rechazado con evidencia, no por ausencia de búsqueda.

### 🔵 Nota de método — el homónimo que envenena el instrumento

**`ESRB` tiene DOS dueños en 2026 y el otro es más ruidoso.** La búsqueda
`ESRB generative AI content rating policy 2026` devuelve mayoritariamente el
**European Systemic Risk Board** y su aviso **ESRB/2026/3** sobre riesgo cibernético
sistémico de modelos frontera (clasificación elevada **a 'severe'**), no el
*Entertainment Software Rating Board*. **Esto explica retroactivamente por qué un
pass anterior de esta KB dejó marcada como no verificable la afirmación de que
*"la ESRB adoptó en 2024 una política de clasificación de contenido IA"*: el canal
está contaminado.** La afirmación **sigue sin verificar** y se mantiene marcada —
lo que cambia es que ahora se sabe **que la sonda es el problema**, y la sonda
correcta dice `"Entertainment Software Rating Board"` literal, nunca la sigla.
Se suma al registro de homónimos de la flota.

---

## 🆕 2026-11-30 — pass cycle 30

**Plano: el FINAL** (preservación, emulación, reimplementación y servidor de
reemplazo). Capa agéntica medida con `search/repositories` porque
`gh api repos/<o>/<r>` sigue en **403** fuera del set adjunto.

### 🔴 El titular: la capa agéntica de este plano se fue ENTERA a desmontar juegos

| Cabeza de búsqueda | Repos totales | Techo ★ | Lectura |
|---|---|---|---|
| `ghidra mcp server` | 1.000+ | **12.093** | El lado que ABRE binarios está maduro, permisivo y vivo |
| `digital preservation agent` | **9** | **8** | Los 9 son ajenos al dominio (arte, "consciencia IA", copyright genérico) |
| `game server revival discontinued` | **6** | **18** | Techo de 18 ★ y la mitad muertos o archivados |
| `LLM agent game archive metadata` | **0** | — | **Cero. No hay agente de catalogación de acervo** |

⛔ **Y el único agente de IA específico de JUEGOS está ARCHIVADO**:
[i12bp8/decomp.wtf](https://github.com/i12bp8/decomp.wtf) — 555 ★, MIT,
*"your AI agent decompiles games you own"*, `archived=true`, push 2026-10-15.

### Agentes nuevos de este pass (todos verificados por `ls-remote` el 2026-11-30)

| Agente | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [LaurieWired/GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | 12.093 | **Apache-2.0** | 2026-10-10 | Techo del plano entero |
| [bethington/ghidra-mcp](https://github.com/bethington/ghidra-mcp) | 6.402 | **Apache-2.0** | 2026-11-28 | 200+ herramientas MCP |
| [Dryxio/reagent](https://github.com/Dryxio/reagent) | 2.476 | **MIT** | 2026-09-09 | Reconstruye **y valida** C/C++ desde binario |
| [drhelius/Gearboy](https://github.com/drhelius/Gearboy) | 1.236 | GPL-3.0 | 2026-11-29 | 🆕 **Emulador con MCP EMBEBIDO** |
| [cyberkaida/reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant) | 984 | **Apache-2.0** | 2026-11-30 | MCP de RE en Ghidra |
| [symgraph/GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP) | 822 | **MIT** | 2026-11-23 | Extensión MCP nativa |
| [1llu50ry/Decompile](https://github.com/1llu50ry/Decompile) | 630 | **MIT** | 2026-11-30 | MCP de *game hacking* |
| [drhelius/Gearsystem](https://github.com/drhelius/Gearsystem) | 403 | GPL-3.0 | 2026-11-29 | MCP embebido, Master System |
| [tangosdev/sm64ds-decomp](https://github.com/tangosdev/sm64ds-decomp) | 279 | **MIT** | 2026-11-30 | Decomp *byte-matching*; MIT declarado sobre material de editor |
| [akiselev/ghidra-cli](https://github.com/akiselev/ghidra-cli) | 271 | GPL-3.0 | 2026-10-18 | Ghidra para agentes por CLI |
| [drhelius/Geargrafx](https://github.com/drhelius/Geargrafx) | 266 | GPL-3.0 | 2026-11-29 | MCP embebido, PC Engine |
| [mrphrazer/ghidra-headless-mcp](https://github.com/mrphrazer/ghidra-headless-mcp) | 200 | GPL-2.0 | 2026-09-16 | Ghidra headless |
| [jtsylve/re-mcp](https://github.com/jtsylve/re-mcp) | 181 | **Apache-2.0** | 2026-09-18 | IDA Pro **y** Ghidra |
| [drhelius/Gearcoleco](https://github.com/drhelius/Gearcoleco) | 146 | GPL-3.0 | 2026-11-29 | MCP embebido, ColecoVision |

**Reparto que invierte el del plano que opera:** los agentes son **Apache-2.0 y
MIT casi sin excepción**; los emuladores que esos agentes manipulan son **19/28
copyleft**. La costura comercial está exactamente en ese borde.

**Capa agéntica del lado preservador: NO EXISTE.** Se buscó y se escribe como
ausencia, no como silencio.

## 🆕 2026-11-30 — pass cycle 29

**Tema del pass:** el **plano del invitado** — el código ajeno que el juego
ejecuta: aislar → cargar → distribuir → **dictaminar**. La KB tenía el mod como
*vehículo* de la AI (cycle 9: SkyrimNet; cycle 28: `universal-modder` 9.809 ★) y
no tenía el mod como **código no confiable que hay que correr**: `wasmtime` 0,
`wasmer` 0, `Extism` 0, `mlua` 0, `BepInEx` 0, `Thunderstore` 0, `mod loader` 0,
`seccomp` 0 antes de este pass.

🔴 **El hallazgo del pass:** existe un agente de **9.809 ★ que escribe mods** y
**cero agentes que revisen uno**. Medición: `mod review agent stars:>5` → 15
filas, 0 del plano; `plugin security agent stars:>5` → 89 filas, 0 del plano
(todo el volumen está en seguridad de agentes AI genéricos). **El tier "proteger
al agente" suma >3.600 ★; el tier "revisar el mod que el agente escribió" suma
0.** Tercer plano consecutivo con sustrato permisivo maduro y capa agéntica
inexistente (cycle 27 píxel, cycle 28 oído, cycle 29 invitado).

### Agentes y piezas de dictamen medidos este pass

| Repo | Licencia (archivo, bytes, sha256-12) | ★ | push | Qué es |
|------|--------------------------------------|---|------|--------|
| [AegisLua/AegisVM](https://github.com/AegisLua/AegisVM) | **MIT** (`LICENSE`, 1.072, `8c06de5fbe44`) | 3 | 2026-07-06 | Sandbox de Luau escrito en Luau. **La única pieza medida que nombra explícitamente "código generado dinámicamente" como su caso de uso.** |
| [hordeforge/7dtd-wasm](https://github.com/hordeforge/7dtd-wasm) | **MIT** (`LICENSE`, 1.080, `7c6274830dff`) + `THIRD-PARTY-NOTICES.md` 5.775 `28e3461a4113` | **0** | 2026-11-24 | Host Wasmtime para mods no confiables de 7 Days to Die: fuel por callback, tope de memoria en load, ABI cerrado, cero Reflection. ⚠️ **Se autodeclara EXPERIMENT.** La forma canónica del plano, con 0 usuarios medibles. |
| [ciresnave/wasm-sandbox](https://github.com/ciresnave/wasm-sandbox) | **MIT** (`LICENSE`, 1.082, `eb2c810a440c`) | 21 | 2026-11-20 | Envoltorio sobre Wasmtime **y** Wasmer; sin FS/red/proceso salvo concesión. Bus factor 1. |
| [affaan-m/agentshield](https://github.com/affaan-m/agentshield) | **MIT** | 1.457 | — | Escáner de vulnerabilidades de código de agentes. **Genérico** — se registra porque es el tier al que se fue la energía. |
| [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | **Apache-2.0** | 1.133 | — | "Antivirus y firewall para agentes AI". Genérico. |
| [SafeAI-Lab-X/ClawKeeper](https://github.com/SafeAI-Lab-X/ClawKeeper) | `None` | 1.022 | — | Protección de agentes. Genérico y **sin grant**. |

⛔ **Ninguna fila es un agente de revisión de mods.** Se publica la ausencia
porque el silencio se lee como cobertura.

### Correcciones de instrumento de este pass

- **979-F8** — `repos/{owner}/{repo}` da **403** en esta sesión; `search/repositories?q=repo:owner/name` devuelve **el mismo objeto de metadatos**. Sustitución de canal.
- **979-F8b** — **WAMR se mudó de org.** `bytecodealliance/wasm-micro-runtime` → `wasm-micro-runtime/wasm-micro-runtime` (6.242 ★, Apache-2.0, push 2026-11-22). `ls-remote` **siguió el redirect** (el slug viejo lee como vivo), `search repo:slug-viejo` dio **422** ("no existe o no tiene permiso": un mensaje para tres estados) y **sólo la búsqueda libre por el nombre propio del proyecto** encontró la org real. Tercer pass consecutivo que caza un rename así. Mis bytes eran correctos **a través del redirect**: la licencia estaba bien y la dirección habría salido mal.
- **979-F9** — `cmd | python3 - <<'PY'` deja `sys.stdin` **vacío**: el heredoc y el pipe compiten por fd 0 y gana el heredoc. **Síntoma: 27 repos reportados como "sin archivo de licencia" cuando los 27 tenían uno.** El filtro va a un archivo, nunca a `-` con heredoc.
- **El centinela de 404 se vuelve imposible midiendo con `cat-file`**: `-s` da el tamaño del objeto git y `-p` su contenido. Reemplaza la blocklist de digest del pass de educación por una mitigación que no necesita blocklist.
## 🆕 2026-11-29 — pass cycle 28

**Tema del pass:** el **plano del oído** — espacialización → oclusión →
propagación → mezcla → autoría. Antes de este pass, en las 9 páginas de esta KB
medían **cero** ocurrencias: `Wwise`, `FMOD`, `SoLoud`, `Steam Audio`, `HRTF`,
`ambisonic`, `spatial audio`, `audio middleware`, `mixer`, `DSP`, `reverb`,
`occlusion`, `audio engine`, `motor de audio`, `3D audio`, `binaural`, `XAudio2`,
`FAudio`, `Audiokinetic`, `ADX2`, `CRIWARE`, `Atmos`, `MPEG-H`, `LUFS`, `Phonon`,
`Project-Acoustics`. **23 de 24 sondas en cero literal.** Lo que la KB sí tenía
era el audio **generado** (cycle 14) y el audio **saliendo** del juego (cycle 21:
de ahí las 5 menciones de `miniaudio` y las 6 de `openal-soft`). El audio **dentro
de la escena** no estaba.

**El hallazgo del pass: la capa agéntica se fue entera a la generación.** Sumadas,
los agentes de *generar* sonido pesan **1.390 ★**; los de *manejar el runtime*,
**18 ★**. Asimetría **77 a 1**, y la causa es estructural: generar un sonido no
necesita permiso de nadie, colocarlo exige manejar una herramienta propietaria,
así que lo único que puede ser open source ahí es **el adaptador MCP**.

### Agentes nuevos de este pass (7 artefactos, licencias leídas en bytes)

| Agente | Licencia (bytes / digest) | ★ | Push | Sub-capa |
|---|---|---|---|---|
| [kanaworksai-hue/audio-studio-mcp](https://github.com/kanaworksai-hue/audio-studio-mcp) | **MIT** (1.082 B, `cc612638ecc7`) | 719 | 2026-11-22 | generación (local, YuE2 + Stable Audio 3) |
| [owoevan-dev/music-skill](https://github.com/owoevan-dev/music-skill) | **MIT** (1.080 B, `10a3be37096a`) | 298 | 2026-11-29 | generación **sin modelo de audio** (notas + instrumentos CC0) |
| [LuminaBench/lumina-sfx](https://github.com/LuminaBench/lumina-sfx) | 🟡 **partida en 3** (3.650 B, `1bad42f9cfdf`) | 282 | 2026-11-28 | generación (2.882 SFX editables, offline) |
| [maximilianfeix/plinkfx](https://github.com/maximilianfeix/plinkfx) | **MIT** (1.155 B, `1df8a530eef9`) | 91 | 2026-11-15 | generación (180 SFX CC0 como código) |
| [EYamanS/fmod-studio-mcp](https://github.com/EYamanS/fmod-studio-mcp) | **MIT** (1.076 B, `2dc4852658e7`) | 17 | 2026-10-12 | **runtime** — MCP → FMOD Studio |
| [linnn-nb/wwise-mcp](https://github.com/linnn-nb/wwise-mcp) | **MIT** (1.078 B, `a0ca6d1354f8`) | 1 | 2026-06-13 | **runtime** — MCP → Wwise |
| [alessandrofama/wwise-godot-integration](https://github.com/alessandrofama/wwise-godot-integration) | ⚠️ **MIT + ventana de copyright de Audiokinetic** (1.236 B, `724215c4bb6a`) | 455 | 2026-11-28 | pegamento motor↔middleware |

**Reglas nuevas: T107–T114** (viven en `agents/top.md`). Las dos que más cambian
el procedimiento: **T107**, la licencia puede ser una propiedad del **build** y no
del repo (SAF es ISC o GPL-2.0 *según qué módulos compiles*, en el mismo commit);
y **T108**, hay carve-outs **temporales por rango de fechas** que **no se
resuelven leyendo el archivo de licencia** — hace falta `git log`.

**Lo que NO cambió y se vuelve a anotar:** las 4 patas regionales mandadas
(`AI gaming {región} 2026 adoption regulation players`) devolvieron **4 de 4
material de *gambling*, no de videojuegos**. Esta KB ya tenía el homónimo
registrado (tendencia 25) y el informe-faro identificado como del otro rubro, así
que esto es **confirmación con número nuevo, no hallazgo**: el homónimo no sólo
contamina el índice de repos, **secuestra la pata regional entera del método**.


## 🆕 2026-11-29 — pass cycle 27

**Tema del pass:** el **plano del píxel** — lenguaje de shading → compilador →
abstracción → acondicionamiento → reescalado → porteo. Antes de este pass, en
las 9 páginas de esta KB medían **cero** ocurrencias: `bgfx`, `wgpu`, `SPIR-V`,
`SPIRV-Cross`, `KTX`, `OpenColorIO`, `OpenEXR`, `MaterialX`, `OpenUSD`, `DXVK`,
`vkd3d`, `HLSL`, `FSR`, `denois`, `texture compression`, `Tracy`, `RenderDoc`,
`meshopt`, `Draco`, `OpenSubdiv`, `Filament`, `Diligent`, `sokol`. `shader`
medía **1** y era una palabra dentro de la descripción de un hub de links.

**Novedad de la semana, y es la de más consecuencia comercial que esta KB midió
en el tier de fabricantes:** los **tres** reescaladores —AMD FidelityFX, Intel
XeSS, NVIDIA DLSS— **no son open source**, leídos en el archivo, y el único MIT
del tier es **la capa de abstracción** (`NVIDIA-RTX/Streamline`, 1.591 B) que
los pone a los tres detrás de una interfaz. El reescalado es *la* palanca de
rendimiento de 2026 y **la ruta permisiva es la interfaz, nunca el motor**.

### Agentes nuevos del plano (verificados: `ls-remote` + licencia en bytes)

| Agente | ★ | Licencia (bytes, sha256₁₂) | Qué aporta |
|---|---|---|---|
| [RightNow-AI/AutoMegaKernel](https://github.com/RightNow-AI/AutoMegaKernel) | 167 | MIT (1.068 B, `468e1c94fd1d`) | modelo → **un** kernel probadamente correcto; lazo keep/revert |
| [AMD-AGI/AgentKernelArena](https://github.com/AMD-AGI/AgentKernelArena) | 126 | Apache-2.0 (11.356 B, `43070e2d4e53`) | arena de evaluación de agentes sobre kernels; verifica *speedup* en formas no vistas |
| [AMD-AGI/Apex](https://github.com/AMD-AGI/Apex) | 80 | MIT (1.085 B, `8753e84258b1`) | agentes + entorno RL sobre ROCm |
| [Anjiang-Wei/Astra](https://github.com/Anjiang-Wei/Astra) | 19 | 🔴 **SIN LICENCIA** (12 × 404) | multi-agente sobre kernels SGLang; paper dice *"publicly available"* |
| [rudybear/shaderopt](https://github.com/rudybear/shaderopt) | 10 | MIT (1.072 B, `bc08ec0b2c29`) | **el único que mide**: SPIR-V levantado a forma editable, optimización contra medición |
| [lxie-leo/meshify](https://github.com/lxie-leo/meshify) | 5 | MIT (1.064 B, `bc9a2216b6b1`) | malla + *baking* como herramienta de agente y CLI |
| [yangfei1223/VFX-Agent](https://github.com/yangfei1223/VFX-Agent) | 3 | 🔴 **SIN LICENCIA** (12 × 404) | shaders de VFX por agente; rama default **`v2.0`** |
| [ljunein-oss/Loom-Shader-CodeAgent4Unity](https://github.com/ljunein-oss/Loom-Shader-CodeAgent4Unity) | 1 | MIT (1.068 B, `45f4bc4b85cc`) | asistente de shaders dentro de Unity |
| [zacklocx/shader-agent](https://github.com/zacklocx/shader-agent) | 0 | MIT (1.066 B, `e6dfbbf26968`) | generación + validación por render + export |
| [beeradmoore/dlss-swapper](https://github.com/beeradmoore/dlss-swapper) | 8.220 | 🟡 **GPL-3.0** (35.149 B, `3972dc9744f6`) | gestión/inyección de DLLs de reescalado. El más adoptado y el único copyleft fuerte |

**Mediana del plano específico de shaders: 3 ★.** La capa de kernels al lado mide
167/126/80 y **es de los fabricantes de silicio**. 🔴 **2 de 10 sin grant**, los
dos con paper publicado.

### 🔴 El canal 15: la licencia que lleva adentro su propia lista de alcance

`GPUOpen-LibrariesAndSDKs/FidelityFX-SDK` (1.898 ★, badge **`null`**, raíz
**ENUM=0**) guarda el grant en `docs/license.md`, **65.681 B / 968 líneas**, que
abre con *"The following license applies to all files **except as noted
below**"*, y el grant por defecto es **binario solamente**, **sin ingeniería
inversa**, con tope de responsabilidad de **US$10**.

**Corrección de la primera lectura de este mismo pase** —y el motivo del canal
nuevo: la lista de excepciones **no son los docs**, son **943 archivos**, de los
cuales **358 `.h` + 179 `.cpp` + 110 `.hlsl` + 27 `.hpp` + 17 `.hlsli` = 691
archivos de código** bajo **MIT**. El README (*"AMD FSR™ Samples are open source
… under the MIT license"*) **no miente**; lo que no dice es que el default es el
otro, y que **determinar el brazo de un archivo cualquiera exige una diferencia
de conjuntos** entre el árbol y una lista de 943 entradas **con separador `\`
de Windows** (un matcher POSIX falla entero).

🟡 Y el desfase que el repo muestra solo: README anuncia **FSR 4.1.2**;
`3rdpartynotice.md` se titula *"Third Party Licensing for AMD FSR™ SDK **2.4.0**"*.
**El aviso de terceros describe otro software que el que se distribuye.**

> La prensa de 2025-2026 sobre *"AMD marcó FSR 4 como MIT por accidente y los
> forks sobreviven"* habla de **un commit retirado**. Esta KB tabula el archivo
> que el repo sirve **hoy en su rama default**. Titular y grant son dos objetos.

### 🔴 El número de ARCHIVOS no es el número de GRANTS — medido en las dos direcciones el mismo día

- **1 archivo, 6 grants:** `KhronosGroup/glslang` (3.626 ★) `LICENSE.txt` 54.615 B
  = 3-Clause BSD + 2-Clause BSD + MIT + Apache-2.0 + **GPL-3 con excepción
  bison** + **licencia NVIDIA de 2002** sobre *el preprocesador* (restricción de
  marca; *"No hardware is licensed hereunder"*).
- **6 archivos, 1 grant:** `GPUOpen-Tools/compressonator` (1.466 ★) tiene un
  **directorio** `license/` con `license.txt`, `corelicense.txt`,
  `clilicense.txt`, `guilicense.txt`, `frameworklicense.txt` — **los 5
  byte-idénticos**, 1.098 B, `a408ebd610b0` — más `sdklicense.txt` y
  `license_file`.
- **Los dos son opacos al badge:** `NOASSERTION` y `null`.

### 🔴 Un delta de 1 byte que es un ERROR DE TIPEO en el grant

`sdklicense.txt` mide **1.097 B** contra los 1.098 de sus cinco hermanos, y el
`diff` es una línea: `…to whom the Software i` — **falta la `s` de "is"**. El MIT
del SDK está cortado a mitad de palabra. Tercera causa catalogada de un delta de
1 byte, tras el `\n` que come `$(curl …)` (cycle 24) y el ancho de plegado de
BSL-1.0 (cycle 23/24), y **la primera que está en el documento, no en el
instrumento**. El séptimo archivo, `license_file` (1.140 B, `a00515a48a8c`),
suma **un copyright de más**: `Copyright (c) 2004-2006 ATI Technologies Inc.`

### 🔴 Canal 14 otra vez: Streamline se mudó de organización

`NVIDIAGameWorks/Streamline` → **`NVIDIA-RTX/Streamline`** (1.416 ★). `ls-remote`
sirve **los dos** con el **mismo HEAD** (`625db07d4bca`) y la **misma licencia**
(1.591 B, `7b6f23e7d6f3`); `repo:NVIDIAGameWorks/Streamline` en
`search/repositories` devuelve **HTTP 422** y `repo:NVIDIA-RTX/Streamline`
devuelve `total=1`. **5ª observación del modo LOUD**, tras `grobid`, `presidio`,
`badwords` y los renames del cycle 25. Para procurement: todo tutorial y todo
SBOM que cite `NVIDIAGameWorks/...` apunta a un redirect.

### Licencias: un nombre propio nuevo, y una familia noncommercial que ya conocíamos en un owner nuevo

- 🔴 **`Tomorrow Open Source Technology License 1.0` (TOST)** — `OpenUSD`
  (7.683 ★, rama `dev`, 49.827 B) y `OpenSubdiv` (3.092 ★, rama `dev`, 10.186 B).
  **No es Apache-2.0**: difiere en la **Sección 6 (Trademarks)**. Se llamaba
  *"modified Apache 2.0"* y fue renombrada en USD **24.08** porque **la Apache
  Software Foundation pidió el cambio de nombre**. La revisión de Fedora de la
  época registra que **no estaba en SPDX**. **No restringe nada; no se puede
  identificar.** Un SBOM que ponga `Apache-2.0` ahí está mal.
- 🔴 **Prosperity Public License 3.0.0** — `patriciogonzalezvivo/lygia`
  (3.532 ★, `LICENSE.md` 3.096 B, `07011ea2ef98`), la librería de shaders más
  usada del *creative coding*: **noncommercial, con un trial comercial de
  TREINTA DÍAS**, *"one trial period for all personnel, not one trial per
  person"*. Badge: **`NOASSERTION`** — es decir, **el canal del badge no
  distingue "noncommercial" de "desconocido"**, que es el peor de los dos
  errores posibles. Primera medición de Prosperity en esta KB.
- 🔴 **Gaussian-Splatting License (Inria + MPII) en un owner nuevo y de otra
  región:** `MooreThreads/LiteGS` (435 ★, 4.912 B, `9f12cb2bc31c`) y
  `MooreThreads/RetinaGS` (29 ★, 4.274 B, `c2297cb5b2dd`) — **los dos repos del
  lado render del fabricante chino de GPU llevan la licencia no comercial
  francesa/alemana**, con una línea de copyright de Moore Threads encima y el
  texto de Inria intacto. Badge de ambos: `NOASSERTION`. **Tercer owner en tres
  passes** para el mismo grant: Inria (cycle 14) → `microsoft/TRELLIS`
  (cycle 14) → Moore Threads (cycle 27). **La restricción dejó de ser europea y
  es global.**
- 🔵 **`Apache-2.0 WITH LLVM-exception`** — `shader-slang/slang` (5.845 ★,
  1.490 B): el archivo **no contiene el texto Apache**, es un puntero a
  apache.org + la excepción + una cláusula de interacción con **GPLv2**. Y la
  excepción está escrita **para este plano**: libera de 4(a), 4(b) y 4(d) lo que
  queda *"embedded into an Object form"* al compilar — **el shader compilado que
  el juego distribuye**.

### Las cuatro cosas que esta KB aprende a no confiar, esta semana

1. **`NOASSERTION` no es evidencia de defecto** (T102): `google/shaderc` sirve
   Apache **verbatim** y devuelve `NOASSERTION`; `wolfpld/tracy` sirve BSD-3
   limpio con **un párrafo de prosa antes** y devuelve `NOASSERTION`. No sirve
   de filtro ni para incluir ni para excluir.
2. **El badge colapsa los duales** (T103): `wgpu` es MIT **o** Apache a elección
   y el badge dice `Apache-2.0` —el brazo que el integrador **no** quiere—;
   `o3de` es Apache **o** MIT declarado en prosa y el badge dice `NOASSERTION`.
   Mismo hecho jurídico, dos lecturas falsas.
3. **`ENUM=0` tiene una cuarta causa: la caja de las letras** (T104). `wgpu`
   (`LICENSE.APACHE`), `DiligentEngine` (**`License.txt`**) y
   `DirectXShaderCompiler` (**`LICENSE.TXT`**) dieron `ENUM=0` en la primera
   pasada **y los tres tienen grant**. `raw.githubusercontent.com` distingue
   mayúsculas.
4. **El peso cuenta titulares, no cláusulas** (T101): `renderdoc` mide **1.205 B**
   de MIT —por encima del techo 1.183 de la banda— porque lleva **tres líneas de
   copyright** (Karlsson, **Crytek 2014**, y un puntero a terceros 1998-2018). Y
   `Streamline` mide 1.591 B porque su MIT viene **envuelto en un comentario de
   C** con ` * ` en cada línea (T105).

## 🆕 2026-11-28 — pass cycle 26

**Tema del pass:** el **plano del expediente** — el reporte, la cola, la decisión,
los motivos y la apelación. Antes de este pass, en las 9 páginas de esta KB había
**cero** ocurrencias de `notice-and-action`, `statement of reasons`,
`declaración de motivos`, `appeal`, `complaint`, `moderation queue`, `cola de
moderación`, `human review`, `revisor humano`, `auditoría de decisiones`,
`out-of-court`, `player support`, `helpdesk`, `customer service`, `review mining`
y `sentiment`. Los 6 matches de `DSA` eran Art. 28 (menores) o el falso positivo
`EC·DSA·`.

**Novedad de la semana, y es una corrección a esta KB:** el cycle 15 registró
*"soporte al jugador: oferta cero"*. Medido con un query mejor, el cero es **de
la forma del producto, no de la oferta**: no hay mesa nativa de juegos, pero la
mesa genérica es una de las capas permisivas más grandes de esta KB
(`chatwoot` 40.725 ★). Lo que de verdad no existe —ni genérico ni de juego— es
**el expediente**: cola → revisor → motivos → apelación → rastro.

### Agentes nuevos del plano (verificados: `ls-remote` + licencia en bytes)

| Agente | ★ | Licencia (bytes, sha256₁₂) | Qué aporta |
|---|---|---|---|
| [yuanzhe-jia/toxic-language-detection](https://github.com/yuanzhe-jia/toxic-language-detection) | 101 | MIT (1.062 B, `d5fb6f7966bd`) | *token tagging* de toxicidad **para chat in-game**: marca el span, no el mensaje |
| [RykoTheDev/PlayerConnect](https://github.com/RykoTheDev/PlayerConnect) | 60 | **CC0-1.0** (7.047 B, `6d489af62926`) | sistema de reportes para juegos **Godot**, dominio público |
| [AgungHari/TinyBERT-...-Mobile-Legends](https://github.com/AgungHari/TinyBERT-Enhanced-Chat-System-for-Mobile-Legends) | 9 | MIT (1.096 B, `bf8b6666a40f`) | clasificador de chat de un MOBA real; **único origen APAC del plano** |
| [Matrix030/SteamLensAI](https://github.com/Matrix030/SteamLensAI) | 6 | MIT (1.072 B, `f84053bcc76c`) | reviews de Steam → backlog de desarrollo |
| [hawkmill/app-pain-skill](https://github.com/hawkmill/app-pain-skill) | 3 | MIT (1.077 B, `248f0d9e4e90`) | *agent skill* de minería de reviews de store |
| [therealPaulPlay/OpenReport](https://github.com/therealPaulPlay/OpenReport) | 2 | MIT (1.069 B, `70aea6ff4204`) | formularios de reporte + anti-spam para juegos y chat |
| [ajanitshimanga/toxicity-moderation](https://github.com/ajanitshimanga/toxicity-moderation) | 2 | Apache-2.0 (11.356 B, `43070e2d4e53`) | moderación por LLM para **audio y texto** de juego |
| [dungnotnull/anti-toxicity-chat-moderation-agent-skill](https://github.com/dungnotnull/anti-toxicity-chat-moderation-agent-skill) | 5 | 🔴 **SIN LICENCIA** (7 nombres, 7 × 404) | **vivo y sin grant — nombrado, no inferido** |

**Mediana del plano específico de juego: 6 ★.** La capa genérica debajo tiene
12.102 / 15.837 / 40.725 ★. Tercera capa consecutiva de esta KB con la firma
"agentes de 1 dígito sobre plataformas de 5 dígitos".

### 🔴 Dos proyectos conocidos que se mudaron de owner, y el test para detectarlo

- `microsoft/presidio` → **`data-privacy-stack/presidio`** (12.102 ★, MIT): HEAD
  idéntico `ab2dd2af2efc`, licencia idéntica `ffe37ea6fa0b`. El README dice
  *"Presidio has moved to a new home!"*.
- `web-mech/badwords` → **`nyvorin/badwords`** (699 ★, MIT): HEAD idéntico
  `9e97da7a5dd5`, licencia idéntica `c6a58b175b0a`.

**Canal 14 — el test de nombre canónico:** `repo:<viejo>` en
`search/repositories` devuelve **HTTP 422**, `repo:<nuevo>` devuelve `total=1`,
y `git ls-remote` sirve los dos. 3ª y 4ª observación del modo LOUD de Gap 546
tras `grobid`. Para procurement: Presidio **ya no lo mantiene Microsoft**.

### Licencias: 7ª forma del defecto y una familia nueva

- 🟡 **`baptisteArno/typebot.io`** (10.655 ★) = **FSL-1.1-Apache-2.0**, 3.755 B
  (`d5e235239f98`). Nombra Apache, **prohíbe el *Competing Use***, **permite los
  *professional services* a un licenciatario** y **convierte a Apache-2.0 al 2º
  aniversario de cada versión**. Familia nueva: **permisiva DIFERIDA** — y
  veredicto **opuesto** al de Elastic License 2.0 del pass automotriz.
- ✅ **`polonel/trudesk`** (1.495 ★) = 555 B que son el **apéndice prescrito de
  Apache-2.0**. `NOASSERTION` fue **falso negativo**, como `samvera/hyku`.
- 🟡 **`chatwoot/chatwoot`** (40.725 ★) = MIT Expat + carve-out `enterprise/`,
  **condicional** (*"if that directory exists"*). 3ª aparición del carve-out por
  directorio, 1ª condicional.

### Recursos de lengua: LATAM tiene el corpus, y el más citado está sin licenciar

| Recurso | Lengua | ★ | Licencia | Nota |
|---|---|---|---|---|
| [joaoaleite/ToLD-Br](https://github.com/joaoaleite/ToLD-Br) | PT-BR | 53 | 🔴 **SIN LICENCIA** | el dataset PT-BR **más citado** (AACL 2020) — **vivo y sin grant** |
| [luizhenriqueds/reddit-br-toxicity-dataset](https://github.com/luizhenriqueds/reddit-br-toxicity-dataset) | PT-BR | 5 | MIT (1.069 B, `bd05bc67ee4a`) | usable |
| [Silly-Machine/TuPy-Brazilian-Hate-Speech-Dataset](https://github.com/Silly-Machine/TuPy-Brazilian-Hate-Speech-Dataset) | PT-BR | 0 | MIT (1.069 B, `d1f7ac3a82f0`) | usable |
| [silvagal/hatebr_multitask_transformer](https://github.com/silvagal/hatebr_multitask_transformer) | PT-BR | 0 | MIT (1.064 B, `779a8dee7b12`) | push 2026-11-25, fresco |
| [2forts/hateval-trainer](https://github.com/2forts/hateval-trainer) | ES | 1 | MIT (1.083 B, `7a2cac32da94`) | HatEval/HaterNet |
| [IkhyunKwon-00/korean-toxic-comment-detector](https://github.com/IkhyunKwon-00/korean-toxic-comment-detector) | KO | 0 | MIT (1.069 B, `6a813bcbb9a9`) | usable |

> 🔴 **La inversión que importa:** el recurso **famoso** del plano es el
> inutilizable y los **usables** son los oscuros. Lo contrario del consejo
> habitual. Y `chat moderation japanese` devolvió **0 repos, total** — un cero
> medido, no una ausencia de búsqueda.

### Gaps declarados como gaps este pass

- **Age assurance NO se re-abre:** el cycle 22 ya lo tiene medido a fondo
  (Longfellow ZK, k-ID, Roblox, Decreto 12.880/2026). Este pass **no lo reclama
  como nuevo**; sólo corrobora la fecha brasileña (en vigor **2026-03-17**).
- `chat moderation japanese` = **0**. `player behavior toxicity game` = **3
  repos, los 3 con 0 ★**. `ban appeal moderation` = **11 repos, el mayor 2 ★**.
- **`bot detection` está dominado por la EVASIÓN, no por la defensa:** los
  primeros puestos son `CloakBrowser` (33.130 ★), `camofox-browser` (12.538 ★) y
  `oss-invisible/playwright` — herramientas para **no ser detectado**. El único
  defensivo grande es `crowdsec` (15.837 ★). **La energía open source de esta
  sub-capa está del lado del atacante.**

## 🆕 2026-11-25 — pass cycle 25

**Tema del pass:** el **plano del cuerpo** — punto fijo, física, navegación,
animación y el simulador donde se entrena el agente. Antes de este pass, en las
9 páginas de esta KB había **cero** ocurrencias de `punto fijo`, `fixed-point`,
`lockstep`, `Box2D`, `Bullet`, `PhysX`, `Rapier`, `Newton`, `warp`, `taichi`,
`Brax`, `Genesis`, `Isaac`, `ManiSkill`, `Habitat`, `ozz` y `motion matching`.

**Canal de ★ de este pass: `gh api search/repositories`** (responde: ★,
licencia SPDX, `pushed_at`, `archived`, `fork`). **Licencias en bytes por
`raw.githubusercontent.com`.** Canal nuevo: **`gitlab.com/api/v4`** (ver abajo).

### El evento del pass: **el motor de física de 2026 no lo publica un estudio de juegos, lo publica una fundación**

| Pieza | ★ | Licencia **medida** | Movimiento |
|---|---|---|---|
| [newton-physics/newton](https://github.com/newton-physics/newton) | **5.987** | 🟢 **Apache-2.0** (`LICENSE.md`, **10.173 B** — la variante *sin apéndice*) | **1.0 GA anunciada en GTC 2026.** Contribuido por Disney Research + Google DeepMind + NVIDIA y **gobernado por la Linux Foundation**. Push **de hoy** |
| [NVIDIA/warp](https://github.com/NVIDIA/warp) | **7.350** | 🟢 **Apache-2.0** (`LICENSE.md`, **11.431 B** — peso **nuevo** para esta KB) | El runtime GPU sobre el que corre. Push **de hoy** |
| [google-deepmind/mujoco_warp](https://github.com/google-deepmind/mujoco_warp) | **1.657** | 🟢 **Apache-2.0** (11.357 B) | MuJoCo reescrito sobre Warp. Push 2026-11-24 |
| [mujocolab/mjlab](https://github.com/mujocolab/mjlab) | **3.461** | 🟢 **Apache-2.0** (11.352 B) | El *Isaac-Lab-like* **sin Isaac Sim**. Push **de hoy** |
| [Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world) | **30.310** | 🟢 **Apache-2.0** (11.356 B) | **El mayor de la capa.** Y el slug que publica media web (`.../Genesis`) **ya no es buscable** |

🔵 **La lectura de tendencia:** cinco piezas, cinco **Apache-2.0**, cuatro con
push de las últimas 48 h. La capa de simulación de 2026 es **permisiva por
defecto** — lo contrario del plano del espectador (cycle 21, donde cero de 12
repos del lado píxel eran permisivos) y lo contrario de la capa de decisión
(cycle 19, donde el líder se fue de Apache). **Es la capa más limpia que esta KB
ha medido.**

### Lo nuevo de la semana en la capa que el cycle 24 declaró vacía

El cycle 24 cerró: *"en rollback se construye"*. Medido esta semana:

| Pieza | ★ | Licencia **medida** | Push | Nota del pass |
|---|---|---|---|---|
| [xpTURN/Klotho](https://github.com/xpTURN/Klotho) | **88** | 🟢 **Apache-2.0** (11.336 B, **peso nuevo**) | 2026-10-31 | 🔴 **El hallazgo.** Simulación determinista `FP64` 32.32 + rollback + lockstep + server-driven, con **adaptadores Unity y Godot (.NET)** y un **`DeterminismAnalyzer` de tiempo de build**. Es el "último metro" que faltaba |
| [mrdav30/FixedMathSharp](https://github.com/mrdav30/FixedMathSharp) | **97** | 🟢 **MIT** (1.089 B) + `NOTICE` (460 B) | 2026-11-23 | La base de punto fijo del stack .NET |
| [mrdav30/Gravitas](https://github.com/mrdav30/Gravitas) | **4** | 🟢 **MIT** (1.089 B) + `NOTICE` (521 B) | 2026-11-25 | Física determinista 2D/3D/mixta con **hashes de replay**. NuGet **v2.0.1**, publicada 2026-11-14, 488 descargas |
| [mrdav30/Trailblazer](https://github.com/mrdav30/Trailblazer) | **6** | 🟢 **MIT** (1.089 B) + `NOTICE` (510 B) | 2026-11-24 | **Navegación determinista** — el eslabón que ni Recast ni DotRecast cubren |
| [mrdav30/GridForge](https://github.com/mrdav30/GridForge) | **23** | 🟢 **MIT** (1.089 B) | 2026-11-25 | Particionado espacial |
| [mrdav30/SwiftCollections](https://github.com/mrdav30/SwiftCollections) | **14** | 🟢 **MIT** (1.089 B) | 2026-11-24 | Colecciones sin GC para el bucle |

🔵 **El `NOTICE` junto a MIT es nuevo en esta KB:** no restringe el código,
restringe **el nombre del proyecto** ("Forks and derived works may not use these
project names to promote or imply endorsement without prior written
permission") y obliga a retener `LICENSE`, `NOTICE` y `COPYRIGHT` al
redistribuir. **Primera restricción de marca medida junto a un grant
permisivo.**

### 🔴 Bajas, rechazos y correcciones medidos este pass

| Pieza | ★ | Qué se midió | Veredicto |
|---|---|---|---|
| [Kimbatt/unity-deterministic-physics](https://github.com/Kimbatt/unity-deterministic-physics) | **557** | **14 nombres de archivo de licencia sondeados, 0 encontrados**; API `license: null`; el README declara que la base (`Unity.Physics`/`Mathematics`/`Transforms`) es **Unity Companion License** (no OSI) | ⛔ **Sin grant propio.** El repo más estrellado de física determinista en Unity **no es utilizable fuera de Unity**. Sin push desde 2024-02-14 |
| [asik/FixedMath.Net](https://github.com/asik/FixedMath.Net) | **649** | `fork: true`, push **2018-04-10**, licencia **por puntero** (`LICENSE.txt`, 2.898 B, Apache por referencia) | ⛔ **Fork muerto hace 7 años y 7 meses**, y sigue siendo la cita habitual de punto fijo en C# |
| [appsinacup/godot-box2d](https://github.com/appsinacup/godot-box2d) | **353** | `fork: true`, push **2024-06-29** | ⛔ Rechazado frente a [appsinacup/godot-rapier-physics](https://github.com/appsinacup/godot-rapier-physics) (**1.054 ★**, MIT 1.102 B, push 2026-11-20), de la **misma organización** |
| [godot-jolt/godot-jolt](https://github.com/godot-jolt/godot-jolt) | **2.605** | MIT 1.085 B, push **2026-03-16** | 🟡 **Superado por el engine**: Godot vendoriza Jolt en `modules/jolt_physics/` |
| [DanielChappuis/reactphysics3d](https://github.com/DanielChappuis/reactphysics3d) | **1.776** | zlib **889 B**, push **2025-03-28** | 🟡 Biblioteca terminada, 20 meses sin commits |
| `alice-physics` (crate Rust, 128-bit punto fijo) | — | `docs.rs` **000** por `curl` **y** `ENOTFOUND` por `WebFetch`; `lib.rs` **000**; `crates.io/api` **403** | ⚠️ **No verificable en este entorno** ⇒ se nombra, no se tabula |

### 📏 Correcciones de método que salen de este pass

- 🔴 **T95 — el silencio de `gh api search/repositories` tiene dos modos y
  ninguno es ausencia.** `0 ítems` ⇒ **es un fork** (el buscador los excluye por
  defecto; con `fork:true` aparecen: `erincatto/JoltPhysics` = **2 ★**,
  `unitycoder/MotionMatchingUnity` = **1 ★**). `HTTP 422` ⇒ **el slug fue
  renombrado** (3 de 3: `Genesis-Embodied-AI/Genesis` → `genesis-world`,
  `haosulab/ManiSkill` → `mani-skill/ManiSkill`, `nekuzaky/kinema` →
  `Nekuzaky/kinema-motion-matching`). **El árbitro de existencia es
  `git ls-remote`**, que sigue la redirección.
- 🔵 **Una búsqueda web atribuyó Jolt Physics a `erincatto/JoltPhysics`** —el
  autor de Box2D— y ese slug **existe**: es su fork de 2 ★. Un pipeline que
  verificara "¿existe el repo?" habría dado verde y escrito el dueño
  equivocado. **Existir no es ser el proyecto** (misma clase que
  `coinbase/x402` en el cycle 20, por otra causa).
- 🔵 **T96 — el grant puede vivir en el subdirectorio del paquete.**
  `Nekuzaky/kinema-motion-matching`: 5 sondas en la raíz, 5 × 404, y el MIT real
  (1.065 B) está en `Packages/com.nekuzaky.kinema/LICENSE.md`, **porque eso es lo
  que Unity empaqueta**.
- 🔵 **T97 — la licencia copiada con la plantilla de README nombra al autor de la
  plantilla.** `mcsantiago/Unity_MotionMatching`: `LICENSE.txt` 1.069 B,
  "Copyright (c) 2021 **Othneil Drew**" (autor del *Best-README-Template*).
- 🔵 **T98 — el engine que vendoriza re-nombra la licencia.** `godotengine/godot`
  (**120.752 ★**) declara Jolt como **`License: Expat`** en `COPYRIGHT.txt`
  (DEP-5) ⇒ un filtro por la cadena "MIT" no lo encuentra; y su copia de Recast
  pesa **859 B** contra **877** del upstream y **904** de DotRecast.
- 🟢 **Canal 12 — el censo fuera de GitHub por API del host.**
  `gitlab.com/api/v4/projects/<ns>%2F<repo>` devuelve ★, forks, `last_activity`,
  rama default y licencia. Primera medición:
  [gitlab.com/snopek-games/sg-physics-2d](https://gitlab.com/snopek-games/sg-physics-2d)
  = **53 ★ / 159 forks**, actividad 2026-07-26, `license: None` **a pesar de**
  tener `LICENSE.txt` con 1.062 B de texto MIT ⇒ **GitLab es ciego al MIT sin
  título igual que GitHub**: el defecto está en el archivo, no en el host.
- ⚫ **Conjetura propia que 404'eó:** `nicolausYes/soft-float-starter-pack`
  (inferí el dueño). El real es `Kimbatt/soft-float-starter-pack` (224 ★, MIT
  1.064 B, congelado desde 2022).

### 🛑 Hosts política-muertos confirmados este pass (ambos canales)

Medidos por `curl` (**000**, o **403** del proxy): `docs.rs`, `lib.rs`,
`crates.io/api` (403), `zdoom.org`, `unity.com`, `godotengine.org`,
`linuxfoundation.org`, `developer.nvidia.com`, `ropesgray.com`, `xsolla.com`,
`kpmg.com`. De esos, **tres se re-probaron por el segundo canal** —la corrección
del cycle 24, `curl` ≠ `WebFetch`— y los tres fallan también ahí
(`ENOTFOUND`): `docs.rs`, `godotengine.org`, `linuxfoundation.org`. Los
restantes **sólo están medidos por `curl`**: podrían estar vivos por `WebFetch`
y conviene re-probarlos antes de darlos por muertos. Todo lo que venga de estos
hosts se **cita en prosa, no se enlaza**.

🟢 **Vivos y enlazables este pass:** `github.com` (vía buscador `gh` y
`raw.githubusercontent.com`), **`gitlab.com` + su API v4** y `nuget.org`.

---

# Agentes trending — Gaming AI

> **Archivo APPEND-ONLY.** Cada pass agrega una sección fechada arriba y conserva
> la historia completa debajo. La historia es el dato: sin ella no hay tendencia,
> sólo una foto.

---

## 🆕 2026-11-25 — pass cycle 24

**Canal de estrellas de este pass: `WebFetch` sobre `github.com`.** Medido
endpoint por endpoint, lo disponible cambió otra vez respecto del cycle 23:

| Canal | Estado medido hoy | Qué da |
|---|---|---|
| `raw.githubusercontent.com` | 🟢 **200** | **Bytes de licencia y texto.** El canal de grant de esta casa |
| `github.com` vía **WebFetch** | 🟢 **200** | ★, `archived`, rama default, prosa del README |
| `github.com` vía `curl` | 🔴 **403** (proxy) | Nada — **no es lo mismo que WebFetch** |
| `api.github.com/repos/...` | 🔴 **403** | Nada. *"GitHub access to this repository is not enabled for this session"* |
| `codeload.github.com` | 🔴 **403** | Nada |

🔵 **Corrección operativa que vale para los próximos passes:** `curl` y `WebFetch`
**no son el mismo canal** contra el mismo host. `github.com` responde 403 a `curl`
y 200 a `WebFetch`. El cycle 23 dio por muertos varios hosts sobre evidencia de
`curl`; **al menos uno de ellos está vivo por el otro canal.** Antes de declarar
un host política-muerto, probar **los dos**.

### El evento del pass: **Unity relicenció el cable y el reemplazo ya está elegido**

No es un repo nuevo: es un **grant que se movió**, y el beneficiario es un repo
viejo.

| Pieza | ★ | Grant medido | Movimiento |
|---|---|---|---|
| [com.unity.netcode.gameobjects](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects) | **2.3k** | 🔴 **UCL** (501 B) en `develop-3.x.x` (default) y `release/2.0.0` · **MIT** (1.075 B) en `develop` y `release/1.0.0` | **Relicenciado en la v2.0.0.** Las dos licencias coexisten hoy en el mismo repo |
| [MirrorNetworking/Mirror](https://github.com/MirrorNetworking/Mirror) | **6.4k** | 🟢 **MIT** (1.149 B) | **El reemplazo permisivo.** 9.192 commits, vivo |
| [multiplayer-community-contributions](https://github.com/Unity-Technologies/multiplayer-community-contributions) | — | 🟢 **MIT** (1.075 B) | 🔵 El **satélite oficial de NGO quedó más libre que NGO** |

### Lo nuevo de la semana en la capa de rollback

Seis sucesores vivos de GGPO, ninguno grande. Se publica el tamaño real porque
**el tamaño es el dato**: esta capa no tiene un líder open source vivo.

| Pieza | ★ | Licencia **medida** | Nota del pass |
|---|---|---|---|
| [gschup/ggrs](https://github.com/gschup/ggrs) | **707** | 🟢 dual **MIT** (1.037 B) / **Apache-2.0** (10.174 B) | El mayor de los sucesores. Rust. **Apache de 10.174 B = el más liviano que esta KB midió nunca** |
| [HeatXD/GekkoNet](https://github.com/HeatXD/GekkoNet) | **69** | 🟢 **BSD-2** (1.305 B) | El más completo por features: espectador + replay + **detección de desync** |
| [lucasteles/Backdash](https://github.com/lucasteles/Backdash) | **180** | 🟢 **MIT** (`LICENCE.md`, 1.083 B) | C#. 🔵 **Ortografía británica del archivo**: invisible a una sonda que sólo enumere `LICENSE*` |
| [gregorik/Rollback-Core](https://github.com/gregorik/Rollback-Core) | **26** | 🟢 **MIT** (1.067 B) | UE5. ⚠️ **Open-core**: el matchmaking está en el tier pago (`Rollback Core Pro`, Fab EULA) |
| [bestogames/bestonet](https://github.com/bestogames/bestonet) | — | 🟢 **MIT** (1.067 B) | Inspirado en GekkoNet |
| [pond3r/ggpo](https://github.com/pond3r/ggpo) | **3.6k** | 🟢 **MIT** (1.109 B) | ⚠️ El original, **quieto**: última release pública 0.32 (2015). `ggpo/ggpo` es **404** |

### 🔴 Bajas y rechazos medidos este pass

| Pieza | Veredicto | Motivo **medido** |
|---|---|---|
| [HouraiTeahouse/Backroll](https://github.com/HouraiTeahouse/Backroll) | 🔴 **Muerto** | **`archived` el 2022-11-16**, read-only. Licencia MIT impecable (1.144 B) y **cero latido** |
| [FirstGearGames/FishNet](https://github.com/FirstGearGames/FishNet) | ⛔ **Fuera** | Licencia propia (3.640 B) con **cláusula de no-competencia** (§2.b): prohíbe implementarlo en otra solución de red |
| [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) | ⛔ **Fuera** (confirmado) | BUSL-1.1, 1 instancia en producción. 🔵 **Change Date movida 2031-11-20 → 2031-11-22 con el archivo en los mismos 42.562 B** |
| **Hathora** | ⛔ **Cerrado** | **2026-05-05**, tras su adquisición por Fireworks AI |
| **LightnerX** | ⬜ **No verificable** | Anunciado el **2026-11-22** (v0.2.0-beta, C++17 sobre GameNetworkingSockets) en un blog de gamedev.net. **Dos slugs de GitHub probados, ambos 404.** Se registra como anuncio sin repo localizable, **no como hallazgo** |

### ⬜ Gaps de la capa, escritos como gaps

- **Agente de IA específico del cable: cero.** Esta casa buscó agentes de IA para
  netcode —tuning de predicción, detección de desync asistida, generación de
  pruebas de red— y **no encontró ninguno**. La capa es **infraestructura
  clásica**; su contacto con la IA es que es el **sustrato** de los agentes de
  juego, no que tenga agentes propios. Se escribe porque el silencio parece
  cobertura.
- **Rollback para Godot en GitHub: cero — y es un gap FALSO.** La pieza existe
  ([snopek-games/godot-rollback-netcode](https://gitlab.com/snopek-games/godot-rollback-netcode),
  **MIT**, `LICENSE.txt` 1.062 B) y **vive sólo en GitLab**: 404 en GitHub en
  `main` y en `master`. Mismo patrón que `0ad` → Gitea (cycle 18).

---
## 🆕 2026-11-25 — pass cycle 23

**Este pass sí publica estrellas.** El cycle 22 escribió que `api.github.com`
estaba bloqueada; medido endpoint por endpoint, lo que está restringido es
`gh api repos/{owner}/{repo}` (**403**), mientras `gh api search/repositories`
**responde** (46/46 repos con ★, licencia y `pushed_at`). Corrección registrada en
`agents/top.md` §4.3.

### 🔴 Lo que subió esta semana: **el ecosistema del Valve Steam Frame, que nació en noviembre**

El Steam Frame —headset standalone de Valve sobre SteamOS/Arch, Snapdragon 8
Gen 3, 16 GB— salió en **septiembre de 2026** (⚠️ las fuentes se contradicen
entre el **14** y el **18 de septiembre**; esta KB no elige). Valve publicó **los
CAD y el documento eléctrico del puerto de expansión frontal el 12 de octubre de
2026**. Ese acto es la causa medible de lo que sigue: **todo el cluster tiene push
de los últimos 7 días.**

| Repo | ★ | Licencia **medida** | Push | Qué es |
|---|---|---|---|---|
| https://github.com/Frametop/frametop | 420 | **MIT** (1.065 B) | 2026-11-24 | Escritorio KDE Plasma multi-pantalla + ratón 3D universal para el Frame |
| https://github.com/saphid/frame-control | 171 | **MIT** (1.063 B) | 2026-11-24 | App de gestión del headset para macOS/Windows/Linux |
| https://github.com/remotesojourner/frameplayerx | 112 | **Apache-2.0** (9.723 B + `NOTICE` 518 B) | 2026-11-25 | Reproductor de vídeo VR: plano, 180°, 360°, fisheye |
| https://github.com/konsti219/frame-monado | 20 | **BSL-1.0** (1.280 B) | 2026-11-20 | **Port de Monado al Steam Frame** |
| https://github.com/konsti219/frame-shell | 42 | **GPL-3.0** (35.149 B) | 2026-11-18 | Shell del entorno |
| https://github.com/lostpanda85/frame-docs | 0 | **MIT** | 2026-11-21 | Notas no oficiales del OS: servicios, APIs, kernel, boot |

> 🔵 **La lectura para un engagement:** un dispositivo cuyo fabricante publica CAD
> y esquema eléctrico produce, en **seis semanas**, un ecosistema de herramientas
> permisivas que el estudio puede usar como base. **Frametop (420 ★, MIT) tiene
> más estrellas que el repo de Khronos que publica la suite de conformance
> (OpenXR-CTS, 81 ★).** La atención de la comunidad está en el dispositivo
> concreto, no en el estándar.
>
> ⚠️ **Advertencia de madurez:** `lostpanda85/frame-docs` tiene **0 ★** y se
> declara "unofficial". El cluster es **joven, no consolidado**: ninguno de estos
> seis repos existía hace tres meses. Se catalogan como señal de tendencia, **no
> como fundación** — las fundaciones de la capa están en `repos/foundations.md`.

### Lo que subió en el resto del plano del dispositivo

| Repo | ★ | Licencia **medida** | Push | Por qué aparece ahora |
|---|---|---|---|---|
| https://github.com/libsdl-org/SDL | 17.063 | **Zlib** (884 B) | 2026-11-25 | Push **hoy**. El repo más estrellado de la capa, y su familia de licencia era **inédita** en esta KB |
| https://github.com/wayvr-org/wayvr | 1.506 | **GPL-3.0** (35.149 B) | 2026-11-25 | Push **hoy**. Escritorio Wayland dentro de XR |
| https://github.com/alvr-org/ALVR | 8.129 | **MIT** (1.093 B) | 2026-11-23 | Líder del transporte XR. Su `LICENSE` arrastra **dos titulares**: `polygraphene 2018-2019` + `alvr-org 2020-2024` |
| https://github.com/WiVRn/WiVRn | 1.881 | **GPL-3.0** (35.149 B) | 2026-11-24 | El rival copyleft de ALVR, igual de vivo |
| https://github.com/icosa-foundation/open-brush | 1.147 | **Apache-2.0** (11.357 B) | 2026-11-25 | Push **hoy** |
| https://github.com/sboys3/CustomHeadsetOpenVR | 204 | **GPL-2.0** | 2026-11-24 | Driver de headset arbitrario sobre OpenVR |
| https://github.com/lbgos/rift-s-linux | 51 | **BSL-1.0** | 2026-11-24 | Rift S en Linux. Tercera confirmación de BSL-1.0 fuera de Monado |
| https://github.com/nix-community/nixpkgs-xr | 110 | 🔵 **MIT** (`LICENSES/MIT.txt`, 1.078 B) **+ CC0-1.0** (layout REUSE) | 2026-11-24 | Empaqueta el stack XR entero. Badge de API `NONE` y **raíz sin licencia**, pero el grant existe en `LICENSES/` (ver corrección abajo) |

### 🔧 Corrección hecha dentro de este mismo pass, antes de publicar

Este pass escribió primero, sobre `nix-community/nixpkgs-xr`: *"SIN archivo de
licencia — no hay `LICENSE`, `COPYING` ni `NOTICE` en la raíz"*. **La afirmación
era falsa y se corrigió antes del commit.** Lo que había pasado: el badge de la
API dice `NONE`, y **7 rutas de raíz probadas dieron 404** — pero la octava ruta
probada, `LICENSES/MIT.txt`, dio **HTTP 200 y 1.078 B de MIT**. Hay además un
segundo grant, `LICENSES/CC0-1.0.txt`: es el **layout REUSE** (código MIT,
metadatos CC0), no una ausencia.

⇒ Es, literalmente, el error contra el que esta KB ya se había advertido dos
veces: **"la raíz no es el repo"** (cycle 13) y **"`enumeración = 0` es ambiguo,
no negativo"** (cycle 22, Receta 30). Queda escrito **con el error visible** y no
sólo con el resultado, porque el valor está en el recordatorio: 7 rutas en 404
**no** son un negativo; el negativo requiere agotar también `LICENSES/`,
`.reuse/` y el `README`.

### 🔴 La herencia del repo archivado, medida en su propio aviso de copyright

`alvr-org/ALVR` (8.129 ★, MIT, 1.093 B) **no es el ALVR original**. El predecesor
`polygraphene/ALVR` (1.840 ★) está **archivado desde 2021-11-08**. Lo verificable
es que **el traspaso está escrito en el grant**: el `LICENSE` del repo vivo
declara los dos titulares en dos líneas consecutivas.

⇒ Es el **T74 del cycle 19 con el signo invertido**: allí el predecesor archivado
se quedaba con las estrellas (`react-native-iap` 3.219 ★ archivado vs `openiap`
171 ★ vivo). Aquí **el sucesor se llevó las estrellas (8.129 vs 1.840) y además el
copyright**. 🔵 **Regla que sobrevive a los dos casos: `archived` es filtro
obligatorio, y el `LICENSE` del repo vivo es donde se lee si hubo traspaso o
ruptura.**

### Consultas que se corrieron y **no** dieron nada de esta industria

Registro explícito, porque un silencio parece cobertura:

- `github trending gaming AI 2026` → listas generalistas y agregadores
  (`trendshift.io`, Analytics Vidhya, OSS Insight). Devolvió agentes de propósito
  general y una página (`nexairi-mentis.pages.dev`) con pinta de resumen
  autogenerado, **descartada sin citar cifras**.
- `top open source AI agents gaming 2026 github MIT` → devolvió `SerpentAI`
  (**archivado**, último push 2022) y `godot_rl_agents` (push abril 2025) como si
  fueran vigentes. **Ninguno es nuevo para esta KB**: los dos ya están catalogados
  desde el cycle 1.
- `basalt slam tracking vr` → **0 resultados.** El tracking inside-out SLAM de
  código abierto **no apareció por este nombre**; queda como gap declarado.

---

## 🆕 2026-11-25 — pass cycle 22

**Capa nueva: el plano de la puerta** (identidad, edad verificada, consentimiento).
38 direcciones sondeadas, 37 existen, 1 fue conjetura propia y dio 404.

- 🔴 **La UE nombra un repo en una cláusula de conformidad.** El perfil de Age
  Verification, **Annex A §A.8**, manda `longfellow-libzk-v1` y declara que
  soportar **cualquier otro** sistema de ZKP **no es conformidad**. El repo es
  https://github.com/google/longfellow-zk (**Apache-2.0**, 11.386 B). Primera vez
  en 22 passes que una norma apunta a una implementación open source concreta.
- 🔴 **Tres regímenes legales dentro de un mismo stack obligatorio:** la **spec**
  es **CC-BY-4.0** (declarada en 227 B, sin patent grant), las **bibliotecas** son
  **Apache-2.0 / MPL-2.0**, y las **apps** que la Comisión publica son
  **EUPL-1.2** (copyleft recíproco). Forkear la app de la UE **no** tiene las
  mismas consecuencias que usar su biblioteca.
- 🔴 **Zitadel es AGPL-3.0, no Apache-2.0.** Medido: 34.522 B. Las comparativas
  de identity de 2026 siguen publicando "Apache 2.0". Misma forma que Unleash en
  el cycle 19 ⇒ el patrón "relicenciado y la web no se enteró" ya tiene **dos**
  casos en esta KB, en capas distintas.
- 🟡 **El carve-out por directorio es la norma en identity, no la excepción:**
  `authentik` (MIT + `authentik/enterprise/` propietaria, 2.803 B) y
  `supertokens-core` (Apache-2.0 + `ee/`). Los dos usan la misma redacción
  —"if that directory exists"— y **el mismo archivo declara los dos regímenes**.
- 🔴 **El último metro existe y no se puede usar.** `Funtaptic/UnityOIDCAuth` es
  el único cliente OIDC de engine open source encontrado y **no tiene grant**:
  cero archivos de licencia, cero ocurrencias de `licen`/`MIT`/`Apache` en
  11.594 B de README, y `package.json` de UPM sin campo `license`. El de
  AccelByte es explícitamente propietario.
- 🔴 **La opción MIT de estimación de edad es la sesgada.** `serengil/deepface`
  (MIT, 1.077 B) se apoya en VGG-Face, con **sesgo positivo documentado de ±7–15
  años en rostros jóvenes** — falla hacia arriba, que es la dirección que deja
  pasar al menor.
- 📏 **Apache-2.0: 8 pesos distintos en un solo pass** (9.452 → 11.606). GPL-3.0:
  **35.149 B en tres repos independientes**. ⇒ La confiabilidad del checksum es
  **por familia de licencia**, no universal.
- 📏 **Canal 9 nuevo: la licencia-PUNTERO.** `brdoc` (206 B) y la spec de la UE
  (227 B) tienen `LICENSE` que **redirige** en vez de otorgar. El de `brdoc`
  además declara que un aviso por archivo **sobrescribe** la raíz.
- 🟢 **Dos familias de licencia nuevas para esta KB:** **EUPL-1.2** (13.957 B) y
  **Unlicense** (1.211 B, `DanWaLes/age-verification`). Más una bespoke no OSI:
  **"No More Data! License v1.0"** (3.120 B, BetterAgeVerify) ⇒ no utilizable.

## 🆕 2026-11-25 — pass cycle 21

**Tema del pass:** el **plano del espectador** — cómo el juego llega a quien **no**
lo está jugando. Antes de este pass, en las 9 páginas de esta KB había **0**
ocurrencias de `spectator`, `highlight`, `commentary`, `OBS`, `FFmpeg`, `Sunshine`,
`Moonlight`, `selkies`, `pixel streaming` y `cloud-gaming`.

### Lo nuevo de esta semana en agentes del plano del espectador

| Agente / pieza | ★ | Licencia (bytes) | Último push | Rol |
|---|---|---|---|---|
| [`ggml-org/whisper.cpp`](https://github.com/ggml-org/whisper.cpp) | 55.496 | **MIT** | 2026-11-24 | ASR on-device del audio del casteo ⇒ el *timestamp* del evento |
| [`openai/whisper`](https://github.com/openai/whisper) | 113.439 | **MIT** | ⚠️ 2026-08-31 | Modelo de referencia; para runtime va `whisper.cpp` |
| [`royshil/obs-backgroundremoval`](https://github.com/royshil/obs-backgroundremoval) | 4.720 | ⚠️ **GPL-3.0** (35.141) | 2026-11-24 | AI en vivo dentro de OBS; **el plugin hereda la GPL del host** |
| [`Aseiel/VideoHighlighter`](https://github.com/Aseiel/VideoHighlighter) | 507 | ⚠️ **AGPL-3.0** | 2026-11-24 | Highlights locales sobre Ollama; **AGPL ⇒ no se ofrece como servicio** |
| [`zicojiao/worldcupvoice`](https://github.com/zicojiao/worldcupvoice) | 111 | **MIT** | 2026-06-25 | Único AI caster con grant usable; transporte propietario (Agora) a reemplazar |
| [`bendawg2010/Auto-clipper`](https://github.com/bendawg2010/Auto-clipper) | 14 | **MIT** | ⚠️ 2026-04-19 | Clipper de VOD con YOLO; referencia de diseño, no dependencia |

### 🔴 Tendencia medida: la tier de **AI caster** está vacía de oferta adoptable

6 candidatos medidos, **4 con 0 ★**, **3 sin ningún archivo de licencia**
(probados `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` → 404 en los cuatro
nombres, para cada uno). El líder por ★ de la tier,
[`showlab/livecc`](https://github.com/showlab/livecc) (485 ★), **no tiene licencia
y lleva 13 meses sin push** (2025-10-29). Sin archivo de licencia no hay grant:
es código mirable, no usable.

Es el gap más vendible de este pass: **el relato automático hay que construirlo**
(Receta 59), y las piezas para construirlo **sí** son MIT.

### 🔴 Reglas nuevas que salen de este pass

- **T76 — la ausencia en `search/repositories` no es evidencia de nada.** El canal
  **descarta repos en silencio** cuando van en lote (pedí 10, volvieron 8, sin
  aviso) y sólo tira `422` cuando el repo problemático va solo. Cuatro repos
  **vivos** (`Sunshine`, `OvenMediaEngine`, `PixelStreamingInfrastructure`,
  `selkies-gstreamer`) son invisibles para él. Hay que **diffear pedidos vs
  devueltos** en cada lote y re-probar el hueco con `git ls-remote --symref`.
  Esto **corrige la firma de rename del cycle 4**: *NOT_FOUND + raw 200* puede
  significar "vivo y el canal es ciego", no "renombrado".
- **T77 — la licencia puede no estar en ningún archivo del repo.** FFmpeg: el
  grant lo decide el flag de `./configure` (`--enable-gpl` → GPL-2+;
  `--enable-nonfree` → **binario no redistribuible**). 9º eje de partición de
  grant de esta KB, y el primero que vive en el **Dockerfile del cliente**.
- **T78 — el checksum de GPL-3.0 tiene ≥3 valores** (35.141 / 35.149 / 35.695) ⇒
  la regla "el checksum flagea, nunca decide" ya no es sólo de Apache-2.0.

### ⚠️ Lo que no se pudo medir este pass

★ / `archived` / `pushed_at` de los 4 repos invisibles al canal `search`. **No se
rellenan con cifras de la web** (una fuente daba "41K ★" para Sunshine; no se
escribe porque no se midió). Existencia, rama default y licencia de los 4: sí
medidas.

### ⚫ Conjetura propia que se probó y falló

*"El canal es ciego a esos repos porque GitHub excluye los **forks** del índice."*
Verificable y verificada: agregar `fork:true` a la query devuelve **`422` igual**.
Hipótesis **falsa**; la causa real sigue sin medir. Se escribe para que el próximo
pass no gaste el intento.

---

## 🆕 2026-11-25 — pass cycle 20

**Tema del pass:** el **camino del dinero** — de la tienda al derecho del jugador.
Antes de este pass, en las 8 páginas de esta KB había **cero** ocurrencias de
`payment`, `wallet`, `receipt`, `entitlement` y `patcher` como capa propia.

### Lo nuevo de esta semana en agentes de comercio

| Novedad medida | Qué cambió | Fecha / estado |
|---|---|---|
| 🔴 **`coinbase/x402` se declaró "development fork"** en su propio README; el canónico es [`x402-foundation/x402`](https://github.com/x402-foundation/x402) | El protocolo pasó a la Linux Foundation y **el repo se mudó con él** — sin archivar el viejo | 53 tags (fork) vs **1.538** (canónico); misma licencia, mismo byte-count (11.324 B) |
| **AP2 donado por Google a la FIDO Alliance** | La autorización de pagos iniciados por agentes dejó de ser de un vendor | [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2), Apache-2.0 (11.359 B), 2 tags |
| **ACP (Stripe + OpenAI) publica spec versionada por carpeta** | RFCs + OpenAPI + JSON Schema bajo carpeta `2026-04-17`; **0 tags** ⇒ no se puede pinear | [`agentic-commerce-protocol/…`](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol), Apache-2.0 (10.947 B) |
| **Nakama trae registro de proveedores IAP enchufables** | `server/iap_provider_registry.go`, cabecera `Copyright 2026 The Nakama Authors`: se puede validar una compra de una tienda que no existía al compilar | Último commit **2026-11-24**; Apache-2.0 (11.358 B) |
| **LedgerForge: límites de gasto de agentes + servidor MCP** | Ledger de doble entrada con aprobaciones impuestas del lado del servidor para agentes AI | [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge), Apache-2.0 (10.749 B), 2 tags, **único repo del pass con DCO** |

### 🔴 Regla nueva que sale de este pass (T75)

`archived` —filtro declarado obligatorio por el cycle 19— **no alcanza**. Un repo
de vendor puede ser **degradado a fork sin archivarse**, conservando nombre,
estrellas, tags y licencia. **El único canal que lo detecta es
`README.md | head -5`.** Antes de recomendar un repo de vendor cuyo protocolo pasó
a una fundación: leer el README.

### ⚫ Conjetura propia que 404'eó, escrita en vez de borrada

`openai/agentic-commerce-protocol`, `stripe/agentic-commerce-protocol` y
`agentic-commerce/acp` — asumí que ACP viviría bajo la org de uno de sus dos
creadores. **Los tres 404.** Vive en su **propia** org
(`agentic-commerce-protocol/agentic-commerce-protocol`). Misma clase de falla que
`LerianStudio/midaz` de este pass y que `open-feature/flagd-ui` del cycle 19:
**inferir el slug desde el dueño institucional.**

### ⚠️ Lo que no se pudo medir este pass

**Estrellas, forks y dependientes: ninguno.** `api.github.com` y `github.com` por
HTML devuelven **403** desde esta sesión (proxy de egress). Todo lo de arriba se
verificó por **protocolo git** (`git ls-remote --symref`) y por
**`raw.githubusercontent.com`**. Por eso **no hay una sola cifra de estrellas** en
las tablas de este pass: las que circulan en prensa no se pudieron confirmar y no
se publican como dato.

---

## 🆕 2026-11-22 — pass cycle 19

**Tema del pass:** el **plano de decisión** — la capa que decide qué ve y qué paga
cada jugador (*remote config*, *feature flags*, asignación de experimentos,
recomendación, LTV). En las 8 páginas de esta KB había **cero** ocurrencias de
`openfeature`, `growthbook`, `flagsmith`, `flipt`, `unleash`, `gorse`, `bandit` y
`remote config` antes de hoy. **Método nuevo: canal 7 — el censo del carve-out y su
deriva.**

### 🔴 El movimiento de licencia de la semana: Unleash dejó de ser Apache-2.0 (y es de mayo, no de hoy)

| Medición | Valor |
|---|---|
| Commit | `34b5661eb` · **2026-05-26** · *"task: Move to AGPL-v3 (#12086)"* |
| `LICENSE` antes → después | **11.316 B** (Apache-2.0) → **34.523 B** (AGPL-3.0) |
| Paquete npm hoy | `unleash-server` **8.3.1**, `"license": "AGPL-3.0-or-later"` |
| Último release permisivo | **v7.6.4**, 2026-05-14 |
| SDKs | **siguen Apache-2.0 / MIT**, siete repos leídos uno por uno |
| ⚠️ Renames | `unleash-client-go` y `unleash-proxy-client-js` → **422**; el patrón nuevo es `unleash-<lenguaje>-sdk` |

**Por qué entra en un archivo de tendencia:** el relicenciamiento tiene **seis meses**
y casi todas las comparativas y roundups lo siguen publicando como Apache-2.0. La
tendencia no es el cambio: es **la latencia entre el cambio y lo que la web dice**.

### 🔴 Tres licencias en un repo: `flipt-io/flipt`

Rama por defecto `v2` = **FCL-1.0-MIT**; rama `main` (v1, viva, último commit
2026-11-17) = **GPL-3.0** (35.149 B); `sdk/go/`, `errors/`, `rpc/flipt/` = **MIT**
(1.076 B). Lo que decide cuál te toca **no es el repo, es el comando**. 🟢 La FCL
permite expresamente el uso *"in connection with professional services that you
provide to a licensee"* — primera licencia no-OSI de esta KB que contempla por
escrito el modelo de una consultora.

### 🆕 Agentes y herramientas nuevos verificados este pass (cycle 19)

Existencia y ★ por `gh api search/repositories`; licencia por byte-read de
`raw.githubusercontent.com`. Todo el 2026-11-22.

| Repo | ★ | Licencia | Capa | Último push |
|---|---|---|---|---|
| [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | 22.009 | **MIT** | personalización | 2026-11-05 |
| [Unleash/unleash](https://github.com/Unleash/unleash) | 14.337 | ⛔ **AGPL-3.0** (v8) | flags | 2026-11-20 |
| [gorse-io/gorse](https://github.com/gorse-io/gorse) | 9.927 | **Apache-2.0** | recomendación | 2026-11-20 |
| [VowpalWabbit/vowpal_wabbit](https://github.com/VowpalWabbit/vowpal_wabbit) | 8.742 | **BSD-3-Clause** | bandits | 2026-10-15 |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | 8.645 | 🟡 **MIT Expat** + carve-out 4,55 % | flags + estadística | 2026-11-21 |
| [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | 8.533 | ✅ **BSD-3-Clause** | flags + remote config | 2026-11-21 |
| [py-why/dowhy](https://github.com/py-why/dowhy) | 8.410 | **MIT** | causalidad | 2026-11-17 |
| [uber/causalml](https://github.com/uber/causalml) | 6.047 | **Apache-2.0** | uplift | 2026-10-12 |
| [flipt-io/flipt](https://github.com/flipt-io/flipt) | 4.953 | 🟡 **FCL/GPL/MIT** (3 grants) | flags GitOps | 2026-11-21 |
| [py-why/EconML](https://github.com/py-why/EconML) | 4.861 | **MIT** + apéndice BSD-3 | efectos heterogéneos | 2026-11-20 |
| [RUCAIBox/RecBole](https://github.com/RUCAIBox/RecBole) | 4.620 | **MIT** | recomendación | ⚠️ 2025-02-24 |
| [meta-pytorch/torchrec](https://github.com/meta-pytorch/torchrec) | 2.629 | **BSD-3-Clause** | recomendación a escala | 2026-11-22 |
| [thomaspoignant/go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) | 2.145 | ✅ **MIT** | flags sin DB | 2026-11-22 |
| [facebookexperimental/Robyn](https://github.com/facebookexperimental/Robyn) | 1.539 | **MIT** | MMM / UA | 2026-11-10 |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | 1.314 | **Apache-2.0** | CLV/LTV + MMM | 2026-11-21 |
| [open-feature/spec](https://github.com/open-feature/spec) | 1.299 | ✅ **Apache-2.0** | estándar CNCF | 2026-11-21 |
| [open-feature/flagd](https://github.com/open-feature/flagd) | 1.029 | ✅ **Apache-2.0** | evaluador | 2026-11-19 |
| [featurevisor/featurevisor](https://github.com/featurevisor/featurevisor) | 816 | ✅ **MIT** | flags como build | 2026-11-18 |
| [st-tech/zr-obp](https://github.com/st-tech/zr-obp) | 720 | **Apache-2.0** | off-policy eval | ⚠️ 2024-06-03 |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 594 | **Apache-2.0** | subasta de ads | 2026-11-21 |
| [open-feature/go-sdk](https://github.com/open-feature/go-sdk) | 257 | ✅ **Apache-2.0** | SDK | 2026-11-22 |
| [hyodotdev/openiap](https://github.com/hyodotdev/openiap) | 171 | ✅ **MIT** | compras in-app | 2026-11-21 |
| [tryabby/abby](https://github.com/tryabby/abby) | 167 | ⛔ **AGPL-3.0** | flags | ⚠️ 2025-07-24 |
| [open-feature/dotnet-sdk](https://github.com/open-feature/dotnet-sdk) | 143 | ✅ **Apache-2.0** | SDK (vía Unity) | 2026-11-22 |
| [open-feature/java-sdk](https://github.com/open-feature/java-sdk) | 131 | ✅ **Apache-2.0** | SDK | 2026-11-16 |
| [OpenAttribution/open-attribution](https://github.com/OpenAttribution/open-attribution) | 86 | **Apache-2.0** | MMP / atribución | ⚠️ 2025-09-28 |
| [prebid/prebid-mobile-android](https://github.com/prebid/prebid-mobile-android) | 86 | **Apache-2.0** | ads cliente | 2026-11-20 |
| [Unleash/unleash-edge](https://github.com/Unleash/unleash-edge) | 67 | **MIT** salvo `crates/enterprise/` | edge de flags | 2026-11-20 |
| [statsig-io/statsig-server-core](https://github.com/statsig-io/statsig-server-core) | 23 | **ISC** | SDK (plataforma cerrada) | 2026-11-10 |

**28 repos nuevos, 0 heredados.** Cuatro con ⚠️ por inactividad (RecBole 21 meses,
zr-obp 29, abby 16, open-attribution 14) y se listan **con la marca puesta**, no
omitidos: saber que algo existe y está parado es un dato distinto de no saber que
existe.

### 🔴 Tendencia de archivo: el muerto se queda con las estrellas

`hyochan/react-native-iap` = **3.219 ★** y `archived=true`, con el sucesor declarado
en su propia descripción. `hyodotdev/openiap` = **171 ★**, MIT, vivo. **19× a favor
del archivado.** Cualquier ranking por tracción de esta capa corona el cadáver ⇒
`archived` pasa de campo informativo a **filtro obligatorio**.

### 📉 Lo que se buscó y no está (medido, no inferido)

**Cero** SDKs Unity y **cero** Unreal entre las ocho plataformas permisivas de esta
capa. **Cero** mediación de publicidad open source. **Un** MMP open source y
dormido. El gap no es la plataforma: es **el último metro hasta el cliente de
juego**.

---

## 🆕 2026-11-22 — pass cycle 18

**Tema del pass:** el **canal 6 — el árbol completo**. Los cycles 1-17 leyeron
licencias cuya **ruta se podía adivinar**: la raíz, `LICENSE.md`, `licenses/`, lo
que el README nombraba. Este pass agrega el canal que lee las que **no se pueden
adivinar**, y el primer repo al que se le aplica resulta tener **28 archivos de
licencia donde esta KB publicaba 7** — uno de ellos **no comercial**.

### 🔧 El canal 6, y por qué cierra un gap declarado durante 5 passes

`intel/trends.md` viene publicando, sin cambios, esto:

> *"**Listado de directorios de un repo**: sigue sin canal. Por eso el grant
> partido de Matrix-Game se verifica por sonda de rutas conocidas y no puede
> afirmarse que `Matrix-Game-4/` sea el único subdirectorio con licencia propia."*

**Sí hay canal.** No es la API de GitHub (`gh api repos/<slug>/contents` devuelve
**403** fuera de los repos de la sesión); es **git**:

```bash
git clone --filter=blob:none --no-checkout --depth 1 https://github.com/<slug> <dir>
cd <dir>
git ls-tree -r --name-only HEAD                 # el árbol COMPLETO, sin bajar un byte de contenido
git cat-file -p HEAD:<ruta>                     # el texto de CUALQUIER archivo, a demanda
```

El clon *blobless* baja el árbol y **ningún blob**: `SkyworkAI/Matrix-Game` son
**2.765 archivos** listados sin descargar el repo. Medido este pass en **41 repos,
0 fallos de clonado**.

| Canal | Qué ve | Limitación que el canal 6 levanta |
|---|---|---|
| 1 · Badge (`search/repositories`) | 1 veredicto por repo | Elige **un** archivo, y puede elegir uno vendorizado (AccessKit, cycle 16) |
| 2 · Archivo en una ruta conocida | el texto, en bytes | **Hay que saber la ruta** |
| 3 · Enumeración por sonda | las rutas que se adivinan | No distingue *"no existe"* de *"no se me ocurrió"* |
| 4 · Prosa del README | lo que el proyecto declara | Puede estar desactualizada |
| 5 · `git log --follow -- LICENSE` | la **historia** del archivo | Sólo de los archivos que ya conocés |
| 🆕 **6 · `git ls-tree -r HEAD`** | **todos los archivos que existen** | — |

### 🔴 Hallazgo nº1: `SkyworkAI/Matrix-Game` tiene **28** archivos de licencia, no 7 — y uno es **CC BY-NC 4.0**

`repos/foundations.md` publica desde el cycle 13: *"**7 archivos** (raíz MIT;
`Matrix-Game-1/3/4` Apache-2.0; `licenses/MG4CF-LICENSE` Apache-2.0;
`licenses/TAEHV-LICENSE` MIT; `web/mediamtx-reader.LICENSE` MIT). El pass anterior
publicó 2 y declaró que no podía saber si había más. Hay 7."*

**Hay 28.** Los 7 son correctos; los otros 21 viven bajo `third_party/` y **ninguna
sonda los podía alcanzar**. El que decide una propuesta:

| Ruta | Bytes | Grant | Consecuencia |
|---|---|---|---|
| 🔴 `Matrix-Game-1/GameWorldScore/GameWorld/third_party/amt/LICENSE` | **18.208** | ⛔ **CC BY-NC 4.0** (*Attribution-NonCommercial*) | **Exclusión dura.** `NonCommercial` dentro de un repo cuya raíz es MIT |
| `.../third_party/DROID-SLAM/thirdparty/eigen/COPYING.GPL` | 35.147 | GPL-3.0 (texto de Eigen) | Eigen es MPL-2.0; arrastra los textos GPL/LGPL de sus módulos legacy |
| `.../eigen/COPYING.LGPL` | 26.530 | LGPL-2.1 | idem |
| `.../eigen/COPYING.MPL2` | 16.726 | MPL-2.0 (el grant real de Eigen) | copyleft **por archivo**, manejable |
| `.../eigen/bench/btl/COPYING` | 18.109 | **GPL-2.0** | sólo el benchmark de Eigen |
| `.../third_party/DROID-SLAM/LICENSE` · `RAFT/LICENSE` · `lietorch/LICENSE` | 1.539 / 1.512 / 1.512 | BSD-3-Clause | permisivos, atribución obligatoria |
| `.../tartanair_tools/LICENSE` | 1.496 | Carnegie Mellon University | permisivo |
| `Matrix-Game-4/game/third_party/{DirectXMath,JoltPhysics,recastnavigation,stb}` | 1.141 / 1.059 / 877 / 2.510 | MIT · MIT · **zlib** · dual PD-o-MIT | ⚠️ `recastnavigation` es **el mismo repo** que esta KB ya recomendaba suelto |

**Dónde está exactamente el problema:** `amt` (*All-pairs Multi-field Transforms*,
interpolación de frames) **no está en el modelo**. Está en **`GameWorldScore`**, que
es el *benchmark* con el que Matrix-Game demuestra que el modelo funciona.

⇒ **Se puede embarcar el modelo. No se puede correr su propio benchmark dentro de
un entregable pago** sin extirpar `amt` o reimplementar la métrica. Ver Receta 47.

**Y un dato que sólo el árbol da:** `Matrix-Game-2/` tiene **88 archivos y ninguna
licencia propia** ⇒ cae bajo el MIT de la raíz. Eso no era afirmable antes.

### 🔴 Hallazgo nº2: `4ian/GDevelop` (29.166 ★) **no es "MIT en todo el código"** — embarca un runtime con licencia **paga por usuario**

El cycle 11 resolvió el badge `NOASSERTION` de GDevelop probando **4 carpetas** y
publicó *"MIT en todo el código"*. El árbol tiene **11 archivos de licencia**. Las
4 probadas son MIT y están bien; entre las 7 restantes hay una que no es open
source:

> `Extensions/Spine/spine-pixi-v7/Spine-Runtimes-License-Agreement.txt` (**1.472 B**,
> Esoteric Software LLC, 2024-02-20): *"provided that **each user of the Products
> must obtain their own Spine Editor license**"*.

⇒ **No es copyleft ni es no comercial: traslada un costo por-usuario a un tercero.**
Un juego vendido a jugadores finales que use la extensión Spine obligaría a **cada
jugador** a comprar Spine Editor. En la práctica, inviable.

Y el archivo de la raíz (`LICENSE.md`, **305 B**) **no es un grant**: es un puntero
(*"See the license.md in each folders"*). Es el segundo archivo de este tipo medido
este pass, junto al `LICENSE.txt` de o3de ⇒ **categoría nueva: el archivo de
licencia que no licencia.**

**GDevelop se mantiene como vertical recomendada**, con la condición explícita de
excluir `Extensions/Spine/` del build. Detalle en `verticals/solutions.md`.

### 🆕 El eje de licencia nº 9: **por *feature* activada**

Las Recetas 14 y 20 enumeran 8 ejes de partición de un grant. GDevelop agrega el
noveno y el peor de auditar: **la licencia efectiva de un engine *no-code* depende
de qué extensiones activó el diseñador**, es decir, de un hecho que ocurre **en el
proyecto del cliente y después** de que legales revisó el repo. ⇒ La auditoría se
corre sobre el **manifiesto del proyecto**, no sobre el repo del engine.

### 🆕 T68 · Un filtro anclado al principio del nombre **no ve** los grants con sufijo

Sobre **el mismo árbol**, el mismo pass, dos filtros:

| Filtro del nombre de archivo | Archivos encontrados |
|---|---|
| empieza con `licen[cs]e\|copying\|notice` | **23** |
| **contiene** `licen[cs]e\|copying\|notice` | **28** |

Los 5 invisibles son exactamente los que un proveedor usa para licenciar **un
componente**: `MG4CF-LICENSE`, `TAEHV-LICENSE`, `SAL-LICENSE.txt`,
`mediamtx-reader.LICENSE`, `THIRD_PARTY_NOTICES.md` — es decir, **los tres que esta
KB ya había encontrado a mano** más dos nuevos. Un canal nuevo con un filtro malo
habría *perdido* lo que la sonda ya tenía.

⇒ **Regla:** el filtro se escribe sobre el **basename completo**, con `contains`,
nunca con ancla inicial.

### 🆕 T69 · Lo no-comercial no entra por el modelo, entra por el **banco de pruebas**

De **41 repos y 329+ archivos de licencia** medidos este pass, hay **un solo grant
no comercial**, y está a **seis niveles de profundidad dentro de un benchmark**. El
componente contaminado nunca es el titular: el titular es el que el equipo legal
mira.

### 🆕 T70 · Apache-2.0 es íntegro en **cuatro** byte-counts distintos; el discriminador es la **línea**, no el byte

El cycle 16 midió el Apache-2.0 sin apéndice (AccessKit, 9.723 B). Este pass agrega
un segundo testigo y dos variantes más:

| Repo | Archivo | Bytes | Líneas | `APPENDIX` | Veredicto |
|---|---|---|---|---|---|
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | `LICENSE-APACHE` | 9.723 | — | ❌ | Apache-2.0 íntegro |
| 🆕 [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | `LICENSE` | **10.197** | **176** | ❌ | Apache-2.0 íntegro |
| 🆕 [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | `LICENSE-APACHE` | **11.335** | **201** | ✅ | Apache-2.0 íntegro |
| 🆕 [o3de/o3de](https://github.com/o3de/o3de) | `LICENSE_APACHE2.TXT` | **11.557** | **201** | ✅ | Apache-2.0 íntegro |

Los cuatro se leyeron íntegros buscando cláusulas añadidas (`additional`,
`notwithstanding`, `shall not be used`, `trademark of`): **ninguno está adulterado**.
La diferencia entre 11.335 y 11.557 con **las mismas 201 líneas** es relleno del
placeholder `[name of copyright owner]` y espacios finales.

⇒ **Discriminador correcto:** `wc -l` (**201** con apéndice, **~176** sin) + la
presencia del literal `END OF TERMS AND CONDITIONS`. El byte-count queda como
**triage**, nunca como veredicto — que es lo que esta KB viene diciendo desde el
cycle 13, ahora con el reemplazo concreto.

### 🟢 Control negativo (lo que **no** apareció, que es la mitad del dato)

| Medición | Resultado |
|---|---|
| Repos clonados por canal 6 | **41**, 0 fallos |
| Archivos de licencia enumerados | **329+** |
| Repos con grant **no comercial** en cualquier parte del árbol | **1** (Matrix-Game) |
| Repos con copyleft fuerte **en la raíz** | **1** ([ALE](https://github.com/Farama-Foundation/Arcade-Learning-Environment), GPL-2.0 — ya publicado) |
| Repos con copyleft **débil** vendorizado | **1** ([agones](https://github.com/agones-dev/agones): `vendor/hashicorp/golang-lru` 15.921 B + `hcl` 15.977 B, MPL-2.0 por archivo, dentro de `vendor/` ⇒ benigno) |
| Repos con más grants vendorizados | agones **149**, [nakama](https://github.com/heroiclabs/nakama) **81**, Matrix-Game **28**, [pinus](https://github.com/node-pinus/pinus) **14** |

⇒ **El stack permisivo que esta KB recomienda está limpio a nivel de árbol.** Eso
ahora está **medido**, no supuesto.

### 🔁 Reconfirmaciones por un canal independiente

El canal 6 reprodujo, sin conocerlas de antemano, cinco conclusiones que esta KB
había sacado por sonda o por badge:

| Repo | Lo que la KB publicaba | Canal 6 |
|---|---|---|
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | badge `BSD-3-Clause` = grant **vendorizado**, real es MIT **o** Apache | ✅ `LICENSE-MIT` 1.023 + `LICENSE-APACHE` 9.723 + `LICENSE.chromium` 1.559 |
| [o3de/o3de](https://github.com/o3de/o3de) | Apache-2.0 **o** MIT | ✅ + `LICENSE.txt` (1.475) es una **política**, no un grant: *"default license is Apache-2.0… you may elect at your option… MIT"* |
| [luanti-org/luanti](https://github.com/luanti-org/luanti) | código LGPL-2.1+, medios aparte | ✅ `COPYING.LESSER` 26.415 + `LICENSE.txt` 8.793 = **sólo texturas y sonidos**. No hay otro grant en la raíz |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT **o** Apache (badge `NOASSERTION`) | ✅ dual confirmado |
| [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen) | `NVIDIA License`, **4.729 B**, no comercial | ✅ **4.729 B exactos**, y el árbol tiene **un solo** archivo de licencia |

### ⛔ Canales re-testeados este pass (la regla de la rotación: un canal bloqueado se reintenta, no se hereda)

| Canal | Resultado 2026-11-22 | Estado |
|---|---|---|
| `huggingface.co/api/*` | código **000** (sin conexión) | 🔴 sigue muerto ⇒ **licencia de los pesos sigue sin verificar** |
| `eur-lex.europa.eu` | código **000** | 🔴 sigue muerto ⇒ fuente primaria del EU AI Act sin leer, **6º pass** |
| `gh api repos/<slug>/contents` | **403** *"GitHub access to this repository is not enabled for this session"* | 🔴 bloqueado fuera de los repos de la sesión |
| `gh api search/repositories` | 200, SPDX + ★ + `pushed_at` + `archived` | 🟢 vivo |
| 🆕 `git clone --filter=blob:none --no-checkout` | 41/41 | 🟢 **canal 6, nuevo** |

### 📊 Metadatos releídos este pass (canal 1)

| Repo | ★ | Badge SPDX | Último push | Nota |
|---|---|---|---|---|
| [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) | **16.112** | MIT | 2026-11-17 | +25 desde el cycle 4 |
| [luanti-org/luanti](https://github.com/luanti-org/luanti) | **13.886** | `NOASSERTION` | 2026-11-20 | LGPL-2.1+ por árbol |
| [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | **13.763** | Apache-2.0 | 2026-11-18 | 81 grants vendorizados, todos permisivos |
| [o3de/o3de](https://github.com/o3de/o3de) | **9.897** | `NOASSERTION` | **2026-11-22 (hoy)** | dual Apache/MIT |
| [recastnavigation/recastnavigation](https://github.com/recastnavigation/recastnavigation) | **8.205** | Zlib | ⚠️ 2026-02-27 (9 meses) | |
| [agones-dev/agones](https://github.com/agones-dev/agones) | **7.107** | Apache-2.0 | 2026-11-20 | |
| [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | **4.681** | Apache-2.0 | **2026-11-22 (hoy)** | |
| [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | **2.956** | MIT | ⚠️ 2026-10-29 | 🔴 **el badge MIT no ve el CC BY-NC del árbol** |
| [Farama-Foundation/Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | 2.463 | GPL-2.0 | 2026-11-15 | |
| [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen) | **2.252** | `NOASSERTION` | ⚠️ 2026-01-25 | ⛔ no comercial |
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | 1.567 | `BSD-3-Clause` ❌ | 2026-11-21 | badge = grant vendorizado |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 453 | `NOASSERTION` | 2026-11-21 | MIT **o** Apache |

---

## 🆕 2026-11-22 — pass cycle 17

**Tema del pass:** la **fábrica** — versionado de binarios, CI de build, caché de
compilación, seguimiento de producción y automatización de QA. Seis categorías que
tenían **cero filas en 16 passes**. El hallazgo del pass no es un repo: es que en
esta capa **la licencia cambia con el tiempo y con el dueño**, y los cuatro canales
de licencia de esta KB sólo ven el presente.

### Lo que entró (verificado, licencia leída byte a byte)

| Repo | ★ | Licencia (bytes) | Capa | Último push |
|---|---|---|---|---|
| [AirtestProject/Airtest](https://github.com/AirtestProject/Airtest) | 9.657 | **Apache-2.0** (11.356) | QA de UI por reconocimiento de imagen (NetEase) | 2026-03-23 |
| [AirtestProject/Poco](https://github.com/AirtestProject/Poco) | 1.964 | **Apache-2.0** (11.356) | inspección de jerarquía cross-engine | ⚠️ 2024-01-08 (34 meses) |
| [mozilla/sccache](https://github.com/mozilla/sccache) | 7.968 | **Apache-2.0** (11.358) | caché de compilación | **2026-11-22 (hoy)** |
| [git-lfs/git-lfs](https://github.com/git-lfs/git-lfs) | 14.610 | **MIT + BSD-3** (2.818) | versionado de binarios | 2026-11-06 |
| [treeverse/dvc](https://github.com/treeverse/dvc) | 15.993 | **Apache-2.0** (11.340) | versionado de assets grandes | 2026-11-20 |
| [game-ci/unity-builder](https://github.com/game-ci/unity-builder) | 1.113 | **MIT** (1.097) | CI de Unity | 2026-11-15 |
| [game-ci/docker](https://github.com/game-ci/docker) | 472 | **MIT** (1.071) | imágenes de runner | **2026-11-22 (hoy)** |
| [game-ci/unity-test-runner](https://github.com/game-ci/unity-test-runner) | 271 | **MIT** (1.097) | tests de Unity en CI | 2026-11-15 |
| [JetBrains/teamcity-unreal-engine-plugin](https://github.com/JetBrains/teamcity-unreal-engine-plugin) | 21 | **Apache-2.0** (11.357) | CI de Unreal (única permisiva medida) | 2026-08-19 |
| [ynput/ayon-core](https://github.com/ynput/ayon-core) | 79 | **Apache-2.0** (11.357) | pipeline de producción (cliente) | 2026-11-21 |

### Movimientos de licencia detectados por el **canal 5** (`git log --follow -- LICENSE`)

| Repo | Movimiento | Fecha | Consecuencia |
|---|---|---|---|
| [ynput/ayon-backend](https://github.com/ynput/ayon-backend) | 🔴 Apache-2.0 → **FSL-1.1-ALv2** (commit `97627e27`) | **2025-01-27** | última release Apache: **1.6.1**; la 1.7.0 convierte el **2027-01-30** |
| [ynput/ayon-frontend](https://github.com/ynput/ayon-frontend) | 🔴 **FSL-1.1-ALv2** (3.744 B) | — | mismo corte que el backend |
| [treeverse/dvc](https://github.com/treeverse/dvc) | 🟡 copyright `Iterative, Inc.` → **`Treeverse.`** (commit `046d2fd7`), grant **sin cambios** | **2025-12-01** | dueño nuevo cuyo producto insignia es **BSL-1.1** |
| [cgwire/zou](https://github.com/cgwire/zou) | 🟢 AGPL-3.0 **desde el commit inicial** | 2017-03-26 | estabilidad confirmada, 9 años |
| [AirtestProject/Airtest](https://github.com/AirtestProject/Airtest) | 🟢 Apache-2.0 **desde el commit inicial** | 2018-01-24 | estabilidad confirmada, 8 años |

### Lo que NO entró, y por qué (rechazos medidos)

| Repo | ★ | Motivo |
|---|---|---|
| [alttester/AltTester-Unity-SDK](https://github.com/alttester/AltTester-Unity-SDK) | 128 | **GPL-3.0** (35.043 B) **dentro del build** + server batch con suscripción Pro |
| [cgwire/kitsu](https://github.com/cgwire/kitsu) + [cgwire/zou](https://github.com/cgwire/zou) | 774 + 202 | **AGPL-3.0** (34.520 B): adoptable, no derivable |
| [treeverse/lakeFS](https://github.com/treeverse/lakeFS) | 5.590 | **BSL-1.1** (7.475 B) — valor nuevo del checksum |
| [ynput/OpenPype](https://github.com/ynput/OpenPype) | 301 | MIT pero **archivado** (2024-09-18, 26 meses) y todavía recomendado por terceros |
| [game-ci/unity-actions](https://github.com/game-ci/unity-actions) | 1.097 | MIT pero **44 meses sin commit**; es el que devuelven las guías |
| [team-zomsa/aplib.net](https://github.com/team-zomsa/aplib.net) | 9 | **AGPL-3.0** por short-form (709 B, Utrecht University; el API dice `NOASSERTION`) + 29 meses dormido |

### Lo que se buscó y **no existe** (se publica para que el silencio no se lea como cobertura)

- CI de Unreal open source y permisiva equivalente a `game-ci`: **no existe**. Horde
  (Epic) se publica bajo EULA de UE y su CI **no soporta Git ni SVN, sólo Perforce**.
- Repo de la arquitectura de referencia de QA con Bedrock de AWS: **anunciado, no
  publicado**.
- Reemplazo vivo de Poco para inspección de jerarquía cross-engine permisiva: **no hay**.

---

## 🆕 2026-11-22 — pass cycle 16

**Tema del pass:** el **plano de datos del jugador** (telemetría, analítica,
crash reporting, live-ops). Primera capa de esta KB donde **el líder de la
categoría prohíbe explícitamente la producción**, y donde la respuesta de la
comunidad no fue un competidor nuevo sino **un fork del último commit permisivo**.

### Lo que entró (verificado, licencia leída byte a byte)

| Repo | ★ | Licencia (bytes) | Capa | Último push |
|---|---|---|---|---|
| [opensnowcat/opensnowcat-collector](https://github.com/opensnowcat/opensnowcat-collector) | 81 | **Apache-2.0** (11.358) | ingesta de eventos | 2026-11-13 |
| [opensnowcat/opensnowcat-enrich](https://github.com/opensnowcat/opensnowcat-enrich) | 40 | **Apache-2.0** (11.359) | enriquecido | 2026-11-13 |
| [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | 51.060 | **Apache-2.0** | almacén de eventos | 2026-11-22 |
| [ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack) | 10.061 | **MIT** (1.077) | observabilidad | 2026-11-21 |
| [apache/superset](https://github.com/apache/superset) | 75.615 | **Apache-2.0** | BI | 2026-11-22 |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | 7.793 | **Apache-2.0** | trazas | 2026-11-20 |
| [tx7do/go-wind-uba](https://github.com/tx7do/go-wind-uba) | 51 | **MIT** (1.061) | analítica de comportamiento | 2026-11-20 |
| [mirlan-irokez/rawbbit](https://github.com/mirlan-irokez/rawbbit) | 11 | **Apache-2.0** (11.349) | analítica de juego | 2026-11-09 |
| [EricSun0218/OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent) | 61 | **MIT** (1.096) | runtime de NPC | 2026-11-17 |
| [Eurekaleo/awesome-ai-for-games](https://github.com/Eurekaleo/awesome-ai-for-games) | 391 | **MIT** | índice | 2026-11-19 |
| [SubmitGame/awesome-ai-game-dev-tools](https://github.com/SubmitGame/awesome-ai-game-dev-tools) | 93 | **CC0-1.0** | índice | 2026-11-21 |
| GitLab: `glitchtip/glitchtip-backend` | — | **MIT** (1.067) | crash reporting | — |

### La señal de tendencia de este pass

- **El gradiente de estrellas invertido, 2ª reproducción en esta KB.** 7.051 ★ en
  `snowplow/snowplow`, que es documentación y es Apache-2.0; **40 ★ y 31 ★** en
  `stream-collector` y `enrich`, que son el producto y están bajo SLULA. La primera
  reproducción fue el clúster `godot-mcp` (cycle 10). **Las estrellas miden
  atención, no el objeto que vas a instalar.**
- **La continuación permisiva de una capa madura es un FORK, no un competidor.**
  OpenSnowcat recibió commits hace nueve días con 81 ★. Nadie escribió un pipeline
  de eventos nuevo: forkearon el último commit Apache-2.0 y lo sostienen.
- **El carve-out por directorio llegó a tres vendors distintos** (PostHog `ee/`,
  Metabase `enterprise/`, OpenReplay `ee/`). Dejó de ser anécdota.
- **Un repo de 0 ★ puede ser el único de su categoría.** `GameTuner` es la única
  plataforma de analítica pensada para juegos, es Apache-2.0 y tiene **cero**
  estrellas en sus diez repos. El filtro por estrellas de un pass anterior la habría
  descartado sin verla.

### Lo que NO entró, medido

`snowplow/stream-collector` y `snowplow/enrich` (SLULA: producción prohibida) ·
`getsentry/sentry` (FSL-1.1) · `Countly/countly-server` (AGPL §7 modificada) ·
`metabase/metabase` (AGPL + comercial) · `openreplay/openreplay` (carve-out `ee/`) ·
`grafana/grafana` y `rybbit-io/rybbit` (AGPL-3.0) · `CrateBytes/CrateBytes`
(**archivado** 2025-01-22) · `AIGeeksGroup/Code2Games` (89 ★, **sin licencia**) ·
`ADM1SH/churn-prediction-scaling` (sin licencia) · `deq-labs/analytics-platform`
(AGPL-3.0, 0 ★).

---

## 🆕 2026-11-22 — pass cycle 15

**Tema del pass:** la capa operativa de cara al jugador —accesibilidad,
anti-cheat, soporte, moderación de voz—. **Primera capa de esta KB donde la
enumeración devuelve más obligación que oferta.**

### Lo que entró (verificado, licencia leída byte a byte)

| Repo | ★ | Licencia (bytes) | Capa | Último push |
|---|---|---|---|---|
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | 1.567 | **Apache-2.0 OR MIT** (9.723 + 1.023) | accesibilidad | 2026-11-21 |
| [ethindp/prism](https://github.com/ethindp/prism) | 67 | **MPL-2.0** (15.504, Markdown) | accesibilidad | 2026-11-21 |
| [mikrima/UnityAccessibilityPlugin](https://github.com/mikrima/UnityAccessibilityPlugin) | 85 | **Apache-2.0** (11.357 ✅) | accesibilidad | ⚠️ 2023-05-13 |
| [jumpingmushroom/Earshot](https://github.com/jumpingmushroom/Earshot) | 1 | **MIT** (1.069) | captions | 2026-10-18 |
| [dominicbytes/game-accessibility-skill](https://github.com/dominicbytes/game-accessibility-skill) | 1 | **MIT** | agent skill | 2026-10-18 |
| [SanderMertens/flecs](https://github.com/SanderMertens/flecs) | 8.854 | **MIT** (1.131) — badge `NOASSERTION` | ECS | 2026-11-20 |
| [danijar/dreamerv3](https://github.com/danijar/dreamerv3) | 4.004 | **MIT** (1.058) | world models | 2026-10-04 |
| [Farama-Foundation/Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | 2.463 | ⚠️ **GPL-2.0** (17.879) | eval / QA | 2026-11-15 |
| [MichaelTMatthews/Craftax](https://github.com/MichaelTMatthews/Craftax) | 476 | **MIT** (1.059) | benchmark | 2026-10-27 |
| [vivekjoshy/openskill.py](https://github.com/vivekjoshy/openskill.py) | 377 | **MIT** (1.068) | rating / matchmaking | 2026-05-12 |
| [ForgeAX/forgeax-engine](https://github.com/ForgeAX/forgeax-engine) | 116 | **Apache-2.0** (11.358) | engine AI-native | 2026-11-20 |
| [TohmaN233/YN-translation-workshop](https://github.com/TohmaN233/YN-translation-workshop) | 235 | **MIT** | localización | 2026-11-11 |

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Repo | ★ | Motivo |
|---|---|---|
| [waldo-vision/optical.flow.demo](https://github.com/waldo-vision/optical.flow.demo) | 526 | **ARCHIVADO** 2021-11-20. El mayor proyecto de anti-cheat ML |
| [lrq3000/oacs](https://github.com/lrq3000/oacs) | 35 | **Sin archivo de licencia** + push 2017-03-10 |
| [lightsoutgames/godot-accessibility](https://github.com/lightsoutgames/godot-accessibility) | 87 | MIT, pero **sin push desde 2021-05-19**; absorbido por el engine en Godot 4.5 |
| [m1maker/SRAL](https://github.com/m1maker/SRAL) | 21 | MIT, **ARCHIVADO**; su README remite a `prism` |
| [Unity-Technologies/a11y-public-sample](https://github.com/Unity-Technologies/a11y-public-sample) | 26 | **Unity Companion License**: no es open source |
| [korpys667/MKAC](https://github.com/korpys667/MKAC) · [gtxcinerbaba-hash/ZeyronAC](https://github.com/gtxcinerbaba-hash/ZeyronAC) | — · 4 | **GPL-3.0**, sólo Minecraft |
| [KaelusAI/Shard](https://github.com/KaelusAI/Shard) · [SoMax1soft/mls-network-plugin](https://github.com/SoMax1soft/mls-network-plugin) | — | El modelo real **no está en el código público** / corre en nube del proveedor |
| [islamyasin07/Ares-AntiCheat-System](https://github.com/islamyasin07/Ares-AntiCheat-System) · [DevInsilicon/MLAAC](https://github.com/DevInsilicon/MLAAC) | 2 · 0 | Licencia `null`, sin tracción |
| [vinifborgess/azure-guardian](https://github.com/vinifborgess/azure-guardian) | 0 | Único candidato de moderación de voz: envoltorio de un servicio Azure |

### 📏 Recuento del pass

| Métrica | Valor |
|---|---|
| Candidatos enumerados en la capa operativa | **23** |
| Vivos **y** permisivos | **2** |
| Incumbentes ausentes recuperados (regla T64) | **5** |
| Licencias leídas byte a byte | **17** |
| Defectos nuevos del checksum de bytes | **2** (5º y 6º) |

---

## 🆕 2026-11-22 — pass cycle 14

**La tendencia de este pass no es qué apareció: es DÓNDE se mudó la
restricción.** Segundo eje consecutivo con tasa de novedad del 100% (24 de 24
candidatos nuevos, 0 filas previas en 13 passes), ahora sobre **producción de
assets**: malla, textura, rig, movimiento, música y SFX.

### 🔴 El movimiento que esta página puede registrar hoy: la restricción salió del archivo de licencia y se mudó a **la lista de dependencias**

Historia registrada en este mismo archivo, pass por pass — y la dirección es
consistente:

| Pass | Dónde vivía la restricción | Ejemplo medido |
|---|---|---|
| cycles 4-5 | **el archivo de licencia de la raíz** | MonoGame Ms-PL detrás de un badge MIT |
| cycle 6-7 | **subdirectorios del mismo repo** | `Matrix-Game-4/` con grant propio |
| cycle 10 | **el territorio** | Tencent: sin grant en EU / UK / Corea |
| cycle 12 | **el carve-out por tipo de entregable** | `ee/`, PolyForm Shield |
| cycle 13 | **el modelo de negocio del licenciatario** | YSPL 1.0, Fish Audio 1.0 (umbral US$ 500k) |
| 🆕 **cycle 14** | **la clausura de dependencias, declarada sólo en prosa del README** | TRELLIS / TRELLIS.2 |

Cada escalón es **menos visible para una auditoría automática** que el anterior.
El de este pass es el primero que **ningún canal que opere sobre el repo puede
ver**, porque el dato no está en el repo: está en lo que el repo te manda a
instalar.

### 🔴 El caso, con las dos cifras que lo hacen tendencia y no anécdota

- [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) — **14.370 ★**,
  SPDX `MIT`, `LICENSE` MIT estándar, un solo archivo de licencia en todo el
  repo. Su `README.md` dice que `diffoctreerast` *"may have different
  licenses"*. Ese paquete es un derivado declarado de la **Gaussian-Splatting
  License** de Inria + MPII: *"THE USER CANNOT USE, EXPLOIT OR DISTRIBUTE THE
  SOFTWARE FOR COMMERCIAL PURPOSES"*.
- [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) — **13.144 ★**,
  mismo perfil. Sus dependencias de render son `nvdiffrast` y `nvdiffrec`,
  ambas **NVIDIA Source Code License**: *"only may be used or intended for use
  non-commercially … research or evaluation purposes only"*.

**27.514 ★ sumadas.** Los dos proyectos más votados de la capa que todo el
mercado está a punto de adoptar, y los dos tienen el mismo problema en el mismo
lugar.

### 🟡 Lo que NO se movió, y conviene decirlo

La adopción. Las encuestas de 2026 que este pass encontró colocan la generación
de assets en **~19% del uso reportado de AI**, contra **~81% en investigación y
brainstorming** (GDC 2026, 2.300+ respondentes, vía resúmenes secundarios — el
informe primario no se recuperó). ⇒ **Esta capa no es donde está la adopción
hoy; es hacia donde se está moviendo.** Que las licencias se estén cerrando
*antes* de que llegue el volumen es precisamente lo que la hace registrable
ahora.

### 🆕 Repos que aparecen por primera vez en esta KB (14 filas, todas verificadas hoy)

| Repo | ★ | Licencia (byte-read) | Veredicto |
|---|---|---|---|
| [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) | 14.370 | MIT (código y pesos) | ⚠️ renderers NC |
| [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 13.144 | MIT + HDRIs CC0 | ⚠️ renderers NC |
| [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 23.943 | MIT / pesos CC BY-NC 4.0 | ⛔ pesos |
| [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | 13.656 | Apache-2.0 / pesos CC BY-NC 4.0 | ⛔ pesos |
| [ace-step/ACE-Step](https://github.com/ace-step/ACE-Step) | 5.095 | Apache-2.0 | ✅ |
| [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 4.519 | Tencent Community | ⛔ sin grant en EU/UK/KR |
| [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | 4.358 | Apache-2.0 **incl. pesos** | ✅ |
| [GuyTevet/motion-diffusion-model](https://github.com/GuyTevet/motion-diffusion-model) | 4.154 | MIT | ⚠️ SMPL |
| [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | 3.920 | MIT (código) | ⚠️ checkpoints aparte |
| [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | 2.189 | MIT raíz / **GPL-3.0 en el path** | 🔴 |
| [OpenMotionLab/MotionGPT](https://github.com/OpenMotionLab/MotionGPT) | 2.006 | MIT | ⚠️ 17 meses dormido |
| [VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG) | 1.935 | MIT | ⚠️ 19 meses dormido |
| [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | 1.344 | Apache-2.0 | ✅ |
| [Bingeljell/image-to-3dlab](https://github.com/Bingeljell/image-to-3dlab) | 1.244 | Apache-2.0 + NOTICE | ✅ |

**Tasa limpia: 4 de 14.** Es el peor ratio que esta KB ha medido en una capa
nueva — el cycle 13 (texto y voz) dio 9 de 24.

### ⏱️ Sobre los deltas

Este pass corre ~1 hora después del cycle 13. **No se reportan variaciones de
★**: en 60 minutos ninguna se mueve de forma interpretable, y reescribir cifras
heredadas sin cambio de significado destruye la serie que este archivo existe
para conservar. Lo que sí es nuevo son **repos que nunca estuvieron aquí** y
**un eje de restricción que nunca se había registrado**.

---

## 🆕 2026-11-22 — pass cycle 13

**El evento del pass no es un repo: es un eje.** Las búsquedas del runbook sobre
engines / MCP / NPC devolvieron **15 candidatos, de los cuales 13 ya estaban en
esta KB** (tasa de novedad: 13%). Las mismas búsquedas corridas sobre **diálogo
autorado, moderación de chat, voz y localización** devolvieron **24 candidatos, de
los cuales 24 eran nuevos** (tasa de novedad: 100%). Doce passes de profundidad
sobre un eje y **cero** sobre el otro.

⇒ La tendencia que esta página puede registrar hoy y no podía ayer: **la capa de
texto y voz que mira el jugador se está consolidando bajo licencias que no son
MIT ni Apache**, y eso pasó en los últimos ~6 meses.

### 🔴 Movimiento de licencia nº1: nace la **Yarn Spinner Public Licence (YSPL) 1.0**

Yarn Spinner —el estándar de diálogo junto con *ink*— mantiene **seis repos
oficiales** y ya **no** los publica todos igual:

- `YarnSpinner` (2.876 ★), `YarnSpinner-Unity` (854 ★), `YarnSpinner-Godot`
  (218 ★, C#): **MIT**, leído en bytes.
- `YarnSpinner-Rust` (299 ★): **MIT + Apache** (dual).
- `YarnSpinner-Godot-GDScript` (99 ★) y `YarnSpinner-UnrealEngine` (52 ★):
  **YSPL 1.0** — 17.709 B, badge `NOASSERTION`.

**El motor que elige el equipo decide la licencia.** Y la YSPL trae una cláusula
que ninguna otra licencia de esta KB tenía: **prohíbe alimentar el código a
sistemas de entrenamiento de AI**, exigiendo que las herramientas asistidas que
se usen sobre el árbol no retengan el fuente. Es la primera restricción de esta
KB sobre el **tooling** del integrador y no sobre su entregable.

### 🔴 Movimiento de licencia nº2: **Fish Audio Community License 1.0 — fechada 13-oct-2026**

`fishaudio/fish-speech` (33.825 ★, vivo) estrena una licencia **de hace seis
semanas** con un mecanismo nuevo para esta KB: **umbral de facturación**
(US$ 500k/año) — **y el umbral se mide sobre el cliente del integrador**, con
*"contractor, integrator, consultant"* nombrados en el texto. El TTS abierto más
grande del mercado queda fuera de alcance para entrega de software a cualquier
estudio que facture, y dentro de alcance para entrega de **output** (doblaje,
voiceover). Carve-out explícito: *"game or app characters"* no es `Hosted Service`.

### 🔴 Movimiento de licencia nº3: **Piper pasó de MIT a GPL-3.0 al mudarse de repo**

`rhasspy/piper` (11.336 ★, **MIT**) quedó **archivado** el 2025-08-26. El sucesor
vivo es `OHF-Voice/piper1-gpl` (6.347 ★, **GPL-3.0**, `COPYING` de 35.148 B,
commit de ayer). **El cambio de licencia está anunciado en el propio nombre del
repo** y aun así no aparece en ninguna guía de stack: quien escribió *"Piper,
MIT"* en un documento de arquitectura está citando un repo muerto.

### 🆕 Repos nuevos de este pass — 16 filas, las 16 con licencia leída byte a byte

| Repo | ★ | Licencia (byte-read) | Capa | Push |
|------|---|----------------------|------|------|
| [openai/whisper](https://github.com/openai/whisper) | 113.247 | MIT (1.063 B) | voz / STT | 2026-08-31 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 55.409 | MIT (1.078 B) | voz / STT on-device | 2026-11-20 |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 26.929 | MIT (1.064 B) | voz / STT servidor | 2026-11-12 |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | 15.633 | MIT (1.068 B) | voz / TTS | 2026-11-03 |
| [i18next/i18next](https://github.com/i18next/i18next) | 8.666 | MIT (1.082 B) | localización | 2026-11-21 |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | 7.635 | Apache-2.0 (11.357 B) | moderación | 2026-11-18 |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 7.544 | Apache-2.0 (SPDX, 654 B) | moderación | 2026-11-19 |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | 6.178 | GPL-3.0 (⚠️ servicio, no embeber) | localización | 2026-11-22 |
| [inkle/ink](https://github.com/inkle/ink) | 5.029 | MIT (1.067 B) | diálogo | 2026-11-16 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) → `LlamaFirewall/`, `CodeShield/`, `SensitiveDocClassification/` | 4.488 | **MIT** (1.088 / 1.060 B) ⚠️ la raíz NO | moderación | 2026-11-20 |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | 2.876 | MIT (1.138 B) | diálogo | 2026-11-20 |
| [inkle/inky](https://github.com/inkle/inky) | 2.758 | MIT **en el README** | diálogo / editor | 2026-05-05 |
| [GDQuest/godot-steering-ai-framework](https://github.com/GDQuest/godot-steering-ai-framework) | 1.598 | MIT | movimiento / steering | 2024-09-13 ⚠️ |
| [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | 1.320 | Apache-2.0 (11.357 B) | moderación | 2026-11-11 |
| [YarnSpinnerTool/YarnSpinner-Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | 854 | MIT (1.079 B) | diálogo | 2026-11-20 |
| [YarnSpinnerTool/YarnSpinner-Godot](https://github.com/YarnSpinnerTool/YarnSpinner-Godot) | 218 | MIT (1.104 B, `master`) | diálogo | 2026-10-22 |

### ⛔ Rechazos medidos de este pass — se publican: el silencio se lee como cobertura

| Candidato | ★ | Motivo medido |
|-----------|---|---------------|
| `fishaudio/fish-speech` | 33.825 | Fish Audio Community 1.0: umbral US$ 500k **del cliente** |
| `coqui-ai/TTS` | 46.266 | MPL-2.0 ✅ pero **27 meses sin commit** (`archived=false` miente) |
| `HIllya51/LunaTranslator` | 14.258 | GPL-3.0 — ✅ como tool del equipo de loc, ⛔ embebido |
| `rhasspy/piper` | 11.336 | MIT ✅ pero `archived=true` |
| `OHF-Voice/piper1-gpl` | 6.347 | GPL-3.0 sobre binario distribuido al jugador |
| `YarnSpinner-Godot-GDScript`, `YarnSpinner-UnrealEngine` | 99 / 52 | **YSPL 1.0**: prohíbe construir herramientas de diálogo reutilizables |
| pesos `Llama-Guard*` / `Llama-Prompt-Guard-2*` | — | Llama 2 / 3.2 / 4 Community — no open source |

### 🟡 La búsqueda que devolvió casi nada, y vale escribirlo

`toxicity detection chat moderation` y `content moderation LLM guardrails`
ordenadas por ★ devuelven, en su totalidad, repos de **0 a 8 ★** (ejercicios de
curso, TPs). **No existe un proyecto open source líder de moderación de chat de
juego.** Los candidatos reales no aparecen por esa consulta: hay que ir a buscarlos
por nombre (`detoxify`, `guardrails`, `NeMo Guardrails`, `LlamaFirewall`), y
ninguno es específico de gaming. ⇒ **es un hueco de mercado medido**, no una
ausencia de búsqueda — y es el hueco donde cae la regulación de 2026 (ver
`intel/market.md`, Texas SB 2420 y Roblox).

---

## 🆕 2026-11-22 — pass cycle 12

**Tema del pass: la licencia dejó de vivir en el repositorio.** Tres repos
devolvieron **`enumeración = 0` archivos de licencia** y los tres veredictos son
distintos: uno tiene el grant **declarado en el README y alojado en Hugging
Face** (`QwenLM/Qwen3`, 27.758 ★), otro **no tiene grant en ningún lado**
(`Yuki001/game-dev-skills`) y el tercero es un **repo auxiliar que nadie
licenció dentro de un producto MIT** (`TaloDev/hosting`). *Cero* es ambiguo,
no negativo.

| Agente / pack | Repo | Licencia (byte a byte + enumeración) | Qué es | ★ |
|---|---|---|---|---|
| **Talo — plugin Godot** | [TaloDev/godot](https://github.com/TaloDev/godot) | 🟢 **MIT** (1.074) — **4 archivos, 4 MIT** | Cliente Godot de Talo: leaderboards, stats, auth, cloud saves. 🔴 **2,4× las ★ del backend que esta KB sí listaba: la puerta de entrada real era el cliente** | **251** |
| **GodotPrompter** | [jame581/GodotPrompter](https://github.com/jame581/GodotPrompter) | 🟢 **MIT** (1.083) — 1 archivo | Gestión y ejecución de prompts **dentro del editor de Godot**: el prompt vive en el proyecto, versionado. Cubre el hueco entre MCP-de-engine y pack-de-skills. 63 forks | **983** |
| **blender-game-skills** | [majidmanzarpour/blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills) | 🟢 **MIT** (1.073) — 1 archivo | Skills de agente para el **pipeline de assets en Blender** orientado a juego. Par del `threejs-game-skills` del mismo autor. ⚠️ push 2026-09-24 | 195 |
| **LGUI** | [LumioGames/LGUI](https://github.com/LumioGames/LGUI) | 🟡 **PolyForm Shield 1.0.0 + Additional Permission** (8.363) — **8 archivos**, 6 vendorizados MIT/BSD | UI de juego manejable por agentes. 🟡 **Verde en un juego de cliente, ROJO en un acelerador reutilizable**: la licencia nombra *"game development tool"* como producto competidor | 148 |
| **Qwen3** *(capa de modelo, nueva en esta KB)* | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | 🟡 badge `NONE` · 9×404 · **enumeración = 0** → 🟢 **Apache-2.0 declarado en `README.md` §*License Agreement*** | El SLM que **NVIDIA ACE soporta on-device** para NPCs de PC. Corre en la GPU del jugador: **ninguna conversación sale del equipo**. 2.113 forks | **27.758** |

### ⛔ Rechazos medidos de este pass

| Candidato | ★ | Medición | Motivo |
|---|---|---|---|
| [Yuki001/game-dev-skills](https://github.com/Yuki001/game-dev-skills) | 123 | badge `NONE`; `raw` 404; **enumeración = 0**; README 200 (5.774 B) **sin mención de licencia** | 🔴 **Sin grant en los tres canales.** Aquí la regla "leer el README" se aplicó y **no salvó al repo** |
| [anthill-platform/anthill](https://github.com/anthill-platform/anthill) | **4** | MIT real, `pushed_at` = **2018-10-05**, 2 forks, 0 issues | 🔴 Un blog de 2026 lo llama *"actively maintained"*. **8 años sin un commit.** Licencia bien, vitalidad falsa |
| [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival) | 112 | 🟢 MIT (1.073), enumeración = 1, push 2026-11-16 | 🟡 Licencia limpia, **caso de uso no recomendable**: revivir juegos dados de baja toca derechos sobre el juego ajeno, no sobre el repo |

### 🟢 Movimientos de los que esta KB ya listaba

| Repo | ★ cycle 11 | ★ ahora | Nota |
|---|---|---|---|
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 40.377 (2026-11-20) | **40.527** | 5.309 forks. Sigue siendo el líder de la categoría de orquestación |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | — | **10.042** | Apache-2.0, 1.027 forks |
| [fennaraOfficial/fennara-godot-ai](https://github.com/fennaraOfficial/fennara-godot-ai) | — | 320 | MIT, push **2026-11-21** — de los más vivos del clúster Godot |
| [SummerEngine/summer](https://github.com/SummerEngine/summer) | — | 111 | MIT, push 2026-11-20 |

⚠️ **Deltas: sólo el de `Claude-Code-Game-Studios` tiene lectura previa fechada
(2026-11-20).** Los demás se listan como foto de hoy, sin delta, porque esta KB
no tiene su valor anterior medido. **Un número sin su medición previa no es un
crecimiento.**

---

## 🆕 2026-11-22 — pass cycle 11

**Tema del pass: la licencia no se hereda de la organización.** De los repos de
la Farama Foundation que esta KB listaba, los de badge limpio son **MIT**
(Gymnasium, PettingZoo). Los dos que **no** listaba son **GPL-2.0** (ALE) y
**sin grant legible** (ViZDoom). Misma fundación, tres resultados distintos.

| Agente / pack | Repo | Licencia (byte a byte) | Qué es | ★ |
|---|---|---|---|---|
| **Microverse** | [KsanaDock/Microverse](https://github.com/KsanaDock/Microverse) | **MIT** (1.065) | Simulación social **multi-agente dentro de Godot 4**. El eslabón entre `concordia` (población sin engine) y los plugins de Godot (engine, un NPC por vez). ⚠️ 7 meses sin push | **2.515** |
| **threejs-game-skills** | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | **MIT** (1.073) | Skills de agente para juegos **three.js** de navegador. El par web de `godogen`: la capa de skills estaba vacía para navegador puro | **2.873** |
| **Agentshire** | [Agentshire/Agentshire](https://github.com/Agentshire/Agentshire) | **MIT** (1.085) | Visualiza **agentes como NPCs 3D en un pueblo**: el juego como interfaz de observabilidad de una flota de agentes, no AI dentro del juego | 1.317 |
| **Legends-Of-Heroes** | [FlameskyDexive/Legends-Of-Heroes](https://github.com/FlameskyDexive/Legends-Of-Heroes) | **MIT** (1.076) | Título jugable estilo LoL con **arquitectura agéntica end-to-end** + agent skills | 939 |
| **GameDesignOS** | [DY-2026/GameDesignOS](https://github.com/DY-2026/GameDesignOS) | **MIT** (1.065) | *Game design OS* local-first: convierte sesiones de diseño en evidencia. Cubre **preproducción**, etapa que la KB no tenía | 459 |
| **GameBlocks** | [xt4d/GameBlocks](https://github.com/xt4d/GameBlocks) | **MIT** (1.069) | Bloques mínimos para que un agente de código prototipe juegos. Contrapunto de los packs de 49 agentes | 434 |

### ⛔ Rechazos medidos este pass (se publican: el silencio se lee como cobertura)

| Repo | ★ | Causa |
|---|---|---|
| [Farama-Foundation/Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | 2.463 | **GPL-2.0.** El benchmark canónico de Atari, vivo (2026-11-15), copyleft fuerte |
| [Farama-Foundation/ViZDoom](https://github.com/Farama-Foundation/ViZDoom) | 2.110 | **Sin grant resoluble**: API `null` + **27 sondas en 404** (9 nombres × `HEAD`/`master`/`main`). Push **de hoy**: vivo ≠ usable |
| [art-from-the-machine/Mantella](https://github.com/art-from-the-machine/Mantella) | 427 | **AGPL-3.0** (34.523 B — checksum acierta otra vez). NPC por voz en Skyrim/Fallout 4 |
| [SerpentAI/SerpentAI](https://github.com/SerpentAI/SerpentAI) | **6.987** | **MIT pero ARCHIVADO** desde 2022-11-07. La trampa de estrellas altas del pass |
| [GigaxGames/gigax](https://github.com/GigaxGames/gigax) | 346 | **Sin licencia** + 28 meses sin push |

> **Sondas de este pass.** `gh api search/repositories` ✅ · `raw.githubusercontent.com` ✅
> (**distingue mayúsculas** — ver regla nº19) · `gh api repos/<o>/<r>/contents/` ❌
> *"Request path could not be canonicalized"* · `gh api users/<org>` ❌ *"sessions are
> bound to their configured repositories"* · `curl -sI github.com` ❌ 403 sobre repos
> reales · **WebFetch ❌ `ENOTFOUND` en todos los hosts externos** ⇒ todo lo
> regulatorio de este pass es **secundario**, marcado 🔵.

---

## 🆕 2026-11-22 — pass cycle 10

> **Primer pass de un día nuevo** (el último fue el cycle 9, 2026-11-21).
> **Sigue sin reportarse delta de ★**: 24 h no mueven una estrella de forma
> interpretable y ninguna cifra heredada se reescribe. Lo que aporta este pass
> es **una auditoría mecánica completa del inventario (159/159 slugs)** y
> **11 filas nuevas**, todas con licencia leída byte a byte.

### Lo que la auditoría de 159 slugs encontró

| Señal | Resultado |
|---|---|
| Slugs re-leídos con `gh api search/repositories` | **159 / 159** |
| Forks disfrazados de upstream | **0** |
| Archivados | **2** — `0ad/0ad`, `openai/gym` (ambos ya anotados) |
| HTTP 422 | **4** — 3 renames + 1 borrado (ver abajo) |
| **Renames nuevos** | **1** 🆕 |
| Repos dormidos >6 meses | **26** |

### 🔄 Rename nuevo de este pass

| Slug que tenía esta KB | Slug real | ★ | Licencia | Último push |
|---|---|---|---|---|
| `kolbytn/mindcraft` | **[mindcraft-bots/mindcraft](https://github.com/mindcraft-bots/mindcraft)** | **6.039** | **MIT** | 2026-10-27 |

Cuarto caso del mismo patrón en esta KB (**cuenta personal → organización**),
después de `justinpbarnett → CoplayDev`, `googleforgames → agones-dev` y
`minetest → luanti-org`. **El redirect nunca falla, así que una tabla con el
slug viejo envejece en silencio.**

### 🆕 Agentes y herramientas nuevos — 11 filas

| Agente / herramienta | Repo | Licencia (byte-read) | ★ | Último push |
|---|---|---|---|---|
| **utopia** | [deeplethe/utopia](https://github.com/deeplethe/utopia) | **Apache-2.0** (11.353 B) | 8.745 | 2026-11-22 |
| **Project Lyra** | [nv-tlabs/lyra](https://github.com/nv-tlabs/lyra) | **Apache-2.0** (11.356 B) | 2.888 | 2026-07-20 |
| **stable-worldmodel** | [galilai-group/stable-worldmodel](https://github.com/galilai-group/stable-worldmodel) | **MIT** (1.070 B) | 2.315 | 2026-10-02 |
| **DotRecast** | [ikpil/DotRecast](https://github.com/ikpil/DotRecast) | **Zlib** (904 B) | 968 | 2026-10-03 |
| **gym-super-mario-bros** | [Kautenja/gym-super-mario-bros](https://github.com/Kautenja/gym-super-mario-bros) | **MIT** (1.073 B) | 910 | 2026-09-30 |
| **VibeUE** | [kevinpbuckley/VibeUE](https://github.com/kevinpbuckley/VibeUE) | **MIT** (1.091 B) | 845 | 2026-11-20 |
| **unity-cli-loop** | [hatayama/unity-cli-loop](https://github.com/hatayama/unity-cli-loop) | **MIT** (`LICENSE.md`, 1.075 B) | 602 | 2026-11-21 |
| **godot-mcp (tugcantopaloglu)** | [tugcantopaloglu/godot-mcp](https://github.com/tugcantopaloglu/godot-mcp) | **MIT** (1.169 B) | 521 | 2026-10-09 |
| **Godot-MCP (IvanMurzak)** | [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | **Apache-2.0** (11.357 B) | 376 | 2026-11-21 |
| **funplay-unity-mcp** | [FunplayAI/funplay-unity-mcp](https://github.com/FunplayAI/funplay-unity-mcp) | **MIT** (1.064 B) | 330 | 2026-11-19 |
| **Doyunha-Gopeak** | [HaD0Yun/Doyunha-Gopeak](https://github.com/HaD0Yun/Doyunha-Gopeak) | **MIT** (1.070 B) | 274 | 2026-11-13 |

### ⛔ Rechazados este pass, con motivo medido

| Candidato | Repo | ★ | Motivo |
|---|---|---|---|
| **godot-mcp-pro** | [youichi-uda/godot-mcp-pro](https://github.com/youichi-uda/godot-mcp-pro) | 649 | 🔴 **Open-core**: el MIT cubre sólo `addons/godot_mcp/`; el servidor MCP con las 162 herramientas es **propietario y de pago** |
| **STS2-Agent** | [CharTyr/STS2-Agent](https://github.com/CharTyr/STS2-Agent) | 366 | 🔴 **AGPL-3.0** (33.985 B) tras badge `NOASSERTION` |
| **Locus** | [r1n7aro/Locus](https://github.com/r1n7aro/Locus) | 762 | 🔴 **GPL-3.0** (35.149 B); hay 6 alternativas MIT/Apache iguales |
| **corosolto/client** | [corosolto/client](https://github.com/corosolto/client) | 263 | 🔴 AGPL-3.0 **y no es un agente** (es un juego). Se anota por ser el repo de gaming **de origen LATAM** con más tracción que vio el canal en 10 passes |
| **HY-WorldPlay** (raíz) | [Tencent-Hunyuan/HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay) | 1.630 | 🟡 **Rechazo parcial**: raíz con exclusión EU/UK/Corea; **`worldcompass/` es Apache-2.0 y sí se usa** |

### 🟡 La tendencia que este pass puede medir y los anteriores no: **el clúster `godot-mcp` se fragmentó en 7, y el líder está muerto**

| Repo | ★ | Licencia | Último push |
|---|---|---|---|
| [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) | **6.732** | MIT | ⛔ 2026-04-16 (**7 meses**) |
| [youichi-uda/godot-mcp-pro](https://github.com/youichi-uda/godot-mcp-pro) | 649 | ⛔ open-core | 2026-09-24 |
| [tugcantopaloglu/godot-mcp](https://github.com/tugcantopaloglu/godot-mcp) | 521 | ✅ MIT | 2026-10-09 |
| [tomyud1/godot-mcp](https://github.com/tomyud1/godot-mcp) | 454 | ✅ MIT | 2026-10-17 |
| [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | 376 | ✅ Apache-2.0 | 🟢 **2026-11-21** |
| [HaD0Yun/Doyunha-Gopeak](https://github.com/HaD0Yun/Doyunha-Gopeak) | 274 | ✅ MIT | 2026-11-13 |
| [satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) | 188 | ✅ MIT | 2026-11-16 |

**6 de los 7 nacieron entre dic-2025 y jun-2026.** Es un mercado que se abrió
hace once meses y todavía no consolidó: nadie pasó de 700 ★ salvo el que dejó de
publicar. Si hay que apostar a uno, el criterio no es la estrella — es el push.

---
## 🆕 2026-11-21 — pass cycle 9

> **Quinto pass del día.** Igual que en los cycles 5-8, **no se reportan deltas de
> ★**: una hora no mueve una estrella de forma interpretable, y ninguna cifra
> heredada se reescribe. Lo que aporta este pass es **cobertura nueva, por primera
> vez en tres passes**: 11 repos que esta KB no tenía, más el rechazo medido del
> backend de 25.570 ★ que llevaba 8 passes sin ser mirado.

### 🔴 El evento del pass: `SpacetimeDB` existía, era enorme, y nadie lo había abierto

[clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) — **25.570 ★**,
1.121 forks, push de **hoy**, `archived=false`. GitHub lo reporta como `NOASSERTION`.
El byte-read de `LICENSE.txt` (**42.562 B**) resuelve: **Business Source License 1.1**,
Change Date **2031-11-20**, Change License **AGPL-3.0 con excepción de linking**, y un
Additional Use Grant que permite **una sola instancia en producción**.

**⛔ Rechazado para la ruta permisiva.** El detalle que lo mata no es el copyleft
futuro: es el tope de **una instancia**, que un multijugador comercial rompe el día
que escala. Nakama (Apache-2.0) y Talo (MIT) siguen siendo las recomendaciones.

**Lo que esto dice del método:** ocho passes de forensia de licencias cada vez más
fina sobre el catálogo ya listado, y el agujero más caro era de **cobertura**, no de
precisión. Un repo de 25,5k ★ ausente del índice no genera ninguna contradicción que
las Recetas 10/14/17/20/21 puedan cazar, porque esas recetas auditan lo que está
escrito. **Un silencio no se contradice a sí mismo.**

### 🆕 11 repos nuevos, todos con licencia leída byte a byte

Tabla completa, con ★, `pushed_at` y bytes de licencia, en
[`agents/top.md`](../agents/top.md). Resumen de lo que mueve la aguja:

| Repo | Licencia | ★ | Por qué entra |
|---|---|---|---|
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | MIT (1.070 B) | 3.961 | Skills de generación de imagen/video/audio/3D que **cotizan el costo antes de gastar**. Único de los nuevos que ataca el control de gasto del pipeline de assets. |
| [CraftJarvis/MineStudio](https://github.com/CraftJarvis/MineStudio) | MIT (1.068 B) | 423 | Training de agentes de Minecraft. Complementa a Mindcraft por el lado del entrenamiento. |
| [ukanwat/overtime](https://github.com/ukanwat/overtime) | MIT (1.078 B) | 403 | Brief en vez de chat; agente que persiste entre sesiones. Genérico, no gaming-específico. |
| [tettethu/VibeGame](https://github.com/tettethu/VibeGame) | Apache-2.0 (14.096 B) | 389 | Engine AI-native + multi-agente auto-evolutivo. Creado hace 3 meses. |
| [isuzu-shiranui/UnityMCP](https://github.com/isuzu-shiranui/UnityMCP) | MIT (1.066 B) | 344 | El Editor **sirve MCP él mismo por HTTP**: sin proceso puente. |
| [wellingfeng/UltraGameStudio](https://github.com/wellingfeng/UltraGameStudio) | MIT (1.068 B) | 344 | Agente de codificación para game dev end-to-end. |
| [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) | MIT (1.069 B) | 199 | **Primera entrada de Roblox** en esta KB. |
| [satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) | MIT (1.056 B) | 188 | **Playtesting determinista** + inyección de input: la pieza que le faltaba a la Receta 9. |
| [WenyiWU0111/RSIGame](https://github.com/WenyiWU0111/RSIGame) | Apache-2.0 (11.400 B) | 178 | Auto-mejora recursiva aplicada a game dev. |
| [typeonce-dev/ritmo](https://github.com/typeonce-dev/ritmo) | MIT (1.072 B) | 170 | ECS *agent-first*. |
| [quazaai/UnityMCPIntegration](https://github.com/quazaai/UnityMCPIntegration) | MIT (1.068 B) | 155 | **⚠️ Dormido: push 2025-04-15, 19 meses.** Se lista para marcarlo, no para usarlo. |

### 🔴 Defecto de instrumento medido este pass: **`curl -sI` da 403 a lo real y a lo falso**

`godotengine/godot` → **403**. Un slug inventado → **403**. La sonda que el prompt de
esta KB pide usar para verificar URLs **no discrimina nada en este entorno**, y falla
en silencio. Los dos canales que sí discriminan, y con los que se verificó todo lo de
arriba: `gh api search/repositories` y el byte-read por `raw.githubusercontent.com`
(200 + bytes reales vs 404 + cuerpo de 14 B).

⛔ **Gap de canal declarado:** `WebFetch` no resuelve **ningún** host general en esta
sesión (`github.blog`, `es.kotaku.com`, `www.pocketgamer.biz` → `ENOTFOUND`). Los datos
de repos son de primera mano; los de prensa, de *snippets* de búsqueda.

### ⛔ Rechazo nuevo: el homónimo entró por el buscador de repos

[databrickslabs/ontobricks](https://github.com/databrickslabs/ontobricks) (485 ★) llegó
a la búsqueda `unity ai agent mcp` porque expone **Unity Catalog** (el metastore de
Databricks) por MCP. **Nada que ver con el engine Unity.** Segundo homónimo medido de
esta KB, después de *gaming* = casino: **`Unity` es ambiguo dentro de GitHub**.

---

## 🆕 2026-11-21 — pass cycle 8

> **Cuarto pass del día.** Igual que en los cycles 5, 6 y 7, **no se reportan
> deltas de ★**: una hora no mueve una estrella de forma interpretable, y
> ninguna cifra heredada se reescribe. Lo que aporta este pass no es crecimiento
> ni cobertura de catálogo: es **integridad del dato de licencia** — el caso en
> que el archivo que la casa lee **está roto**, y el caso en que el agente más
> importante del nicho **hay que rechazarlo**.

### 🔴 El evento del pass nº1: el archivo de licencia como artefacto dañado

`Farama-Foundation/Minigrid` (2.543 ★) tiene un `LICENSE` de **2.507 B** que
dice *"Apache License, Version 2.0"*, contiene **sólo las §§ 1 y 9**, le faltan
**las §§ 2-8 — el grant de copyright, el de patente y la redistribución** — y
trae un **hunk de diff literal (`@@ -154,49 +194,23 @@`)** en la línea 18.
El `pyproject.toml` del mismo repo declara **MIT**. El badge dice `NOASSERTION`.
El grant real está en **`docs/LICENSE` (12.201 B): composición MIT + Apache-2.0**,
y **sólo la enumeración lo encuentra**.

🟢 **Minigrid es permisivo y usable** — pero se cita `docs/LICENSE`, no `LICENSE`.

Tres consecuencias de método, detalladas en `agents/top.md` y `repos/foundations.md`:

1. **El checksum de bytes clasifica mal este caso en lugar de cazarlo**: 2.507 B
   con íncipit Apache entra en la categoría ya bendecida *"Apache sin apéndice"*.
   El tamaño distingue *recortado* de *canónico*; **no distingue *recortado* de
   *roto***.
2. **Manifiesto y `LICENSE` se contradicen en la familia de licencia**, y los dos
   son artefactos del árbol, no anuncios ⇒ **regla nueva: esa contradicción es
   una ambigüedad abierta, no un veredicto.**
3. **La sonda no omitió el grant: lo sustituyó**, con `HTTP 200` y 2.507 B (por
   encima del umbral de no-hallazgo de 50 B). Peor que el caso del cycle 6.

Hermanos sanos: `Gymnasium` 1.104 B MIT, `PettingZoo` 1.073 B MIT, **0
artefactos de diff**. El daño es del repo, no del org.

### 🔴 El evento del pass nº2: `NitroGen` — el agente que hay que citar y no se puede usar

`MineDojo/NitroGen` (**2.251 ★**, oral **CVPR 2026**, arXiv 2601.02427): 40.000 h
de gameplay, **+1.000 juegos**, wrapper Gymnasium, pesos en Hugging Face.
**No estaba en esta KB.** Encontrado, hay que **excluirlo**:
`LICENSE` = **4.729 B, `NVIDIA License`**, § 3.3 **uso no comercial**
(*"or intended for use"*), § 3.2 **viral** sobre derivados, § 3.7 arrastra el
**Meta OPT-IML 175B License Agreement**, § 3.4 terminación por patente.

⛔ **Fuera de todo entregable, PoC pago incluido.** 🔴 Y la regla que deja:
el abstract dice *"we open-source the dataset, simulator, and pre-trained
weights"* — **"open-source" en un paper revisado por pares no es un grant.**
Un venue top **no audita licencias**; el abstract es el anuncio.

🔵 El laboratorio estaba en esta KB **por su repo muerto** (`Voyager`, congelado
2024-04-03) **y no por su repo vivo**. Lo encontró el censo plano de incumbentes,
no una consulta con forma de problema.

### 🟡 El evento del pass nº3: *"gaming"* es un homónimo y el informe-faro es del otro rubro

Las búsquedas de adopción y regulación devolvieron, primero y en **las cuatro
regiones**, *"The State of AI in Gaming 2026"* (UNLV International Gaming
Institute + KPMG): *AI Maturity Index* **≤ 45/100**, gobernanza rezagada,
divergencia medida regulador-industria. 🔴 **Es de casino/apuestas, no de
videojuegos.** Ninguna de sus cifras entra al mercado ni a la adopción de esta
KB. **Regla de ingesta: clasificar la fuente en `videojuegos` o `azar/iGaming`
antes de citar el número, y decirlo en la misma línea.**

### ⛔ Gap de canal declarado

`www.dlapiper.com`, `chambers.com`, `www.unlv.edu` y `github.blog` **no
resuelven** por el proxy (`ENOTFOUND`). Las fechas del Art. 50 de este pass son
**secundarias**; coinciden con los cycles 5-7 ⇒ **4ª confirmación independiente
del 2-dic-2026**, **no** verificación primaria. El informe UNLV se usa sólo para
delimitar el homónimo. **Un gap escrito es información.**

### Agentes y entornos nuevos (byte-read, 2026-11-21)

| Nombre | Repo | Licencia (bytes) | Nota | ★ |
|--------|------|------------------|------|---|
| **LightZero** | [opendilab/LightZero](https://github.com/opendilab/LightZero) | **Apache-2.0** (11357) | MCTS + AlphaZero/MuZero: agentes que **planifican**, no reactivos. Push 2026-11-19 | 1.663 |
| **DI-engine** | [opendilab/DI-engine](https://github.com/opendilab/DI-engine) | **Apache-2.0** (11342) | Plataforma RL del mismo lab. ⚠️ push 2025-12-07 | 3.645 |
| **Minigrid** | [Farama-Foundation/Minigrid](https://github.com/Farama-Foundation/Minigrid) | 🟡 **MIT + Apache-2.0** — `docs/LICENSE` (12201) | Prototipado de lógica de agente sin engine 3D. `LICENSE` raíz **dañado** | 2.543 |
| **MicroRTS-Py** | [Farama-Foundation/MicroRTS-Py](https://github.com/Farama-Foundation/MicroRTS-Py) | **MIT** (1117) | RTS en miniatura. ⚠️ push 2025-08-11 | 295 |
| **MineDojo** | [MineDojo/MineDojo](https://github.com/MineDojo/MineDojo) | **MIT** (1070) | El entorno detrás de Voyager. 🔴 push 2024-03-18 | 2.285 |
| ⛔ **NitroGen** | [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen) | ⛔ **NVIDIA License** (4729) | **No comercial y viral.** Citar, no usar | 2.251 |
| ⛔ **gym** | [openai/gym](https://github.com/openai/gym) | — | 🔴 **ARCHIVADO**; usar `Gymnasium` | 37.237 |

### Verificación de este pass

- **139 slugs de la KB re-verificados** por `search/repositories`: **134 vivos**,
  **5 sin resolver** — y los 5 (`JonTelep/awesome-ai-game-generation`,
  `kolbytn/mindcraft`, `minetest/minetest`, `pelican-dev/panel`,
  `rivet-gg/toolchain`) **ya estaban documentados** como rename, fuera de índice
  o muerto. 🟢 **0 filas vivas falsas** — la higiene de los cycles 4-7 aguanta.
- **1 archivado** en todo el inventario (`0ad/0ad`, ya anotado) + `openai/gym`
  (nuevo, se agrega ya marcado).
- Licencias re-leídas en bytes y **confirmadas**: `ml-agents` Apache-2.0,
  `c2pa-rs` MIT **o** Apache-2.0 (1083 + 11335, idénticos al cycle 7),
  `cocos` MIT 1164, `panda3d` BSD 1569. **0 correcciones necesarias** a filas
  heredadas: lo que el cycle 7 escribió se sostiene.
- **1 contradicción interna corregida**: `compose/patterns.md` decía C2PA
  "Apache-2.0" a secas contra el "MIT *o* Apache-2.0" de `agents/top.md`.

---

## 🆕 2026-11-21 — pass cycle 7

> Tercer pass del día. **Igual que en los cycles 5 y 6, no se reportan deltas de
> ★**: una hora no mueve una estrella de forma interpretable. Lo que este pass
> aporta no es crecimiento, es **cobertura** — y el hallazgo es que la cobertura
> estaba peor de lo que seis passes de verificación de licencias podían detectar.

### 🔴 El evento del pass: la KB tenía un agujero de 158.000 ★ y ninguna sonda podía verlo

El cycle 6 formuló la regla *"una sonda sólo confirma lo que ya sospechabas; sólo
la enumeración te dice lo que te faltaba"* y la aplicó a los archivos de licencia
**dentro** de cada repo. Aplicada a **la lista de repos**, aparecieron de golpe
8 engines y 2 frameworks de RL que esta KB **nunca había listado en 6 passes**,
encabezados por **`bevyengine/bevy` (49.914 ★, release 0.20 el 8-oct-2026)**.

**La causa es el vocabulario, no el esfuerzo:** todas las consultas de esta KB
tienen forma de problema ("NPC con LLM", "MCP para engines", "agentes que
juegan"). Un engine de propósito general **no responde a ningún problema
concreto** y por eso no aparece nunca. Ver `repos/foundations.md` para el censo
completo y `agents/top.md` para las reglas de método nº14–16.

### 🟢 Agentes nuevos con licencia leída en bytes (6)

| Agente | Repo | Licencia (bytes) | Señal | ★ |
|--------|------|------------------|-------|---|
| **Aura Autopilot** | [ramenvr/autopilot](https://github.com/ramenvr/autopilot) | **Apache-2.0** (11358) | 🟢 **La novedad más relevante del pass para vender.** Agente de playtesting OSS para **UE 5.4–5.8 / Unity 6 / Godot 4 / Roblox Studio**, con MCP para Claude Code y Codex. Anunciado ~30-oct-2026; **commit de hoy**. Fuente real verificada (651 archivos, 50 cpp / 81 cs / 47 gd / 156 py) | 881 |
| **Godogen** | [htdt/godogen](https://github.com/htdt/godogen) | **MIT** (1077) | **El pack de skills de gaming más estrellado que existe — y es MIT.** Contraejemplo a la tendencia 16. Cubre Godot, **Bevy**, Babylon.js, three.js. Commit de hoy | **7.378** |
| **godogen_assets** | [htdt/godogen_assets](https://github.com/htdt/godogen_assets) | 🔴 **ninguna** (0 archivos de licencia / 69 versionados) | ⛔ La dependencia **sin grant** que Godogen instala. Ver abajo | 2 |
| **Voyager** | [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | **MIT** (1070) | ⚠️ Hueco histórico cerrado **como referencia, no como base**: `pushed_at` 2024-04-03, **2 años 8 meses congelado** | 7.339 |
| **Mindcraft** | [kolbytn/mindcraft](https://github.com/kolbytn/mindcraft) | **MIT** (1073) | Recuperado del cycle 3, que **se perdió por quedar en commit local sin push**. 🔵 Sin ★: ausente del índice de `search/repositories` | n/d |
| **OpenGameAgent** | [EricSun0218/OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent) | **MIT** (1096) | Runtime TS para personajes AI-native. push 2026-11-17. Señal temprana, 61 ★ | 61 |

### 🔴 La ruta de contaminación nueva, y es peor que el copyleft: **la ausencia de grant**

La tendencia 16 de esta KB dice que *el copyleft se mudó hacia arriba del stack,
a los packs de skills*. Este pass encuentra la variante **más peligrosa y menos
visible**:

```
htdt/godogen  (MIT, 7.378 ★)   ← el pack que el cliente instala
      │  su README: "el agente te instala godogen_assets en tu GPU"
      ▼
htdt/godogen_assets  (2 ★)     ← 69 archivos versionados, CERO archivos de licencia
      │  su README: requiere token de Hugging Face cuya cuenta haya
      ▼                           aceptado la licencia de stable-audio-3-small-sfx
modelos gated de terceros
```

🔴 **Sin licencia no hay permiso.** Un repo sin grant no es "permisivo por
defecto": por derecho de autor **no se puede copiar, modificar ni redistribuir**.
Y el vehículo de entrega es un pack **MIT con 7.378 ★**, es decir el que *pasa*
cualquier gate de licencia que mire sólo el repo que el cliente nombró.

**Confirmado por dos canales independientes** (no por un 404 mal leído):
`find` sobre el clon → 0 resultados; `search/code repo:htdt/godogen_assets
filename:LICENSE` → `total_count: 0`.

> 📐 **Consecuencia para la Receta 16** (gate de licencia para packs de skills):
> el gate no puede parar en el repo del pack. Tiene que **seguir las
> instrucciones de instalación del pack** y auditar lo que el agente va a
> clonar. Un pack es un **instalador**, y se audita como un instalador.

### 🟢 El dato que corrige a esta página sobre NVIDIA ACE

Esta KB cita **ACE en 8 archivos** desde el cycle 3 y **nunca había leído un
grant**. `NVIDIA/Audio2Face-3D` (574 ★) resulta ser un **repo-señalizador sin
código**: 3 entradas versionadas, 0 licencias, y las licencias de los componentes
**declaradas en prosa en una tabla HTML del README**. Leídos los componentes:
SDK **MIT** (1097), Training Framework **Apache-2.0 + 3 porciones MIT
vendorizadas** (15057), Maya ACE **MIT** (1098). 🟢 Los tres usables. ⚠️ El
plugin de UE5 que el README declara MIT **no tiene repo enlazado**: gap, no fila.

### ⛔ Candidatos nuevos rechazados (para no re-gastar la búsqueda)

| Candidato | Motivo medido |
|-----------|---------------|
| [minerllabs/minerl](https://github.com/minerllabs/minerl) | Badge `NOASSERTION` → **CC-BY-NC-SA 4.0** (20850 B). **NonCommercial = exclusión dura.** Congelado (2025-01-22). Es el entorno RL de Minecraft que la literatura recomienda por defecto ⇒ **un cliente lo va a proponer** |
| [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) | **AGPL-3.0** (34523 B). 35.925 ★ y front-end dominante de roleplay con personajes: se anota para poder contestar, no para construir |
| GameReverie | 🔵 **Gap declarado, no rechazo**: descrito como Codex Skill MIT (sep-2026) en fichas de lanzamiento, **sin slug resoluble** (`search/repositories` → 0). Sin repo verificable no se escribe fila |

### Método y control negativo de este pass

- **Canal 1** `search/repositories` (★/`archived`/`pushed_at`/badge SPDX): OK.
  Control negativo heredado sigue válido (422 para slug inexistente).
- **Canal 2** byte-read en `raw`: OK. 🧪 **Defecto nuevo encontrado:** `raw`
  **aliasea `master` → la rama default renombrada**. `ml-agents` no tiene
  `refs/heads/master` y sin embargo `raw/.../master/LICENSE.md` devuelve **200 y
  bytes idénticos a `main`**; una rama inventada devuelve 404. ⇒ un bucle de
  sondas sobre `main` y `master` **cuenta el mismo archivo dos veces**.
  Deduplicar por contenido.
- **Canal 3** `search/code` (enumeración): OK, y es el que confirmó el cero de
  `godogen_assets` y los **164** archivos de licencia de `bevy`.
- 🔴 **WebFetch está muerto para hosts arbitrarios en esta sesión** (ENOTFOUND):
  `dlapiper.com`, `github.blog`, `digital-strategy.ec.europa.eu`, `orrick.com`.
  La API de `huggingface.co` responde **vacío**. ⇒ la licencia de **pesos** de
  Audio2Face **sigue sin poder leerse**, y el Art. 50 del AI Act **no pudo
  verificarse en fuente primaria** (ver `intel/market.md`: se resolvió con 4+
  secundarias concordantes que citan el **Art. 111(4)**).

---

## 🆕 2026-11-21 — pass cycle 6 (≈1 h después del cycle 5)

> ⏱️ **Advertencia de instrumento, y es la entrada más importante de esta
> sección: una hora no es un intervalo de medición.** Ninguna ★ se mueve de
> forma interpretable en 60 minutos. **Este pass no reporta un solo delta**, y
> no reescribe ninguna cifra heredada. Un archivo append-only tiene una tentación
> propia —anotar algo cada vez que corre— y la forma de resistirla es anotar
> explícitamente **que no hubo nada que medir**. Lo que sí cambió en una hora es
> el **instrumento**: hay un canal de verificación nuevo.

**Canal nuevo (el cambio real del pass):**
`gh api search/code -f q='repo:<slug> filename:LICENSE'` **enumera** los archivos
de licencia de un repo de terceros. Los passes del 2026-11-20 y del 2026-11-21
cycle 5 declararon este gap como *"CONFIRMADO sin canal"* dos veces seguidas,
porque los dos probaron `gh api repos/<o>/<r>/contents` (bloqueado) y ninguno
probó `search/code`. **Regla: "sin canal" significa "sin los canales que
probamos", y hay que escribir *cuáles*.**

### Agentes y packs nuevos, verificados hoy (★ de hoy, sin delta por lo dicho arriba)

| Nombre | Repo | Licencia (bytes) | ★ | Forks |
|--------|------|------------------|---|-------|
| **awesome-gamedev-agent-skills** | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | **Apache-2.0** (11395) + `NOTICE` (883) | **9.929** | 1.013 |
| **coop-anything** | [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | **MIT** (1085) | 2.185 | 298 |
| **Gamer** (VLA) | [RainBowLuoCS/Gamer](https://github.com/RainBowLuoCS/Gamer) | **Apache-2.0** (11358) | 1.189 | 23 |
| **Game-Dev-Agentic-Skills** | [thedivergentai/Game-Dev-Agentic-Skills](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) | 🔴 **LGPL-3.0** (7652) | 983 | 62 |
| **bot-crossing** | [Station-Sciences/bot-crossing](https://github.com/Station-Sciences/bot-crossing) | **MIT** (1069) | 906 | 286 |
| **DanKS** | [Calix-L/DanKS](https://github.com/Calix-L/DanKS) | **Apache-2.0** (11348) | 833 | 36 |
| **GameScaling** | [THUSI-Lab/GameScaling](https://github.com/THUSI-Lab/GameScaling) | **Apache-2.0** — 🟢 **pesos también (Qwen3.5)** | 604 | 35 |
| **OpenLiberty** | [openfw-game/OpenLiberty](https://github.com/openfw-game/OpenLiberty) | **MIT** en **`LICENCE`** (1066) | 493 | 46 |
| **guizang-game-skill** | [op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill) | 🔴 **AGPL-3.0** (34524) | 431 | 71 |
| **awesome-ai-for-games** | [Eurekaleo/awesome-ai-for-games](https://github.com/Eurekaleo/awesome-ai-for-games) | **MIT** (1082) | 391 | 17 |

### 🔴 La tendencia de licencia que esta página venía contando al revés

Los passes del 20 y del 21 abrieron la tier de orquestación y la celebraron como
*"catálogos de agentes MIT, gratis, con 27k forks"*. Medido sobre los packs
**nuevos** de la misma tier con >400★:

| Grant | Repos | ★ sumadas |
|-------|-------|-----------|
| 🟢 Permisivo (MIT/Apache-2.0) | 3 | 13.020 |
| 🔴 **Copyleft (LGPL-3.0 / AGPL-3.0 ×2)** | **3** | **2.023** |

**3 de 6.** La tier sigue estando dominada en volumen por lo permisivo, pero
**la mitad de los repos nuevos no lo es**, y eso es lo contrario de lo que esta
página comunicaba. El activo viral de gaming ahora es el **pack de skills** —
markdown y prompts, lo más fácil de copiar accidentalmente dentro del repo de un
cliente. Un `.md` de instrucciones bajo AGPL-3.0 pegado en un entregable arrastra
la obligación de red sobre **lo que lo ejecute**. Ver Receta 16.

### 🟢 Señal de procedencia: un `NOTICE` como activo comercial

`awesome-gamedev-agent-skills` (9.929★) trae un `NOTICE` de 883 B que declara que
**todas las skills son obra original escrita desde documentación primaria** y que
*"no text or code was copied"* de otras colecciones, más un disclaimer de marcas
de los 11 engines que nombra. En una industria con la ansiedad de IP que tiene
esta —ver `intel/trends.md` nº 1 y nº 12— **una atestación de procedencia escrita
por el autor es algo que se le puede mostrar al cliente**. Apache-2.0 §4(d)
obliga a propagarla, así que llevarla no es un costo: es el entregable.

### ⚫ Rechazados hoy, con motivo

| Candidato | Medido | Motivo |
|-----------|--------|--------|
| [AIGeeksGroup/Code2Games](https://github.com/AIGeeksGroup/Code2Games) | 89★, SPDX `NONE`, 11 sondas → 404 | **Sin grant.** Apareció en snippets como trending de generación de mundos. |
| [AlterLab-IEU/AlterLab_GameForge](https://github.com/AlterLab-IEU/AlterLab_GameForge) | 57★, MIT, 15 días sin commits | **"Rank #1 de un día" en un tracker no es tracción.** Señal, no ruta. |
| `jaylfc/taOS` | 609★, AGPL-3.0 | Menciona *gaming PC* sólo como hardware de cluster. Falso positivo de query; contó sólo en el reparto de licencias. |
| `shinkuan/Akagi` | 1.151★, Apache-2.0, rama default **`v3`** | Asistente de Mahjong online a un jugador humano, no game dev. Se anota la 4ª rama default no-`main`/`master` de la KB. |

---

## 2026-11-21 — pass cycle 5

Un día desde el pass anterior, así que **este pass no mide crecimiento: resuelve
licencias y descubre.** Las ★ de abajo se releyeron hoy (`repo:` sobre las 83
URLs de la KB + 14 candidatos nuevos); los deltas de 24 h se reportan sólo donde
son grandes en términos relativos.

### 🔴 La categoría de orquestación tiene un techo 4× más alto del que publicamos ayer

Ayer esta KB abrió la tier *"orquestación de agentes para game dev"* y la coronó
con `Donchitos/Claude-Code-Game-Studios` (40.485★, MIT, 5.305 forks), leyéndolo
como *"la demanda es un pipeline de estudio con roles"*. La lectura era correcta;
**el techo estaba mal medido**.

| Repo | ★ | Forks | Licencia | Alcance de gaming |
|------|---|-------|----------|-------------------|
| 🆕 [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | **169.646** | **27.561** | MIT | **1 división de 18** (Game Development: cross-engine + Unity + Unreal + Godot + Blender + Roblox) |
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 40.485 | 5.305 | MIT | 100% gaming (49 agentes + 72–75 skills) |
| [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | 2.571 (+85 en 24 h, **+3,4%/día**) | 313 | Apache-2.0 | 100% gaming |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 2.596 (+67 en 24 h) | 250 | MIT | arte 3D |
| 🆕 [zenstory-ai/novel-to-game](https://github.com/zenstory-ai/novel-to-game) | 1.175 | — | MIT | 100% gaming, **pipeline novela→juego**, targets WeChat/Douyin/TapTap |
| [genex-games/genex-desktop](https://github.com/genex-games/genex-desktop) | 902 | 110 | MIT | 100% gaming |
| 🆕 [SummerEngine/summer](https://github.com/SummerEngine/summer) | 110 | 10 | MIT | engine **diseñado** para agentes |
| 🆕 [aigengame/godot-agent](https://github.com/aigengame/godot-agent) | 58 | — | MIT | build+verify de Godot por agente |

**El repo de agentes por rol más grande del mundo es genérico y trae gaming
adentro**: 169.646★ y 27.561 forks, contra 40.485★ del especializado. El patrón
que el mercado premia es **catálogo horizontal con división vertical**, no
catálogo vertical. Para AI Studios: el inventario de agentes de gaming **ya es
commodity MIT**; el diferencial defendible es el **harness, la evaluación y la
integración con el engine del cliente**.

⚠️ **Y el nº1 de gaming está quieto:** `Claude-Code-Game-Studios` tiene
`pushed_at` = **2026-11-09**, 12 días sin commits. La fila de ayer no lo decía.

### 🟢 Agentes nuevos con licencia leída en bytes (9)

| Repo | ★ | Licencia (archivo, bytes) | Qué aporta que la KB no tenía |
|------|---|---------------------------|-------------------------------|
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 169.646 | MIT | El catálogo horizontal (~230 agentes) con división de gaming |
| [zenstory-ai/novel-to-game](https://github.com/zenstory-ai/novel-to-game) | 1.175 | MIT (`LICENSE`, 1081) | **IP existente → juego**: despiece de novela, diseño, build, *blind-play*. Único repo de la KB que apunta a **mini-juegos de WeChat/Douyin/TapTap** |
| [MinLL/SkyrimNet-GamePlugin](https://github.com/MinLL/SkyrimNet-GamePlugin) | 386 | 🔴 propia (`LICENSE`, 3745) **con `SkyrimNetApi.psc` MIT** | NPCs que hablan, recuerdan **y actúan**, con voz en tiempo real, en un juego con base de jugadores real |
| [christos-antono/NPCTalk](https://github.com/christos-antono/NPCTalk) | 232 | MIT (`LICENSE`, 1078) | La capa **TTS self-hosted** que faltaba junto a `npcpy`/LLMUnity |
| [fennaraOfficial/fennara-godot-ai](https://github.com/fennaraOfficial/fennara-godot-ai) | 321 | MIT (`LICENSE.md`, 1064) | Chat AI **embebido en el editor** de Godot, no sólo MCP |
| [Sagesheep/NarrativeEngine-P](https://github.com/Sagesheep/NarrativeEngine-P) | 131 | MIT (`LICENSE`, 1065) | **Memoria de campaña larga** con NPCs persistentes (TTRPG) |
| [zoyluoblue/mc_aiplayer](https://github.com/zoyluoblue/mc_aiplayer) | 141 | MIT (`LICENSE`, 1063) | Agente que **juega** Minecraft como mod Fabric server-side |
| [SummerEngine/summer](https://github.com/SummerEngine/summer) | 110 | MIT (`LICENSE`, 1070 + `NOTICE`, 1652) | Primer engine **diseñado para agentes**, no adaptado |
| [aigengame/godot-agent](https://github.com/aigengame/godot-agent) | 58 | MIT (`LICENSE`, 1066) | Loop build→verify de Godot por CLI/skill/MCP |

### 🔴 Dos licencias destapadas dentro de tablas que esta KB ya publicaba

1. **`AnkleBreaker-Studio/unity-mcp-server` (549★) y `unity-mcp-plugin` (258★)**
   figuraban como `NOASSERTION` en la tabla de líderes de Unity. Son
   **"AnkleBreaker Open License v1.0"** (3068 B, idéntica en los dos): íncipit
   literal de MIT, y después **atribución obligatoria en el producto**
   (*"Made with AnkleBreaker MCP"* + logo) y **prohibición de reventa** del
   software o de cualquier derivado como herramienta/producto/servicio.
   Permitido explícitamente: uso interno comercial, integración como componente
   **gratuito**, y *"consulting, support, or training services around the
   Software"*. **"Open License" no es open source** — es una licencia con
   restricción de campo de uso.
2. **`Tencent-Hunyuan/HY-World-2.0` (2.900★)**: ayer escribimos "no publica
   ningún archivo de licencia". **Sí lo publica: `License.txt`** (mayúscula L,
   minúscula t), 16.858 B, licencia comunitaria de Tencent que **no se aplica en
   la Unión Europea, Reino Unido ni Corea del Sur**. Corrección completa en
   `agents/top.md`.

### 📐 `NOASSERTION` medido en los 16 repos de la KB: 7 permisivos / 8 restrictivos / 3 sin grant

Aplicando la regla T60 que llegó de la KB de enterprise. El resultado importa
porque **es una moneda al aire**: `NOASSERTION` no sirve ni para descartar ni
para priorizar. Nuevos permisivos destapados: `love2d/love` (zlib),
`AlanLaboratory/UnrealMLAgents` (Apache-2.0 con *"All Rights Reserved."* arriba
del grant, que es lo que rompe al clasificador), **`contentauth/c2pa-rs` y
`c2pa-python` = MIT *o* Apache-2.0** (los dos archivos presentes, 1083 y 11335 B)
— más permisivos de lo que la Receta 7 asumía.

### ⛔ Candidatos nuevos rechazados (para no re-gastar la búsqueda)

| Candidato | Licencia leída | Motivo |
|-----------|----------------|--------|
| [mannychen0225/Agent-Hive-Workbench](https://github.com/mannychen0225/Agent-Hive-Workbench) | **ninguna** (`LICENSE` 404 en todas las variantes) | 119★, commit de hoy, "Open Source Office Agent & Game Platform Beta 2026". Sin archivo no hay permiso. |
| [letuhao/lore-weave](https://github.com/letuhao/lore-weave) | **AGPL-3.0** | Co-autor AI para world-building con RAG de canon. Útil conceptualmente; copyleft de red lo saca de la ruta permisiva. |
| [beralee/PtcgDeckAgent](https://github.com/beralee/PtcgDeckAgent) | Apache-2.0 | Grant limpio, pero 61★ y alcance muy estrecho (simulación de reglas de PTCG en Godot 4.6). Señal, no ruta. |
| [parkerluxu/Awesome-agent-cases](https://github.com/parkerluxu/Awesome-agent-cases) | MIT | 26★. Canal de descubrimiento (tiene una colección de casos de agentes en game dev), no código. |

### Método y control negativo de este pass

- `gh api search/repositories -f q='repo:<slug>'` sobre **las 83 URLs heredadas**
  → 1 `NOT_FOUND` esperado (`JonTelep/awesome-ai-game-generation`, el rename ya
  documentado) y 0 renames nuevos. **La tasa de ~1/21 de ayer no se repitió en
  24 h**, que es lo que corresponde: los renames son un fenómeno de meses.
- Control negativo: `repo:gmilano/control-does-not-exist-xyz-999` → HTTP 422
  *"the listed users and repositories cannot be searched"*. ✅
- Lista de sondas de licencia ampliada a 11 nombres de archivo tras el fallo de
  `License.txt`. **Cinco** variantes distintas aparecen realmente en esta KB.

---

## 🆕 2026-11-20

25 días desde el pass anterior. **Este pass recuperó un canal que el anterior
daba por bloqueado** (`gh api search/repositories -f q='repo:<slug>'`), y con él
★ + SPDX + `archived` + `pushed_at` + rama default en una sola llamada. Todas las
★ de abajo son de hoy, no heredadas.

### 🔴 La corrección que manda: el líder de MCP para Unity no era el que decíamos

El pass del 2026-10-26 escribió que `IvanMurzak/Unity-MCP` era "el MCP de engine
**más adoptado**". Medido hoy, es el **nº2 por un factor de 3,4**.

| Repo | ★ 2026-11-20 | Licencia | Señal |
|------|--------------|----------|-------|
| **[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)** | **16.087** | **MIT** (`LICENSE`, 1066) | **El líder real.** Invisible para este KB porque **fue renombrado**: `justinpbarnett/unity-mcp` → `CoplayDev/unity-mcp`. ⚠️ rama default **`beta`**. |
| [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | 4.672 | Apache-2.0 | Nº2. Sigue siendo la opción si el cliente exige Apache-2.0. |
| [CoderGamester/mcp-unity](https://github.com/CoderGamester/mcp-unity) | 2.018 | MIT | Nº3 con tracción propia. |

Y en Godot el mismo error: este KB listaba `tomyud1/godot-mcp` (455★) como "la
segunda opción real del ecosistema" sin haber visto a
**[Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) (6.713★, MIT)**,
que es **15×** más grande. Con un matiz que cambia la recomendación:
`Coding-Solo` **no tiene commits desde 2026-04-16** (7 meses), mientras
`hi-godot/godot-ai` (3.627★) comiteó **hoy**.

> **Modo de fallo nombrado: *el ascenso del subcampeón*.** Un rename vuelve
> invisible al líder en toda búsqueda por nombre, y el nº2 hereda el título de
> "dominante" sin comparación. Inverso del *name-collision cluster* de la KB de
> enterprise: allí los resultados eran falsos, **aquí todos son reales** y el
> error está en cuál se elige. Discriminador: comparar **≥3 candidatos por ★**
> antes de escribir "dominante"; si el nº1 esperado no aparece, probar `raw` del
> slug viejo para detectar el redirect.

### 🟢 Categoría nueva: orquestación de agentes para game dev

Más grande, en estrellas, que toda la tier de tooling MCP que abrimos en octubre.

| Repo | Licencia | ★ | Señal fechada |
|------|----------|---|---------------|
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | **MIT** (`LICENSE`, 1066) | **40.377** | **49 agentes con rol + 72 skills de workflow.** Repo nº1 de game-development en el trending de GitHub a principios de nov-2026 (34,7k el 3-nov → 40,2k en la lista mensual → **40.377 hoy**). |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | **MIT** | 2.529 | Workflows de Blender **como skills de agente**. Cubre *arte 3D*, que el tooling de engine no toca. |
| [genex-games/genex-desktop](https://github.com/genex-games/genex-desktop) | **MIT** | 900 | Desktop app para hacer juegos con AI sobre Unreal/Unity/Godot/browser. ⚠️ rama default **`dev`**. Commit de hoy. |

**Lectura honesta:** 40.377★ en un repo de **prompts y definiciones de agente**
—sin engine, sin runtime, sin modelo— contra 16.087★ del plugin de editor más
usado. Las estrellas miden **interés**, no producción, y un repo de prompts es
barato de marcar. Pero el orden de magnitud dice qué está pidiendo el mercado:
**un pipeline de estudio con roles**, no un agente en el editor.

### 🟢 Hueco histórico cerrado: la contraparte viva de `generative_agents`

| Repo | Licencia | ★ | Señal |
|------|----------|---|-------|
| [a16z-infra/ai-town](https://github.com/a16z-infra/ai-town) | **MIT** | **10.835** | Starter kit **desplegable** de un pueblo de agentes. **Faltaba desde el primer pass.** Esta KB tenía `joonspk-research/generative_agents` (22.399★, Apache-2.0) como "la arquitectura de referencia" sin decir que **no tiene commits desde 2024-08-05 (27 meses)**. `ai-town` comiteó **hoy**: el patrón es el destino, éste es el vehículo. |

### 📈 Crecimiento medido sobre filas ya existentes (25 días)

| Repo | ★ 2026-10-26 | ★ 2026-11-20 | Δ |
|------|--------------|--------------|---|
| [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | 1,2k | **2.486** | **+107%** — el mayor crecimiento relativo del pass. Commit de hoy. |
| [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | ~8,9k* (sin verificar) | **9.809** | ★ ahora **verificada**; MIT confirmado. Commit de hoy. |
| [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | 2,8k | 2.944 | +5%. El pico del release del 15-oct ya pasó. |
| [hi-godot/godot-ai](https://github.com/hi-godot/godot-ai) | 3,2k | 3.627 | +13%. Commit de hoy. |
| [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | 4,5k | 4.672 | +4%. |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | 998 | 1.006 | +1%. ⚠️ **un año exacto sin commits** (2025-11-16). |
| [IvanMurzak/Unreal-MCP](https://github.com/IvanMurzak/Unreal-MCP) | 51 | 64 | Sigue temprano. |
| [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server) | 16 | 21 | Infra, adopción mínima. Confirma la lectura de octubre: la adopción está en el plugin, no en el backend compartido. |

### 🔴 Señales negativas de esta semana

| Repo | Qué cambió |
|------|-----------|
| [pelican-dev/panel](https://github.com/pelican-dev/panel) | **Desapareció.** En octubre: "vivo, sin archivo de licencia". Hoy: `repo:` → `NOT_FOUND`, `raw` → 404. Un repo sin grant **también puede dejar de existir**; el rechazo de octubre se confirma por la vía más dura. |
| [Tencent-Hunyuan/HY-World-2.0](https://github.com/Tencent-Hunyuan/HY-World-2.0) | 2.891★, se autodenomina "open-source SOTA world model" y **no publica ningún archivo de licencia** (`LICENSE`, `.txt`, `.md` → 404). Mismo patrón que `chongdashu/unreal-mcp` (2.120★, sin grant, parado desde abr-2025). |
| [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | 11.515★ y en listas de trending de game-dev: es **LGPL-3.0**. Reescritura de Minecraft Java en Rust. Aparecerá como "repo de gaming trending"; **no es permisivo**. |
| [SKYHUBDev/Aivill](https://github.com/SKYHUBDev/Aivill) | **0★**, sin licencia y sin README, segundo pass consecutivo. Cerrado definitivamente. |

### 🟢 Un rechazo revertido — los descartes también caducan

[NamazuStudios/elements](https://github.com/NamazuStudios/elements) fue descartado
en octubre como **AGPL-3.0** ("copyleft de red, fuera de la ruta permisiva"). Es
**MPL-2.0**: copyleft **por archivo**, hostearlo **no** obliga a liberar tu
código. El archivo tiene **los mismos 16726 B** que anotó el pass anterior, y
AGPL-3.0 son ~34.500 B — **el dato que refutaba la etiqueta estaba al lado de la
etiqueta**. Sigue siendo chico (22★) y no desplaza a Nakama ni Talo, pero no
estaba descalificado. **Regla nueva: revalidar los rechazos, no sólo las
recomendaciones.** Un descarte mal fundado es peor que una recomendación floja,
porque saca al candidato del campo de visión y nadie vuelve a mirarlo.

### Método y control negativo

38 repos verificados en **dos canales** (`gh api search/repositories` con
qualifier `repo:` exacto + lectura del grant en `raw.../HEAD/`). Control negativo
`gmilano/this-repo-does-not-exist-control-xyz` → `NOT_FOUND` ✅. **7 repos con
rama default ≠ `main`/`master`** detectados (`beta`, `dev`, `develop`,
`development`, `godot-4.x`, `1.0-develop`, `master`): usar `HEAD` en `raw`, que
resuelve la rama default solo.

---

## 2026-10-26

Primer pass sobre esta KB desde el 2026-07-02 (116 días). Todo lo de abajo se
verificó primera mano: `git ls-remote` para existencia y lectura del archivo de
licencia en `raw.githubusercontent.com/<slug>/HEAD/`, con control negativo
(`gmilano/this-repo-does-not-exist-control-xyz` → correctamente UNREACHABLE). Las
★ se leyeron de la página del repo el 2026-10-26.

### 🟢 Lo nuevo con tracción real

| Repo | Licencia (archivo, bytes) | ★ 2026-10-26 | Señal |
|------|--------------------------|--------------|-------|
| [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | Apache-2.0 (`LICENSE`, 10197) | **4.5k** | El MCP de engine más adoptado del ecosistema, y **no estaba en esta KB**. Cualquier método C# se convierte en tool con una línea. |
| [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | ⚠️ partida: raíz MIT (1118) / `Matrix-Game-4/` Apache-2.0 (11357) | **2.8k** | **Matrix-Game 4.0 liberado el 15-oct-2026.** Engine ejecutable + rendering neural causal. **67 FPS en RTX 5080** a 864×480. Tres juegos nativos publicados. |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | MIT (`LICENSE`, 1065) | **998** | **ICLR 2026.** LMGame Bench + harness + leaderboard. El benchmark de agentes que juegan que esta KB declaraba faltante en julio. |
| [microsoft/MineWorld](https://github.com/microsoft/MineWorld) | MIT (`LICENSE`, 1141) | 493 | World model Minecraft en tiempo real. Checkpoints 300M/700M/1200M, 4-7 fps con Diagonal Decoding. Contrapeso no-APAC a Matrix-Game. |
| [tomyud1/godot-mcp](https://github.com/tomyud1/godot-mcp) | MIT (`LICENSE`, 1071) | 444 | Segunda opción MCP real del ecosistema Godot. |
| [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | Apache-2.0 (`LICENSE`, 11357) | **1.2k** | "Estudio de un solo desarrollador": canvas de juego + BYO key. **En el trending de GitHub del 2026-10-26** (release `daily-2026-10-26` de `raiscui/gh-trends`). |
| [IvanMurzak/Unreal-MCP](https://github.com/IvanMurzak/Unreal-MCP) | Apache-2.0 (`LICENSE`, 11341) | 51 | Plugin C++ de editor + bridge .NET. Temprano. |
| [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server) | Apache-2.0 (`LICENSE`, 10197) | 16 | Backend MCP engine-agnostic de los tres anteriores. |
| [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | MIT (`LICENSE`, 1096) | ~8.9k* | Modding asistido por AI: categoría con volumen propio que esta KB no cubría. |

### 📈 Crecimiento medido sobre filas ya existentes

Lo que cambió en 116 días, releído uno por uno:

| Repo | julio 2026 | **2026-10-26** | Δ |
|------|-----------|----------------|---|
| `hi-godot/godot-ai` | 805 ★, "~41 tools" | **3.2k ★, 46 tools, 120+ ops** | **×4** |
| `limbonaut/limboai` | 2.8k ★ | **3.1k ★** | +11% |
| `heroiclabs/nakama` | 12.8k ★ | **13.6k ★** | +6% |
| `undreamai/LLMUnity` | 1.7k ★ | **1.7k ★** | plano |

**La tendencia, en una línea:** el crecimiento se concentró en **tooling MCP de
editor**, no en NPCs. La tier de NPC con LLM está plana; la tier de agente
conectado al editor se multiplicó por cuatro en el líder.

### 🔴 Retirado del radar con motivo

| Repo | Qué decía esta KB en julio | Qué se verificó el 2026-10-26 |
|------|---------------------------|-------------------------------|
| [SKYHUBDev/Aivill](https://github.com/SKYHUBDev/Aivill) | "Villanos adaptativos que aprenden del comportamiento del jugador. Concepto muy relevante, observar." Listado en *Proyectos a seguir* y en el radar de `intel/trends.md`. | Repo **vivo pero vacío**: `README.md` → 404, ningún archivo de licencia en HEAD, 0 ★. **No hay proyecto que observar.** Se observó durante cuatro meses una carpeta vacía. |
| [leigest519/OpenGame](https://github.com/leigest519/OpenGame) | "Primer framework agentico OSS para generación de juegos web, abr 2026" | Sigue vivo y creció (3.0k ★, Apache-2.0 verificado), pero su **última novedad en README es del 2026-04-21**: seis meses sin anuncios. Se mantiene *con* advertencia de estancamiento. |

### ⛔ Candidatos rechazados (para no re-gastar la búsqueda)

| Candidato | Licencia | Por qué no entra |
|-----------|----------|------------------|
| [balaraj74/openNPC](https://github.com/balaraj74/openNPC) | MIT (1077 B, real) | Se presenta como "framework open source para NPCs autónomos". Primera mano: **5 ★, 4 commits, 1 fork**, se autodescribe "production-ready foundation" pero el comando de clonado de su README sigue diciendo `yourusername`, y Actions no muestra tests. El grant es real; el proyecto no. |
| [lschiweck/LLM-NPC-Agents](https://github.com/lschiweck/LLM-NPC-Agents) | Apache-2.0 (11319 B) | **Proyecto real** (55 commits, backend + cliente Unity, módulos STT/TTS/LLM, cita un paper) y el único candidato Apache-2.0 de NPC con voz en tiempo real. Pero **11 ★** y se autodeclara "Early Release": queda como señal a seguir, no en la ruta recomendada. |
| [chongdashu/unreal-mcp](https://github.com/chongdashu/unreal-mcp) | **ninguna** | Citado en guías 2026 como "MIT, ~70 tools". El README muestra un **badge** `License: MIT`, pero **no hay archivo de licencia en HEAD** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` → todos 404) y el repo se autodeclara `Status: Experimental`. **Un badge no es un grant.** |
| [Tencent-Hunyuan/Hunyuan-GameCraft-1.0](https://github.com/Tencent-Hunyuan/Hunyuan-GameCraft-1.0) | Tencent community (16386 B), **no OSI** | Aparece en listas como "open source". No es Apache/MIT; trae restricciones de uso. |

### 🧭 Señal de ecosistema de este pass

- **MCP ganó en gaming, y el premio se lo llevó el plugin de engine.** La asimetría
  **4.5k / 51 / 16** dentro del *mismo autor* (Unity / Unreal / backend compartido)
  localiza la adopción con precisión: está en Unity, no en la abstracción. Se reporta
  además un plugin MCP **first-party experimental en UE 5.8**; si Epic lo estabiliza,
  la tier community de Unreal se consolida de golpe.
- **Los world models jugables dejaron de ser "a observar".** Matrix-Game 4.0 corre en
  una **RTX 5080**, y su arquitectura **conserva el engine** en lugar de reemplazarlo:
  por eso es adoptable por etapas. La línea **Genie de DeepMind no es abierta** (reports
  y blog posts, sin código): todo lo jugable abierto es de **Skywork, Microsoft o
  Tencent**, o sea mayoritariamente I+D de APAC.
- **El sentimiento se dio vuelta y eso cambia el pitch.** GDC 2026 (2.300+
  respondentes): **52%** de los devs dice que la gen AI está dañando la industria y
  sólo **7%** ve impacto positivo; uso declarado **36%** global, **30%** en estudio
  contra **58%** en publishing/marketing. El "87% de estudios usa AI agents" que esta
  KB venía repitiendo mide otra cosa y **no se puede usar como apertura**.

### 🔍 Gaps declarados de este pass

- **`huggingface.co` no resuelve DNS** aquí (`getaddrinfo ENOTFOUND`): la licencia de
  los **pesos** de Matrix-Game 4.0 y de los checkpoints de MineWorld **queda sin
  verificar**. En un world model los pesos son la mitad del entregable.
- **`api.github.com/search/*` rechazado** ("sessions are bound to their configured
  repositories"): cero descubrimiento por topic o por estrellas. Todo salió de
  búsqueda web + lectura de páginas de repo, lo que sesga hacia lo indexado en inglés.
- **Oferta OSS de origen LATAM: ausencia medida.** Se buscó en español apuntando a
  estudios brasileños y argentinos. **Cero repos de gaming AI de origen LATAM.** Lo más
  cercano es **Argentum Online** (primer MMORPG open source argentino, liberado 2018,
  **GPL-3.0-or-later, sin AI de NPC**). No es fallo de búsqueda: es la estructura del
  mercado.
- **★ marcadas con `*`** no se releyeron en este pass.

---

# Historial

Todo lo que sigue es el contenido de los passes anteriores, sin modificar.

---

# Agentes trending — Gaming AI

> Tendencias activas en AI gaming. Última actualización: 2026-07-02
> Investigación manual curada — complementa el pipeline automático de top.md

## Tendencias principales en 2026

### 1. NPCs con LLM + Memoria persistente — en producción
La adopción de LLMs para NPCs pasó de prototipos a producción en 2026. El patrón dominante combina:
- **LLM base** (GPT-4o, Claude 3.5, Llama 3.1 local) para generación de diálogo
- **Vector store** (ChromaDB, Qdrant) para memoria episódica del personaje
- **TTS/voz** (ElevenLabs, Kokoro TTS open source) para output de audio
- **Reconocimiento de emoción** del jugador vía análisis de texto o cámara

Impacto medido: NPCs AI aumentaron immersion scores 40% y session times 28% en RPGs.
Segmento NPCs + Digital Humans: 28.6% del mercado total AI gaming en 2026.

### 2. NVIDIA ACE — Digital Humans en tiempo real
NVIDIA ACE (Avatar Cloud Engine): ASR + NLP + TTS + animación facial para NPCs en tiempo real.
Demo "Covert Protocol" (Inworld + ACE, GDC 2025): jugadores interrogan NPCs adaptativos.
SDK disponible para Unreal Engine y Unity. Tendencia: NPCs con voz generada on-the-fly sin latencia perceptible.
NVIDIA también lanzó un fork de Godot con path tracing en GDC 2026 (MIT).

### 3. Generative Agents — de paper a producción
El paper de Stanford "Generative Agents: Interactive Simulacra of Human Behavior" (2023, 21.7k stars) se convirtió en el estándar de arquitectura NPC. Las 3 capas:
- **Memory stream**: log de eventos con timestamp + relevancia + recencia
- **Reflection**: síntesis de recuerdos en insights de alto nivel
- **Planning**: planes horarios basados en reflexiones

Repos derivados activos: Concordia (Google DeepMind, Apache 2.0), implementaciones para RPGs y MMOs.

### 4. AI integrado en engines — Unity 6.2, Godot MCP, Unreal Aura
- **Unity AI** (v6.2, mid-2025): suite en editor sin suscripción separada. Módulos: Assistant (docs/code), Generators (texturas/sprites con difusión), Inference Engine (ML on-device).
- **Godot MCP** ([hi-godot/godot-ai](https://github.com/hi-godot/godot-ai), abr 2026, MIT, 805 stars): 120+ operaciones, 41 tools MCP. Conecta Godot a Claude Code, Cursor, Codex.
- **Unreal Engine — Aura** (Ramen VR, ene 2026): agente con modos editor y coding. Caso Sinn Studio: lanzó *Zombonks* en 5 meses (~mitad del tiempo normal).
- **Roblox AI Studio** (dic 2025): MCP client integrado + OpenGameEval OSS (47 escenarios de benchmark).

### 5. PCG con LLMs, Diffusion y World Models
- **OpenGame** ([leigest519/OpenGame](https://github.com/leigest519/OpenGame), MIT): framework agentico OSS para generar juegos web end-to-end con GameCoder-27B (RL-entrenado para ejecución de código de juego). Abr 2026.
- **Roblox CUBE 3D**: modelo 1.8B params para generación de objetos 3D on-platform desde texto (mar 2025).
- **PANGeA** (paper 2024): Procedural Artificial Narrative using Generative AI para juegos de turnos.
- World models (Genie 2, etc.): modelos que generan entornos de juego completos e interactivos desde texto/imagen.

### 6. Behavior Trees + LLM — el stack ganador para NPCs
El ecosistema Godot consolidó el patrón Behavior Tree + LLM:
- **Beehave** (MIT, 3.2k stars): BTs componibles en el scene tree de Godot. Lógica reactiva estructurada.
- **LimboAI** (MIT, 2.8k stars): BTs + HSMs (Hierarchical State Machines) combinados.
- **godot_rl_agents** (MIT, 900+ stars): RL sobre juegos Godot con SB3, Sample Factory, RLLib, CleanRL.

Patrón emergente: BT como esqueleto de control → LLM como módulo de diálogo/decisión contextual.

### 7. AI QA automatizado — testing con agentes
- Bots RL que juegan el juego para detectar bugs en casos edge-case (especialmente level design)
- **GameStudio Subagents** ([pamirtuna/gamestudio-subagents](https://github.com/pamirtuna/gamestudio-subagents)): equipo de sub-agentes IA (dev, QA, artist, game designer) en terminal
- LLMs + Playwright + CrewAI para testing semántico de flujos de UI
- Roblox OpenGameEval: benchmark que incluye escenarios de testing AI automatizado

### 8. Player analytics con GNNs — churn prediction
- Graph Neural Networks sobre comportamiento + red social del jugador
- 75.83 AUROC con GNN (PyTorch Geometric) vs 62.44 de LightGBM flat-table (benchmark RelBench)
- Predicción de churn 14 días en adelante con señales: amigos que se van, difficulty walls, session length declining
- F2P mobile en LATAM: driver crítico (retención > adquisición en costo)

## Proyectos a seguir

| Proyecto | URL | Señal |
|----------|-----|-------|
| **godot_rl_agents** | [edbeeching/godot_rl_agents](https://github.com/edbeeching/godot_rl_agents) | RL sobre Godot con 4 frameworks, comunidad activa |
| **LLMUnity** | [undreamai/LLMUnity](https://github.com/undreamai/LLMUnity) | LLMs locales en Unity, 1.7k stars, creciendo |
| **npcpy** | [NPC-Worldwide/npcpy](https://github.com/NPC-Worldwide/npcpy) | Python para NPCs multimodales, 1.4k stars |
| **OpenGame** | [leigest519/OpenGame](https://github.com/leigest519/OpenGame) | Primer framework agentico OSS para generación de juegos web |
| **Aivill** | [SKYHUBDev/Aivill](https://github.com/SKYHUBDev/Aivill) | Villanos adaptativos que aprenden del comportamiento del jugador |

## Señal de mercado — adopción

- 87% de estudios usa AI agents en workflows (Google Cloud survey, 615 devs, jun-jul 2025)
- 50%+ de estudios AAA usa AI en alguna capacidad
- Generative AI in Gaming: $1.79B en 2026, CAGR 23.2%
- NPCs y Digital Humans: mayor segmento (28.6% del total AI gaming)

---
*Fuentes: agentmarketcap.ai, solidaitech.com, aivexify.com, wanderfolk.ai, GitHub (verificado 2026-07-02)*
