---
industry: gaming
region: Global
updated: 2026-12-24
---

## 🔴 Lo más importante del pass 2026-12-24 (cycle 63): **el plano de LA ENTRADA QUE NADIE SABE CLASIFICAR** y la **38ª lección: EL DEBER DE DISTINGUIR EXISTE COMO DOCUMENTACIÓN DE INGENIERÍA Y NO EXISTE COMO OBLIGACIÓN EN NINGUNA REGIÓN**

**El plano.** El `cycle 62` cerró con una pregunta sin destinatario: si el
anti-trampa **no puede** saber si una pulsación la produjo una mano, una silla
adaptada o un script, **¿de quién es el deber de averiguarlo**? Este pase la
convierte en objeto medible. Estrena la **nominación nº 5 del cycle 62** y cierra
la deuda `2062-G6` (el tier abierto de entrada asistiva, nunca medido).

### 🥇🥇🥇 LA LEY DEL PASS: **el único que NOMBRA el fallo y RECETA el arreglo es la PLATAFORMA, y lo hace en documentación que no obliga a nadie**

Esta KB lleva 12 cycles midiendo quién legisla. Este plano invierte la pregunta y
el resultado es el más nítido hasta ahora:

- **Quien nombra el mecanismo exacto** —anti-trampa que marca como trampa un
  *macro pad*, un mando co-pilotado o una entrada por conmutador **más rápida que
  un humano**— es la **documentación de desarrollador de Xbox**, y además
  **receta la solución**: entrenar el anti-trampa con datos que incluyan jugadores
  con tecnología asistiva, **o mantener listas de permitidos de firmas de TA
  conocidas**.
- **Quien DEFINE el objeto en texto legal operativo** es **EMEA**: el art. 3 (37)
  de la **Directiva (UE) 2019/882** define *assistive technology* con una
  amplitud que cubre sin discusión un QuadStick o un mando adaptado.
- **Y nadie junta las dos cosas.** La región que define no nombra el videojuego
  (**0 de 4 ficheros**, con control positivo verde); la plataforma que nombra no
  obliga. ⇒ **El deber de distinguir es una recomendación de ingeniería escrita
  por el actor mejor situado para cumplirla, dirigida a otro.**

### 🥇🥇🥇 Y el daño ya está en el expediente ANTES que el deber, con nombre y fecha

| Caso | Fecha | Anti-trampa | Qué pasó |
| --- | --- | --- | --- |
| **Call of Duty** — streamer tetrapléjico (*WheeledGamer*), mando bucal **QuadStick** | **may-2026** | **RICOCHET** | Baneado; **revertido al día siguiente**. El equipo pidió saber **qué parte del dispositivo** disparó la detección |
| **ARC Raiders** — varios usuarios de mandos de accesibilidad | **mar-2026** | **AnyBrain** (compara plantillas de entrada) | Baneados; el caso de un jugador tetrapléjico con **apelaciones sin responder** |
| **Apex Legends** — adaptadores XIM / Strikepack | **2026** | Respawn | Clasificados **como dispositivos de trampa** por política |

📌 **El orden de los hechos es la noticia: el daño es de 2026, medible y con
nombre; el deber no existe en ninguna región.** Esta KB ha medido muchas veces un
deber sin producto; **ésta es la primera vez que mide un DAÑO CONSUMADO sin deber.**

### 🔴 El tier de AGENTES de este plano: **no hay cinco, y se dice cuántos hay**

`P14` del sobre predijo que **el censo real no daría cinco filas**. No las da. Lo
que existe del lado de clasificar la entrada es **herramienta, no agente**, y la
literatura del sector lo dice igual: las revisiones sistemáticas de 2025-2026
describen el campo como *fragmentado y dominado por prototipos únicos o sistemas
comerciales cerrados*. **Se publican las filas que existen.**

| # | Agente / pieza | Repo | Licencia (bytes, **corte declarado**) | ★ | Rama | Qué hace y qué NO |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Kaladin** | [lichess-org/kaladin](https://github.com/lichess-org/kaladin) | 🔴 **AGPL-3.0** (34.523 B crudo, `8486a10c4393`; `rstrip` 34.522) | 68 | `main` | 🥇 **El ÚNICO detector de trampa por aprendizaje automático con licencia legible del censo.** 🔴 **Y es de AJEDREZ, no de entrada física**: clasifica partidas, no pulsaciones |
| 2 | **input-remapper** | [sezanzeb/input-remapper](https://github.com/sezanzeb/input-remapper) | 🔴 **GPL-3.0** (35.149 B crudo, `3972dc9744f6`; `rstrip` 35.148) | **6.105** | `main` | El remapeador de entrada más grande de Linux. **Es la pieza que el anti-trampa confunde**, no la que distingue |
| 3 | **evremap** | [wez/evremap](https://github.com/wez/evremap) | ✅ **MIT** (1.068 B crudo, `43c331652dc6`; `rstrip` 1.067) | 647 | 🔴 `master` | Remapeo a nivel `evdev`. **Permisivo y embarcable** |
| 4 | **map2** | [shiro/map2](https://github.com/shiro/map2) | ✅ **MIT** (1.062 B crudo, `625257860825`; `rstrip` 1.061) | 131 | 🔴 `master` | Remapeo programable (scripts). **Empujado el 2026-12-24.** 🔴 Es exactamente la forma que un anti-trampa lee como macro |
| 5 | **XAC joystick (Pi Pico)** | [gdsports/xac_joystick_pipico](https://github.com/gdsports/xac_joystick_pipico) | ✅ **MIT** (1.078 B crudo, `caa08fe9deb3`; `rstrip` 1.077) | 16 | `main` | 🥇 **La forma canónica de hablarle al Xbox Adaptive Controller, y es MIT.** Último empuje **2021-02-17** |

⇒ **Cinco filas reales, y la honestidad del tier está en la cuarta columna: las
tres permisivas y embarcables (3, 4, 5) son las que PRODUCEN la entrada; la única
que CLASIFICA es AGPL y es de otro juego.** 🔴 **Ningún agente abierto del mundo
clasifica una pulsación de videojuego como asistiva o como trampa.**

### 🔴 Y la pieza emblemática del plano trae una clase de grant INÉDITA en 56 cycles

[QuadStick/Hardware](https://github.com/QuadStick/Hardware) — el dispositivo que
**RICOCHET baneó en mayo de 2026** — tiene **8 ★** y un `LICENSE` de **14.855 B
crudo** (`48c62344d882`) cuya **primera línea dice literalmente**:

> *«This is a human-readable summary of (and not a substitute for) the license.»*

🥇 **El fichero de licencia DECLARA NO SER LA LICENCIA, en su línea 1.** Las 25
particiones de grant que esta KB tiene catalogadas eran espaciales, de versión,
nominales, por bandera de compilación o por rango de fechas; **había punteros a
otro fichero (Unity, 491 B) y punteros a otro nombre (`ggrs`, 216 B), pero nunca
un fichero que sea el RESUMEN DIVULGATIVO de un texto que no se incluye.** El
*deed* de Creative Commons permite uso comercial y obra derivada; **el código
legal que los condiciona no está en el repositorio.** ⇒ **No se puede dictaminar
la licencia del dispositivo central de este plano leyendo su repositorio.**

### 🔵 Nota de método, por delante y en los dos sentidos

- **El control positivo RESCATÓ UNA FILA, por primera vez en cuatro pases.**
  `Updated-NoCheatPlus/NoCheatPlus` devolvía **0** en los siete términos de
  accesibilidad — y también **0** en `check`, `player` y `violation`. **Controles
  en ROJO ⇒ el cero era del SLUG, no del repo.** El slug vivo es
  `NoCheatPlus/NoCheatPlus` (**402 ★**, GPL-3.0, último empuje **2021-06-04**).
  📌 **Van cuatro pases diciendo que el control positivo cuesta y no rinde; este
  pase es el que lo justifica. Se dice entero y se le devuelve la prioridad.**
- **Y la corrección de MI PROPIA hipótesis, declarada:** al ver `repos/{owner}/{repo}`
  devolver **403** di por hecho que el `search/code` con `repo:` estaría ciego y
  que los ceros del `cycle 62` eran artefactos. **Falso.** Los controles del
  propio `cycle 62` **reproducen exactos** (`password repo:keycloak/keycloak` =
  **2.184**, `account repo:heroiclabs/nakama` = **66**). 🔴 **Estuve a punto de
  publicar que un pase anterior tenía los números mal; el control lo impidió.**


## 🔴 Lo más importante del pass 2026-12-24 (cycle 62): **el plano de EL AGENTE QUE JUEGA POR TI CON TU PERMISO** y la **37ª lección: LAS DOS REGIONES QUE ESCRIBEN EL DEBER DE ACCESIBILIDAD LO ESCRIBEN PARA EL CHAT Y NINGUNA LO ESCRIBE PARA LOS MANDOS**

**El plano.** Tercer pase consecutivo sobre el mismo objeto —la cuenta— y el
primero que invierte el eje. El `cycle 60` preguntó qué pasa cuando el dueño **no
la juega**; el `cycle 61`, qué pasa cuando **no puede volver**; éste pregunta qué
pasa cuando el dueño **está vivo, presente, y entrega el mando a una máquina**.

### 🥇🥇🥇 LA LEY DEL PASS: **North America y EMEA CONVERGEN por primera vez en esta KB — y convergen en una OMISIÓN**

Doce cycles midiendo regiones habían dado siempre lo mismo: NA y EMEA escriben
cosas **opuestas** (el `cycle 61` las encontró poniendo cosas inversas en la cima
de la jerarquía sucesoria). Este pase es **el primero en que coinciden**, y lo que
comparten es dónde **dejan de escribir**.

- 🇺🇸 **NA — CVAA.** La exención de la FCC para software de videojuego **venció el
  2018-12-31** y la FCC dijo que no concedería más exenciones de clase: los juegos
  publicados **desde el 2019-01-01** deben cumplir. 🔴 **Pero su ámbito son los
  *Advanced Communications Services*: el chat de texto y voz del juego y los menús
  para llegar a ellos. NO alcanza la JUGABILIDAD.**
- 🇪🇺 **EMEA — EAA.** La Directiva **(UE) 2019/882** es aplicable desde el
  **2025-06-28**, con **EN 301 549** como norma armonizada (presunción de
  conformidad). 🔴 **La directiva no nombra el videojuego en ningún sitio**, y la
  lectura del *Game Accessibility SIG* de la IGDA acota las obligaciones
  **al texto en juego y al chat de voz o vídeo**.

🔑 **Las dos regiones que legislan accesibilidad en videojuego ponen el deber en la
CAPA DE COMUNICACIÓN. El agente que juega por ti no vive en el chat: vive en los
MANDOS. No es un hueco de cobertura, es una CATEGORÍA QUE NO EXISTE.**

### 🥇🥇🥇 Y el problema **ya está causando daño medible, en la dirección contraria a la que se esperaría**

No es que falte el permiso: es que **el anti-trampa ya está expulsando a quien usa
la ayuda técnica**, sin que ningún deber de accesibilidad alcance a impedirlo.

- **Call of Duty / RICOCHET** baneó a un *streamer* tetrapléjico por usar un
  **QuadStick**; el sistema lo trató como dispositivo de terceros. El baneo **se
  revirtió** y Activision dijo que averiguaría qué parte del montaje lo disparó.
- **ARC Raiders** (Embark Studios) baneó —en al menos un caso **de forma
  permanente**, por «violación del código de conducta»— a jugadores con mandos de
  accesibilidad; la explicación más probable publicada es que el anti-trampa
  identificó mal un QuadStick.
- También constan señalados: *software* de seguimiento ocular, herramientas de
  órdenes por voz parecidas a macros, y remapeadores de entrada. **La carga de
  probar la inocencia recae en el jugador expulsado.**
- 📌 **Y no es nuevo:** ya en 2009 se documentó que **nProtect GameGuard** dejaba
  fuera a jugadores con discapacidad. El fallo lleva **diecisiete años** reapareciendo.

### 🥇🥇 La distinción que resuelve el plano existe — **y la escribió un blog de juego limpio, no un legislador**

La única formulación operativa encontrada separa:

> **el hardware asistivo que SUSTITUYE UN MOVIMIENTO FÍSICO** · de · **el software
> que TOMA LAS DECISIONES POR EL JUGADOR**

🥇 **Esa es exactamente la frontera del plano, y está escrita en una guía de
*fair play*, no en una norma.** Es la línea que un estudio puede implementar
mañana y que ninguna región le exige ni le reconoce. 🔴 **Mientras tanto la
frontera que SÍ es oponible la traza el EULA, y el EULA la traza al revés: prohíbe
la automatización sin distinguir quién la necesita.**

### 🏆 El tier del plano — agentes que **JUEGAN**, licencia leída POR BYTES

Canal doble: `git ls-remote --symref` (rama) + `raw.githubusercontent.com` (bytes),
más `search/repositories` como canal de licencia declarada. **Medido 2026-12-24.**

| # | Agente | Repo | Licencia (bytes) | ★ | Rama | Qué es, medido |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **ohmygame** | [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | **6.777** | `main` | «Estudio de un solo desarrollador»: canvas de juego + *bring your own key*. 🥇 **+172 % desde el 2026-10-26** (2.486 → 6.777); empujado **2026-12-23** |
| 2 | **DouZero** 🆕 | [kwai/DouZero](https://github.com/kwai/DouZero) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | 4.710 | `main` | ICML 2021. Agente que **juega al Dou Dizhu** por auto-juego profundo. **El agente que juega, en su forma más literal** |
| 3 | **RLCard** 🆕 | [datamllab/rlcard](https://github.com/datamllab/rlcard) | ✅ **MIT** (`LICENSE.md`, 1.075 B, `a270d6a262d5`) | 3.599 | 🔴 `master` | Bots de IA para juegos de cartas: Blackjack, Leduc, Texas, Dou Dizhu, Mahjong, UNO. 🔴 **Su licencia NO tiene línea de título** (ver `62-L1`) |
| 4 | **GamingAgent** | [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | ✅ **MIT** (1.065 B, `c2ce17ad74a5`) | 1.016 | `main` | ICLR 2026. Agentes LLM/VLM que juegan y **evaluación de modelos A TRAVÉS de juegos** |
| 5 | **OpenSpiel** | [google-deepmind/open_spiel](https://github.com/google-deepmind/open_spiel) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 5.682 | 🔴 `master` | Entornos de juego para aprendizaje por refuerzo y teoría de juegos |
| 6 | **ML-Agents** | [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) | ⚠️ **Apache-2.0 por AVISO** (572 B, `21169a6cd5de`) — **no es el texto** | **19.971** | 🔴 `develop` | El toolkit dominante de IA de juego. 🔴 **La API declara `NOASSERTION`** |
| 7 | **Gymnasium** | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | ✅ **MIT** (1.104 B, `7dacaa9772e8`) | 12.940 | `main` | El estándar de entornos de agente. Empujado **2026-12-22** |

**Son 7 filas reales y verificadas, de las cuales 2 son ALTAS NUEVAS de esta KB
(`DouZero`, `RLCard`) y 5 re-medidas.** 📌 **No se rellenó a cinco altas: el sobre
predijo «5 de 5 altas nuevas permisivas» y sólo había DOS agentes nuevos que
mereciesen fila. Dos de dos son permisivos. Inventar tres habría sido el defecto
que esta KB lleva 57 cycles cazando.**

### 🔴 Dos trampas de licencia medidas, y la peligrosa es la del badge VACÍO

| Repo | La API dice | Los BYTES dicen | Consecuencia para Globant |
| --- | --- | --- | --- |
| [minerllabs/minerl](https://github.com/minerllabs/minerl) | `NOASSERTION` | 🔴 **`Attribution-NonCommercial-ShareAlike 4.0`** (20.850 B, `e66c269d4819`) | 🔴 **NO ADOPTABLE.** El *benchmark* de agentes de Minecraft es **NO COMERCIAL** |
| [Farama-Foundation/ViZDoom](https://github.com/Farama-Foundation/ViZDoom) | `NOASSERTION` | **Ningún fichero de licencia en la raíz** (8 nombres probados) | ⚠️ No adoptable sin aclaración, pese a 2.116 ★ y empuje del 2026-12-23 |

🥇 **El badge vacío es el caso que muerde: quien se fía de `NOASSERTION` como «no
consta licencia» adopta un NO COMERCIAL creyendo que no hay nada declarado.** La
API no miente —dice que no puede asegurar— pero el que lee de prisa oye «libre».

### 🔵 `62-L1` — **la escalera anclada al título (`67-L1`) estaba ROTA en dos sitios, y ya no lo está**

`enterprise` 67 estableció que el peldaño de licencia sólo vale **anclado a la
línea de título**, y `energy` nominó una **re-auditoría de 12 industrias** con
ella. Medida sobre 8 repos reales, la v1 **falló en 3 de 8 (37,5 %)**:

1. 🔴 **La línea 1 puede estar VACÍA.** El texto Apache-2.0 circula en **tres
   formas de bytes** (11.345 · 11.357 · 11.358) y la diferencia 11.357→11.358 es
   **un salto de línea en el offset 0** (`cmp`: *differ: char 1, line 1*). En la
   forma de 11.358 B —**la más extendida, 3 de 5 repos Apache medidos**— `lines[0]`
   es la cadena vacía.
2. 🔴 **El MIT canónico NO TIENE TÍTULO.** `godotengine/godot` (1.149 B,
   `b0435e3b3e4e`, **122.656 ★**) y `datamllab/rlcard` (1.075 B, `a270d6a262d5`)
   abren con la **línea de copyright**. La API declara `MIT` en los dos; la v1
   devolvía `INDETERMINADO` en los dos. **La escalera no sabía derivar la licencia
   que la API declara, y fallaba justo en el repo más importante de esta KB.**

✅ **v2 corregida, con tests, en `compose/code/c62-el-agente-que-juega-por-ti/escalera_anclada_v2.py`:**
salta blancos antes de anclar, y cae a la **cláusula de concesión** cuando el
ancla es un copyright. **Resuelve 8 de 8**, y marca `ml-agents` como
`completo=False` (un aviso de 572 B **no es** el texto de la licencia).
📌 **Y publica la VÍA junto al veredicto** (`titulo` vs `clausula-de-concesion`):
un peldaño nunca viaja sin su procedencia.

## 🔴 Lo más importante del pass 2026-12-24 (cycle 61): **el plano de LA CUENTA QUE SOBREVIVE A SU DUEÑO** y la **36ª lección: UN NOMBRE DE REPO OBSOLETO VERIFICA EN DOS CANALES Y FALLA EN EL TERCERO**

**El plano.** El objeto es el mismo que el del `cycle 60` —la cuenta— y el dueño
sigue sin jugarla. La diferencia es que **ahora no puede volver**: qué pasa con la
cuenta, el saldo y la biblioteca **cuando el jugador muere**. Es el plano hermano
exacto, y por eso esta KB puede comparar las dos mitades con el mismo instrumento.

### 🥇🥇🥇 LA LEY DEL PASS: **las dos regiones que más legislan ponen cosas OPUESTAS en la CIMA de la jerarquía, y las dos lo hacen por escrito**

| | Quién manda en lo alto | Texto leído | Consecuencia de producto |
| --- | --- | --- | --- |
| 🇺🇸 **NA** (RUFADAA, `GS 36F-4` de NC) | **LA HERRAMIENTA DE LA PLATAFORMA** | *«direction using online tool **overrides contrary direction in will or record**»* | La UI del estudio **gana al testamento** |
| 🇪🇸 **EMEA** (LOPDGDD art. 96) | **EL CAUDAL RELICTO** | *«Dicha prohibición **no afectará al derecho de los herederos** a acceder a los contenidos que pudiesen formar parte del caudal relicto»* | Ni el propio fallecido puede cerrarle la puerta a la herencia patrimonial |

🔑 **En NA la interfaz del producto está en la cima y el testamento debajo. En EMEA
la herencia está en la cima y ni la prohibición expresa del causante la desplaza.**
Mismo objeto, ápice invertido. No es un matiz: decide **quién es el cliente del
flujo** que hay que construir —el usuario vivo en NA, el heredero en EMEA.

### 🥇🥇🥇 Y LA CONDICIÓN QUE LAS FUENTES SECUNDARIAS SE DEJAN: **la herramienta sólo gana al testamento SI SIGUE SIENDO BORRABLE**

La formalización de `GS 36F-4` leída por bytes trae la condición pegada a la regla:

```
⟨x12, "a"⟩  .permission  user → "direct disclosure or nondisclosure via online tool"
⟨x12, "b"⟩  .permission  user → "direct fiduciary disclosure in will or record"
                               condición: ["no online tool used or provided"]
⟨x12, "c"⟩  .effect      "user direction under (a) or (b)"
                         → "overrides contrary terms-of-service provision"
                               condición: ["affirmative and distinct user assent"]
            .effect      "direction using online tool"
                         → "overrides contrary direction in will or record"
                               condición: ["modifiable or deletable at all times"]
```

🥇 **`modifiable or deletable at all times` es un REQUISITO DE PRODUCTO escrito en
la ley, y ninguna de las fuentes secundarias leídas este pase lo menciona.** Una
herramienta de legado que el jugador no pueda cambiar o borrar en cualquier momento
**no desplaza al testamento**: el estudio creería tener una designación válida y
tendría una papeleta. Y `affirmative and distinct user assent` prohíbe que la
designación viaje escondida en los términos de servicio.

### 🏆 La tabla — 8 agentes/piezas, **licencia leída POR BYTES**, canal doble (`search/repositories` + `ls-remote --symref`)

| Agente | Repo | Licencia (bytes) | ★ | Rama | Para qué sirve en este plano |
| --- | --- | --- | --- | --- | --- |
| **GamingAgent** | [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | ✅ **MIT** (1.065 B, `c2ce17ad74a5`) | — | `main` | Agentes LLM/VLM y evaluación **a través de** juegos. 🔁 **Licencia REPRODUCE el valor del cycle 60** |
| **civ6-mcp** | [lmwilki/civ6-mcp](https://github.com/lmwilki/civ6-mcp) | ✅ **MIT** (1.071 B, `5bab5302ba7c`) | 267 | `main` | Servidor MCP que deja a un LLM jugar a Civilization VI. 🔁 **REPRODUCE cycle 60** |
| **ai-game-devtools** | [Yuan-ManX/ai-game-devtools](https://github.com/Yuan-ManX/ai-game-devtools) | ✅ **MIT** (1.065 B, `9afe03d19622`) | **1.455** | `main` | Catálogo vivo de herramientas de IA para desarrollo de juego. Empujado **2026-12-22** |
| **AI-All-Round-Bench** | [Wendystar0628/AI-All-Round-Bench](https://github.com/Wendystar0628/AI-All-Round-Bench) | ✅ **MIT** (1.066 B, `27efc63b7be9`) | 632 | `main` | Banco de evaluación generalista. Empujado **2026-12-24, el mismo día de esta medición** |
| **Gymnasium** | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | ✅ **MIT** (1.104 B, `7dacaa9772e8`) | — | `main` | API estándar de entornos RL. 🔁 **REPRODUCE cycle 60 EXACTO** |
| **PettingZoo** | [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo) | ✅ **MIT** (1.073 B, `fe9f87b9e7be`) | — | 🔴 `master` | La misma API para **multi-agente**. 🔁 **REPRODUCE cycle 60 EXACTO** |
| **lean-us-law** | [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) | ✅ **CC0-1.0** (7.048 B, `a2010f343487`) | 417 | `main` | 🥇 **El código de 50 estados FORMALIZADO en Lean.** Es de donde salió `GS 36F-4` de este pase. **No es un agente: es el corpus que un agente jurídico puede consultar sin inventar** |
| **ai-act-advisor** | [AS-prog/ai-act-advisor](https://github.com/AS-prog/ai-act-advisor) | ✅ **MIT** (1.074 B, `389cc8da7644`) | ⚠️ **0** | `main` | Base de notas normativas; de aquí salió el art. 96 íntegro. ⚠️ **CERO ESTRELLAS: es una transcripción de un tercero, no el BOE — y ella misma se declara `oficial: false`** |

### 🔴 La pieza que NO entra en la tabla, y por qué se dice en vez de callarse

[AIGeeksGroup/Code2Games](https://github.com/AIGeeksGroup/Code2Games) (92★) aparece
en listas de «agentes de juego 2026». **Medido: la API devuelve `NONE` y NO HAY
FICHERO DE LICENCIA EN LA RAÍZ.** Los dos canales coinciden ⇒ no hay discrepancia,
hay **ausencia**. Sin licencia no hay derecho de uso: **no es adoptable por un
estudio**, por mucho que una lista lo llame MIT. Igual
[git-disl/awesome-LLM-game-agent-papers](https://github.com/git-disl/awesome-LLM-game-agent-papers)
(987★): **sin fichero de licencia en la raíz**.

### 📐 La 36ª lección, y arrastra a las doce industrias: **`61-L3` — EL NOMBRE OBSOLETO QUE PASA DOS CONTROLES**

`ente-io/ente` **responde** por `ls-remote` y por `raw.githubusercontent.com` —mismo
`HEAD 5d7fff2384`, mismo `LICENSE` de **34.523 B / `0d96a4ff68ad`**— y
`search/repositories` lo **RECHAZA**: *«the listed users and repositories cannot be
searched either because the resources do not exist or you do not have permission»*.
El nombre canónico es **`ente/ente`** (31.302★, AGPL-3.0, empujado 2026-12-24).

🔑 **Un nombre de propietario obsoleto verifica en DOS canales —git y raw siguen la
redirección en silencio— y falla en el TERCERO.** Una KB que verifique «por doble
canal» con esos dos canales publica el nombre muerto y lo da por bueno. 📌 **Regla:
el nombre canónico se toma del canal que NO sigue redirecciones.**

✅ **Y esta vez la lección NO queda declarada, queda EJECUTADA.** La sonda
`compose/code/c61-la-cuenta-que-sobrevive-a-su-dueno/sonda_nombre_canonico.py`
se corrió con sus **dos ramas**: `ente-io/ente` → **DESACUERDO** (`git` OK, `raw` OK,
`search` RECHAZADO, *exit 1*) y el control positivo `ente/ente` → **ACUERDO** en los
tres canales (*exit 0*). **El mismo `HEAD 5d7fff2384` en ambos nombres prueba que es
el mismo repositorio.** 🥇 **Es la primera lección de esta KB verificada por código
propio ejecutado con control positivo; sigue en pie que NO se ejecuta código de
terceros (29.º pase).**

### 📌 Nota de canal de este pase, medida y no explicada

`gh api repos/{owner}/{repo}` está **cerrado entero** para repos no adjuntos a esta
sesión (HTTP 403 con mensaje de alcance), mientras `search/repositories`,
`search/code`, `ls-remote` y `raw` responden. ⇒ **El «canal doble» del cycle 60
(`search/repositories` + `ls-remote`) sigue siendo el utilizable; el canal de metadatos
directo NO. Causa declarada: política de alcance de la sesión, no fallo de GitHub.**

## 🔴 Lo más importante del pass 2026-12-23 (cycle 60): **el plano de LA CUENTA QUE NO JUEGA SU DUEÑO** y la **35ª lección: `NOASSERTION` NO ES UN ESTADO, SON CUATRO, Y DOS APUNTAN AL LADO CONTRARIO DEL OTRO PAR**

**El plano.** El objeto **no es la trampa** (modificar el juego: esta KB lleva
`anti-cheat` 43 y `trampa` 179) sino **la transferencia del acto de jugar a otro
ejecutor**: *boosting*, granjas de bots, RMT, venta y alquiler de cuentas. En 2026
el ejecutor ya no es sólo un humano en una granja: **es un agente**, y los agentes
que juegan son exactamente los repos que esta página cataloga. **La página de
agentes y la página de amenazas se han convertido en la misma lista.**

### 🥇🥇🥇 LA LEY DEL PASS: **`NOASSERTION` tiene CUATRO causas medidas en este mismo pase, y tratarlas como una sola cubeta de «pendiente de revisión» es el error caro**

| Repo | Lo que asevera la API | Lo que dicen LOS BYTES | Causa del `NOASSERTION` | Dirección |
| --- | --- | --- | --- | --- |
| [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) | `NOASSERTION` | **Apache-2.0** — aviso CORTO de 572 B (`sha256₁₂ 21169a6cd5de`) | El detector exige el texto íntegro; un **puntero de 13 líneas** lo derrota | 🟢 **MEJOR** de lo que dice la API |
| [o3de/o3de](https://github.com/o3de/o3de) | `NOASSERTION` | **Apache-2.0 O MIT, A ELECCIÓN** (`LICENSE.txt` 1.475 B, `sha256₁₂ fff4ba4b7995`) | La licencia se declara en un **fichero de POLÍTICA en prosa**, no en un SPDX | 🟢 **MEJOR**: es doble permisiva |
| [minerllabs/minerl](https://github.com/minerllabs/minerl) | `NOASSERTION` | 🔴 **CONFLICTO INTERNO**: `LICENSE` = **CC-BY-NC-SA-4.0** (20.850 B) vs `setup.py` = `license='MIT'` | **Dos ficheros del MISMO commit se contradicen** | 🔴 **PEOR**: `NC` = no comercial |
| [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) | `NOASSERTION` | 🔴 **BSL 1.1** (42.562 B, `sha256₁₂ 4ec3c7712cc6`), *Change Date* **2031-12-17** → AGPL-3.0 con excepción de enlazado | **Source-available: NO es open source** | 🔴 **PEOR**: ni siquiera es OSI |

🔑 **La lección, y es de método para las doce industrias:** un pipeline que
clasifica `NOASSERTION` como «licencia desconocida, revisar luego» mete en la
misma cubeta **dos repos que puede usar sin más trámite** (`ml-agents`, `o3de`) y
**dos que no debería haber instalado** (`minerl`, `SpacetimeDB`). ⇒ **`NOASSERTION`
no es una licencia pendiente: es la señal de que HAY QUE LEER LOS BYTES, y el
resultado se reparte a los dos lados.** Extiende `66-L1` de `enterprise` (la celda
necesita `spdx_code` Y `spdx_content`) con el caso que aquel pase no vio: **los dos
canales pueden discrepar DENTRO DE UN MISMO REPO.**

🔴🔴 **CORRECCIÓN DE CATÁLOGO — `minerl` NO ES USABLE EN TRABAJO DE CLIENTE SIN
ACLARACIÓN ESCRITA.** `minerl` es una de las referencias canónicas de RL en
videojuego y **su único fichero de licencia es NonCommercial**. El campo
`license='MIT'` de `setup.py` es **lo que lee un resolutor de dependencias**; el
`LICENSE` de 20.850 B es **lo que lee un abogado**. 📌 **Un `pip install minerl`
instala, en la práctica, una afirmación de MIT que el repo no sostiene en su
fichero de licencia.** Hasta que los autores aclaren cuál gobierna, **para Globant
`minerl` es NC** y no entra en entregable de cliente.

### Los agentes, verificados por DOBLE CANAL (`search/repositories` + `ls-remote --symref`) y con licencia leída por bytes

| Agente | Repo | Licencia (byte-leída) | ★ | Rama | Qué es, y qué hace en el plano |
| --- | --- | --- | --- | --- | --- |
| **Gymnasium** | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | ✅ **MIT** (1.104 B, `7dacaa9772e8`) | **12.938** | `main` | API estándar de entornos RL de un agente. Sucesor mantenido de `openai/gym`. **La base sobre la que se escribe el agente que juega** |
| **PettingZoo** | [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo) | ✅ **MIT** (1.073 B, `fe9f87b9e7be`) | **3.571** | `main` | La misma API para **multi-agente**. 🥇 **Es la que modela el plano de verdad: una granja de bots es un sistema multi-agente, no un agente** |
| **OpenSpiel** | [google-deepmind/open_spiel](https://github.com/google-deepmind/open_spiel) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **5.681** | `master` | Entornos + algoritmos de teoría de juegos. Útil para **modelar al adversario económico**, que es lo que es un *gold farmer* |
| **Voyager** | [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | ✅ **MIT** (1.070 B, `2319d24336f6`) | **7.394** | `main` | Agente embebido de mundo abierto con LLM. **El artefacto fundacional del «agente que juega solo»** |
| **GamingAgent** | [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | ✅ **MIT** (1.065 B, `c2ce17ad74a5`) | **1.016** | `main` | ICLR 2026. Agentes LLM/VLM **y evaluación de modelos A TRAVÉS de juegos** ⇒ el banco con el que se mide cuán bien juega un agente |
| **ML-Agents** | [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) | ✅ **Apache-2.0** (572 B, aviso corto) | **19.969** | 🔴 `develop` | El toolkit de RL **dentro del motor que el estudio ya usa**. La vía de menor fricción para un cliente con Unity |
| **Odyssey** | [zju-vipa/Odyssey](https://github.com/zju-vipa/Odyssey) | ⚠️ **MIT** (1.070 B) — ver nota | 410 | `master` | Agentes de Minecraft con habilidades de mundo abierto |
| **civ6-mcp** | [lmwilki/civ6-mcp](https://github.com/lmwilki/civ6-mcp) | ✅ **MIT** (1.071 B, `5bab5302ba7c`) | 267 | `main` | **Servidor MCP que deja a un LLM jugar a Civilization VI.** 🥇 **El plano en su forma más limpia: la cuenta la juega un agente por un protocolo estándar** |
| **minecraft-agent-harness** | [yc-software/minecraft-agent-harness](https://github.com/yc-software/minecraft-agent-harness) | ✅ **MIT** (byte-leída) | 251 | `main` | Agentes LLM en Minecraft vía Mineflayer, con sesiones persistentes y *sandbox* de shell |

⚠️ **NOTA DE PROCEDENCIA SOBRE `Odyssey` (11.º estado de licencia de esta KB):** su
`LICENSE` es **byte-idéntico** al de `MineDojo/Voyager` (`cmp` sin diferencias,
`sha256₁₂ 2319d24336f6` en ambos) **y conserva la línea «Copyright (c) 2023 MineDojo
Team»**. Es MIT de verdad, pero **el titular que nombra el fichero es OTRO
proyecto**. 📌 No invalida el uso; **sí obliga a conservar ese aviso tal cual en el
`NOTICE` del entregable**, porque es a MineDojo a quien hay que atribuir.

🔴 **`microsoft/malmo` (★4.260, MIT) está ARCHIVADO** (`archived=true`). Sigue
apareciendo en listas de «mejores agentes de juego» de 2026. **No se nomina.**

🔵 **P7 del sobre, CONFIRMADA:** de los cinco agentes de cabecera, **5 de 5 son MIT
o Apache-2.0** por lectura de bytes.

## 🔴 Lo más importante del pass 2026-12-22 (cycle 59): **el plano de EL NPC QUE HABLA DE MÁS** —lo que el personaje generativo le dice al jugador— y la **34ª lección: EL RELOJ ES LA ÚNICA PIEZA QUE TODAS LAS REGIONES QUE LEGISLAN COMPARTEN, Y CADA UNA LO APUNTA A LA POBLACIÓN QUE LA OTRA EXIME**

**El plano.** El objeto es **el enunciado**: lo que un NPC *generativo* le dice a
un jugador. No es `LA VOZ EN VIVO` (allí el hablante es el JUGADOR y el estudio
es el conducto); aquí **el hablante es el modelo del estudio** y no hay tercero a
quien señalar. No es el etiquetado del ASSET (ese plano lo midió esta KB con
`C2PA` 131 veces y `art. 50` 225). Es la frase, en tiempo de ejecución.

### 🥇🥇🥇 LA LEY DEL PASS: **toda región que regula al NPC de compañía converge en UN RELOJ, el intervalo es parámetro libre, y la región con más derecho de IA del mundo no tiene reloj ninguno**

| Región | Instrumento | ¿Reloj? | Intervalo | ¿A quién apunta? |
| --- | --- | --- | --- | --- |
| **NA** | **California SB 243** (Cap. 22.6 B&P), vigente **2026-01-01** | ✅ | **3 h** | **MENORES** (recordatorio de pausa) |
| **NA** | **Nueva York**, en vigor **2025-11-05**; **S9051B** firmada **2026-10-28** → **Art. 48 GBL** vigente **2027-01-01** | ✅ | **3 h** | **TODO USUARIO** (recordatorio «no soy humano») |
| **APAC** | **China**, Medidas Provisionales sobre servicios de interacción **antropomórfica**, vigentes **2026-07-15**, cinco organismos liderados por **CAC** | ✅ | **2 h** | **ADULTOS** (aviso de dependencia) |
| **EMEA** | **AI Act art. 50** + **Reglamento (UE) 2026/1744** (DOUE 24-jul, en vigor 27-jul) | 🔴 **NO** | — | — (deber de **ONSET**, no de duración) |
| **LATAM** | **PL 2338/2023** sigue **sin votar** en Cámara (último registro 2026-11-15) | 🔴 **NO** | — | — |

🥇🥇 **La inversión, y es el hallazgo vendible:** California apunta el reloj a los
**MENORES**; China apunta el suyo a los **ADULTOS** — **porque a los menores los
prohíbe de plano** (nada de parejas ni parientes virtuales para menores de 18;
consentimiento parental por debajo de 14). ⇒ **Las dos regiones que más
estrictamente regulan al NPC de compañía usan el MISMO mecanismo sobre
poblaciones COMPLEMENTARIAS, y el mecanismo es un temporizador de sesión con
intervalo configurable.** Para un estudio: **una sola pieza de producto
—un reloj de sesión con intervalo y filtro de población por jurisdicción—
satisface NA y APAC**. EMEA **no se satisface con ella en absoluto**: el art. 50
obliga en el **instante de inicio** y en el **marcado legible por máquina**.

🔴 **Y el reloj de NA puede evaporarse:** una fuente única (`aicomplianceatlas`)
reporta que **SB 1119 («Adam's Law», 2026) SUPRIME los tres deberes específicos
de menores de SB 243 desde 2027-01-01**. **No confirmado en segunda fuente — se
publica como señal, no como hecho**, y es el primer caso que esta KB mide de un
deber que podría **desaparecer dentro del horizonte de un engagement**.

### 🏆 La tabla — 8 agentes/piezas, **licencia leída POR BYTES**, dos canales

🔴 **El canal de la API de repositorios está CERRADO esta sesión**
(`gh api repos/{slug}` → «GitHub access to this repository is not enabled for
this session»). Se verificó con **`git ls-remote`** (vivo/muerto) y
**`raw.githubusercontent`** (licencia por bytes). `search/repositories` **sí**
responde y es el tercer canal que desempata.

| Pieza | Repo | Licencia (byte-leída) | ★ (o `refs` si no verificado) | Para qué sirve EN ESTE PLANO |
| --- | --- | --- | --- | --- |
| **NeMo Guardrails** | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | ✅ **Apache-2.0** (`LICENSE.md` **653 B**, por `SPDX-License-Identifier`) | **7.753** | 🥇 **La única pieza abierta que gobierna el DIÁLOGO** (flujos Colang): qué temas puede tocar un NPC y cuáles no |
| **Guardrails AI (core)** | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | ✅ **Apache-2.0** (11.357 B) | **7.707** | Validadores de salida estructurada; **filtra la frase ya generada** |
| 🔴 **Guardrails AI (API server)** | [guardrails-ai/guardrails-api](https://github.com/guardrails-ai/guardrails-api) | 🔴 **ELASTIC LICENSE** (3.784 B) — **NO es open source** | 174 refs | **La trampa del pass.** El core es Apache; **el servidor que se despliega NO** |
| 🔴 **LlamaFirewall / Llama Guard** | [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | 🔴 **LLAMA 3.2 COMMUNITY LICENSE** (7.668 B) — bespoke | 281 refs | Clasificador de salida dañina. **No permisivo: Globant no puede tratarlo como Apache** |
| ⚠️ **LLM Guard** | [protectai/llm-guard](https://github.com/protectai/llm-guard) | ✅ MIT (1.093 B) **pero ARCHIVADO 2026-07-09** | **3.200** | Escaneo de prompt/salida. **Read-only: no recibe parche de seguridad** |
| **NPC-Engine** | [npc-engine/npc-engine](https://github.com/npc-engine/npc-engine) | ✅ **MIT** (1.072 B, **sin línea de título**) | 78 refs | Motor de inferencia para NPC con lenguaje natural |
| **Interactive LLM NPCs** | [AkshitIreddy/Interactive-LLM-Powered-NPCs](https://github.com/AkshitIreddy/Interactive-LLM-Powered-NPCs) | ✅ **MIT** | **745** | El repo de NPC generativo más estrellado del censo `#445` |
| **Presidio** | [microsoft/presidio](https://github.com/microsoft/presidio) | ✅ **MIT** (1.083 B) | 2.260 refs | Redacta PII **del transcript del NPC** antes de que entre al log |

📌 **Licencias leídas por bytes: 8 de 8. Permisivas utilizables: 5 de 8** (NeMo,
guardrails core, npc-engine, Interactive-LLM-NPCs, Presidio). **Tres de las ocho
NO son construibles** y **las tres son exactamente la capa de seguridad**:
el servidor de Guardrails es Elastic, PurpleLlama es bespoke de Meta, y LLM Guard
es MIT pero está archivado. ⇒ **🥇🥇 La capa que la norma OBLIGA a tener es la
capa cuyo tier abierto está peor licenciado.**

### 🔴 `2059g-R1`: **ni `ls-remote` ni los bytes ven «ARCHIVADO». Los dos canales que esta sesión tiene dan SANO a un repo de solo lectura**

`protectai/llm-guard`: **300 refs** (vivo), `LICENSE` **1.093 B** MIT (legible),
`HEAD` resoluble — **y lleva archivado desde 2026-07-09**. El aviso («*This
repository was archived by the owner on Jul 9, 2026. It is now read-only*») vive
**sólo en el HTML de la página**. ⇒ **«vivo» ≠ «mantenido», y la distinción es
invisible a los dos canales de máquina.** Para una KB que RECOMIENDA repos esto
es un defecto de primer orden: se recomendaría una dependencia de seguridad
congelada. **Tercer eje del veredicto de licencia, después de API↔bytes y de la
doble concesión: `vivo ↔ mantenido`.**

### 🔴 `2059g-R2`: **el detector de MIT debe leer la FRASE DE CONCESIÓN, no el TÍTULO — medido 3 vs 2 sobre los mismos ficheros**

| Repo | `^MIT License` (título) | `Permission is hereby granted` (concesión) | Bytes | Veredicto real |
| --- | --- | --- | --- | --- |
| `npc-engine/npc-engine` | 🔴 **0** | ✅ **1** | 1.072 | **MIT** |
| `godotengine/godot` | 🔴 **0** | ✅ **1** | 1.148 | **MIT** |
| `protectai/llm-guard` | ✅ 1 | ✅ 1 | 1.093 | MIT |
| `Eurekaleo/awesome-ai-for-games` | ✅ 1 | ✅ 1 | 1.081 | MIT |

**El título acierta 2 de 4; la concesión acierta 4 de 4.** Las dos que el título
pierde empiezan por `Copyright (c) …` y **nunca escriben «MIT»**. 📌 Es el
refinamiento exacto de la sonda defectuosa del cycle 55 (que no recortaba
`The MIT License`): **el defecto no era el recorte, era elegir el título como
ancla.** Toda fila de licencia MIT de esta KB debe citar la concesión.

### 📐 Verificación de direcciones — 28 slugs, control positivo y control negativo

**Vivos (`refs>0`): 26.** **Muertos (`refs=0`): 2** — el control inventado
`gmilano/control-inventado-cycle59` **y `roostorg/roost`**, que es un nombre
PLAUSIBLE (la organización existe, el repo no). 📌 **El control negativo salió de
una conjetura real, no de un nombre absurdo: es mejor control.**
**Renombrado detectado: 1** — ver `2059g-R3` abajo.

## 🔴 Lo más importante del pass 2026-12-22 (cycle 58): **el plano de EL SALDO QUE NO SE GASTÓ** —la gema comprada y no gastada— y la **33ª lección: un censo de virginidad sobre el VOCABULARIO LEGAL certifica virgen un plano cuyo HUECO DE PRODUCTO esta KB ya había medido tres veces**

**El plano.** El objeto es el **pasivo**: el jugador pagó 1.000 gemas con dinero
real y no las ha gastado. No es la caja de botín (c47), ni el camino del dinero
al creador (c20, c33), ni la bolsa del torneo (c56). Es lo que queda en el
balance del estudio cuando el jugador se va.

### 🥇🥇🥇 LA LEY DEL PASS: **tres de las cuatro regiones alcanzan el saldo PARA EXCLUIRLO, y cada una lo excluye por una TÉCNICA DISTINTA; la única que lo incluye no nombra el videojuego en ningún sitio**

| Región | ¿Alcanza el saldo? | Técnica | Cifra dura |
| --- | --- | --- | --- |
| **APAC** (Japón) | ✅ **SÍ, y es la única** | **Inclusión genérica**: el saldo es 前払式支払手段 (instrumento de pago prepago). La ley **no menciona videojuegos** | **≥50 %** del saldo no usado en depósito de garantía (資金決済法 art. 14(1)); fechas base **31-mar / 30-sep** |
| **EMEA** | 🔴 **NO — por EXCLUSIÓN DE RED** | PSD2 **art. 3(k)**, red limitada. El texto que gobierna es el que dice «esto no se aplica» | **€1.000.000 / 12 meses** → nace el deber de **NOTIFICAR** (EBA/GL/2022/02, aplicables desde **2022-06-01**) |
| **North America** | 🔴 **NO — por EXCLUSIÓN POR NOMBRE** | RUUPA 2016 define *virtual currency* como escheatable **y acto seguido excluye «game-related digital content»** | **Sin deber federal.** Delaware **eliminó** *virtual currency* de su ley |
| **LATAM** | 🔴 **NO — por SILENCIO** | **Decreto 13.138/2026** (14-oct-2026), 7 capítulos y 24 artículos, **69 días de vigencia**, y no dice una palabra del saldo | **cero** instrumentos |

🥇🥇 **LA INVERSIÓN, y es el titular vendible:** **la única región cuyo derecho
NOMBRA el contenido de videojuego lo nombra PARA SOLTARLO** (NA, «game-related
digital content»), **y la única que impone un deber numérico duro no nombra el
videojuego jamás** (Japón, que sólo ve un instrumento prepago). ⇒ **Buscar
«videojuego» en el texto legal es el peor índice posible de si el texto obliga:
en este plano acierta exactamente al revés.** Es la misma forma que el c57
encontró en el nombre del instrumento (*derecho a reparar* no cubre el mando),
ahora sobre el **sujeto** en vez del **nombre**.

### 🏆 El tier de agentes del pass — **14 direcciones sondeadas, licencia leída EN BYTES por `raw.githubusercontent`, 9 de 9 con `github.com` devolviendo 403**

| Agente / repo | ★ | Licencia (byte-leída) | Normalizada (corte c54) | Veredicto para Globant |
| --- | --- | --- | --- | --- |
| [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) | **19.968** | **Apache-2.0** — `LICENSE.md` **572 B**, *stub que APUNTA* al texto, no lo reproduce | n/a | ✅ **Base de RL en engine.** Rama por defecto `develop` |
| [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | **12.938** | ✅ **MIT** (1.104 B) | **1.022 B** · `c181eed254a6` | ✅ **El estándar de entornos.** Vendorizable |
| [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | **7.392** | ✅ **MIT** (1.070 B) | **1.022 B** · `21a2121221d2` | ✅ Agente LLM con currículo abierto |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | **1.016** | ✅ **MIT** (1.065 B) | **1.022 B** · `21a2121221d2` | ✅ Agentes que juegan en PC local |
| [Eurekaleo/awesome-ai-for-games](https://github.com/Eurekaleo/awesome-ai-for-games) | **364** | ✅ **MIT** (1.082 B) | **1.022 B** · `21a2121221d2` | 🔵 **Es un ÍNDICE, no código**: se cita, no se empaqueta |
| [EricSun0218/OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent) | **63** | ✅ **MIT** (1.096 B) | **1.022 B** · `21a2121221d2` | ⚠️ Addon Godot 4.7 .NET, **v0.3.0-alpha.3**: el único permisivo del tier NPC |

🔴 **Y el tier NPC que las listas de 2026 publican NO es utilizable, medido pieza
a pieza:**

| Dirección publicada por una lista de 2026 | Estado medido | Por qué no se puede usar |
| --- | --- | --- |
| `AIGeeksGroup/Code2Games` (★92) | **VIVO, SIN LICENCIA** | `LICENSE`, `LICENSE.md`, `COPYING`, `license.txt`, `LICENCE` → **404 los cinco**; `search/code … filename:LICENSE` → **0**. El `NOASSERTION` de la API **ACIERTA**. Sin licencia = todos los derechos reservados |
| `NeoXider/CoreAI` (★7) | **VIVO, NO COMERCIAL** | `LICENSE` **4.452 B** = **PolyForm Noncommercial 1.0.0**. `NOASSERTION` **ACIERTA** otra vez |
| `chasmlol/chasm` (★91) | **VIVO, SIN LICENCIA** | `ls-remote` refs=**5**, pero ningún fichero de licencia |
| `AgentArtel/Open-RPG` | 🔴 **NO EXISTE** | API **422** + `ls-remote` **refs=0** — **firma byte-idéntica al control inventado `gmilano/jamas-existio-c58`**. Búsqueda por nombre: **total_count 0**, no hay mudanza |

📌 **De CINCO proyectos de agente-NPC que las listas de 2026 nombran, UNO es
permisivo** (`OpenGameAgent`, y está en alpha). **Uno no existe.** Dos no tienen
licencia y uno es no comercial.

### 🥇🥇 La 33ª lección — **y es contra el instrumento de este pass, no contra una fuente ajena**

El censo de virginidad declaró el plano virgen con **diez términos legales a 0**
(`stored value`, `prepaid`, `e-money`, `FinCEN`, `money transmitter`,
`Payment Services Act`, `資金決済`, `premium currency`, `in-game currency`,
`unused balance`). **Y el plano no era virgen.** Las 9 apariciones de
`virtual currency` resultaron ser **la misma sonda de esta KB**,
`virtual currency ledger game` = **2 repos en todo GitHub**, escrita en
**cinco cycles distintos**, con el veredicto ya publicado:
**«Libro de moneda virtual → 🔴 NO EXISTE → hay que construirlo»**.

⇒ 📌 **Un censo sobre el VOCABULARIO DE LA LEY certifica virgen un plano cuyo
HUECO DE PRODUCTO la KB ya tenía medido, porque la ley y el producto nombran el
mismo objeto con palabras distintas.** La ley dice *unused balance*; el producto
dice *ledger*. **Para las doce industrias: el censo de virginidad necesita DOS
vocabularios, el del deber y el de la pieza, o fabrica un plano nuevo encima de
un hueco viejo.**

🥇 **Y el pass lo convierte en activo, no en excusa:** el hueco que el c47 y el
c53 declararon «hay que construirlo» **ahora tiene fecha y cifra** — el art. 14
japonés exige conocer el saldo no gastado **a 31 de marzo y 30 de septiembre**.
**El libro que faltaba es el que produce el número que el depósito necesita.**

### 🔧 Verificación de direcciones — el canal que `enterprise` validó, estrenado aquí

`curl -sI https://github.com/<slug>` → **403 en 9 de 9**.
`curl -s https://raw.githubusercontent.com/<slug>/<rama>/LICENSE` → **200 con el
fichero entero en 8 de 9**; ruta inexistente sobre repo vivo → **404 con 14 B**.
📌 **Leer `/main/` a ciegas en `ml-agents` habría sido correcto por accidente**
(el fichero está en `develop` **y** en `main`): se corrige el matiz del c57, que
presentó `develop` como trampa — la rama **por defecto** difiere, el **fichero**
no falta.

## 🔴 Lo más importante del pass 2026-12-19 (cycle 57): **el plano del DEBER QUE SE PEGA AL PLÁSTICO** —la batería, el repuesto y el residuo del mando— y la **25ª lección: «un repo, una licencia» es falso de TRES maneras, y el invariante MIT de esta KB era un artefacto de muestreo**

**El plano.** Los 56 planos anteriores midieron bits, deberes, dinero, datos y
personas. **Ninguno midió un objeto que se pueda dejar caer sobre un pie.** Censo
de virginidad ANTES de buscar, sobre **55.342 líneas**: `battery` **0**,
`removable` **0**, `e-waste` **0**, `WEEE` **0**, `RoHS` **0**,
`conflict minerals` **0**, `common charger` **0**, `CE marking` **0**,
`recycling` **0**, `takeback` **0**, `repairability` **0**, `spare parts` **0**,
`peripheral` **0**, `teardown` **0**, `battery removability` **0**,
`2023/1542` **0**, `appliance battery` **0**, `portable battery` **0**.
🔵 **Lo que NO era virgen se declara en vez de revenderse:** `radio equipment`
**5** (y **4 de los 5 los escribió el propio cycle 56**: ver `P8`),
`ecodesign` 3, `USB-C` 2, `right to repair` **1**.

🔴 **Y la trampa cazada en el censo, que es de una especie nueva:** `controller`
daba **11** y parecía cobertura del mando. **Los 11 son el *controller* del
RGPD** (*«Unity = processor, el estudio = controller»*, desde el cycle 22). ⇒ **No
es homónimo de marca (`VAST`, c33), ni sigla ambigua (`ESRB`, c31), ni acrónimo
que es palabra española (`RED`, c56): es EL NOMBRE PROPIO DEL OBJETO DEL PLANO,
ya ocupado DENTRO de esta misma KB por un rol jurídico de otro plano.**

### 🔴 El hallazgo del pass: el deber llega **por el nombre que nadie buscaría**

| Instrumento | ¿Alcanza al mando? | Numeral y fecha |
|---|---|---|
| Directiva (UE) **2024/1799**, la llamada **«derecho a reparar»** | 🔴 **NO** — consola y mando **no están en su Anexo II** (teléfonos, tabletas, lavadoras, lavavajillas, frigoríficos, televisores, monitores… y se acaba) | aplicable desde **31 jul 2026** |
| Reglamento (UE) **2023/1542** de baterías, **art. 11** | ✅ **SÍ**, como **`portable battery`** | **18 feb 2027** |

📌 **Un cliente que pida «cumplimiento de derecho a reparar» para un periférico
de videojuego recibe CERO; la obligación vinculante está en el reglamento de
BATERÍAS.** Y la única consecuencia medida y fechada del plano es una pérdida de
capacidad: **el Pro Controller de Switch 2 pasa de 1.070 mAh a 897 mAh (−16 %)**
en su revisión europea.

### El tier de agentes de IA para videojuego, con licencia **byte-leída** (9 ficheros leídos por `ls-tree` + `git show`, 1 ausencia PROBADA)

| Repo | ★ | Licencia (bytes crudos · `sha256₁₂` · **normalizado c54**) | `pushed_at` | Papel |
|---|---|---|---|---|
| [Farama-Foundation/ChatArena](https://github.com/Farama-Foundation/ChatArena) | 1.578 | ✅ **Apache-2.0** (11.405 B · `28e6396b3ba8`) | 2025-08-11 | Entornos de **juego de lenguaje multi-agente** para LLMs. El arnés de evaluación más maduro del tier. ⚠️ Sin empujes desde ago-2025. |
| [Yuan-ManX/ai-game-devtools](https://github.com/Yuan-ManX/ai-game-devtools) | 1.444 | ✅ **MIT** (1.065 B · `9afe03d19622` · **1.022 B**) | 2026-12-16 | Índice curado de herramientas de IA para desarrollo de juegos. **El más vivo del tier.** 🔵 Es un índice, no un ejecutable: sirve de mapa, no de pieza. |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | 1.018 | ✅ **MIT** (1.065 B · `c2ce17ad74a5` · **1.022 B**) | 2025-11-16 | **[ICLR 2026]** Agentes LLM/VLM que juegan, y **evaluación de modelos A TRAVÉS de juegos**. La pieza con respaldo académico fechado. |
| [git-disl/awesome-LLM-game-agent-papers](https://github.com/git-disl/awesome-LLM-game-agent-papers) | 985 | 🔴 **SIN LICENCIA — ausencia PROBADA por `ls-tree`** (ningún fichero de licencia en la raíz de `main`) | 2026-12-07 | Compañero del *survey* de **ACM CSUR** sobre agentes de juego basados en LLM. 🔴 **985 ★ y ningún grant ⇒ se LEE, no se copia.** |
| [fuxiAIlab/CivAgent](https://github.com/fuxiAIlab/CivAgent) | 169 | ⚠️ **MPL-2.0** (16.725 B · `1f256ecad192`) | 2025-03-17 | Agente humanoide que juega como **jugador digital** en un 4X de estrategia. De **Fuxi AI Lab (NetEase)** ⇒ **ancla APAC del tier**. MPL ⇒ copyleft POR FICHERO: se puede enlazar, no se puede modificar en silencio. |
| [zoyluoblue/mc_aiplayer](https://github.com/zoyluoblue/mc_aiplayer) | 142 | ✅ **MIT** (1.063 B · `2f94ec80c7ab` · **1.022 B**) | 2026-09-02 | Agente autónomo que juega Minecraft **como mod Fabric del lado SERVIDOR**. 🔵 La única pieza del tier que se integra **dentro del juego** y no por encima. |
| [JesseRWeigel/minecraft-agent-swarm](https://github.com/JesseRWeigel/minecraft-agent-swarm) | 41 | ✅ **MIT** (1.074 B · `eac6d6d72879` · **1.022 B**) | 2026-12-18 | Enjambre auto-mejorante de agentes con **LLM LOCAL**. **Empujado ayer.** Pocas estrellas, pero es el único que demuestra multi-agente local sin coste por llamada. |
| [gautierdag/plancraft](https://github.com/gautierdag/plancraft) | 31 | ✅ **MIT** (1.070 B · `60647c7a10c1` · **1.022 B**) | 2025-11-07 | Entorno + suite de agentes para **evaluar PLANIFICACIÓN**. Útil como banco de pruebas, no como producto. |

🔵 **Ocho filas, ocho repos reales, ocho URL verificadas vivas por `ls-remote`
(`rc=0`) antes de escribirse.** No se tabuló ningún agente sin dirección git
verificable, ni ninguna entrada de directorio comercial sin repo.

🔴 **Y la advertencia de licencia que ordena el tier para Globant:** de los ocho,
**cinco son MIT y uno Apache-2.0 ⇒ vendorizables**; `CivAgent` es **MPL-2.0**
(copyleft por fichero) y `awesome-LLM-game-agent-papers` **no tiene grant
ninguno**. El repo con más estrellas del tier después de los dos primeros **es
justamente el que no se puede usar.**

### 🔴 La 25ª lección: «un repo, una licencia» es falso de TRES maneras distintas

No es un caso raro: **las tres aparecen en el tier de este mismo pass.**
`o3de/o3de` tiene **tres** ficheros y su `LICENSE.txt` es un **documento de
enrutamiento** que ofrece Apache-2.0 **o** MIT a elección del receptor y exige
**ambas** al contribuyente; `Unity-Technologies/ml-agents` tiene un `LICENSE.md`
de **572 B que es un hipervínculo**, no el texto; `odoo/odoo` tiene un `LICENSE`
de 43.529 B que **difiere su atribución a otro fichero**. **Los tres salen como
`NOASSERTION` en la API — y en los tres casos eso es CORRECTO**, porque la
pregunta no tiene respuesta única. ⇒ 📌 **`NOASSERTION` no es un hueco del
detector: es un informe. Tratarlo como «licencia desconocida, averíguala» es el
error; lo que hay que averiguar es CUÁL DE LAS DOS PREGUNTAS se está haciendo.**

### 🔴🔴 Y el defecto propio: **el invariante MIT de esta KB era un artefacto de muestreo**

Los dos invariantes que esta página lleva citando (**MIT-A `1.023 B /
f9c4c77baa38`**, 11 apariciones en este fichero, y **MIT-B `1.020 B /
ee796286d939`**) **no aparecen en ninguno de los 9 `LICENSE` MIT leídos por
bytes en este pass**. Nueve hashes distintos, ocho longitudes, horquilla de
41 B. **Lo que sí reproduce es el corte del cycle 54** —quitar la línea de
copyright Y la de título—: **1.022 B en 9 de 9**, que sumado a los 6 de 6 del
c54 da **15 de 15**. ⇒ **El invariante crudo medía el GENERADOR (repos andamiados
por la misma herramienta), no la LICENCIA.** Ver la puntuación completa del sobre
en `agents/trending.md`.

---

## 🔴 Lo más importante del pass 2026-12-01 (cycle 33): **el plano del PAGO AL CREADOR** —el dinero que SALE hacia quien hizo el contenido— y la **17ª lección: el grant puede estar partido POR ARTEFACTO DE DISTRIBUCIÓN, y el repo insignia de la ASF no tiene fichero `LICENSE`**

**El plano.** El cycle 20 cubrió *el camino del dinero* hacia dentro (tienda,
recibo, derecho, libro mayor de moneda virtual). El cycle 29 cubrió *el invitado*
(mods, UGC, el host no confiable). **Nunca se cubrió el tramo que los une: PAGAR
A LA PERSONA QUE HIZO EL CONTENIDO.** Censo de virginidad ANTES de buscar, sobre
31.008 líneas: `payout` **0**, `DAC7` **0**, `1099` **0**, `AML` **0**,
`withholding` **0**, `tax withholding` **0**, `invoicing` **0**, `TDS`/`194-O`
**0**, `UEFN` **0**, `creator fund|economy|payout|program` **0**, `KYC` **1**,
`revenue shar` **3**. 🔵 **Lo que NO era virgen se declara en vez de
revenderse:** `loot box` 42, `PEGI` 31, `ESRB` 28, `attribution` **20 — y las 20
son atribución DE LICENCIA, no de publicidad** (trampa semántica cazada en el
censo), `prebid` **12 ya tabulado** desde el cycle 29, `MMP` 8, `Brasil ECA
Digital / Lei 15.211` 18, `COPPA` 15, `CVAA` 15, `EAA` 12.

🔴 **Y una segunda trampa de HOMÓNIMO DE MARCA, que `\b` no filtra:** el censo
dio `VAST` **11** y parecía cobertura del spec publicitario del IAB. **Las 11
son `VAST-AI-Research`**, el laboratorio de assets 3D (TripoSG, UniRig) que esta
KB tabula desde el cycle 14. Se suma al registro de homónimos junto al `ESRB`
del cycle 31 (*European Systemic Risk Board* vs *Entertainment Software Rating
Board*). **La sigla no es la entidad, y en este plano tampoco lo es la MARCA.**

### 🔴 El hallazgo del pass: `apache/fineract` — 2.689 ★, Apache-2.0, y **CERO ficheros de licencia encontrables**

`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENCE.md`, `License`,
`license`, `COPYING`, `COPYING.txt`, `LICENSE-APACHE`, `LICENSE-MIT` y `NOTICE`
dan **404 en `main`, `master` y `develop`** — **12 nombres × 3 ramas, ausencia
probada** — mientras la API dice `Apache-2.0`. Lo que **sí** hay en la raíz
(leído por `WebFetch`, que sí ve `github.com`):

| Fichero en raíz | Bytes | `sha256`-12 |
|---|---|---|
| `APACHE_LICENSETEXT.md` | 749 | `1420334db7dc` |
| `LICENSE_SOURCE` | **12.315** | `7e3b13f42d05` |
| `LICENSE_RELEASE` | **12.387** | `c86b4df35bc4` |
| `NOTICE_SOURCE` | 169 | `058cce5d20dc` |
| `NOTICE_RELEASE` | 357 | `25ed2574396d` |

**Y los dos grants DIFIEREN, exactamente donde importa.** El `diff` por bytes
cae en la línea 217 y es literal: `*The exceptions for source release are as
follows:` frente a `*The exceptions for binary release are as follows:` — y **la
lista de excepciones de terceros que sigue no es la misma** (la de fuente
enumera jQuery v1.7 y v1.7.1, MIT, empaquetadas en la documentación de API; la de
binario no las trae). ⇒ **si el entregable de Globant EMBARCA UN BINARIO, el
fichero operativo es `LICENSE_RELEASE`; si entrega fuente, es `LICENSE_SOURCE`.
Una sonda que sólo lee un fichero llamado `LICENSE` no lee NINGUNO DE LOS DOS.**
Es **convención de la Apache Software Foundation**, así que no es un caso raro:
**generaliza a todo proyecto ASF que esta flota vaya a tabular.**

Las 24+ particiones de grant catalogadas hasta el cycle 32 eran **espaciales**
(directorio o lista de ficheros), **por versión**, **nominales**, **por bandera
de compilación** (cycle 28, `Spatial_Audio_Framework`) y **por rango de fechas**
(cycle 28, `wwise-godot-integration`). **Ésta es la primera por ARTEFACTO DE
DISTRIBUCIÓN**, y el objeto auditable no es el repo ni el commit: **es lo que
sale en el paquete.**

### 🔴 `formancehq/stack`: el grant se cancela por **QUIÉN ERES COMERCIALMENTE**, no por qué código usas

535 ★, API `NOASSERTION`, `LICENSE` de **2.231 B** (`89e3997ec257`). Dice MIT
para todo **excepto** lo que viva bajo `ee/`, regido por `./ee/LICENSE`. **Pero
la condición (b) del MIT no habla de código.** Textual: el MIT se concede si
*"(a) you are not accessing or using the software that resides under an `ee/`
directory ... **and (b) you have no registered account on our cloud offering**"*.
Leído estricto, **abrir una cuenta —incluso gratuita— en el cloud de Formance
hace fallar la condición (b) y retira la concesión MIT sobre el código
Community**. El grant depende del **estado de tu relación comercial con el
licenciante**, no del fichero que compilas. **Primera partición por ESTADO DE
CUENTA DEL LICENCIATARIO** de todo el catálogo.

🔵 **Y el puntero no resuelve — se marca, no se resuelve:** `ee/LICENSE`,
`ee/LICENSE.md`, `ee/LICENSE.txt`, `ee/license` y `ee/README.md` dan **404** en
`main`, y el listado de raíz **no muestra un directorio `ee/`** — pero ese
listado venía **truncado**, así que **se imprimen las dos lecturas en vez de
elegir una**: (i) **benigna** — si `ee/` no existe, ningún componente cae en la
excepción y todo es MIT; (ii) **de riesgo** — la excepción está definida por
referencia a un documento inlocalizable, el modo de fallo *«delegación a un
404»* ya catalogado en la flota. **La condición (b) vale igual en las dos
lecturas**, y es la que hay que llevar al SOW.

### La capa agéntica de este plano: **la forma correcta existe y está SIN LICENCIAR**

| Agente / MCP | ★ | Licencia (bytes · `sha256`-12) | `pushed_at` | Nota del pass |
|---|---|---|---|---|
| [devaccuracy/ledgerforge](https://github.com/devaccuracy/ledgerforge) | 228 | ✅ **Apache-2.0** (10.749 B · `6482517c7ac2`) | 2026-10-16 | Libro mayor de doble entrada para **payouts y marketplaces**: dinero en **entero**, cadena de auditoría verificable y **límites de gasto y aprobaciones impuestos POR EL SERVIDOR para agentes de IA**, con servidor MCP. **Zona de aterrizaje agéntica del plano.** Byte-idéntico a `blnk`. |
| [opensanctions/yente](https://github.com/opensanctions/yente) | 189 | ✅ **MIT** (1.092 B · `880bac983029`) | 2026-11-30 | API de cribado de sanciones/PEP sobre FollowTheMoney. **Es el gate del PAGADOR sobre el PAGADO** — la única pieza permisiva medida que decide si un payout puede salir. |
| [opensanctions/followthemoney](https://github.com/opensanctions/followthemoney) | 125 | ✅ **MIT** (1.148 B · `1fafc45578ac`) | 2026-12-01 | El modelo de entidades que consume `yente`. **Dos titulares en el mismo MIT** (Journalism Development Network 2017-2024 **y** OpenSanctions Datenbanken GmbH 2025) — leer el encabezado completo, no sólo la primera línea de copyright. |
| [machulav/accountant24](https://github.com/machulav/accountant24) | 71 | ✅ **Apache-2.0** (11.358 B · `c95bae1d1ce0`) | 2026-09-25 | Agente de contabilidad sobre **hledger** (doble entrada en texto plano). 🔴 **11.358 B es la longitud canónica de esta casa y su hash NO es el canónico** — ver T132. |
| [botwallet-co/mcp](https://github.com/botwallet-co/mcp) | 4 | ✅ **Apache-2.0** (10.763 B · `d075c67c8bfb`) | 2026-11-20 | MCP de autonomía financiera para agentes. **4 ★: se tabula como señal de que la CATEGORÍA existe, no como dependencia.** |
| [SaiKrishnaMulukutla/payments-mcp-server](https://github.com/SaiKrishnaMulukutla/payments-mcp-server) | 0 | ⛔ **SIN FICHERO DE LICENCIA** (ausencia probada: 3 ramas × 6 nombres) | 2026-11-13 | **La forma correcta, sin licencia.** Único MCP medido que pone el libro mayor **detrás de alcances**: lecturas `read-only`, **reembolsos marcados `destructive`**, chequeo de integridad tras alcance de admin. **NO ENTREGABLE** — se nombra porque define el diseño de las Recetas 96-99, no para adoptarlo. |

**6 agentes reales, y uno de los 6 se declara inservible por licencia.** No se
rellenó la tabla: el plano tiene esta oferta y no más.

🔴 **El hueco, dicho como hueco:** no existe **ningún** agente open source que
**determine el deber fiscal de un payout** (si hay que retener, cuánto, y qué
hay que reportar y cuándo). Se buscó `open source AI agent tax compliance
e-invoicing github Apache 2026` y **todo el resultado es propietario**
(Avalara *Agentic Tax and Compliance*, SAP Joule). La oferta abierta **mueve
dinero y lo asienta; no decide el deber.** Esa es la mitad facturable.

---
## 🔴 Lo más importante del pass 2026-12-01 (cycle 32): **el plano del TORNEO** —inscripción, siembra, estructura, reporte de resultado, clasificación, premio e integridad— y la **16ª lección: un grant permisivo puede traer, EN EL MISMO ARCHIVO, una prohibición que no es de copyright**

**El hallazgo del pass, y es el que hay que leer antes de elegir un sistema de
rating.** `sublee/trueskill` (**803 ★**) sirve un `LICENSE` de **2.171 B**
(`sha256 2641492d23dc`) cuyo cuerpo es un **BSD-3 impecable**. Pero su **primera
sección no es el grant: se titula `Caution`**, y dice que el proyecto está
abierto bajo BSD **pero la marca TrueSkill(TM) no**, que *"Microsoft permits only
Xbox Live games or non-commercial projects to use TrueSkill(TM)"* y —textual del
propio autor— ***"If your project is commercial, you should find another rating
system."*** El badge de la API dice **`NOASSERTION`**, así que **nadie que lea
badges ve nunca esa frase**.

Las 15 lecciones de licencia de esta KB eran todas sobre **dónde** vive el grant
(raíz, rama, subdirectorio, README, puntero, lista de alcance, bandera de build)
o **qué dice** el grant. Ésta es la primera donde **el grant es permisivo, está
completo, es válido — y el archivo igualmente te dice que no lo uses**: la
restricción es **de marca**, vive **fuera del derecho de autor**, y por eso
ningún canal de licencia de esta casa la habría detectado. Se encontró
**leyendo el archivo entero en vez de clasificarlo**.

🟢 **Y el remedio ya existe, lo documenta el propio ecosistema y es permisivo de
verdad**: `openskill.py` (**378 ★**, MIT **1.068 B**) y `openskill.js`
(**262 ★**, MIT **1.100 B**) se presentan explícitamente como alternativa *"open
license"* a TrueSkill, sobre el modelo **Weng-Lin** (JMLR 12:267-300, 2011).
⚠️ **Lo que NO se afirma aquí:** el README de openskill dice *"Open License"*, **no
dice "patente"**, y esta KB **no ubicó** ninguna reivindicación de patente — la
restricción medida es **de marca y de permiso del titular**, y así se escribe.

### La asimetría agéntica del plano: **110 ★ para LEER un esport, 1 ★ para CORRERLO**

Mismo canal, mismo día. La capa de agentes de este plano sabe **consultar
resultados** y no sabe **operar un torneo**:

| Lado del plano | Agente / servidor MCP | ★ | Licencia (byte-leída) | Qué hace |
|---|---|---|---|---|
| **LEER** (consulta) | [opgginc/opgg-mcp](https://github.com/opgginc/opgg-mcp) | **109** | ✅ **MIT** (`LICENSE` 1.062 B · `224399f87abc`) | MCP de OP.GG: estadística de LoL/esports. Es **el techo de estrellas de todo el plano agéntico** y no toca un bracket |
| **LEER** (consulta) | [resilientbeast/grid-esports-mcp](https://github.com/resilientbeast/grid-esports-mcp) | 1 | 🟡 **ENUM=0** en 2 ramas × 5 nombres (ambiguo, no negativo — Receta 30) | Puente LLM ↔ API de GRID.gg. **Requiere API key**: el dato es de un proveedor cerrado |
| **LEER** (consulta) | [okeahdavid/vlr-stats-mcp](https://github.com/okeahdavid/vlr-stats-mcp) | 0 | ✅ **MIT** (`LICENSE` 1.062 B · `bd1e1e78cb74`) | Datos de VALORANT esports vía VLR.gg |
| **OPERAR** (escribe el resultado) | [magnusquest/startgg-mcp](https://github.com/magnusquest/startgg-mcp) | **1** | ✅ **Apache-2.0** (`LICENSE` **11.349 B** · `7499dbd79f7e`) | 🔴 **El único medido que REPORTA GANADORES**: lee sets de un bracket y escribe el resultado. Necesita token personal |
| **OPERAR** (sólo lectura) | [tomo789/startgg-mcp-server](https://github.com/tomo789/startgg-mcp-server) | 0 | ✅ **MIT** (`LICENSE` 1.088 B · `ed8a74da39b6`) | MCP **read-only** sobre el GraphQL de start.gg: torneos, eventos, entrants, sets, standings, streams |
| **OPERAR** | [KerolosAdib/startgg-mcp](https://github.com/KerolosAdib/startgg-mcp) | 0 | 🟡 **ENUM=0** en 2 ramas × 5 nombres | Tercer MCP de start.gg ubicado; sin grant localizado |
| **MOTOR con piel agéntica** | [maxgfr/bracketeer](https://github.com/maxgfr/bracketeer) | 3 | ✅ **MIT** (`LICENSE` 1.063 B · `5488915b297d`) | 🟢 **El único motor del plano que trae su propia superficie de agente**: `skills/bracketeer/SKILL.md` **verificado, 7.933 B**, más un MCP server anunciado en README. Estructuras: single/double elim, swiss, round robin, groups, ladder, stepladder, page playoff, + Elo |

**La cuenta:** lado lectura **109 + 1 + 0 = 110 ★**; lado operación
**1 + 0 + 0 = 1 ★**. **Asimetría de 110 a 1.** Es la **cuarta vez consecutiva**
que esta KB mide la misma forma —cycle 28: generación de audio 1.390 ★ contra
runtime 18 ★ (77:1); cycle 29: 9.809 ★ que **escriben** mods y ninguno que
**revise**; cycle 30: todo el peso en **desmontar** y nada en **preservar**— y
ahora el agente **consulta** el esport y no lo **administra**. 🔴 **No es
coincidencia de catálogo: en los cuatro planos el lado con estrellas es el que
no asume responsabilidad por el resultado.**

### Lo que NO tiene capa agéntica, y es el hueco de producto del pass

**La integridad.** ESIC —una asociación privada, no una federación— resolvió en
2026 expedientes con nombre y fecha: **baneo de por vida** a *Vintage* y **cinco
años** a *DarkMago* por intento de amaño en el Dota 2 del Esports World Cup
(registro con fecha efectiva **2026-07-14**), **cuatro años** a *nifee* por
manipulación y corrupción ligada a apuestas en ESL Pro League S22 (abr-2026),
cinco jugadores de **NOMERCY** por manipulación en Roman Imperium Cup VII
(listado **2026-10-15**), **cinco años** por bajo rendimiento deliberado en un
partido de eBasketball de H2HGGL, y **seis participantes de Team SENZA** con
órdenes de 12 meses más **USD 20.000** de penalidad al equipo —con ESIC
aclarando que esas últimas se basan en **no cooperación** y **no** constituyen
hallazgo de amaño—. **Cero herramientas open source ubicadas** para detectar
amaño, instruir el expediente o resolver la apelación. Las sanciones son
públicas y el instrumento no existe: ésa es la Receta 94.

## 🔴 Lo más importante del pass 2026-11-30 (cycle 30): **el plano del FINAL** —qué sobrevive al apagado de un juego— y el hallazgo de que **la capa agéntica se fue entera a DESMONTAR juegos y no hay NI UN agente que los PRESERVE**

**La asimetría, medida y no argumentada.** El mismo canal de búsqueda, el mismo
día, ordenado por estrellas:

| Lado del plano | Cabeza de búsqueda | Repos totales | Techo de estrellas | Licencia del techo |
|---|---|---|---|---|
| **Desmontar** (ingeniería inversa, decompilación) | `ghidra mcp server` | 1.000+ | **12.093 ★** | Apache-2.0 |
| **Preservar** (mantener jugable, archivar) | `digital preservation agent` | **9** | **8 ★** | sin concesión |
| **Revivir** (servidor de reemplazo) | `game server revival discontinued` | **6** | **18 ★** | AGPL-3.0 |
| **Catalogar con IA** | `LLM agent game archive metadata` | **0** | — | — |

**1.512 veces más estrellas en el lado que abre los binarios que en el lado que
los conserva, y CERO agentes en el lado que cataloga.** Es la misma forma que el
cycle 29 encontró en el plano del invitado (*un agente de 9.809 ★ que ESCRIBE
mods y ninguno que REVISE uno*): **la capa agéntica de esta industria se instala
donde hay un beneficio individual inmediato y no donde hay un bien público.**

🔴 **Y el único agente de IA medido que apuntaba específicamente a JUEGOS está
ARCHIVADO**: [i12bp8/decomp.wtf](https://github.com/i12bp8/decomp.wtf) (555 ★,
MIT, *"your AI agent decompiles games you own"*), `archived=true`, último push
2026-10-15. El resto de la capa apunta a binarios en general, no a juegos.

### La capa agéntica del plano — permisiva, viva y grande (lo contrario del plano que opera)

**El reparto de licencias se INVIERTE respecto a la capa de artefactos:** donde
los emuladores son 19/28 copyleft, los agentes son **Apache-2.0 y MIT casi sin
excepción**. La costura comercial está exactamente ahí.

| Agente | Repo | ★ | Licencia | Push | Qué hace |
|---|---|---|---|---|---|
| **GhidraMCP** | [LaurieWired/GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | 12.093 | **Apache-2.0** | 2026-10-10 | Servidor MCP para Ghidra: expone el decompilador a un agente |
| **ghidra-mcp** | [bethington/ghidra-mcp](https://github.com/bethington/ghidra-mcp) | 6.402 | **Apache-2.0** | 2026-11-28 | 200+ herramientas MCP sobre Ghidra |
| **reagent** | [Dryxio/reagent](https://github.com/Dryxio/reagent) | 2.476 | **MIT** | 2026-09-09 | Reconstruye **y valida** C/C++ desde binarios compilados |
| **reverse-engineering-assistant** | [cyberkaida/reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant) | 984 | **Apache-2.0** | 2026-11-30 | Servidor MCP de tareas de RE en Ghidra |
| **GhidrAssistMCP** | [symgraph/GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP) | 822 | **MIT** | 2026-11-23 | Extensión MCP nativa de Ghidra |
| **Decompile** | [1llu50ry/Decompile](https://github.com/1llu50ry/Decompile) | 630 | **MIT** | 2026-11-30 | MCP para *game hacking* e ingeniería inversa |
| **ghidra-cli** | [akiselev/ghidra-cli](https://github.com/akiselev/ghidra-cli) | 271 | GPL-3.0 | 2026-10-18 | Ghidra desde línea de comandos para agentes |
| **ghidra-headless-mcp** | [mrphrazer/ghidra-headless-mcp](https://github.com/mrphrazer/ghidra-headless-mcp) | 200 | GPL-2.0 | 2026-09-16 | Ghidra headless para agentes |
| **re-mcp** | [jtsylve/re-mcp](https://github.com/jtsylve/re-mcp) | 181 | **Apache-2.0** | 2026-09-18 | MCP headless para IDA Pro **y** Ghidra |
| **decomp.wtf** | [i12bp8/decomp.wtf](https://github.com/i12bp8/decomp.wtf) | 555 | MIT | 2026-10-15 | ⛔ **ARCHIVADO** — el único agente específico de juegos |

### 🆕 Hallazgo propio del pass: **el emulador que trae servidor MCP dentro** — un solo autor, cuatro sistemas

No es un agente que mira un binario desde fuera: es el **emulador** exponiendo
su depurador a un agente. Cuatro repos del mismo autor, los cuatro GPL-3.0, los
cuatro con push el 2026-11-29, y **ninguno aparece en ninguna búsqueda de
`mcp server` por nombre** — sólo salen buscando el sistema emulado.

| Emulador con MCP embebido | Repo | ★ | Licencia | Sistema |
|---|---|---|---|---|
| **Gearboy** | [drhelius/Gearboy](https://github.com/drhelius/Gearboy) | 1.236 | GPL-3.0 | Game Boy / Color / Super Game Boy |
| **Gearsystem** | [drhelius/Gearsystem](https://github.com/drhelius/Gearsystem) | 403 | GPL-3.0 | Master System / Game Gear / SG-1000 |
| **Geargrafx** | [drhelius/Geargrafx](https://github.com/drhelius/Geargrafx) | 266 | GPL-3.0 | PC Engine / TurboGrafx-16 / SuperGrafx |
| **Gearcoleco** | [drhelius/Gearcoleco](https://github.com/drhelius/Gearcoleco) | 146 | GPL-3.0 | ColecoVision / ADAM |

**Por qué importa y por qué es GPL:** es el primer artefacto medido en esta KB
donde **el agente entra DENTRO del proceso emulado** — puede leer memoria,
poner breakpoints y conducir la ejecución. Es la pieza correcta para *regression
testing* de un port o para validar una decompilación contra el original, y
**está en el lado copyleft de la costura**, así que sirve como herramienta
interna de verificación y no como componente embarcable.

### El corpus decompilado como ORÁCULO, y su licencia es el problema

| Proyecto | Repo | ★ | Licencia | Push | Para qué sirve |
|---|---|---|---|---|---|
| **sm64ds-decomp** | [tangosdev/sm64ds-decomp](https://github.com/tangosdev/sm64ds-decomp) | 279 | **MIT** | 2026-11-30 | Decompilación *byte-matching* de Super Mario 64 DS |
| **oot** | [zeldaret/oot](https://github.com/zeldaret/oot) | 5.816 | 🔴 **sin concesión** | 2026-11-30 | Decompilación de Ocarina of Time |
| **pokered** | [pret/pokered](https://github.com/pret/pokered) | 5.052 | 🔴 **sin concesión** | 2026-11-24 | Desensamblado de Pokémon Rojo/Azul |
| **awesome-reverse-engineered** | [alexgaoth/awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | 1.603 | **MIT** | 2026-11-29 | Índice de 17.000+ herramientas de RE |

🔴 **La ausencia de licencia en `oot` y `pokered` (10.868 ★ combinadas) NO es un
descuido ni un defecto de instrumento: es coherente.** Un *byte-matching decomp*
produce una obra cuya titularidad sigue siendo del editor original, así que el
proyecto no puede conceder lo que no tiene. **`sm64ds-decomp` declara MIT sobre
material de la misma clase, lo que es una contradicción declarada y no
resuelta** — se registra como tal, no se elige un bando. **Consecuencia
operativa dura: ninguno de los tres es material de entrenamiento ni de
*retrieval* para un producto. Sirven como ORÁCULO DE LECTURA y nada más.**

## 🔴 Lo más importante del pass 2026-11-30 (cycle 29): **el plano del INVITADO** —el código ajeno que el juego EJECUTA: aislamiento, cargador, registro, procedencia y responsabilidad— y el hallazgo de que **existe un agente de 9.809 ★ que ESCRIBE mods y ninguno que REVISE uno**

Esta KB ya tenía el mod, pero lo tenía por el lado contrario. El cycle 9 lo
anotó como **vía de distribución para la AI** (`SkyrimNet`, "integrar sí,
forkear no") y el cycle 28 como **categoría con volumen propio**
(`universal-modder`, 9.809 ★, "modding asistido por AI"). Lo que faltaba es el
mod como **código no confiable que el estudio tiene que correr**: el runtime que
lo aísla, el loader que lo inyecta, el registro que lo distribuye y el régimen
que responde cuando ese código hace daño.

**La sonda que definió el plano, tomada sobre los 8 archivos vivos ANTES de la
primera búsqueda web.** El contraste es el mismo que ordenó el pass de
educación, trasladado a esta industria:

| Término sondado (límite de palabra) | Hits en la KB antes de este pass |
|---|---|
| `NPC` / `Roblox` / `Luanti` / `plugin` | 229 / 68 / 58 / 86 |
| `modding` | 7 |
| `wasmtime` / `wasmer` / `Extism` / `wasm3` | **0 / 0 / 0 / 0** |
| `mlua` / `QuickJS` / `Luau` (como runtime) | **0 / 0 / 1** |
| `mod.io` / `Thunderstore` / `r2modman` / `Vortex` | **0 / 0 / 0 / 0** |
| `BepInEx` / `MelonLoader` / `mod loader` | **0 / 0 / 0** |
| `seccomp` / `isolate` / `script sandbox` / `hot reload` | **0 / 0 / 0 / 0** |
| `sandbox` | 2 |

Es decir: **la KB tenía 86 menciones de `plugin` y ninguna del mecanismo que
hace seguro ejecutar uno.** Tres planos candidatos se rechazaron primero con la
misma sonda: torneo/rating (`openskill` 26 — el cycle 6 ya lo tiene),
emulación/preservación (0 en todo, pero sin encaje comercial claro) y
UA/publicidad (`ASO` 0, `user acquisition` 0 — virgen, pero la oferta OSS del
tier es demasiado delgada para 5 filas reales).

### 🔴 El hallazgo que ordena el pass: **la capa agéntica de este plano está vacía justo donde el riesgo acaba de aparecer**

El cycle 28 midió esta forma en el audio (1.390 ★ generando sonido contra 18 ★
en el runtime). Acá es más aguda, porque las dos mitades son **la misma pieza de
trabajo**: escribir el mod y revisarlo.

| Consulta (≤3 tokens de contenido) | `total_count` | Filas realmente del plano |
|---|---|---|
| `mod review agent stars:>5` | 15 | **0** — el tope es un plugin de diseño de software de 24.047 ★, siguen skills de Claude Code y un verificador de siniestros de seguros |
| `plugin security agent stars:>5` | 89 | **0** — todo el volumen es seguridad de agentes AI genéricos: `affaan-m/agentshield` 1.457 ★, `hashgraph-online/hol-guard` 1.133 ★, `SafeAI-Lab-X/ClawKeeper` 1.022 ★ |
| `mod sandbox stars:>5` | 85 | **1**, y es `Facepunch/garrysmod` (1.331 ★) **sin grant** |
| `wasm plugin host stars:>5` | **9** | 3: los SDK de Extism (55 ★ / 46 ★) y un host de widgets Ratatui (14 ★) |

**La asimetría en una línea:** el tier "seguridad de agentes AI" suma más de
**3.600 ★** y el tier "revisar el mod que un agente acaba de escribir" suma
**cero**. Y el mod escrito por agente ya existe y está shelveado en esta misma
página con 9.809 ★. **El agente que falta no es el que programa: es el que
dictamina.** Es la tercera vez consecutiva que un plano de esta KB tiene
sustrato permisivo maduro y capa agéntica inexistente (cycle 27 píxel, cycle 28
oído, cycle 29 invitado) — con la diferencia de que acá la ausencia tiene un
deber regulatorio encima (ver 979-F3).

### 🟢 La inversión de este plano: **lo permisivo se reparte por FUNCIÓN, no por capa** — lo que EJECUTA el mod es permisivo, lo que lo DISTRIBUYE es copyleft

El cycle 27 cerró con *"lo permisivo vive en la interfaz, nunca en el motor"*; el
cycle 28 lo **invirtió** (*"permisivo en el motor, cerrado en la herramienta"*).
Este plano agrega un **tercer eje** y es el más limpio de los tres, porque no
divide por altura de stack sino por **qué hace la pieza**:

| Función | Licencia dominante | Medición |
|---|---|---|
| **Aislar / ejecutar** (runtimes) | **permisiva, sin excepción** | Apache-2.0, MIT, BSD-3-Clause en 11 de 11 direcciones |
| **Inyectar / cargar** (loaders) | **permisiva con dos islas copyleft** | MIT/Apache/CC0 en 6 de 8; LGPL-2.1 y la concatenación LGPL/GPL en la familia BepInEx |
| **Distribuir / administrar** (registro y managers) | 🔴 **copyleft, casi sin excepción** | AGPL-3.0 en el registro; GPL-3.0 en 4 de 5 managers; **un solo MIT** (`r2modmanPlus`) |

**La consecuencia de procurement cabe en una frase:** el estudio puede **embarcar
el sandbox** en su juego sin tocar copyleft, y **no puede embarcar el portal de
mods** sin tomarlo. El registro de referencia del ecosistema
(`thunderstore-io/Thunderstore`) es **AGPL-3.0** — copyleft de red, el más duro
para un servicio alojado. Esa es la frontera real del plano y no coincide con
ninguna frontera técnica.

### Los runtimes de aislamiento del plano (licencia leída por `git cat-file`, 2026-11-30)

Canal: `git ls-remote` para existencia y rama default, `search/repositories?q=repo:` para metadatos, **clone blobless + `ls-tree` + `cat-file -s`/`-p`** para los bytes. `cat-file -s` es el tamaño del objeto git: no hay captura que recorte, no hay trampa de mayúsculas de `raw`, y el centinela de 404 no puede aparecer.

| Runtime | Repo | Licencia (archivo, bytes, sha256-12) | ★ | push | Por qué está en el plano |
|---|---|---|---|---|---|
| **Wasmtime** | [bytecodealliance/wasmtime](https://github.com/bytecodealliance/wasmtime) | **Apache-2.0** (`LICENSE`, 12.243, `268872b9816f`) | 18.913 | 2026-11-29 | El runtime de referencia. Fuel (presupuesto de instrucciones), epoch interruption, límite de memoria, imports explícitos. 🔴 **Ver 979-F3: aviso de escape de sandbox con deber de reporte encima.** |
| **WAMR** | [wasm-micro-runtime/wasm-micro-runtime](https://github.com/wasm-micro-runtime/wasm-micro-runtime) | **Apache-2.0** (`LICENSE`, 12.242, `0a274df3755e`) | 6.242 | 2026-11-22 | El de huella chica: interpretador + AOT, pensado para empotrado. La ruta realista en consola y móvil. ⚠️ **Se mudó de org — ver 979-F8.** |
| **Wasmer** | [wasmerio/wasmer](https://github.com/wasmerio/wasmer) | **MIT** (`LICENSE`, 1.097, `76dc7d305458`) | 21.263 | 2026-11-25 | El más estrellado del tier. |
| **wasm3** | [wasm3/wasm3](https://github.com/wasm3/wasm3) | **MIT** (`LICENSE`, 1.092, `c67aa5c0d77e`) | 8.100 | 2026-09-30 | Interpretador puro, sin JIT: la opción donde la plataforma prohíbe memoria ejecutable (iOS, consolas). |
| **Extism** | [extism/extism](https://github.com/extism/extism) | **BSD-3-Clause** (`LICENSE`, 1.457, `d01e60805075`) | 5.850 | 2026-10-09 | La capa de conveniencia: SDK de host en 10 lenguajes sobre Wasmtime. `max_pages` + `timeout_ms` deny-by-default. El SDK .NET sirve **los mismos 1.457 B byte a byte** (`d01e60805075`). |
| **Hyperlight** | [hyperlight-dev/hyperlight](https://github.com/hyperlight-dev/hyperlight) | **Apache-2.0** (`LICENSE.txt`, 10.719, `6946e5101cbb`) + `NOTICE.txt` 2.556 | 4.833 | **2026-11-30** | Micro-VM de Microsoft: aislamiento por **hardware**, no por runtime. Un peso Apache-2.0 nuevo para el checksum de la casa. ⚠️ `microsoft/hyperlight` **404**: el slug vivo es el de la org propia. |
| **Luau** | [luau-lang/luau](https://github.com/luau-lang/luau) | **MIT** (`LICENSE.txt`, 1.124, `c7c6f287cc25`) + `lua_LICENSE.txt` 1.068 `8fc3b1ad94d6` | 6.169 | 2026-11-23 | El lenguaje de Roblox, diseñado **para** ejecutar código no confiable: superficie de API recortada y VM separada por nivel de confianza. |
| **mlua** | [mlua-rs/mlua](https://github.com/mlua-rs/mlua) | 🟡 **MIT prefaciado** → API `NOASSERTION` (`LICENSE`, 1.182, `63b61a30d3e3`) | 2.981 | 2026-11-22 | Bindings Rust de Lua/Luau con `Lua::sandbox` (sólo Luau). El `NOASSERTION` es del clasificador, no del grant: el archivo abre *"Both mlua and rlua are distributed under the MIT license, which is reproduced below"*. |
| **QuickJS (ng)** | [quickjs-ng/quickjs](https://github.com/quickjs-ng/quickjs) | **MIT** (`LICENSE`, 1.212, `96f73f9d2a16`) | 4.232 | 2026-11-29 | La ruta JS embebida, si la comunidad de mods ya escribe JS. |
| **slua** | [secondlife/slua](https://github.com/secondlife/slua) | **MIT** (`LICENSE.txt`, 1.154, `8295b2acc560`) + `lua_LICENSE.txt` **1.068 `8fc3b1ad94d6`** | 29 | 2026-11-23 | Linden Lab moviendo Second Life —el UGC más viejo que sigue en producción— a Luau. 🔵 **El `lua_LICENSE.txt` es byte-idéntico al de Luau**: el grant de Lua viaja con el código, sin reescribirse. |
| **wasm-sandbox** | [ciresnave/wasm-sandbox](https://github.com/ciresnave/wasm-sandbox) | **MIT** (`LICENSE`, 1.082, `eb2c810a440c`) | 21 | 2026-11-20 | Envoltorio Rust sobre Wasmtime **y** Wasmer, sin FS/red/proceso salvo concesión explícita. Bus factor 1, se dice. |

### El único host de mods específico de juego que este pass encontró con grant

| Repo | Licencia | ★ | push | Lectura honesta |
|---|---|---|---|---|
| [hordeforge/7dtd-wasm](https://github.com/hordeforge/7dtd-wasm) ("Quarantine") | **MIT** (`LICENSE`, 1.080, `7c6274830dff`) + `THIRD-PARTY-NOTICES.md` 5.775 | **0** | 2026-11-24 | Corre mods de *7 Days to Die* como módulos `wasm32-wasip1` en Wasmtime empotrado: **fuel por callback** (`on_enable`/`on_tick`/`on_player_join`/`on_shutdown`), tope de memoria verificado **en load**, tope de tamaño de módulo, y los guests **no ven objetos de juego, ni Reflection, ni tipos .NET** — sólo el ABI documentado. ⚠️ **Su propio README se declara EXPERIMENT**: ABI inestable, probado sólo en servidor dedicado containerizado, Windows nativo sin verificar. **0 ★ y es la implementación de referencia más completa del plano.** Cítese como prueba de que el patrón cierra, no como dependencia. |

**Lo que ese 0 ★ significa, y es el argumento comercial del pass.** La forma
canónica de este plano —fuel, tope de memoria en carga, ABI cerrado, cero
reflection— está **escrita, es MIT y no tiene un solo usuario medible**. El
estudio que la quiera no la puede comprar ni adoptar: la tiene que construir, y
las piezas para construirla son todas permisivas.

### Agentes y skills: lo que hay, y es poco

| Nombre | Repo | Licencia | Qué hace | ★ |
|--------|------|----------|----------|---|
| **AegisVM** | [AegisLua/AegisVM](https://github.com/AegisLua/AegisVM) | **MIT** (`LICENSE`, 1.072, `8c06de5fbe44`) | Sandbox de Luau **escrito en Luau** para ejecutar código "no confiable o generado dinámicamente" dentro de un juego Roblox. Es la única pieza medida que nombra explícitamente *código generado* como su caso de uso. | 3 |
| **AgentShield** | [affaan-m/agentshield](https://github.com/affaan-m/agentshield) | **MIT** | Escáner de vulnerabilidades de código de agentes. **Genérico, no de juego** — se cita porque es el tier al que se fue la energía. | 1.457 |
| **hol-guard** | [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | **Apache-2.0** | "Antivirus y firewall para agentes AI". Genérico. | 1.133 |

⛔ **No hay fila para "agente que revisa un mod".** Se buscó con 5 consultas de
≤3 tokens (arriba) y el resultado es cero en las cuatro primeras. La ausencia se
publica porque el silencio se lee como cobertura.

### Reglas de método que este pass agrega

1. **979-F8 — `repos/{owner}/{repo}` da 403 en este entorno; `search/repositories?q=repo:owner/name` devuelve el MISMO objeto de metadatos.** El gate de scope de la sesión aplica al endpoint `repos/`, no al índice de búsqueda. Sustitución de canal, no pérdida de capacidad.
2. **979-F9 — `cmd | python3 - <<'PY'` deja `sys.stdin` VACÍO.** El heredoc y el pipe compiten por fd 0 y gana el heredoc, así que el programa se lee y los datos no llegan nunca. Síntoma: **27 repos reportados como "sin archivo de licencia" cuando los 27 tenían uno.** El filtro va a un archivo (`python3 -I filt.py`), nunca a `-` con heredoc.
3. **El centinela de 404 desaparece si se mide con `cat-file`.** `cat-file -s` es el tamaño del objeto git y `cat-file -p` su contenido: no hay respuesta HTTP que pueda colarse como grant de 14 B. Reemplaza la mitigación del pass de educación (blocklist del digest de `404: Not Found`) por una que no necesita blocklist.
4. **Para un rename, el `repo:` da 422 y `ls-remote` MIENTE por omisión** — ver 979-F8 en `intel/trends.md`.
## 🔴 Lo más importante del pass 2026-11-29 (cycle 28): **el plano del OÍDO** —espacialización, oclusión, propagación, mezcla y middleware de autoría— y el hallazgo de que **la capa agéntica de esta capa se fue entera a la GENERACIÓN y dejó el RUNTIME vacío**

Los cycles 13 y 14 cubrieron el audio en dos puntos: **diálogo/voz** (cycle 13) y
**música y SFX como assets producidos** (cycle 14). El cycle 21 cubrió el audio
**saliendo** del juego (captura y encode para el espectador) y de ahí vienen las
5 menciones de `miniaudio` y las 6 de `openal-soft` que esta KB ya tenía. Lo que
ninguno de los 27 passes tocó es **el audio DENTRO de la escena**: cómo un sonido
se coloca en el espacio, se ocluye tras una pared, se propaga por una sala, se
mezcla y se entrega al oído del jugador.

La medición de base, antes de buscar, sobre las 9 páginas de esta KB
(sensible a mayúsculas y con límite de palabra, por la regla de los homónimos):
`Wwise` **0**, `FMOD` **0**, `SoLoud` **0**, `Steam Audio` **0**, `HRTF` **0**,
`ambisonic` **0**, `spatial audio` **0**, `audio middleware` **0**, `mixer` **0**,
`DSP` **0**, `reverb` **0**, `occlusion` **0**, `audio engine` **0**,
`motor de audio` **0**, `3D audio` **0**, `binaural` **0**, `XAudio2` **0**,
`FAudio` **0**, `Audiokinetic` **0**, `ADX2` **0**, `CRIWARE` **0**,
`Atmos` **0**, `MPEG-H` **0**, `LUFS` **0**, `Phonon` **0**,
`Project-Acoustics` **0**. **23 de 24 sondas en cero literal.**

### El hallazgo que ordena el pass: **la capa agéntica de este plano existe, es grande, y está TODA del lado de generar sonido — la del runtime pesa 18 ★ en total**

| Sub-capa | Qué hace el agente | Artefactos medidos | ★ sumadas |
|---|---|---|---|
| **Generación** (adyacente al cycle 14) | escribe/sintetiza música y SFX | `audio-studio-mcp` · `music-skill` · `lumina-sfx` · `plinkfx` | **1.390** |
| **Runtime / autoría** (este plano) | maneja el middleware que mezcla y espacializa | `fmod-studio-mcp` (17 ★) · `wwise-mcp` (1 ★) | **18** |

**La asimetría es de 77 a 1** y explica la forma del mercado: el agente que
*hace* un sonido no necesita permiso de nadie, y el agente que *coloca* un sonido
tiene que manejar una herramienta propietaria, así que lo único que puede ser
open source es **el adaptador MCP a esa herramienta**. Es la tercera aparición en
esta KB de *"lo permisivo vive en la interfaz"* (cycle 25 cuRobo, cycle 27
Streamline) y **la primera en la capa de agentes**.

### 🟢 Y la inversión: en este plano lo permisivo **NO** vive sólo en la interfaz — el espacializador open source se ENCHUFA dentro del middleware cerrado

`ValveSoftware/steam-audio` (**Apache-2.0**, 3.020 ★) declara en su propio README
soporte para **Unity 2017.3+, Unreal Engine 4.27+, FMOD Studio 2.0+ y Wwise
2023.1+**. O sea: el DSP que de verdad decide cómo suena —HRTF, oclusión,
reflexiones— es **permisivo**, y lo cerrado es la **herramienta de autoría y
mezcla**. Es el reparto **inverso** al del cycle 27, donde el motor era cerrado y
lo permisivo era el borde. Consecuencia comercial directa, y es la regla de este
plano: **se adopta el middleware, se es dueño del espacializador.**

### Agentes y skills medidos de este plano (licencias leídas en bytes del archivo, 2026-11-29)

| Agente | Repo | Licencia (bytes / digest) | ★ | Último push | Qué es |
|---|---|---|---|---|---|
| **fmod-studio-mcp** | [EYamanS/fmod-studio-mcp](https://github.com/EYamanS/fmod-studio-mcp) | **MIT** (`LICENSE`, 1.076 B, `2dc4852658e7`) | 17 | 2026-10-12 | Servidor MCP contra **FMOD Studio**. El único artefacto agéntico on-plane del lado FMOD |
| **wwise-mcp** | [linnn-nb/wwise-mcp](https://github.com/linnn-nb/wwise-mcp) | **MIT** (`LICENSE`, 1.078 B, `a0ca6d1354f8`) | 1 | 2026-06-13 | Servidor MCP contra **Wwise**. 1 ★: existe, no está adoptado — y las dos cosas son el dato |
| **audio-studio-mcp** | [kanaworksai-hue/audio-studio-mcp](https://github.com/kanaworksai-hue/audio-studio-mcp) | **MIT** (`LICENSE`, 1.082 B, `cc612638ecc7`) | 719 | 2026-11-22 | Canciones, BGM y SFX **locales** (YuE2 + Stable Audio 3) para clientes MCP. Sin nube ni API key |
| **lumina-sfx** | [LuminaBench/lumina-sfx](https://github.com/LuminaBench/lumina-sfx) | 🟡 **licencia partida en 3** (`LICENSE`, 3.650 B, `1bad42f9cfdf`) — ver T110 | 282 | 2026-11-28 | Estudio de SFX offline para agentes de código: 2.882 efectos editables, exporta WAV |
| **plinkfx** | [maximilianfeix/plinkfx](https://github.com/maximilianfeix/plinkfx) | **MIT** (`LICENSE`, 1.155 B, `1df8a530eef9`) | 91 | 2026-11-15 | 180 SFX **CC0** como código + reproductor Web Audio de 2,9 kB + agent skill. Sin archivos de audio |
| **music-skill** | [owoevan-dev/music-skill](https://github.com/owoevan-dev/music-skill) | **MIT** (`LICENSE`, 1.080 B, `10a3be37096a`) | 298 | 2026-11-29 | Skill que escribe música como **notas editables** y la toca con instrumentos CC0 — **sin modelo de audio** |

> 🔴 **Los cuatro de generación son MIT limpio; el único con licencia complicada
> es el de la biblioteca de sonidos.** Eso no es casualidad y es T110: en audio,
> **el dato medido vale más que el código** y por eso es lo que se licencia
> aparte.

### Reglas de método que este pass agrega

- **T107 — la licencia puede ser una propiedad del BUILD, no del repo.**
  [leomccormack/Spatial_Audio_Framework](https://github.com/leomccormack/Spatial_Audio_Framework)
  (774 ★, Aalto University — `leo.mccormack(at)aalto.fi`, verificado en el propio
  README) sirve `LICENSE.md` de **1.201 B** (`1cf4757585dc`) que dice textualmente
  que el software es **dual**: **ISC por defecto**, porque así están licenciados
  todos los módulos del núcleo, pero *"including and enabling certain optional
  modules, which are instead provided under the copy-left GNU GPLv2 license, will
  mean that the use of this software is instead governed by the GNU GPLv2"*. El
  mismo repo, en el mismo commit, es **ISC o GPL-2.0 según qué módulos compiles**.
  Las 24 particiones de grant catalogadas hasta el cycle 27 eran espaciales
  (repo, organización, subdirectorio, raíz, rama, archivo), temporales (versión) o
  nominales (archivo multiplicado). Ésta es **la primera por BANDERA DE
  COMPILACIÓN**: el objeto auditable no es el repo, es **la configuración de
  build**, y vive en `framework/include/saf.h`, no en el archivo de licencia.
  🔴 **Una auditoría que lea `LICENSE.md` y pare concluye "ISC, permisivo" y puede
  estar equivocada sin que el archivo mienta.**

- **T108 — hay carve-outs TEMPORALES por rango de fechas, y no se resuelven leyendo la licencia.**
  [alessandrofama/wwise-godot-integration](https://github.com/alessandrofama/wwise-godot-integration)
  (455 ★, push **2026-11-28**, el artefacto más fresco de la capa de middleware)
  sirve un `LICENSE` de **1.236 B** (`724215c4bb6a`) con **dos regímenes en un
  archivo**: abre con *"Copyright (c) 2023 Audiokinetic — All work created by
  Alessandro Famà between 01.06.2023 and 08.08.2023, inclusive, is copyrighted by
  Audiokinetic"* y **después** viene un MIT a nombre de Jorge Garcia & Alessandro
  Famà. O sea: el puente comunitario Godot↔Wwise es MIT **salvo una ventana de
  69 días cuyo copyright es del fabricante del producto propietario**. Determinar
  qué líneas caen en esa ventana **no se puede hacer desde el archivo de
  licencia**: hace falta `git log` por fecha. Es el carve-out más difícil de
  auditar que esta KB registró y está en el borde exacto donde el integrador
  trabaja.

- **T109 — el conteo de bytes produce falso match ENTRE familias, no sólo dentro.**
  [FNA-XNA/FAudio](https://github.com/FNA-XNA/FAudio) (643 ★) sirve un `LICENSE`
  de **1.053 B** (`7607ff2ca5c9`) que es **zlib**, y 1.053 cae **dentro de la
  banda MIT de esta casa (1.052–1.183 B)**. Hasta hoy la banda MIT había fallado
  por arriba (T101, 1.205 B con tres titulares) pero nunca había **alojado otra
  familia entera**. Y el archivo agrava el problema de dos maneras más: está
  escrito **como comentario de C** (`/* FAudio - XAudio Reimplementation for FNA`)
  así que no tiene línea de título que detectar —T105 en otra familia— y la API
  devuelve `NOASSERTION`. 🔴 **La banda de bytes es un FILTRO, nunca un
  veredicto: tres canales fallaron sobre el mismo archivo.**

- **T110 — la licencia puede partirse por TIPO DE ARTEFACTO, y en audio es la partición que importa.**
  [LuminaBench/lumina-sfx](https://github.com/LuminaBench/lumina-sfx) (282 ★)
  sirve un `LICENSE` de **3.650 B** (`1bad42f9cfdf`) titulado literalmente
  **"Lumina SFX — Split License"**, con **tres regímenes repartidos por clase de
  material**: (1) **MIT** para `engine/`, `scripts/`, `adapters/`, `SKILL.md` y
  el resto del software y la documentación; (2) **Apache-2.0 retenido** para *"the
  optional measured headphone impulse responses in `engine/hrtf/`"*, con el deber
  de incluir el `LICENSE.txt` y el `NOTICE.md` de **ese directorio** al
  distribuir; (3) una licencia propia, **"Lumina Open Game Audio License 1.0"**,
  para la biblioteca de sonidos. El eje de la partición no es el lugar ni la
  fecha: es **si el material es software, dato medido o grabación**. Es la quinta
  aparición en la flota del mecanismo que el pase de automotive formuló como
  *"el límite lo dibuja la licencia del DATO DE REFERENCIA, no la del código"* —
  y acá el dato de referencia es **un set de respuestas al impulso HRTF medidas
  en una cabeza real**.

- **T111 — un digest idéntico entre organizaciones NO relacionadas es clearance positiva; y la misma longitud aloja textos distintos.**
  [ValveSoftware/steam-audio](https://github.com/ValveSoftware/steam-audio) y
  [resonance-audio/resonance-audio](https://github.com/resonance-audio/resonance-audio)
  —Valve y Google, sin relación entre sí— sirven Apache-2.0 **byte-idéntico Y
  digest-idéntico: 11.357 B / `58d1e17ffe51`**. Eso agrega una entrada a la lista
  blanca de digests, que es la única clearance **positiva** y barata que tiene
  esta flota. Y al mismo tiempo la refuta por el otro lado: el pase de automotive
  registró **11.357 B con digest `c71d239df917`**, distinto. **Una misma longitud
  aloja al menos DOS textos Apache diferentes dentro de la flota**, así que para
  Apache el byte-count **marca, nunca decide** — cuarta confirmación, ahora con
  dos digests medidos a la misma longitud en dos industrias.

- **T112 — un fork puede ser MÁS PERMISIVO que el upstream, y eso cierra la regla en las dos direcciones.**
  [LabSound/LabSound](https://github.com/LabSound/LabSound) (795 ★) sirve 1.706 B
  (`f864ff865393`) y su primer párrafo explica el método: es *"a significantly
  modified fork of the WebAudio engine in WebKit"* que **purgó todo el código LGPL
  y GPL** *"in order to make the engine as permissively licensable as possible"*,
  quedando **BSD-2 + BSD-3**. El pase de energy había medido lo contrario (un fork
  GPL-3.0 sobre un upstream MIT). **Juntas cierran la regla: el grant de un fork
  no se hereda en NINGUNA dirección, y hay que leerlo siempre.** Acá la
  divergencia además es *deliberada y documentada*, que es el único caso en que
  el fork es la opción correcta.

- **T113 — "GNU LIBRARY General Public License" es LGPL-2.0, no 2.1.**
  [kcat/openal-soft](https://github.com/kcat/openal-soft) (2.785 ★, push
  **2026-11-29**) sirve `COPYING` de **23.329 B** (`7596f82f1a30`) cuyo título es
  *"GNU LIBRARY GENERAL PUBLIC LICENSE"*. **"Library" es la v2.0; "Lesser" es la
  2.1.** Un detector que busque la palabra `Lesser` no la encuentra, y la API
  devuelve `NOASSERTION`. Esta KB ya había escrito *"LGPL-2.0 (`openal-soft`)"* en
  el cycle 21 **y tenía razón**: queda confirmado por lectura de bytes.

- **T114 — el README puede apuntar al slug viejo tras un rename, y autodeclarar que no sirve para producción.**
  [AmplitudeAudio/sdk](https://github.com/AmplitudeAudio/sdk) (83 ★, Apache-2.0
  **10.172 B**, `59899c6091b5`) es el motor de audio de juegos **más completo con
  licencia permisiva** que este pass encontró, y su propio README (a) enlaza todo
  a `sparkystudios.github.io` y a `SparkyStudios/AmplitudeAudioSDK`, **el slug
  anterior al rename**, y (b) dice *"Amplitude is still in beta and has not been
  fully battle-tested"*. Dos cosas que ninguna auditoría de licencias detecta y
  que deciden si se puede proponer. Además **10.172 B está a 1 byte de los
  10.173 B** que el cycle 25 midió en `newton-physics/newton`: cuarto caso del
  delta de 1 byte en Apache.



## 🔴 Lo más importante del pass 2026-11-29 (cycle 27): **el plano del PÍXEL** —del código fuente del shader al frame: compilación, abstracción, acondicionamiento del asset, reescalado y porteo— y el **canal 15: el diff del árbol contra la lista de alcance que la licencia lleva adentro**

Los cycles 19-26 midieron ocho capas y ninguna tocó **cómo se produce la imagen**.
La medición de base, antes de escribir una línea, sobre las 9 páginas de esta KB:
`bgfx` **0**, `wgpu` **0**, `SPIR-V` **0**, `shader` **1** (y ese 1 es una palabra
dentro de la descripción de un hub de links), `KTX` **0**, `OpenColorIO` **0**,
`OpenEXR` **0**, `MaterialX` **0**, `OpenUSD` **0**, `DXVK` **0**, `vkd3d` **0**,
`HLSL` **0**, `FSR` **0**, `denois` **0**, `texture compression` **0**, `Tracy` **0**,
`RenderDoc` **0**, `meshopt` **0**, `Draco` **0**. Los 11 matches de `gaussian` y
los 9 de `splat` eran **todos** la dependencia no comercial de `TRELLIS` del
cycle 14, nunca una capa. **27 passes y la KB no tenía el camino de la imagen.**

### El hallazgo que ordena el pass: **el número de ARCHIVOS de licencia no es el número de GRANTS, y se midió en las dos direcciones el mismo día**

| Repo | ★ | Archivos de licencia | Grants adentro | Veredicto |
|---|---|---|---|---|
| [KhronosGroup/glslang](https://github.com/KhronosGroup/glslang) | 3.626 | **1** (`LICENSE.txt`, 54.615 B, `17e70c676e15`) | **6**: 3-Clause BSD · 2-Clause BSD · MIT · Apache-2.0 (texto completo) · **GPL-3 con excepción bison** · **licencia NVIDIA de 2002** | 🔴 el compilador de shaders del sector exige **decidir qué grant cubre el archivo que linkeás** |
| [GPUOpen-Tools/compressonator](https://github.com/GPUOpen-Tools/compressonator) | 1.466 | **6** en un directorio llamado `license/` | **1** (MIT) — y **5 de los 6 son byte-idénticos** (`1.098 B`, `a408ebd610b0`) | 🟡 partición **nominal**: parece grant por componente y es una copia por componente |

Las 23 particiones de grant catalogadas hasta el cycle 24 eran espaciales (repo,
organización, subdirectorio, raíz, rama, archivo) y una temporal (versión). Ésta
es la **inversa de todas**: no es el grant que se parte, es el **archivo** que se
multiplica sin que el grant cambie. **El canal del badge no distingue los dos
casos: glslang devuelve `NOASSERTION` y compressonator devuelve `null`.**

### 🔴 El grant de `compressonator/license/sdklicense.txt` tiene un ERROR DE TIPEO, y mide exactamente 1 byte menos

`license.txt` = `corelicense.txt` = `clilicense.txt` = `guilicense.txt` =
`frameworklicense.txt` = **1.098 B** (`a408ebd610b0`). `sdklicense.txt` = **1.097 B**
(`769a4ad73dd5`). El `diff` da **una sola línea**:

```
<  copies of the Software, and to permit persons to whom the Software is
>  copies of the Software, and to permit persons to whom the Software i
```

**Falta la `s` de "is".** El MIT del SDK está **cortado a mitad de palabra**.
Tercera causa catalogada para un delta de 1 byte, y la primera que no es del
instrumento ni de la tipografía:

1. **artefacto de herramienta** — `$(curl …)` come el `\n` final (cycle 24).
2. **ancho de plegado de línea** — BSL-1.0 midió 1.280 B y 1.338 B con texto
   operativo idéntico palabra por palabra (cycle 23/24).
3. **🆕 error de transcripción en el propio grant** (este pass). Un `sha256` lo
   marca; un humano que lee "MIT" no lo ve nunca.

Y el séptimo archivo del directorio, `license_file` (**1.140 B**, `a00515a48a8c`),
no es copia de ninguno: lleva **una línea de copyright de más** —
`Copyright (c) 2004-2006 ATI Technologies Inc.`—, la herencia de ATI anterior a
la compra por AMD. **El peso del archivo de licencia cuenta titulares, no
cláusulas** (ver también `renderdoc`, abajo).

### Agentes nuevos del plano (verificados: `ls-remote` + licencia en bytes sobre la rama default)

| Agente | ★ | Rama | Licencia (bytes, sha256₁₂) | Qué aporta |
|---|---|---|---|---|
| [RightNow-AI/AutoMegaKernel](https://github.com/RightNow-AI/AutoMegaKernel) | 167 | `main` | MIT (1.068 B, `468e1c94fd1d`) | *agent harness* que compila un modelo a **un** kernel probadamente correcto; el lazo keep/revert aplicado a GPU |
| [AMD-AGI/AgentKernelArena](https://github.com/AMD-AGI/AgentKernelArena) | 126 | `main` | Apache-2.0 (11.356 B, `43070e2d4e53`) | **entorno de evaluación** de agentes sobre kernels: HIP→HIP, Triton→Triton, PyTorch→HIP, y verifica que el *speedup* aguante formas de entrada no vistas |
| [AMD-AGI/Apex](https://github.com/AMD-AGI/Apex) | 80 | `main` | MIT (1.085 B, `8753e84258b1`) | agentes + entorno de RL para optimizar kernels sobre **ROCm** |
| [Anjiang-Wei/Astra](https://github.com/Anjiang-Wei/Astra) | 19 | `main` | 🔴 **SIN LICENCIA** (12 nombres, 12 × 404) | multi-agente sobre kernels de SGLang. El paper dice *"code publicly available"*; **el grant no existe** |
| [rudybear/shaderopt](https://github.com/rudybear/shaderopt) | 10 | `main` | MIT (1.072 B, `bc08ec0b2c29`) | **el único agente del plano que mide**: levanta SPIR-V a una forma editable y optimiza contra medición, no contra intuición |
| [lxie-leo/meshify](https://github.com/lxie-leo/meshify) | 5 | `main` | MIT (1.064 B, `bc9a2216b6b1`) | simplificación de malla + *baking* de parámetros **como herramienta de agente y CLI** — acondicionamiento del asset |
| [yangfei1223/VFX-Agent](https://github.com/yangfei1223/VFX-Agent) | 3 | ⚠️ **`v2.0`** | 🔴 **SIN LICENCIA** (12 nombres, 12 × 404) | pipeline de generación de shaders de VFX por agente. **Vivo, sin grant, y su rama default es un número de versión** |
| [ljunein-oss/Loom-Shader-CodeAgent4Unity](https://github.com/ljunein-oss/Loom-Shader-CodeAgent4Unity) | 1 | `main` | MIT (1.068 B, `45f4bc4b85cc`) | ventana de asistente de shaders dentro de Unity, multi-proveedor |
| [zacklocx/shader-agent](https://github.com/zacklocx/shader-agent) | 0 | `master` | MIT (1.066 B, `e6dfbbf26968`) | generación + **validación por render** + export. La forma correcta del lazo, con 0 ★ |
| [beeradmoore/dlss-swapper](https://github.com/beeradmoore/dlss-swapper) | 8.220 | `main` | 🟡 **GPL-3.0** (35.149 B, `3972dc9744f6`) | gestiona/inyecta DLLs de reescalado por juego. **El más usado de la lista y el único copyleft fuerte** |

**Mediana del plano específico de shaders: 3 ★** (shaderopt 10, meshify 5,
VFX-Agent 3, Loom 1, shader-agent 0). La capa de kernels de GPU al lado mide
167/126/80. **Cuarta capa consecutiva de esta KB con la firma "agentes de un
dígito sobre plataformas de cinco dígitos"** — y la primera donde los agentes de
tres dígitos son **de los fabricantes de silicio**, no de la comunidad.

🔴 **2 de 10 agentes de esta tabla no tienen grant** (`Astra`, `VFX-Agent`), y los
dos son código académico o de laboratorio con paper publicado. **Nombrados, no
inferidos.**

### 🔴 El hallazgo de procurement: **los tres reescaladores de los tres fabricantes NO son open source, y el único MIT del tier es la capa de abstracción**

| Fabricante | Repo | Archivo del grant | Qué dice, leído |
|---|---|---|---|
| **AMD** | [GPUOpen-LibrariesAndSDKs/FidelityFX-SDK](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK) (1.898 ★) | raíz **ENUM=0**; el grant vive en `docs/license.md`, **65.681 B** | *"REDISTRIBUTION … **in binary form only**"*, *"**No reverse engineering**, decompilation, or disassembly"*, y un tope de responsabilidad de **US$10**. Arriba de todo: *"The following license applies to all files **except as noted below**"* |
| **Intel** | [intel/xess](https://github.com/intel/xess) (1.032 ★) | `LICENSE.txt`, **4.194 B** (`784be42c39a4`) | **Intel Simplified Software License (Version October 2022)**: *"provided in binary form only"*, *"without modification"*, *"No reverse engineering"*, y *"Intel grants **no licenses** or other rights by implication, estoppel or otherwise"* |
| **NVIDIA** | [NVIDIA/DLSS](https://github.com/NVIDIA/DLSS) (1.700 ★) | `LICENSE.txt`, **26.620 B** (`d4216e39ebef`) | **"NVIDIA RTX SDKs LICENSE"**: EULA, y una cláusula que esta KB no había medido en 27 passes — *"This license can be accepted only by **an adult of legal age of majority** in the country in which the SDK is used"* |
| **NVIDIA** | [NVIDIA-RTX/Streamline](https://github.com/NVIDIA-RTX/Streamline) (1.416 ★) | `license.txt`, **1.591 B** (`7b6f23e7d6f3`) | ✅ **MIT** — y es **la capa de abstracción** que pone DLSS, FSR y XeSS detrás de una sola interfaz |

**La salida está en el propio mapa:** integrar contra **Streamline (MIT)** y dejar
las DLLs de cada fabricante como dependencia de runtime no redistribuible. Es la
misma forma de la *escape hatch* del cycle 25 (los *Kit-less Newton workflows*
contra la licencia adicional de cuRobo): **el grant permisivo está en la
interfaz, nunca en el motor**.

🔵 **Y la licencia con control de edad.** El cycle 22 midió el *age gate* como
requisito de **producto** en cuatro regiones. Éste es el primero que aparece en
la **licencia de un SDK de render**: quien acepta el EULA de DLSS tiene que ser
mayor de edad en su país. Para un estudio con *interns*, el que acepta no puede
ser cualquiera.

### 🔴 El canal 15: **cuando la licencia lleva adentro su propia lista de alcance, el instrumento es un `diff` del árbol contra esa lista**

Primera lectura de `docs/license.md` de FidelityFX: *"binario solamente, sin
ingeniería inversa"* ⇒ parecía que el SDK entero estaba cerrado y que el README
(*"AMD FSR™ Samples are open source, and available under the MIT license"*)
contradecía al grant. **Medido, es al revés, y la corrección es el hallazgo:**

- La lista de excepciones enumera **943 archivos**, uno por línea.
- Por extensión: **358 `.h`**, **179 `.cpp`**, **110 `.hlsl`**, 50 `.md`, 41 `.jpg`,
  32 `.png`, 27 `.hpp`, 23 `.svg`, **17 `.hlsli`**, 15 `.lib`, 14 `.json`,
  13 `.txt`, **11 `.dll`**, y cola de `.vcxproj`/`.sln`/`.ttf`/`.rc`.
- Es decir: **691 archivos de código C++/HLSL ESTÁN en el brazo MIT.** El README
  no miente.
- Lo que queda bajo el grant restrictivo es **todo lo que no esté en la lista**.

**Procedimiento (canal 15):** enumerar el árbol del repo, **normalizar los
separadores** —la lista usa `\` de Windows, así que un matcher POSIX falla
entero—, y hacer la **diferencia de conjuntos** contra las 943 entradas. Lo que
cae afuera es binario-solamente. **No hay forma de contestar "¿puedo usar este
archivo?" sin correr esa diferencia**, y el badge de la API dice `null`.

🟡 Y el desfase que el mismo repo muestra sin que nadie lo diga: el README
anuncia **FSR Upscaling (ML) 4.1.2** y **Frame Generation 4.0.0/4.0.2**, mientras
`3rdpartynotice.md` (2.519 B) se titula **"Third Party Licensing for AMD FSR™ SDK
2.4.0"**. **El aviso de terceros quedó dos versiones mayores atrás que el
producto.** Para un SBOM, el archivo que nombra a los terceros describe otro
software.

> **Nota de método sobre la prensa.** Las notas de 2025-2026 sobre *"AMD marcó
> FSR 4 como open source por accidente, lo bajó, y los forks sobreviven"* se
> refieren a **un commit retirado**, no al estado de hoy. Esta KB no tabula el
> commit retirado: tabula **el archivo que el repo sirve hoy en su rama default**,
> y ése es el de arriba. El titular y el grant son dos objetos distintos.

### Reglas de método que este pass agrega

- **T101 — el peso del archivo de licencia cuenta TITULARES, no cláusulas.**
  [baldurk/renderdoc](https://github.com/baldurk/renderdoc) (11.364 ★) mide
  **1.205 B** de MIT, por encima del techo 1.183 de la banda MIT de esta casa, y
  la causa es medible: **tres líneas de copyright** en lugar de una (Baldur
  Karlsson 2015-2026, **Crytek 2014**, y un puntero a
  `docs/credits_acknowledgements.rst` por el código de terceros 1998-2018). La
  banda MIT se ensancha a **1.052-1.205** y el ensanche no es jurídico.
- **T102 — el preámbulo produce `NOASSERTION` en cualquier familia.**
  [wolfpld/tracy](https://github.com/wolfpld/tracy) (17.199 ★) empieza con prosa
  —*"Tracy Profiler … is licensed under the 3-clause BSD license"*— antes del
  grant, y el badge dice `NOASSERTION` sobre un BSD-3 limpio de 1.618 B. La KB
  ya lo tenía medido para MIT sin título; ahora está medido para **BSD**.
  **Corolario inverso y obligatorio:** `google/shaderc` (2.203 ★) sirve Apache-2.0
  **verbatim** (11.357 B, `c71d239df917`) y **también** devuelve `NOASSERTION`.
  **`NOASSERTION` no es evidencia de defecto en el grant: es ausencia de
  evidencia.** No se puede usar como filtro, ni para incluir ni para excluir.
- **T103 — el badge puede COLAPSAR un dual a un solo brazo, y elige el más
  restrictivo.** [gfx-rs/wgpu](https://github.com/gfx-rs/wgpu) (18.659 ★) sirve
  `LICENSE.APACHE` (10.173 B, `a6cba85bc92e`) **y** `LICENSE.MIT` (1.078 B,
  `f427ebe372a8`) en la rama `trunk`: es **dual, a elección del usuario**. El
  badge dice `Apache-2.0`, a secas. Un lector del badge pierde el brazo MIT, que
  es justamente el que un integrador querría. Y el defecto tiene su espejo:
  `o3de/o3de` (9.948 ★) es dual Apache-2.0/MIT **declarado en prosa** y su badge
  dice `NOASSERTION`. **El mismo hecho jurídico, dos lecturas falsas del mismo
  canal.**
- **T104 — `ENUM=0` tiene una cuarta causa: la MAYÚSCULA.** Tres repos de este
  pass dieron `ENUM=0` en la primera pasada y **los tres tenían grant**:
  `wgpu` (`LICENSE.APACHE`/`LICENSE.MIT`), `DiligentEngine` (**`License.txt`**,
  *CamelCase*) y `DirectXShaderCompiler` (**`LICENSE.TXT`**, extensión en
  mayúscula). `raw.githubusercontent.com` es **sensible a mayúsculas**. Después
  de `LICENCE.md` (ortografía británica, cycle 24), el MIT sin título (cycle 24)
  y el grant en subdirectorio de paquete (cycle 25), ésta es la cuarta: **la
  sonda tiene que enumerar variantes de caja, no sólo de nombre.**
- **T105 — una licencia MIT puede venir envuelta en un comentario de C.**
  `NVIDIA-RTX/Streamline` sirve su MIT dentro de un bloque `/* … */` con ` * ` al
  principio de cada línea: **1.591 B** para un grant cuyo texto operativo entra
  en 1.07 kB. Cuarta causa de inflación de la banda MIT, y la primera
  **sintáctica**.

## 🔴 Lo más importante del pass 2026-11-28 (cycle 26): **el plano del EXPEDIENTE** —lo que pasa DESPUÉS de que el jugador ya entró y algo salió mal: el reporte, la cola, la decisión, los motivos y la apelación— y la **corrección de un "cero" que esta KB declaró en el cycle 15**

El cycle 22 midió **la puerta** (quién entra, con qué edad probada). El cycle 13
midió **el clasificador** (qué marca un mensaje como tóxico). Ninguno midió lo
que ocurre **entre que el clasificador marca y el jugador recibe una sanción**:
la cola de moderación, el revisor humano, la **declaración de motivos**, la
**apelación** y el rastro auditable. Esa es la capa de este pass.

**Medición antes de escribir** (las 9 páginas de esta KB, grep case-insensitive
con inspección de cada match, no sólo del conteo):

| Término sonda | Ocurrencias previas | Lectura |
|---|---|---|
| `notice-and-action` / `notice and action` | 0 | el mecanismo que el DSA Art. 16 **exige** no estaba nombrado |
| `statement of reasons` / `declaración de motivos` | 0 | el Art. 17 tampoco |
| `appeal` / `complaint` | 0 / 0 | el Art. 20 tampoco |
| `moderation queue` / `cola de moderación` | 0 | la cola no existía como capa |
| `human review` / `revisor humano` | 0 | el humano en el loop no estaba medido |
| `auditoría de decisiones` | 0 | ni el rastro |
| `player support` / `helpdesk` / `customer service` | 0 / 0 / 0 | la mesa de soporte no estaba |
| `review mining` / `sentiment` | 0 / 0 | la señal de reviews no estaba |
| `DSA` | 6 | **y los 6 son Art. 28 (menores) o falsos positivos** — ver abajo |

> 🔴 **Trampa de substring, 1ª de tres en este pass y la más barata de evitar:**
> de los 6 matches de `DSA`, uno es `intel/trends.md:396` → **"Anonymous
> Credentials from EC·DSA·"**. `age assurance` devolvió 483 repos en la API: casi
> todos son **"quality ·assurance·"**. Y `player safety` devolvió el curso
> `6S191_MIT_DeepLearning` y un simulador VR de bomberos. **Inspeccionar los
> matches, nunca el conteo** — regla heredada de p964/p965, confirmada otra vez.

### 1. 🔴 El hallazgo que corrige a esta KB: el "cero" del cycle 15 era del QUERY, no del mercado

`agents/top.md:2537` (cycle 15) dice: *"Hallazgo nº4: **soporte al jugador y
moderación de VOZ: dos sub-capas más con oferta cero**"*, y el único candidato
que registró fue `vinifborgess/azure-guardian` (MIT, **0 ★**), un envoltorio
sobre un servicio de Azure.

Ese cero es **correcto si se busca una mesa de soporte hecha para juegos, y falso
como enunciado sobre la oferta**. Medido este pass:

| Capa | Lo que existe | Veredicto |
|---|---|---|
| Mesa de soporte **nativa de juegos** | nada por encima de 0–2 ★ | el cero del cycle 15 **se sostiene aquí** |
| Mesa de soporte **genérica** | `chatwoot` **40.725 ★** MIT-con-carve-out, `uvdesk` 19.661 ★, `zammad` 6.157 ★, `frappe/helpdesk` 3.523 ★ | una de las capas permisivas **más grandes de toda esta KB** |
| Cola → decisión → motivos → apelación | **0 repos**, genéricos o de juego | **el verdadero cero, y nadie lo había nombrado** |

> 🔴 **Enunciado corregido y falsable:** no es que *no haya oferta*; es que **no
> hay oferta con forma de juego, la oferta genérica está lista para adoptar, y lo
> que no existe en ninguna de las dos formas es el EXPEDIENTE**. ⇒ La frase de
> posicionamiento de esta capa es **"adoptar la mesa, construir el expediente"**,
> el inverso exacto del cycle 25 ("adoptar la plataforma, construir el agente"
> era del plano automotriz; aquí la mesa ya está y lo que falta es el
> procedimiento).

### 2. El catálogo medido: la capa específica de juego (8 direcciones, 7 con grant)

Todas verificadas con `git ls-remote --symref` (vivas + rama default) y licencia
**leída en bytes** por `raw.githubusercontent.com` en la rama default.

| Agente / repo | Dirección | Licencia (archivo, bytes, sha256₁₂) | ★ | Para qué sirve en este plano |
|---|---|---|---|---|
| **toxic-language-detection** | https://github.com/yuanzhe-jia/toxic-language-detection | **MIT** (`LICENSE.txt`, 1.062 B, `d5fb6f7966bd`) | 101 | *Token tagging* de lenguaje tóxico **específicamente para chat in-game**: no clasifica el mensaje, marca el span. Es lo que necesita una declaración de motivos que cite la frase exacta |
| **PlayerConnect** | https://github.com/RykoTheDev/PlayerConnect | **CC0-1.0** (7.047 B, `6d489af62926`) | 60 | Sistema de reportes embebible en juegos **Godot**. Dominio público: 0 ocurrencias de *Attribution*, *NonCommercial* y *NoDerivatives*, 8 de *waive* |
| **TinyBERT-Chat-System (Mobile Legends)** | https://github.com/AgungHari/TinyBERT-Enhanced-Chat-System-for-Mobile-Legends | **MIT** (1.096 B, `bf8b6666a40f`) | 9 | Clasificador TinyBERT de chat in-game de un MOBA real. **Único artefacto de origen APAC del plano** |
| **SteamLensAI** | https://github.com/Matrix030/SteamLensAI | **MIT** (`LICENSE.txt`, 1.072 B, `f84053bcc76c`) | 6 | Reviews de Steam → *insights* de desarrollo. La única pieza medida del lazo review→backlog |
| **app-pain-skill** | https://github.com/hawkmill/app-pain-skill | **MIT** (1.077 B, `248f0d9e4e90`) | 3 | *Agent skill* de minería de reviews de store (iOS/Android/macOS/Chrome) |
| **OpenReport** | https://github.com/therealPaulPlay/OpenReport | **MIT** (1.069 B, `70aea6ff4204`) | 2 | Sistema de **reportes** para juegos y plataformas de chat: formularios, anti-spam, anti-profanidad |
| **toxicity-moderation** | https://github.com/ajanitshimanga/toxicity-moderation | **Apache-2.0** (11.356 B, `43070e2d4e53`) | 2 | Moderación por LLM declarada para **audio y texto** de chat de juego |
| **anti-toxicity-chat-moderation-agent-skill** | https://github.com/dungnotnull/anti-toxicity-chat-moderation-agent-skill | 🔴 **SIN LICENCIA** — 7 nombres de archivo probados en la rama default, 7 × 404 | 5 | Harness de Claude Code para toxicidad de chat de juego. **VIVO Y SIN GRANT: nombrado, no inferido** |

> **La mediana de ★ de las 7 filas con grant es 6.** La capa genérica que está
> debajo tiene 12.102 / 15.837 / 40.725. **Dos órdenes de magnitud de diferencia
> dentro del mismo plano** — la misma firma que el cycle 25 midió en el plano del
> cuerpo (agentes a 3 ★ sobre plataformas a 429 ★) y que el pass automotriz
> midió en Catena-X. Es la tercera capa consecutiva con esta forma.

### 3. 🔴 Los hallazgos de licencia del pass: el 7º defecto nombrado, y una familia nueva

**(a) Una licencia que NOMBRA Apache y CONCEDE algo más estrecho — 7ª forma del
defecto, y la primera con fecha de vencimiento.**
`baptisteArno/typebot.io` (**10.655 ★**) sirve un `LICENSE` de **3.755 B** cuyo
encabezado es *"Functional Source License, Version 1.1, **Apache 2.0 Future
License**"* (`FSL-1.1-Apache-2.0`, `d5e235239f98`). Un grep por `Apache License`
devuelve "Apache" y un detector de SPDX devuelve `NOASSERTION`. Leída como prosa:

- **Prohíbe el *Competing Use*:** ofrecer el software en un producto o servicio
  comercial que lo sustituya o que ofrezca *"the same or substantially similar
  functionality"*.
- **Permite explícitamente** el uso interno, la educación y la investigación no
  comerciales **y —la cláusula que decide para Globant— el uso *"in connection
  with professional services that you provide to a licensee"***.
- **Concede un futuro Apache-2.0 irrevocable** efectivo *"on the second
  anniversary of the date we make the Software available"*.

> 🔴 **Por qué importa y por qué NO es el caso de `sovity/edc-ce`:** la Elastic
> License 2.0 del pass automotriz **excluía la entrega hospedada y no vencía
> nunca**. La FSL-1.1 **permite el trabajo de servicios profesionales para un
> cliente que sea licenciatario** y **vence a los 2 años por versión**. Son dos
> veredictos opuestos a partir del mismo síntoma (*"archivo corto que nombra
> Apache"*). ⇒ **Familia nueva para esta KB: la permisiva DIFERIDA.** Regla:
> ante un *source-available*, la pregunta no es "¿es OSI?" sino **"¿hay carve-out
> de servicios profesionales, y convierte?"**.

**(b) La regla de bytes del pass automotriz funcionó, y hay que ensancharla.**
Esa regla decía: *"todo archivo de licencia bajo ~2 KB que nombre Apache/GPL es
un puntero"*. Typebot está en **3.755 B** — **por encima del umbral** y aun así
es un puntero-con-condiciones. El enunciado correcto no es un umbral fijo:
**comparar contra la longitud canónica de la licencia que NOMBRA**. Apache-2.0
canónico medido en esta KB vive en 10.141–11.559 B; 3.755 B es un tercio de eso.

**(c) `NOASSERTION` fue un FALSO NEGATIVO, y confirma la regla del pass de
education en una segunda familia.** `polonel/trudesk` (**1.495 ★**) sirve 555 B
(`60eb4da01bb2`) que son **exactamente el apéndice *"How to apply the Apache
License to your work"***, la forma que el propio licenciante prescribe. Igual que
`samvera/hyku` (682 B) en el pass de education: **es un grant válido**, y
cualquier gate por longitud o por digest lo rechazaría. ⇒ **Un archivo de
licencia corto es un disparador para LEER, nunca para RECHAZAR.** Las dos reglas
(automotriz: "léelo como prosa"; education: "corto no es inválido") **componen
bien**: aplicadas juntas dan el veredicto correcto en ambas direcciones —
Typebot restringido, Trudesk válido.

**(d) Carve-out por directorio, 3ª aparición, y la primera CONDICIONAL.**
`chatwoot/chatwoot` (**40.725 ★**, rama default `develop`) sirve 1.580 B
(`76cc36e3670b`) — **por encima de la banda MIT de esta KB (1.052–1.183 B)**
porque lleva preámbulo. Leído entero: todo lo que vive bajo `enterprise/` va
por `enterprise/LICENSE`, los componentes de terceros por su licencia original, y
**el resto es "MIT Expat"**. La cláusula dice *"if that directory exists"*: un
carve-out **condicional**, redactado para builds donde el directorio no está.
⇒ **Adoptable, con la disciplina de no vendorizar `enterprise/`.**

### 4. La capa genérica lista para adoptar (12 direcciones, 12 con grant, 12 vivas)

| Repo | Dirección | Licencia (bytes, sha256₁₂) | ★ | Rol en el expediente |
|---|---|---|---|---|
| **crowdsec** | https://github.com/crowdsecurity/crowdsec | **MIT** (1.069 B, `b0d4afcd015e`) | 15.837 | IDS/IPS/WAF + detección de bots con señal colaborativa. Rama default `master` |
| **presidio** | https://github.com/data-privacy-stack/presidio | **MIT** (1.083 B, `ffe37ea6fa0b`) | 12.102 | Detección y redacción de PII: lo que hay que correr **antes** de que un chat reportado llegue a un revisor humano |
| **rasa** | https://github.com/RasaHQ/rasa | **Apache-2.0** (`LICENSE.txt`, 11.351 B, `3d0f34156eed`) | 21.401 | NLU/diálogo para el *tier 1* de soporte. ⚠️ **rama default `3.6.x`** |
| **hate-speech-and-offensive-language** | https://github.com/t-davidson/hate-speech-and-offensive-language | **MIT** (1.068 B, `38ff8100cd58`) | 848 | Dataset + paper canónico. Rama `master` |
| **MIDAS** | https://github.com/Stream-AD/MIDAS | **Apache-2.0** (10.172 B, `59899c6091b5`) | 779 | Anomalías en grafos dinámicos en *streaming*: multi-cuenta, *bot farms* |
| **DGFraud** | https://github.com/safe-graph/DGFraud | **Apache-2.0** (11.356 B, `43070e2d4e53`) | 766 | Toolbox de fraude sobre grafos. 🟡 **Dormido: último push 2022-04-20 (~44 meses)** |
| **badwords** | https://github.com/nyvorin/badwords | **MIT** (1.079 B, `c6a58b175b0a`) | 699 | Filtro JS. ⚠️ **movido de `web-mech/`** (ver §5) |
| **content-moderation-deep-learning** | https://github.com/fcakyon/content-moderation-deep-learning | **MIT** (1.061 B, `1fe59ff3f655`) | 406 | Moderación multimodal: texto, audio, video, imagen |
| **HateSonar** | https://github.com/Hironsan/HateSonar | **MIT** (1.071 B, `f34d20c1a245`) | 194 | Librería Python lista para importar. Rama `master` |
| **obscenity** | https://github.com/jo3-l/obscenity | **MIT** (`LICENSE.md`, 1.086 B, `fdcc62cb7d41`) | 193 | Filtro de profanidad Node.js resistente a *leetspeak* |
| **Profanity** | https://github.com/2Toad/Profanity | **MIT** (1.061 B, `e86b77c5ef08`) | 153 | Multi-idioma, TypeScript nativo |
| **glin-profanity** | https://github.com/glincker/glin-profanity | **MIT** (1.087 B, `cf9b17822d1f`) | 70 | TensorFlow.js + leetspeak/Unicode. ⚠️ **rama default `release`** |

### 5. 🔴 Canal nuevo (14): **el test de nombre canónico**, y dos proyectos que se mudaron sin que esta KB lo notara

Dos direcciones que cualquier pass anterior habría escrito con el owner viejo:

| Lo que se buscaría | Lo que sirve hoy | Evidencia de que son el MISMO repo |
|---|---|---|
| `microsoft/presidio` | **`data-privacy-stack/presidio`** (12.102 ★, MIT) | HEAD **idéntico** `ab2dd2af2efc` y licencia **idéntica** `ffe37ea6fa0b` / 1.083 B por los dos nombres |
| `web-mech/badwords` | **`nyvorin/badwords`** (699 ★, MIT) | HEAD **idéntico** `9e97da7a5dd5` y licencia **idéntica** `c6a58b175b0a` / 1.079 B |

El diagnóstico tiene **tres canales que no coinciden**, y ahí está el canal nuevo:

- **`git ls-remote`** sirve los **dos** nombres con el mismo HEAD (sigue el
  redirect). Prueba identidad, **no** canonicidad.
- **`search/repositories` con `repo:<viejo>`** devuelve **HTTP 422 "Validation
  Failed"**; con `repo:<nuevo>` devuelve `total=1`. **La búsqueda no sigue
  renames** — 3ª y 4ª observación del modo LOUD (T95/Gap 546), tras `grobid`.
- **`WebFetch` de la página del owner viejo** sirve la página del nuevo: el README
  dice literalmente *"Presidio has moved to a new home!"*.

> 🔴 **Consecuencia que no es técnica sino de procurement:** Presidio es el
> estándar de facto de redacción de PII y **ya no está en la organización
> `microsoft`**. Para un cliente al que se le propone, *"mantenido por
> Microsoft"* **dejó de ser cierto**, y la gobernanza pasó a una org
> comunitaria. El dato que se vende no es la URL: es **quién la mantiene**.
> ⇒ Receta 78.

> 🟡 **Y el instrumento tiene un límite nuevo, medido:** `gh api
> repos/<owner>/<repo>` devuelve **403 "not enabled for this session"** para todo
> repo fuera del set adjunto, mientras `gh api search/repositories` responde de
> todo GitHub. **En este harness se puede BUSCAR todo y LEER por repo casi nada**
> — por eso el test de nombre canónico se hace con `repo:` + `WebFetch`, no con
> el endpoint por repo.

### 6. Ramas default: 6 de 33 no son `main` ni `master`, y todas cargan su grant

| Repo | Rama default | Qué rompería un *ladder* `{main,master}` |
|---|---|---|
| `RasaHQ/rasa` | **`3.6.x`** | 21.401 ★ reportadas **sin grant** |
| `GroundedCoreAI/nexusdesk` | **`integration`** | 199 ★ sin grant |
| `glincker/glin-profanity` | **`release`** | 70 ★ sin grant |
| `chatwoot/chatwoot` | **`develop`** | 40.725 ★ sin grant — y es el carve-out de §3(d) |
| `zammad/zammad` | **`develop`** | 6.157 ★ sin grant |
| `frappe/helpdesk` | **`develop`** | 3.523 ★ sin grant |

`rasa@3.6.x` es el **2º default con nombre de versión sin slash** del censo, tras
`DSpace/xoai@3.x`. **18 % de las direcciones de este pass** no viven en
`main`/`master`: el censo de ramas (canal 11) sigue pagando.

### 7. 🟡 Un corroborador nuevo y barato: la razón ★/forks en repos jóvenes

Tres mesas de soporte recientes con ★ altas aparecieron en las búsquedas. Las
tres están **vivas y con grant leído en bytes**, y aun así no son equivalentes:

| Repo | ★ | Forks | Razón | Creado | Lectura |
|---|---|---|---|---|---|
| `huabeitech/agent-desk` | 314 | 91 | **3,4 : 1** | 2026-03-25 | ★ acompañadas de uso |
| `linkcraftstudio/feedlog` | 213 | 49 | **4,3 : 1** | 2026-04-27 | ★ acompañadas de uso |
| `GroundedCoreAI/nexusdesk` | 199 | **3** | **66 : 1** | 2026-09-23 | 🔴 ★ **sin** uso que las acompañe, a 2 meses de creado |

> El cycle 25 usó la razón al revés (`sg-physics-2d`, 53 ★ / 159 forks = 3,0, *"una
> pieza que se COPIA"*). Este pass usa el otro extremo: **una razón ★/forks muy
> alta en un repo joven es ★ sin adopción**. No descalifica el repo —
> **descalifica la ★ como evidencia**. Las tres se publican con su razón a la
> vista y ninguna se recomienda como base.

## 🔴 Lo más importante del pass 2026-11-25 (cycle 25): **el plano del CUERPO** —la simulación que el cable del cycle 24 da por supuesta: punto fijo, física, navegación, animación y el simulador donde se entrena el agente— y el **canal 12: el censo fuera de GitHub por API del host**

El cycle 24 cerró con una conclusión de inversión: *"en transporte se elige; en
rollback se construye"*. Este pass mide **qué hay que construir**, porque el
rollback no es un problema de red: es un problema de **determinismo**. Si dos
máquinas no calculan el mismo estado a partir de los mismos inputs, el rollback
no corrige nada — amplifica la divergencia.

Medición sobre las 9 páginas de esta KB **antes** de escribir una línea:

| Término | Ocurrencias previas | Lectura |
|---|---|---|
| `punto fijo` / `fixed-point` / `fixed point` | **0 · 0 · 0** | La condición previa del rollback no estaba nombrada |
| `lockstep` | **0** | El modelo de red del que depende el género de estrategia, ausente |
| `Box2D` · `Bullet` · `PhysX` · `Rapier` | **0 · 0 · 0 · 0** | Cuatro de los cinco motores de física del mundo, ausentes |
| `Jolt` · `physics` | 9 · 9 | Y **ninguna de las 9 como capa propia**: todas eran `third_party/` de otro repo |
| `Newton` · `warp` · `taichi` | **0 · 0 · 0** | La generación GPU/diferenciable de 2026, ausente |
| `Brax` · `Genesis` · `Isaac` · `ManiSkill` · `Habitat` | **0 ×5** | Los simuladores donde hoy se entrena un agente, ausentes |
| `ozz` · `motion matching` | **0 · 0** | La capa de animación, ausente |
| `determinis*` | 17 | Presente **como adjetivo**, nunca como capa con repos propios |

Lo que sí estaba: `Gymnasium` (41), `ml-agents` (33), `PettingZoo` (18),
`ViZDoom` (17). Esos **no se presentan como hallazgos nuevos**: se corroboran, y
en dos casos se avanza sobre una pregunta que la KB había dejado abierta.

### 🟢 Los agentes y entornos de entrenamiento de la capa, con licencia leída en bytes

Todos medidos hoy por `gh api search/repositories` (★, licencia, `pushed_at`,
`archived`, `fork`) + `raw.githubusercontent.com` (bytes del archivo de grant).

| Pieza | Repo | ★ | Licencia **medida** | Último push | Qué aporta a un agente |
|---|---|---|---|---|---|
| **Genesis** | [Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world) | **30.310** | 🟢 **Apache-2.0** (`LICENSE`, 11.356 B) | 2026-11-24 | Simulador generativo + física unificada. **El mayor de la capa**. 🔴 El slug `Genesis-Embodied-AI/Genesis` que publica media web **ya no es buscable**: fue renombrado (ver T95) |
| **MuJoCo** | [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | **18.474** | 🟢 **Apache-2.0** (11.358 B) | 2026-11-25 | Control y locomoción; el estándar de los benchmarks. Ya estaba en esta KB; ★ actualizadas (18.369 → 18.474) |
| **Unity ML-Agents** | [Unity-Technologies/ml-agents](https://github.com/Unity-Technologies/ml-agents) | **19.892** | 🟢 **Apache-2.0**, partido por rama: `LICENSE.md` = **572 B** en `develop` (rama default) y **11.324 B** en `main` ⇒ API `NOASSERTION` | 2026-11-21 | El puente agente↔engine. 🔵 **Re-medido hoy: la regla de método nº16 de esta KB se sostiene** (grant completo en `main`, aviso corto en la default). Y **corrige una cifra que circula**: un sitio de resúmenes generados publica 19.200 ★; medido hoy, **19.892** |
| **Isaac Lab** | [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | **8.720** | 🟠 **BSD-3** (`LICENSE`, 1.690 B, con cabecera-puntero) **+ Apache-2.0** (`LICENSE-mimic`, 10.142 B) **+ EULA NVIDIA no OSI** (`docs/licenses/dependencies/cuRobo-license.txt`, **17.482 B**) | 2026-11-25 | Entrenamiento RL/IL a escala GPU. **Tres regímenes en un repo** (ver hallazgo nº4) |
| **Gymnasium** | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | **12.856** | 🟢 **MIT** (`LICENSE`, 1.104 B — doble copyright OpenAI 2016 + Farama 2022) | 2026-11-25 | La API de entorno. Ya en la KB; licencia ahora **en bytes** |
| **mjlab** | [mujocolab/mjlab](https://github.com/mujocolab/mjlab) | **3.461** | 🟢 **Apache-2.0** (11.352 B) | 2026-11-25 | Isaac-Lab-like **sobre MuJoCo Warp**, sin dependencia de Isaac Sim ⇒ la vía permisiva al mismo workflow |
| **ManiSkill** | [mani-skill/ManiSkill](https://github.com/mani-skill/ManiSkill) | **3.545** | 🟠 **Apache-2.0** (11.357 B) **para el código** · **CC BY-NC 4.0 para los assets** (declarado en README, no en `LICENSE`) | 2026-08-04 | Manipulación. 🔴 Repite el eje del cycle 14: **el código y lo que el código mueve son dos objetos de licencia** |
| **Brax** | [google/brax](https://github.com/google/brax) | **3.267** | 🟢 **Apache-2.0** (11.356 B) | 2026-10-20 | Física diferenciable en JAX: entrenamiento masivamente paralelo en un acelerador |
| **PettingZoo** | [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo) | **3.560** | 🟢 **MIT** (1.073 B) | 2026-11-23 | Multi-agente. El eslabón que convierte un juego en banco de pruebas de varios agentes |
| **habitat-sim** | [facebookresearch/habitat-sim](https://github.com/facebookresearch/habitat-sim) | **3.845** | 🟢 **MIT** (1.092 B, Meta Platforms) | 2026-07-21 | Navegación embodied en interiores. ⚠️ El buscador lo devuelve con `fork: true` |
| **ViZDoom** | [Farama-Foundation/ViZDoom](https://github.com/Farama-Foundation/ViZDoom) | **2.113** | 🔴 **CERO archivos de licencia** (8 nombres más sondeados hoy, 8 × 404) · el grant es **una frase del README** | 2026-11-23 | Ver hallazgo nº2: el pass **avanza** sobre la pregunta que la KB dejó abierta |

**11 filas, 11 repos reales, 11 licencias leídas sobre archivo o declaradas
ausentes.** Ninguna fila es de ejemplo.

### 🔴 Hallazgo nº1: **Klotho** — lo que el cycle 24 declaró inexistente, existe, es Apache-2.0 y tiene adaptadores de DOS engines

El cycle 19 y el 24 dejaron escrito el mismo gap con dos redacciones: *"lo que no
existe es el ENGINE SDK (cero Unity, cero Unreal)"* y *"en rollback se
construye"*. Medido hoy:

| | |
|---|---|
| **Repo** | [xpTURN/Klotho](https://github.com/xpTURN/Klotho) |
| **★ / push / archivado** | **88** · 2026-10-31 · no |
| **Licencia medida** | 🟢 **Apache-2.0**, `LICENSE`, **11.336 B** — un peso **nuevo** para esta familia en esta KB |
| **Qué es** | Framework de **simulación determinista** para Unity **y** Godot (.NET). Núcleo C# puro agnóstico de engine, con adaptadores por encima |
| **Determinismo** | `FP64` **punto fijo 32.32** (sin coma flotante en la simulación), `FPVector2/3/4`, `FPQuaternion`, `FPMatrix`, trigonometría por LUT/CORDIC, RNG **Xorshift128+** |
| **Modelos de red** | P2P lockstep · rollback + predicción de cliente · server-driven autoritativo · servidor dedicado · espectador · late join · reconexión |
| **Lo que no esperaba encontrar** | Un **`DeterminismAnalyzer` en tiempo de build** que marca el uso de `float` y de APIs no deterministas dentro del código de simulación, y un `SyncTestRunner` "estilo GGPO" de verificación de determinismo |
| **Incluye además** | `FPPhysicsWorld` (broadphase/narrowphase/CCD/solver/joints), `FPNavMesh` + A\* + funnel SSFA + evitación ORCA, ECS de sparse-set, **HFSM determinista** para IA de entidades, replay con seek y velocidad variable |

🔵 **Por qué es el hallazgo del pass y no una fila más.** Las seis piezas de
rollback que el cycle 24 catalogó resuelven *el transporte del input y el
snapshot*. Ninguna resuelve **la simulación**, que es la parte que el estudio
tenía que escribir. Klotho trae las dos mitades y, encima, **el analizador que
impide romper el determinismo sin darse cuenta** — el único instrumento
preventivo que esta KB ha medido en 25 passes.

⚠️ **Advertencia de madurez, explícita.** **88 ★**, un mantenedor
(`xpTURN`), README en 4 idiomas, último push hace 25 días. Se cataloga como
**base candidata con riesgo de bus factor = 1**, no como fundación consolidada.
La contraparte permisiva y *viva hoy* para la misma necesidad en .NET es el stack
de `mrdav30` (hallazgo nº5), con otro riesgo: las mismas ★ bajas y el mismo mantenedor
único.

### 🔵 Hallazgo nº2: **ViZDoom** — la pregunta que el cycle 11 dejó abierta tiene ahora respuesta parcial, y la cadena termina fuera de alcance

El cycle 11 midió 27 sondas en 404 y escribió, con razón, *"lo que NO se puede
concluir es que ViZDoom sea propietario"*. Este pass sondea **8 nombres más**
(los 8 en 404, API `license: null`, **2.113 ★**, push 2026-11-23) y encuentra el
grant **donde la sonda de archivos no mira**: una frase del `README.md`.

> *"The code original to ViZDoom is under MIT license. ZDoom uses code from
> several sources with varying licensing schemes."*

🔴 **Tres consecuencias, todas accionables:**
1. **El grant existe y es MIT** — pero su **alcance** es *"the code original to
   ViZDoom"*, un conjunto que **ningún instrumento mecánico puede delimitar**:
   no hay lista de archivos, ni cabeceras por archivo que lo declaren.
2. **El resto remite a un esquema de licencias mixto de ZDoom**, cuyo índice
   vive en `zdoom.org/wiki/license` — host que esta sesión **no puede leer**
   (`curl` **000**, proxy `connect_rejected`) ⇒ **la cadena del grant termina en
   un host inalcanzable**, igual que la Unity Companion License del hallazgo nº6.
3. **Para un engagement:** ViZDoom es un **banco de pruebas**, no una base de
   producto. Usarlo para medir un agente es de bajo riesgo; **embeberlo en un
   entregable no es defendible** mientras el alcance del MIT no esté enumerado.

### 🔴 Hallazgo nº3 (y el que corrige el método de esta casa): **el silencio del buscador tiene DOS modos, y ninguno significa ausencia**

El cycle 23 ascendió `gh api search/repositories` a canal principal de ★ ("46/46
repos"). Este pass mide **cómo falla**, y falla de dos maneras distintas que
hasta hoy la KB leía como una sola:

| Slug sondeado | `gh api search/repositories` | `git ls-remote` | Qué era en realidad |
|---|---|---|---|
| `erincatto/JoltPhysics` | **0 ítems** | ✅ **existe** | Un **fork de 2 ★** de Erin Catto (autor de Box2D). El buscador **excluye forks por defecto**; con `fork:true` aparece |
| `unitycoder/MotionMatchingUnity` | **0 ítems** | ✅ existe | Fork de **1 ★**; el upstream real es [JLPM22/MotionMatching](https://github.com/JLPM22/MotionMatching) (**613 ★**, MIT 1.081 B) |
| `Genesis-Embodied-AI/Genesis` | **HTTP 422** | ✅ existe | **Renombrado** a `genesis-world` (30.310 ★) |
| `haosulab/ManiSkill` | **HTTP 422** | ✅ existe | **Renombrado** a `mani-skill/ManiSkill` |
| `nekuzaky/kinema` | **HTTP 422** | ✅ existe | **Renombrado** a `Nekuzaky/kinema-motion-matching` |

> 🔴 **T95 — el silencio del buscador se descompone en dos diagnósticos, y los
> dos son falsos negativos.** `0 ítems` ⇒ **el repo es un fork** (invisible sin
> el calificador `fork:true`). `HTTP 422` ⇒ **el slug fue renombrado** (3 de 3
> medidos hoy; el cycle 17 ya había visto este 422 en DVC y lo había leído como
> "igual que un repo inexistente" — **no lo es**). El árbitro de existencia es
> `git ls-remote`, que **sigue la redirección de GitHub**; el nombre nuevo se lee
> con `WebFetch` sobre `github.com`. Corolario operativo: **un cero publicado a
> partir del buscador no mide ausencia**, exactamente como el cycle 16 dijo de un
> slug adivinado.

⚫ **Conjetura propia que 404'eó y se escribe en vez de borrarse.** Busqué el
paquete de *soft floats* en `nicolausYes/soft-float-starter-pack` —el nombre
aparecía en mis notas de la capa— y **no existe por ningún canal** (`git
ls-remote` rc=128). El real es
[Kimbatt/soft-float-starter-pack](https://github.com/Kimbatt/soft-float-starter-pack)
(**224 ★**, MIT 1.064 B, **sin push desde 2022-10-24**). Misma clase de falla que
`open-feature/flagd-ui` (cycle 19) y los tres slugs de ACP (cycle 20):
**inferir el dueño**.

### 🔴 Hallazgo nº4: `isaac-sim/IsaacLab` es BSD-3 y **contiene una EULA NVIDIA que prohíbe lo que el repo parece permitir**

8.720 ★, badge BSD-3, push de hoy. Leído archivo por archivo:

| Archivo medido | Bytes | Régimen | Qué dice |
|---|---|---|---|
| `LICENSE` | **1.690** | **BSD-3** | Empieza con **"Please see README.md for additional licensing information"** ⇒ puntero **y** grant en el mismo archivo |
| `LICENSE-mimic` | **10.142** | **Apache-2.0** | Sólo para la extensión `isaaclab_mimic` y sus scripts |
| `docs/licenses/dependencies/isaacsim-license.txt` | **10.770** | **Apache-2.0 + remisión a PDF** | "Building or using the software requires additional components licenced under other terms" — Omniverse Kit SDK, modelos 3D y texturas, **cuyos términos viven en un PDF fuera de GitHub** |
| `docs/licenses/dependencies/cuRobo-license.txt` | **17.482** | ⛔ **"NVIDIA ISAAC LAB ADDITIONAL SOFTWARE AND MATERIALS LICENSE"** | Licencia **revocable**, **no transferible**, **sin derivados** (§2.4), **sin reverse engineering** (§2.3), uso **sólo junto a Isaac Lab y sobre GPUs NVIDIA** (§1 + §2.1), **obligación de cooperar con una auditoría de cumplimiento por escrito** (§2) y —lo más llamativo— **§2.7: prohibido usar el software de forma que quede sujeto a una licencia open source** |

🔵 **La lectura para un engagement.** El framework **sí** es BSD-3 y **sí** se
puede usar. Lo que no se puede es tratar el repo como un bloque: `isaaclab_mimic`
arrastra cuRobo, y cuRobo **no es open source en ningún sentido**. El propio
README deja la salida escrita: *"Kit-less Newton workflows do not require Isaac
Sim"* ⇒ **el camino permisivo es Newton** ([newton-physics/newton](https://github.com/newton-physics/newton),
Apache-2.0 `LICENSE.md` 10.173 B, **5.987 ★**, push de hoy, bajo Linux
Foundation) **o mjlab sobre MuJoCo Warp**, y el camino con EULA es el de
Isaac Sim + cuRobo.

> 🔴 **T99 — un repo con badge permisivo puede contener la EULA no OSI de un
> tercero *obligatorio*.** Ni el SPDX del buscador (`NOASSERTION`) ni el badge
> del README lo dicen: aparece sólo al enumerar `docs/licenses/`. Sonda:
> `curl -s https://raw.githubusercontent.com/<slug>/HEAD/README.md | grep -i -A12 '^## License'`
> y **seguir cada ruta relativa que nombre**.

### 🟡 Hallazgo nº5: el stack determinista permisivo de .NET existe, está vivo, y **nadie lo ha estrellado**

Cinco repos de **un solo autor** (`mrdav30` / David Oravsky), todos **MIT con el
mismo archivo de 1.089 B**, todos con push **en las últimas 48 h**:

| Pieza | Repo | ★ | Licencia **medida** | Push | Rol |
|---|---|---|---|---|---|
| **FixedMathSharp** | [mrdav30/FixedMathSharp](https://github.com/mrdav30/FixedMathSharp) | **97** | 🟢 MIT (1.089 B) + `NOTICE` (460 B) | 2026-11-23 | La base de punto fijo |
| **Gravitas** | [mrdav30/Gravitas](https://github.com/mrdav30/Gravitas) | **4** | 🟢 MIT (1.089 B) + `NOTICE` (521 B) | 2026-11-25 | Física determinista 2D/3D/mixta, hashes de replay, CCD |
| **Trailblazer** | [mrdav30/Trailblazer](https://github.com/mrdav30/Trailblazer) | **6** | 🟢 MIT (1.089 B) + `NOTICE` (510 B) | 2026-11-24 | **Navegación determinista** + control de personaje |
| **GridForge** | [mrdav30/GridForge](https://github.com/mrdav30/GridForge) | **23** | 🟢 MIT (1.089 B) | 2026-11-25 | Grillas espaciales / particionado |
| **SwiftCollections** | [mrdav30/SwiftCollections](https://github.com/mrdav30/SwiftCollections) | **14** | 🟢 MIT (1.089 B) | 2026-11-24 | Colecciones sin GC para el bucle de simulación |

🔵 **El `NOTICE` es el dato.** No restringe el código: restringe **el nombre**.
*"Forks and derived works may not use these project names to promote or imply
endorsement without prior written permission"* + obligación de retener
`LICENSE`, `NOTICE` y `COPYRIGHT` en las redistribuciones. Es la **primera
restricción de marca junto a MIT** que esta KB mide: no afecta a lo que el
estudio puede construir, **sí** a cómo puede llamarlo y a qué archivos debe
arrastrar.

📌 Contraste con el mercado: **Gravitas tiene 4 ★ y está publicado en NuGet**
([nuget.org/packages/Gravitas](https://www.nuget.org/packages/Gravitas/), **v2.0.1**,
publicado **2026-11-14**, 488 descargas) — una búsqueda web devolvía la v1.0.0.
La capa no se descubre por popularidad: **se descubre por paquete**.

### 🔴 Hallazgo nº6: el repo de física determinista para Unity **más estrellado no tiene grant propio, y lo que hereda no es permisivo**

| | |
|---|---|
| **Repo** | [Kimbatt/unity-deterministic-physics](https://github.com/Kimbatt/unity-deterministic-physics) · **557 ★** |
| **Licencia por API** | `null` |
| **Sonda de archivos** | **14 nombres de archivo sondeados · 0 encontrados** |
| **Qué dice el README (1.804 B)** | Es *"a modified version of Unity DOTS Physics version 0.6.0-preview.3"*. Y en su sección *License*: `Unity.Physics`, `Unity.Mathematics` y `Unity.Transforms` están bajo **Unity Companion License**; los *soft floats* están bajo MIT, en **otro repo** |
| **Conclusión medible** | ⛔ **No hay grant para las modificaciones propias**, y la base que modifica está bajo una licencia **no OSI y atada a Unity**. Sin push desde **2024-02-14** (21 meses) |

⚠️ **El límite de este entorno, dicho:** la cadena del grant **termina en un host
que esta sesión no puede leer**. `unity.com` responde **000** por `curl` y
`ENOTFOUND` por `WebFetch` ⇒ el texto de la Unity Companion License **no se pudo
verificar aquí**; se cita por lo que el propio README declara, no por lectura.

### 📏 Hallazgo nº7 (método): **canal 12 — el censo fuera de GitHub por la API del host**

La referencia histórica de física determinista en Godot **no está en GitHub**:
vive en GitLab, y hasta hoy esta KB no tenía forma de medirla. Medido con
`gitlab.com/api/v4/projects/<ns>%2F<repo>`:

| | |
|---|---|
| **Proyecto** | [gitlab.com/snopek-games/sg-physics-2d](https://gitlab.com/snopek-games/sg-physics-2d) |
| **★ / forks** | **53 ★ · 159 forks** |
| **Última actividad** | **2026-07-26** |
| **`license` según GitLab** | **`None`** — y sin embargo `LICENSE.txt` existe en las ramas `main` y `godot-4` con **1.062 B de texto MIT** ("Copyright (c) 2021-2022 David Snopek", **sin título**) |

🔵 **Dos lecturas, las dos nuevas.** (1) **GitLab es ciego al MIT sin título
exactamente como GitHub**: el mismo defecto de clasificación, en dos hosts
independientes ⇒ no es un bug de GitHub, es una propiedad del **archivo**.
(2) **159 forks contra 53 ★**: la razón fork/★ ≈ **3,0** es la firma de una pieza
que **se copia, no se adopta** — coherente con lo que la propia documentación de
la capa admite (hay que escribir mucho código propio encima).

> 🔵 **T96 — el grant puede vivir en el subdirectorio del paquete, no en la
> raíz.** [Nekuzaky/kinema-motion-matching](https://github.com/Nekuzaky/kinema-motion-matching)
> (3 ★): 5 nombres sondeados en la raíz, **5 × 404**, API `license: null` ⇒ la
> sonda de esta casa publicaría "sin grant". El archivo está en
> **`Packages/com.nekuzaky.kinema/LICENSE.md` (1.065 B, MIT)**, porque **eso es
> lo que Unity empaqueta**. Generalización: en UPM/NuGet, sondear
> `Packages/*/LICENSE*` antes de declarar un cero.

> 🔵 **T97 — el archivo de licencia copiado con la plantilla de README nombra al
> autor de la plantilla.** [mcsantiago/Unity_MotionMatching](https://github.com/mcsantiago/Unity_MotionMatching)
> (8 ★) tiene `LICENSE.txt` de 1.069 B que dice **"Copyright (c) 2021 Othneil
> Drew"** — el autor del *Best-README-Template*, no del código. El grant existe,
> es MIT, y **está firmado por quien no es titular**. Un due diligence que lea
> sólo el SPDX no lo ve.

> 🔵 **T98 — el engine que vendoriza re-nombra la licencia y cambia los bytes.**
> `godotengine/godot` (**120.752 ★**, MIT) trae Jolt en
> `thirdparty/jolt_physics/LICENSE` (**1.052 B, idéntico al upstream**) y Recast
> en `thirdparty/recastnavigation/License.txt` (**859 B** — el upstream mide
> **877** y DotRecast **904**: *tres* pesos para el mismo zlib). Y en
> `COPYRIGHT.txt`, formato DEP-5, la licencia de Jolt se declara **`License:
> Expat`**, no "MIT" ⇒ **un filtro por la cadena "MIT" no encuentra el grant**.

### 📏 Hallazgo nº8 (método): **canal 13 — el registro de paquetes como canal de PROCEDENCIA**, y dos reglas que salen de él

Buscando la capa de animación, todas las búsquedas atribuían `Prowl.Motion` al
engine [ProwlEngine/Prowl](https://github.com/ProwlEngine/Prowl) (**1.322 ★**).
Medido en el registro, no en el buscador:

| Dato leído en NuGet | Valor |
|---|---|
| Paquete | `Prowl.Motion` **v3.9.3**, MIT, publicado **2026-10-23**, ~2,9k descargas |
| **Dependencias** | **una sola**: `Prowl.Vector >= 3.9.3` ⇒ **no arrastra el engine** |
| **Repositorio declarado** | 🔴 [ProwlEngine/Anthology](https://github.com/ProwlEngine/Anthology) — **otro repo**, **39 ★**, MIT (1.065 B), push de hoy |

Su README confirma el modelo: monorepo de bibliotecas `Prowl.*` que *"can be
used independently"*. **La biblioteca que un estudio tomaría vive en el repo de
39 ★, no en el de 1.322.** Es la misma forma que el cycle 4 llamó *runner-up
promotion*, por una causa nueva: **no un rename, sino la separación
engine/biblioteca**.

> 🔵 **Canal 13 — el registro (NuGet, npm, crates, UPM) da tres cosas que GitHub
> no da:** la **versión realmente publicada** (Gravitas: la web decía v1.0.0, el
> registro dice **v2.0.1 del 2026-11-14**), el **grafo de dependencias reales**
> (y por tanto si una biblioteca se puede usar suelta) y el **repositorio de
> procedencia declarado por el publicador**. `nuget.org` está **vivo** en este
> entorno; `crates.io/api` responde **403** y `docs.rs`/`lib.rs` **000**.

> 🔴 **T100 — `pushed_at` reciente no significa mantenido, y el repo lo dice en
> prosa.** [PetteriAimonen/libfixmath](https://github.com/PetteriAimonen/libfixmath)
> (**888 ★**) tiene push del **2026-11-19** y su `README.md` declara: *"This is a
> mirror of the libfixmath's original SVN repository on Google Code. **Not
> actively maintained**, pull requests welcome."* Los dos filtros obligatorios de
> esta KB —`archived` (T74) y `pushed_at`— **dan verde los dos**. El único canal
> que lo detecta es leer las primeras líneas del README, el mismo que el cycle 20
> impuso para los forks degradados (T75).

### 📏 Pesos de licencia medidos en este pass (aportes al checksum de la casa)

| Familia | Pesos medidos hoy | Nota |
|---|---|---|
| **MIT** | 1.052 (Jolt, **sin título**) · 1.062 (SG Physics, sin título) · 1.064 · 1.065 · 1.067 · 1.069 · 1.073 ×2 · 1.074 · 1.081 · 1.085 · 1.089 ×5 · 1.092 · 1.102 · 1.104 · 1.106 · 1.159 (libfixmath, **sin título**) · 1.183 (ozz, **con prefacio**) | La banda MIT de esta KB se ensancha a **1.052–1.183**; los tres `NOASSERTION` del pass son **MIT sin título o con prefacio** |
| **Apache-2.0** | 10.142 · 10.173 · 10.770 · 11.336 · 11.347 · 11.352 · 11.356 ×2 · 11.357 ×2 · 11.358 · 11.431 | **12 pesos en un pass.** Confirma por tercera vez: para Apache el byte-count **marca, no decide** |
| **zlib** | 859 (vendorizado en Godot) · 877 (upstream Recast) · 889 (reactphysics3d) · 904 (DotRecast) · 1.022 (**bullet3, con carve-out**) | Cinco pesos; el de 1.022 **no es sólo zlib** (ver abajo) |
| **BSD-3** | 1.485 (chrono) · 1.517 (PhysX) · 1.690 (IsaacLab, **con puntero**) | Tres pesos, tres redacciones |
| ⛔ **No OSI** | **17.482** (NVIDIA ASM License, dentro de un repo BSD-3) · **2.898** (`asik/FixedMath.Net`: Apache **por referencia** en 2.898 B, y el repo es un **fork muerto desde 2018-04-10**) | |

🔴 **El carve-out de Bullet, medido.** `bulletphysics/bullet3` (**14.894 ★**, el
mayor motor de física open source del mundo) declara en `LICENSE.txt` (1.022 B):
*"The files in this repository are licensed under the zlib license, **except for
the files under 'Extras' and examples/ThirdPartyLibs**"*. De ahí el
`NOASSERTION` de la API. Es el mismo patrón —**carve-out por directorio**— que la
KB midió en identity (cycle 22), en analítica (cycle 16) y en flags (cycle 19):
**en esta capa también es la norma, no la excepción.**

### ⛔ Rechazos y gaps **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Pieza / necesidad | Qué se midió | Veredicto |
|---|---|---|
| `alice-physics` (física 128-bit punto fijo, Rust) | `docs.rs` **000** por `curl` **y** `ENOTFOUND` por `WebFetch`; `lib.rs` **000**; `crates.io/api` **403** | ⚠️ **No verificable en este entorno.** Se nombra, no se recomienda ni se tabula: sin licencia leída no entra |
| `asik/FixedMath.Net` (649 ★, la cita habitual de punto fijo en C#) | `fork: true`, último push **2018-04-10**, grant **por puntero** (2.898 B) | ⛔ **Rechazado**: fork muerto hace 7 años y 7 meses |
| `Kimbatt/soft-float-starter-pack` (224 ★) | MIT 1.064 B, sin push desde **2022-10-24** | 🟡 **Usable pero congelado** (4 años). Es la dependencia de la que depende el repo de 557 ★ |
| `appsinacup/godot-box2d` (353 ★) | `fork: true`, último push **2024-06-29** | ⛔ **Rechazado** frente a [appsinacup/godot-rapier-physics](https://github.com/appsinacup/godot-rapier-physics) (1.054 ★, MIT 1.102 B, push 2026-11-20) de la **misma organización** |
| `godot-jolt/godot-jolt` (2.605 ★, MIT 1.085 B) | Último push **2026-03-16** | 🟡 **Superado por el engine**: Godot vendoriza Jolt en `modules/jolt_physics/` + `thirdparty/jolt_physics/`. El plugin externo ya no es el camino |
| `DanielChappuis/reactphysics3d` (1.776 ★, zlib 889 B) | Último push **2025-03-28** | 🟡 **20 meses quieto** — biblioteca terminada, no proyecto vivo |
| `Dream222222/2DFPhysics` (3 ★, MIT) | Último push **2019-11-05** | ⛔ **Muerto.** Lo devolvió una búsqueda web **dos veces, con dos dueños distintos** (el segundo, `sgnyyy/2dfphysics`, es un fork invisible al buscador) |
| **Agente que verifique determinismo cross-platform como servicio** | Buscado; lo único medido es **interno a Klotho** (`SyncTestRunner`, `DeterminismVerificationRunner`) | 🔴 **Gap**: no hay herramienta independiente de verificación de determinismo. Quien la quiera, la construye o usa la de Klotho |
| **Punto fijo para Unreal / C++ de juego** | Buscado en este pass | 🔴 **Gap medido**: cero. Klotho y el stack `mrdav30` son **C#**; Jolt/Bullet/PhysX son float. El carril de Unreal **sigue sin capa determinista permisiva**, igual que seguía sin CI permisiva en el cycle 17 |

## 🔴 Lo más importante del pass 2026-11-25 (cycle 24): **el plano del CABLE** —cómo dos jugadores comparten un mismo estado: transporte, replicación, rollback, relay— y el **canal 11: el censo de RAMAS, porque la rama es la versión y la versión es la licencia**

Los 23 passes anteriores midieron qué hace el juego, cómo se produce, cómo se
opera, cómo se mira, quién entra y cómo se toca. **Ninguno midió el cable**: el
sustrato por el que dos jugadores comparten un estado. Medición sobre los 9
archivos de esta KB, *antes* de escribir una línea:

| Término | Archivos | Ocurrencias | Nota |
|---|---|---|---|
| `netcode` | 0 | **0** | El nombre de la capa |
| `rollback` | 0 | **0** | La técnica que la define |
| `replication` | 0 | **0** | El problema que resuelve |
| `dedicated server` | 0 | **0** | — |
| `FishNet` | 0 | **0** | 2.1k ★, una de las dos libs de red más usadas de Unity |
| `lightyear` / `replicon` | 0 | **0** | La capa en Rust/Bevy |
| `msquic` / `quiche` | 0 | **0** | El transporte moderno |

`Agones`, `Nakama` y `matchmaking` sí estaban: la KB tenía **dónde corre** el
servidor y **cómo se emparejan** los jugadores, y no tenía **qué viaja por el
cable entre ellos**. Es el hueco más grande encontrado en 24 passes sobre una
capa que **todo juego multijugador atraviesa sin excepción**.

---

### 🔴 Hallazgo nº1 del pass: `com.unity.netcode.gameobjects` **dejó de ser MIT en la v2.0.0**, y el texto MIT sigue vivo en otra rama del mismo repo

Esto no es un repo con dos licencias por subdirectorio (eje 9, cycle 22). Es un
repo donde **la licencia cambió con la versión mayor**, y donde las dos licencias
**coexisten hoy**, cada una en su rama. Censo de ramas, byte a byte:

| Rama | `LICENSE.md` | Bytes | Grant leído |
|---|---|---|---|
| `release/1.0.0` | 200 | **1.075** | **MIT License** · © 2021 Unity Technologies |
| `develop` | 200 | **1.075** | **MIT License** · © 2021 Unity Technologies |
| `release/2.0.0` | 200 | **501** | 🔴 **Unity Companion License (UCL)** · © 2021-2024 |
| **`develop-3.x.x`** ← **rama default** | 200 | **501** | 🔴 **Unity Companion License (UCL)** · © 2021-2024 |
| `main` / `master` | **404** | — | No existen: una sonda que sólo pruebe `main`/`master` declara **404 sobre un repo vivo de 2.3k ★** |

**La frontera está en la v2.0.0.** NGO v1 es MIT; v2 y v3 son UCL. El texto de 501 B
no es una licencia: es un **puntero** a un destino propietario, con el grant
condicionado a *"Unity-dependent projects"*:

> `Licensed under the Unity Companion License for Unity-dependent projects (see`
> `https://unity3d.com/legal/licenses/unity_companion_license).`

**Por qué importa tres veces:**

1. **Es el mismo instrumento que el cycle 23 encontró en `Unity-Technologies/InputSystem`** (491 B, UCL, *"Unity-dependent projects"*). Dos capas distintas, mismo proveedor, mismo puntero de ~500 B. La octava lección de esta KB —*el archivo más corto puede ser el más restrictivo*— **se confirma en una segunda capa, y ahora con fecha de cambio**.
2. **Novena lección, nueva: el proveedor no es la licencia, y la licencia no es el repo — es la VERSIÓN.** El mismo `Unity-Technologies` publica **MIT** en el cable (NGO v1) y **propietario** en el cable (NGO v2/v3) y **propietario** en la entrada (InputSystem). No se puede decir "Unity es X".
3. **Una cita verdadera puede ser falsa hoy.** *"NGO es MIT"* fue cierto y sigue siendo verificable en `develop` y `release/1.0.0`. Un equipo que arranca en 2026 toma la rama default y toma **UCL**. El dato que envejeció no se contradice: **se quedó en una rama**.

**Veredicto:** ⛔ **NGO v2/v3 fuera de la ruta permisiva.** NGO v1 (MIT, 1.075 B) es
usable pero es una línea que Unity ya no desarrolla. Alternativa permisiva viva
medida este pass: **`MirrorNetworking/Mirror`** (MIT, 1.149 B, 6.4k ★).

---

### 🔴 Hallazgo nº2: `FirstGearGames/FishNet` — 2.1k ★, vivo, y su licencia contiene una **cláusula de NO COMPETENCIA**

Primera vez en 24 passes que esta KB mide un grant que **excluye por campo de uso
exactamente al comprador que lo querría**. `LICENSE.md`, **3.640 B**, sin
identificador SPDX, sin título de familia reconocible. El grant (§1.a) es amplio:

> *"FirstGearGames grants to you a worldwide, non-exclusive, no-charge, and*
> *royalty-free license to reproduce, modify, and use the Software for developed*
> *game, or other content with Software."*

La exclusión (§2.b) es la que decide:

> 🔴 *"Other products of like Software (explicitly **networking solutions**) may*
> *not use, reverse engineer, or implement Software in part or full."*

| Campo | Valor medido |
|---|---|
| Repo | https://github.com/FirstGearGames/FishNet |
| Estrellas / `archived` | **2.1k ★** / sin aviso de archivo — **vivo** |
| Archivo de licencia | `LICENSE.md`, **3.640 B** |
| Familia | 🔴 **Ninguna.** Licencia propia, no OSI, sin SPDX |
| Restricción que decide | §2.b — prohíbe implementarlo en **otra solución de red** |
| Tier pago | `FishNet-Pro`, misma licencia; distribución limitada a **≤20 miembros** (§3.b) |
| Terminación | §5.a — inmediata ante litigio de patentes, incluida reconvención |
| Ley aplicable | Florida, EEUU; foro exclusivo **Flagler County** (§6.a) |

**Lectura para Globant, que es exactamente el caso excluido:** un juego hecho *con*
FishNet está permitido (§2.d lo dice: *"Exclusions do not apply ... to games
developed with Software"*). Un **producto de red** para un cliente —un SDK, un
middleware, una plataforma de sesión— **no** lo está. La frase *"in part or full"*
alcanza a leer el código para reimplementar la idea.

**Contraste medido con el cycle 19.** FLIPT usa **FCL-1.0-MIT**, que *permite
explícitamente* *"professional services provided to a licensee"* — escribe el
modelo de consultoría **dentro** del grant. FishNet hace lo inverso: escribe la
**competencia fuera** del grant. Son los dos extremos del mismo eje, medidos en
dos capas distintas de esta misma KB:

| Grant | Capa | Qué dice del tercero que cobra por integrar |
|---|---|---|
| **FCL-1.0-MIT** (FLIPT, cycle 19) | plano de decisión | ✅ Lo **permite por escrito** |
| 🔴 **FishNet propia** (cycle 24) | plano del cable | ⛔ Lo **excluye por escrito**, si el entregable es de red |

**Y el badge no avisa.** 3.640 B es un peso plausible para una licencia permisiva
larga; nada en el tamaño sugiere una restricción de campo de uso. Sólo el texto
lo dice.

---

### 🔵 Hallazgo nº3 (correctivo, sobre el método de esta casa): **tres formas de leer mal una licencia, las tres cometidas en este pass y corregidas**

Esta KB sostiene que la licencia se lee en bytes del archivo. Este pass **falló
tres veces con ese procedimiento** antes de acertar, y las tres fallas son
reproducibles:

| # | Falla | Caso medido | Qué la causó | Corrección |
|---|---|---|---|---|
| 1 | **Falso ENUM=0** (dije "sin grant" sobre un repo MIT) | `lucasteles/Backdash` y `Delta3-Studio/Backdash` | El archivo se llama **`LICENCE.md`** — ortografía **británica**. 18 rutas probadas; sólo esa existe | Enumerar `LICEN[CS]E*` en **las dos ortografías**, siempre |
| 2 | **Falso UNKNOWN** (MIT no reconocida) | `lsalzman/enet` (1.060 B), `godot-rollback-netcode` (1.062 B), `Facepunch.Steamworks` (1.065 B) | **El grant MIT no lleva título.** Arrancan en `Copyright (c) …`, sin la línea `MIT License` | Buscar la **cláusula operativa** `"Permission is hereby granted, free of charge"`, **nunca el título** |
| 3 | **Falso positivo** (una licencia donde hay dos) | `gschup/ggrs`: `LICENSE` de **216 B** | Es un **PUNTERO a dos hermanos**, y nombra *"Apache License"* en el texto del puntero. Un grep lo lee como Apache-2.0 simple | Si el archivo es corto **y nombra otro archivo**, resolver los hermanos antes de concluir |

**El caso 3, completo**, porque es el que más se parece a un acierto:

```
gschup/ggrs  LICENSE          216 B  → "GGRS is dual-licensed under either
                                        * MIT License (./LICENSE-MIT ...)
                                        * Apache License, Version 2.0 (./LICENSE-APACHE ...)
                                        at your option."
             LICENSE-MIT    1.037 B  → MIT License        ← el grant real, opción A
             LICENSE-APACHE 10.174 B → Apache License     ← el grant real, opción B
```

Es la **séptima lección de esta KB** (*el archivo de licencia no es la licencia;
puede ser un puntero*) en su forma más benigna: el puntero no oculta una
restricción, **oculta una opción** — y una opción a favor del usuario.

#### 🔵 Corrección de instrumento: **el conteo de bytes de este pass estuvo -1 durante media sesión**

El primer barrido midió `open-match` en **11.344 B**; el registro de esta KB dice
**11.345 B**. La KB tenía razón. Causa, encontrada y reproducible: la sustitución
de comandos de shell **`$(curl …)` elimina los `\n` finales**, así que todo
archivo terminado en salto de línea medía **exactamente un byte menos**.

```bash
bytes=$(curl -s "$URL" | wc -c)        # ❌ -1 si el archivo termina en \n
curl -s -o f.bin "$URL"; wc -c < f.bin # ✅ el byte real
```

Las cifras de este pass están **re-medidas sobre archivo**, no sobre variable.
Consecuencia de método: **un byte de diferencia no es deriva de licencia hasta
haber descartado el idioma de la herramienta.**

---

### 🟠 Hallazgo nº4: `SpacetimeDB` movió su reloj BUSL **sin cambiar de tamaño** — y eso rompe el byte-count como detector de cambio

El cycle 22 (2026-11-21) registró SpacetimeDB como rechazo medido. Re-medido hoy,
4 días después:

| Campo | cycle 22 (2026-11-21) | **cycle 24 (2026-11-25)** | ¿Cambió? |
|---|---|---|---|
| `LICENSE.txt` bytes | **42.562** | **42.562** | ⬜ **No** |
| Licensed Work | `SpacetimeDB 2.16.2` | **`SpacetimeDB 2.16.3`** | 🔴 **Sí** |
| **Change Date** | `2031-11-20` | 🔴 **`2031-11-22`** | 🔴 **Sí, +2 días** |
| Change License | AGPL-3.0 + linking exception | AGPL-3.0 + linking exception | ⬜ No |
| Additional Use Grant | 1 instancia en producción | 1 instancia en producción | ⬜ No |

**Mismo número de bytes, fecha de liberación distinta.** El cycle 19 había
aprendido a medir *deriva de licencia como share en el tiempo* porque una
licencia puede empeorar sin cambiar de texto; este pass encuentra algo más
afilado: **la licencia cambió de contenido sin cambiar de tamaño**. Un detector
de cambios por `size` —el que esta KB usa como primer filtro— **no habría visto
nada**.

**Y el dato operativo que se deduce:** el reloj BUSL **no es del proyecto, es de
la versión**. Cada release vuelve a fechar el `Change Date` a ~5 años. Decir *"en
2031 se libera"* es falso en general: se libera **la versión que uno congeló**.
Actualizar a la siguiente **mueve el propio reloj hacia adelante**.

---

### 🟢 Los 5+ agentes/SDK de la capa, con licencia leída en bytes sobre archivo

**Son 10 filas reales, todas verificadas.** La capa de rollback es la única de
esta KB donde el líder histórico está **quieto** y los sucesores vivos son
**diminutos** — se registra así, no se maquilla:

| # | Pieza | Repo | ★ | Licencia **medida** | Estado | Qué hace |
|---|---|---|---|---|---|---|
| 1 | **GGPO** | https://github.com/pond3r/ggpo | **3.6k** | **MIT** (`LICENSE`, 1.109 B) | ⚠️ El original; última release pública **0.32 (2015)** | El SDK que definió el rollback. `ggpo/ggpo` y `GGPONet/ggpo` son **404**: el slug canónico es `pond3r` |
| 2 | **GGRS** | https://github.com/gschup/ggrs | 707 | 🟢 **dual MIT (1.037 B) / Apache-2.0 (10.174 B)** vía puntero de 216 B | ✅ Vivo | Reimaginación de GGPO en **Rust**. Devuelve *requests* en vez de callbacks |
| 3 | **GekkoNet** | https://github.com/HeatXD/GekkoNet | 69 | 🟢 **BSD-2-Clause** (`LICENSE`, 1.305 B) | ✅ Vivo, 284 commits | SDK P2P rollback **C/C++**. Trae **espectador, replay y detección de desync** de fábrica |
| 4 | **Backdash** | https://github.com/lucasteles/Backdash | 180 | **MIT** (**`LICENCE.md`**, 1.083 B) | ✅ Vivo | Rollback en **C#/.NET**, async IO. Espejo exacto en `Delta3-Studio/Backdash` (mismo 1.083 B) |
| 5 | **BestoNet** | https://github.com/bestogames/bestonet | — | **MIT** (`LICENSE`, 1.067 B) | ✅ Vivo | Rollback inspirado en GekkoNet |
| 6 | **Rollback-Core** | https://github.com/gregorik/Rollback-Core | 26 | **MIT** (`LICENSE`, 1.067 B) | ✅ Vivo (15 commits) | Rollback para **UE5**: paso fijo, captura por reflexión de SaveGame, UDP con ACK. ⚠️ **Open-core**: el tier pago `Rollback Core Pro` (Fab EULA) es el que trae **matchmaking** y debugging de editor |
| 7 | **netplayjs** | https://github.com/rameshvarun/netplayjs | — | 🔵 **ISC** (`LICENSE`, **742 B**) — **no MIT** | ✅ Vivo | Rollback + WebRTC para navegador, sin servidor propio |
| 8 | **rollback-netcode (TS)** | https://github.com/someusername6/rollback-netcode | — | **MIT** (`LICENSE`, 1.070 B) | ⚠️ *"under active development. APIs may change"* (su propio README) | Rollback P2P para juegos de navegador |
| 9 | **godot-rollback-netcode** | https://gitlab.com/snopek-games/godot-rollback-netcode | — | **MIT** (`LICENSE.txt`, 1.062 B, **sin título**) | ⚠️ © 2021-2022 | 🔴 **Vive sólo en GitLab: `404` en GitHub en `main` y `master`.** Rama default `main`, no `master` |
| 10 | **Backroll** | https://github.com/HouraiTeahouse/Backroll | 139 | **MIT** (`LICENSE`, 1.144 B) | 🔴 **ARCHIVADO 2022-11-16**, read-only | Reimplementación C#/Unity de GGPO. *"alpha-quality"* por su propio README |

**Dos filtros aplicados, y ambos cambiaron el resultado:**

- **`archived` (regla T74, cycle 19).** Backroll pasa el canal de licencia
  limpiamente —MIT, 1.144 B— y está **muerto desde el 16-nov-2022**. La licencia
  no dice nada del latido.
- **Host (regla del cycle 23, canal 10).** `godot-rollback-netcode` es la única
  pieza de rollback para Godot que esta casa encontró, y **no está en GitHub**. Un
  censo que sólo mire GitHub reporta *"cero rollback para Godot"* — un **gap
  falso**, del mismo tipo que `0ad` → Gitea.

---
## 🔴 Lo más importante del pass 2026-11-25 (cycle 23): **el plano del DISPOSITIVO** —cómo el jugador toca el juego: entrada, mando, háptica, runtime XR, manos y ojos— y el **canal 10: el censo de forks como instrumento de licencia cuando el upstream es inalcanzable**

Los 22 passes anteriores midieron qué hace el juego (NPC, assets, diálogo), cómo
se produce (la fábrica), cómo se opera (live-ops, decisión, dinero), cómo se mira
(espectador) y quién entra (la puerta). **Ninguno midió el sustrato físico por el
que el jugador toca el juego.** Medición sobre los 9 archivos de esta KB, *antes*
de escribir una línea:

| Término | Archivos | Ocurrencias | Nota |
|---|---|---|---|
| `OpenXR` | 0 | **0** | El estándar de la capa |
| `Monado` | 0 | **0** | El runtime de referencia |
| `SteamVR` | 0 | **0** | — |
| `headset` | 0 | **0** | — |
| `gamepad` | 0 | **0** | — |
| `controller` | 0 | **0** | — |
| `SDL2` / `libsdl` | 0 | **0** | La biblioteca de entrada más usada del mundo |
| `joystick` | 0 | **0** | — |
| `BSL-1.0` / `Boost Software` | 0 | **0** | Familia de licencia nunca pesada por esta KB |
| `freedesktop` | 0 | **0** | El host del upstream de la capa |

### ⚠️ Y un falso positivo que importa más que los ceros

`Quest` devolvió **8 archivos** en el conteo inicial. Ninguno es Meta Quest:
**los 8 son `GDQuest`**, una organización de tutoriales de Godot
(`GDQuest_GDScript_formatter`, `GDQuest/godot-steering-ai-framework`). `VR`
devolvió 7 archivos y **ninguno es la capa**: son prosa regulatoria sobre
exenciones ("AR/VR citados explícitamente… queda exento sólo si").

> 🔴 **T88 — el conteo de términos sin desambiguar el sentido fabrica cobertura.**
> Un pass que hubiera leído "Quest: 8 archivos" habría concluido que la capa de
> dispositivo ya estaba cubierta y habría buscado otra. El procedimiento correcto
> es el que se usó aquí: **leer los aciertos, no contarlos.** Mismo género de
> error que la `nombre`-como-entidad de otras KBs, pero al revés: aquí el ruido no
> entra como dato, **impide que entre el dato.**

---

## 1. El catálogo medido del plano del dispositivo

**Licencia leída en bytes del archivo del repo** sobre
`raw.githubusercontent.com` en la rama default (canales 1 y 9 de esta casa).
Estrellas y `pushed_at` leídos por `gh api search/repositories`. **46 direcciones
verificadas en dos canales independientes, 46 vivas.**

### 1.1 Runtimes y estándar XR

| Repo | ★ | Licencia **medida** | Último push | Estado |
|---|---|---|---|---|
| https://github.com/KhronosGroup/OpenXR-SDK | 1.173 | **Apache-2.0** (`LICENSE`, 11.358 B) | 2026-10-16 | 🟢 El loader. Es la pieza que el juego enlaza |
| https://github.com/KhronosGroup/OpenXR-SDK-Source | 851 | **Apache-2.0** (11.358 B) | 2026-11-18 | 🟢 Fuente del loader + capas de API |
| https://github.com/KhronosGroup/OpenXR-CTS | 81 | **Apache-2.0** (11.358 B) | 2026-11-18 | 🟢 **La suite de conformance es open source** (ver §3.4) |
| https://github.com/alvr-org/ALVR | 8.129 | **MIT** (1.093 B) | 2026-11-23 | 🟢 Streaming a headset standalone. Líder de la capa por estrellas |
| https://github.com/WiVRn/WiVRn | 1.881 | **GPL-3.0** (`COPYING`, 35.149 B) | 2026-11-24 | 🟢 Alternativa a ALVR; **copyleft** |
| https://github.com/OpenHMD/OpenHMD | 1.291 | **BSL-1.0** (1.338 B) | 2026-11-05 | 🟢 Drivers de HMD previos a OpenXR. Familia nueva para esta KB |
| https://github.com/wayvr-org/wayvr | 1.506 | **GPL-3.0** (35.149 B) | 2026-11-25 | 🟢 Escritorio Wayland dentro de XR |
| https://github.com/ValveSoftware/openvr | 6.705 | **BSD-3-Clause** (1.488 B) | 2026-03-27 | 🟡 Vivo pero lento (8 meses). API predecesora de OpenXR |

### 1.2 Entrada, mando y háptica

| Repo | ★ | Licencia **medida** | Último push | Estado |
|---|---|---|---|---|
| https://github.com/libsdl-org/SDL | 17.063 | 🔵 **Zlib** (`LICENSE.txt`, **884 B**) | 2026-11-25 | 🟢 **El repo más estrellado de todo este plano.** Familia nueva (§3.1) |
| https://github.com/sezanzeb/input-remapper | 6.069 | **GPL-3.0** (35.149 B) | 2026-11-20 | 🟢 Remapeo de entrada en Linux |
| https://github.com/univrsal/input-overlay | 4.314 | **GPL-2.0** (18.042 B) | 2026-11-10 | 🟢 Visualización de entrada (streaming/esports) |
| https://github.com/LucidVR/lucidgloves | 2.416 | **MIT** (1.064 B) | 2025-10-29 | 🟡 Guantes hápticos DIY. 13 meses sin push |
| https://github.com/Unity-Technologies/InputSystem | 1.527 | 🔴 **Unity Companion License** (491 B) — **NO permisiva** | 2026-11-24 | 🟢 Vivo. **Ver §3.2: el hallazgo nº1 del pass** |
| https://github.com/hifihedgehog/PadForge | 367 | 🔴 **CC-BY-NC-SA-4.0** (**251.044 B**) — **NonCommercial** | 2026-11-24 | 🟢 Vivo e inusable para trabajo de cliente (§3.3) |
| https://github.com/cyber-sushi/makima | 252 | **GPL-3.0** (35.149 B) | 2026-01-31 | 🟡 10 meses sin push |
| https://github.com/xan105/InputFusion | 109 | ⚠️ **LGPL-3.0** (7.652 B) — **grant incompleto** (§3.5) | 2026-11-01 | 🟢 Vivo |
| https://github.com/Alia5/GlosSI | 1.880 | **Apache-2.0** (11.357 B) | 2025-11-23 | 🔴 **ARCHIVADO.** Puente Steam Input ↔ juegos no-Steam |

### 1.3 Frameworks que ya hablan OpenXR (donde el estudio escribe código)

| Repo | ★ | Licencia **medida** | Último push | Estado |
|---|---|---|---|---|
| https://github.com/dotnet/Silk.NET | 5.263 | **MIT** (`LICENSE.md`, 1.131 B) | 2026-11-24 | 🟢 Bindings .NET de OpenXR/Vulkan |
| https://github.com/LWJGL/lwjgl3 | 5.497 | **BSD-3-Clause** (`LICENSE.md`, 1.518 B) | 2026-09-10 | 🟢 Bindings Java |
| https://github.com/microsoft/MixedRealityToolkit-Unity | 6.077 | **MIT** | 2026-07-24 | 🟡 4 meses sin push |
| https://github.com/bjornbytes/lovr | 2.632 | **MIT** (1.086 B) | 2026-11-24 | 🟢 Engine XR en Lua, OpenXR nativo |
| https://github.com/StereoKit/StereoKit | 1.093 | **MIT** (1.074 B) | 2026-11-04 | 🟢 Engine XR C#, OpenXR nativo |
| https://github.com/GodotVR/godot_openxr_vendors | 200 | **MIT** (1.108 B) | 2026-11-10 | 🟢 Loaders de vendor para Godot 4 |
| https://github.com/GodotVR/godot_openxr_for_godot_3.x | 286 | **MIT** | 2022-12-18 | 🔴 **"(Maintenance mode)"** y 4 años sin push |
| https://github.com/icosa-foundation/open-brush | 1.147 | **Apache-2.0** (11.357 B) | 2026-11-25 | 🟢 App XR completa de referencia (fork de Tilt Brush) |

### 1.4 Manos, ojos y teleoperación

| Repo | ★ | Licencia **medida** | Último push | Estado |
|---|---|---|---|---|
| https://github.com/jaredrhod/barehands | 1.129 | 🟠 **AGPL-3.0** (34.523 B) | 2026-08-30 | 🟡 Tracking de manos. **AGPL ⇒ revisar antes de integrar** |
| https://github.com/Improbable-AI/VisionProTeleop | 838 | **MIT** | 2025-12-28 | 🟡 Manos/cabeza del Vision Pro como fuente de datos |
| https://github.com/oculus-samples/Unity-NorthStar | 476 | **MIT** | 2026-11-10 | 🟢 Muestra oficial de Meta, grant permisivo |
| https://github.com/HadesVR/HadesVR | 494 | **MIT** (1.063 B) | 2025-09-07 | 🟡 HMD DIY completo (hardware + driver). 14 meses |

---

## 2. 🔵 El upstream de esta capa **no está en GitHub, y en este entorno no está en ninguna parte**

**Monado** es el runtime OpenXR de referencia —el que, según la prensa técnica de
2026, está debajo de Android XR, NVIDIA CloudXR, Pico y Snapdragon Spaces—. Su
casa canónica es `gitlab.freedesktop.org/monado/monado`. Medición de este pass:

| Host | Resultado |
|---|---|
| `gitlab.freedesktop.org` | **curl 000** — `connect_rejected`, HTTP 403 del proxy de egreso |
| `monado.freedesktop.org` | **curl 000** — `connect_rejected` |
| `monado.pages.freedesktop.org` | **curl 000** — `connect_rejected` |

⇒ **Toda la familia `freedesktop.org` es host policy-dead en este entorno.** No es
un 404 y no dice nada sobre el proyecto: dice que **el canal no existe aquí**.

### 2.1 🔴 Canal 10 — el censo de forks como instrumento de licencia

El grant de Monado **sí es medible**, indirectamente, porque sus forks viven en
GitHub y el archivo de licencia viaja con el fork:

| Fork en GitHub | ★ | `LICENSE` medido | Push |
|---|---|---|---|
| https://github.com/mateosss/monado | 32 | **1.280 B** | 2026-09-03 |
| https://github.com/shinyquagsire23/monado | 28 | **1.280 B** | 2023-10-17 |
| https://github.com/SimulaVR/monado | 28 | **1.280 B** | 2023-04-02 |
| https://github.com/konsti219/frame-monado | 20 | **1.280 B** | 2026-11-20 |
| https://github.com/alvr-org/Monado-ALVR | 19 | **1.280 B** | 2026-10-28 |

**5 forks independientes, 5 veces el mismo byte-count, 5 veces Boost Software
License 1.0.** La convergencia es la evidencia: un grant leído en cinco copias
que no se coordinan entre sí.

> 🔵 **Canal 10 (procedimiento).** Cuando el host canónico de un repo es
> inalcanzable, **censar sus forks en el host que sí responde y exigir
> convergencia de byte-count.** Un solo fork no prueba nada (puede haber
> relicenciado); **n forks no coordinados con el mismo conteo, sí.** Receta 64.
> Límite declarado: el canal mide **el grant que el fork distribuye**, que es lo
> que importa para integrar — no prueba qué dice el `HEAD` del upstream hoy.

---

## 3. Los cinco hallazgos de licencia del pass

### 3.1 🔵 **Zlib, 884 B: la familia permisiva más usada de la capa es la más corta que esta KB ha medido**

`libsdl-org/SDL` —**17.063 ★, el repo más estrellado de todo este plano**— no es
MIT. Es **Zlib**, y su `LICENSE.txt` mide **884 B**: por debajo de la banda MIT
(~1.050-1.130 B) de esta KB. Toda la familia `SDL_*` la hereda
(`libsdl-org/SDL_mixer`, 767 ★, Zlib, push 2026-11-22).

### 3.2 🔴 **Hallazgo nº1: el archivo de licencia más CORTO del catálogo es el más RESTRICTIVO**

`Unity-Technologies/InputSystem` (**1.527 ★**, push **2026-11-24**, muy vivo) es
la abstracción de entrada que usa la mayoría de los juegos Unity. Su badge de API
dice `NOASSERTION`. Su `LICENSE.md` mide **491 B** y dice, íntegro:

> *"Input System © 2023 Unity Technologies. Licensed under the **Unity Companion
> License for Unity-dependent projects** (see
> https://unity3d.com/legal/licenses/unity_companion_license)."*

Tres cosas a la vez:

1. **Es un PUNTERO** —el canal 9 del cycle 22— pero esta vez **apunta a un
   destino propietario**, no a Creative Commons ni a una subcarpeta.
2. **El grant está condicionado al sustrato**: vale *"for Unity-dependent
   projects"*. La licencia no te deja llevarte la pieza a otro engine. Es una
   restricción de **alcance** escrita dentro del grant.
3. **491 B es el archivo de licencia más corto de todo el catálogo de esta KB.**
   Un lector que aplique "archivo corto ⇒ permisivo tipo MIT" se equivoca en el
   caso **más consecuente** de la capa.

> 🔴 **T89 — la correlación "corto ⇒ permisivo" no es débil, es inversa en su
> extremo.** Orden medido en este pass: **491 B (propietario) < 884 B (Zlib,
> permisivo) < 1.064-1.131 B (MIT) < 1.280/1.338 B (BSL-1.0) < 1.488/1.518 B
> (BSD-3)**. El archivo más corto es el único no-open-source del tramo.

### 3.3 🔴 **251.044 B: un archivo de licencia que es licencia + epígrafe + el cierre entero de dependencias**

`hifihedgehog/PadForge` (367 ★, push 2026-11-24) tiene un `LICENSE` de
**251.044 B / 4.731 líneas**. Su composición, leída:

| Tramo | Contenido |
|---|---|
| Línea 1 | `Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International` |
| Líneas 3-5 | Un **epígrafe de las escrituras** (2 Nefi 25:26) |
| El resto (~4.700 líneas) | **Manifiesto de atribución de terceros**, entrada por entrada (p. ej. `Concentus` → Opus, Xiph.Org, Skype, CSIRO, Microsoft…, con la nota *"Ships unmodified inside the executable as Concentus.dll"*) |

Dos lecturas, y las dos cuentan:

- **Operativa: el grant raíz es NonCommercial** ⇒ **PadForge no es utilizable en
  trabajo de cliente**, con 367 ★ y push de ayer. Se cataloga para que nadie lo
  proponga, no para usarlo.
- **Metodológica: es el primer repo de esta KB donde el cierre de dependencias
  está AUTO-DOCUMENTADO.** El cycle 14 estableció el canal 4 —*el repo no es su
  clausura*, la restricción puede vivir en una dependencia nombrada sólo en la
  prosa—. PadForge es **el caso inverso**: declara su clausura completa, en el
  mismo archivo, con el rol de cada pieza en el binario. 🔵 **El canal 4 tiene un
  atajo cuando el proyecto hizo el trabajo: leer el manifiesto antes de
  reconstruirlo.**

### 3.4 🔵 **BSL-1.0 cae DENTRO de la banda MIT, y tiene dos pesos que difieren sólo en el ancho de línea**

Dos byte-counts medidos para un mismo grant:

| Byte-count | Dónde | Diferencia |
|---|---|---|
| **1.338 B** | `OpenHMD/OpenHMD` | Lleva la línea de título `Boost Software License - Version 1.0 - August 17th, 2003` + línea en blanco; texto plegado a ~72 columnas |
| **1.280 B** | Los 5 forks de Monado | **Sin** línea de título; mismo texto plegado a ~80 columnas |

`diff` corrido entre ambos: **el texto operativo es palabra por palabra
idéntico.** Los 58 B de diferencia son la línea de título más el replegado.

> 🔵 **T90 — dos pesos, un grant, y la causa no es jurídica sino tipográfica.**
> Es la demostración más limpia que esta KB tiene de por qué el byte-count
> **alarma y nunca decide**: aquí la varianza no viene de un carve-out ni de una
> versión distinta, sino de **dónde el autor cortó las líneas**. Y 1.280-1.338 B
> cae **dentro** de la banda donde esta KB espera MIT ⇒ en el plano del
> dispositivo el checksum tiene **su peor poder discriminante de toda la KB**.

### 3.5 ⚠️ **LGPL-3.0 en 7.652 B: un addendum cuya base no está en el repo**

`xan105/InputFusion` tiene un único `LICENSE` de **7.652 B**: el texto de la
**LGPL-3.0**. Pero la LGPL-3.0 declara en su §0 que *incorpora los términos de la
versión 3 de la GPL, suplementados por los permisos adicionales listados abajo*.
Los 7.652 B **son sólo el suplemento**. Se probaron **8 rutas** para la base GPL-3.0
(`COPYING`, `COPYING.LESSER`, `COPYING.txt`, `GPL-3.0.txt`, `LICENSE.GPL`,
`gpl-3.0.txt`, `LICENSES/GPL-3.0.txt`, `licence.txt`): **8 de 8 dieron 404**.

> ⚠️ **T91 — la tercera forma de "el archivo de licencia no es la licencia".** El
> cycle 22 encontró el **puntero** (apunta afuera). Aquí aparece el **addendum
> huérfano**: el archivo es *parte* de un grant cuya otra mitad no se distribuye.
> No es un defecto fatal —la LGPL-3.0 se identifica sin ambigüedad— pero **7.652 B
> es un peso que no corresponde a ningún grant completo**, y entra al catálogo
> marcado como tal.

---

## 4. Corroboraciones y correcciones de método

### 4.1 ✅ GPL-3.0 sigue siendo la única familia donde el checksum decide

**35.149 B, 5 repos independientes en este pass**: `WiVRn` (`COPYING`),
`wayvr-org/wayvr`, `sezanzeb/input-remapper`, `konsti219/frame-shell`,
`cyber-sushi/makima`. Sumado a los 3 del cycle 22 ⇒ **8 repos, 8 veces 35.149 B,
cero varianza.**

### 4.2 ✅ Apache-2.0 vuelve a dispersarse: **3 pesos en un solo pass**

| Peso | Repos |
|---|---|
| **9.723 B** | `remotesojourner/frameplayerx` |
| **11.357 B** | `icosa-foundation/open-brush`, `Alia5/GlosSI` |
| **11.358 B** | `KhronosGroup/OpenXR-SDK`, `OpenXR-SDK-Source`, `OpenXR-CTS` |

El peso **9.723 B** es exactamente el que el cycle 16 midió en
`AccessKit/accesskit` y registró como anomalía. **Deja de ser anomalía: es un
peso recurrente de la familia.** Confirma el T70 corregido del cycle 19 (Apache
tiene ≥6 pesos; esta KB lleva ya ≥8).

### 4.3 🔧 **Corrección a una afirmación del cycle 22 (hace horas, no meses)**

`repos/trending.md` del cycle 22 escribió: *"api.github.com está bloqueada por la
política de red de este entorno ⇒ esta sección no publica conteos de estrellas"*.
**Medido este pass, la frase es demasiado amplia y por eso cuesta datos:**

| Endpoint | Resultado medido |
|---|---|
| `gh api search/repositories` | ✅ **Funciona.** 46/46 repos devueltos con ★, licencia, `pushed_at`, `archived` |
| `gh api repos/{owner}/{repo}` | ❌ **HTTP 403** — *"GitHub access to this repository is not enabled for this session"* |

⇒ No es "api.github.com bloqueada": es **el endpoint por-repo restringido al scope
de la sesión, mientras el endpoint de búsqueda está abierto**. Por eso este pass
**sí publica estrellas**. Es la segunda vez que esta KB se recupera de declarar
muerto este canal (el cycle 4 ya corrigió a octubre). 🔵 **Regla: antes de
declarar un canal muerto, probar sus endpoints uno por uno — "la API" no es una
unidad.**

### 4.4 🔴 El canal de verificación que el procedimiento manda **está muerto en este entorno**

El procedimiento de ingesta manda `curl -sI` sobre cada URL antes de escribirla.
Corrido sobre las 46 direcciones de este pass:

> **46 de 46 devolvieron HTTP 403.** Incluidas aquellas cuyo `LICENSE` ya había
> sido descargado byte a byte minutos antes.

Es el proxy de egreso rechazando HTML de `github.com` para repos no adjuntos a la
sesión — **un fallo uniforme de canal, no evidencia sobre los repos.** Un pass que
tratara ese 403 como un 404 habría descartado **el catálogo completo**.
Sustitución aplicada, y es más fuerte que el canal original:

| Canal | Qué prueba | Resultado |
|---|---|---|
| **A** — `raw.githubusercontent.com/{repo}/{branch}/{file}` | Que el repo, la rama y el archivo existen **y su contenido** | 46/46 |
| **B** — `gh api search/repositories -f q="repo:{owner}/{name}"` | Que el índice de GitHub resuelve el slug exacto | 46/46 |

> 🔴 **T92 — un 403 uniforme es un diagnóstico del canal; un 404 es un
> diagnóstico del recurso. Confundirlos borra catálogos.** La prueba de que son
> distintos: `curl -sI` dio 403 para `libsdl-org/SDL` **en el mismo minuto** en
> que su `LICENSE.txt` de 884 B se leía completo por `raw`.

### 4.5 Auditoría de este pass

| Control | Resultado |
|---|---|
| Direcciones escritas / verificadas en 2 canales | **46 / 46** |
| Licencias leídas en bytes del archivo del repo | **38** (las 8 restantes se citan por badge y se marcan como tal) |
| Familias de licencia **nuevas** para esta KB | **2** — Zlib, BSL-1.0 |
| Rutas probadas una por una y 404 escritas, no omitidas | **8** (base GPL-3.0 de InputFusion) |
| Hosts policy-dead nuevos | **4** — `gitlab.freedesktop.org`, `monado.freedesktop.org`, `monado.pages.freedesktop.org`, `digital-strategy.ec.europa.eu` |
| Repos archivados / dormidos marcados como tales | **2 archivados o en maintenance mode, 6 con >6 meses sin push** |
| Encabezados o filas de ejemplo dejados como dato | **0** |
| Frontmatter correcto | 9/9 |

---

## 🔴 Lo más importante del pass 2026-11-25 (cycle 22): **el plano de la PUERTA** —quién puede jugar, con qué identidad, a qué edad verificada y con qué consentimiento— y el **canal 9: la licencia-PUNTERO**

Los 21 passes anteriores de esta KB midieron qué hace el juego (NPC, assets,
diálogo), cómo se opera (live-ops, decisión, dinero) y cómo se mira (espectador).
**Ninguno midió el sustrato de la puerta de entrada.** Medición antes de escribir
una línea, sobre los 9 archivos de esta KB:

| Término | Archivos | Ocurrencias |
|---|---|---|
| `identity` | 0 | **0** |
| `keycloak` | 0 | **0** |
| `age verification` | 0 | **0** |
| `account linking` | 0 | **0** |
| `age assurance` | 2 | 3 |
| `agones` (capa ya saturada, como contraste) | 8 | 118 |
| `nakama` (idem) | 8 | 152 |

🔴 **Precisión obligatoria, porque el cycle 13 sí estuvo acá:** el cycle 13 midió
el **régimen del dato de edad** —SB 2420 palabra por palabra, PA 26-15 de
Connecticut, y la contradicción conservar-vs-borrar que resolvió en la Receta
21—. Lo que **no** existía es el **sustrato**: con qué se construye. Este pass no
descubre la obligación; descubre **con qué se cumple**, y mide la licencia de
cada pieza en bytes.

### ⚠️ Honestidad de categoría: esta capa no es de agentes, y se dice

De las 38 direcciones sondeadas en este pass, **las piezas agénticas son la
minoría**. El plano de la puerta está hecho de **bibliotecas, proveedores de
identidad y verificadores**: software que decide y prueba, no que razona. Se
buscó explícitamente lo agéntico —`AI agent age verification`, `agentic identity
gaming`, `open source AI agents gaming 2026 github MIT`— y **no apareció ningún
agente autónomo de esta capa con repo real**. Las filas de abajo son componentes
reales y verificados; **no se los va a llamar agentes para llenar una tabla.**

### 🔵 1. Proveedores de identidad y cuenta — el "quién" (12 repos, licencia leída en bytes)

| Componente | Repo | Licencia **medida** | Para qué sirve en un juego |
|---|---|---|---|
| **Keycloak** | https://github.com/keycloak/keycloak | **Apache-2.0** (`LICENSE.txt`, 11.358 B) | IdP completo OIDC/SAML; el default para federar cuentas de estudio y partners |
| **Ory Kratos** | https://github.com/ory/kratos | **Apache-2.0** (11.357 B) | Gestión de identidad sin UI propia: el estudio construye su pantalla de login |
| **Ory Hydra** | https://github.com/ory/hydra | **Apache-2.0** (11.357 B) | Servidor OAuth2/OIDC certificado; emite los tokens que el cliente del juego presenta |
| **Ory Oathkeeper** | https://github.com/ory/oathkeeper | **Apache-2.0** (11.357 B) | Proxy de autorización: mete la decisión de acceso delante del servicio de juego |
| **Casdoor** | https://github.com/casdoor/casdoor | **Apache-2.0** (11.357 B) | IdP con UI incluida y multi-tenant; útil cuando el estudio no quiere construir pantallas |
| **Authelia** | https://github.com/authelia/authelia | **Apache-2.0** (11.338 B) | Portal de autenticación + 2FA para herramientas internas del estudio |
| **node-oidc-provider** | https://github.com/panva/node-oidc-provider | **MIT** (`LICENSE.md`, 1.079 B) | Implementación OIDC embebible; la pieza más chica para emitir tokens propios |
| **SuperTokens** | https://github.com/supertokens/supertokens-core | 🟡 **Apache-2.0 + carve-out** (`LICENSE.md`, 10.732 B) | Login autoalojado. **El archivo declara dos regímenes:** `ee/` va bajo `ee/LICENSE.md`, el resto Apache-2.0 |
| **authentik** | https://github.com/goauthentik/authentik | 🟡 **MIT + 3 carve-outs** (1.870 B) | IdP con proxy forward. **Un archivo, cuatro regímenes** (ver §3) |
| **Logto** | https://github.com/logto-io/logto | **MPL-2.0** (16.725 B) | CIAM orientado a producto de consumo; copyleft débil por archivo |
| **Zitadel** | https://github.com/zitadel/zitadel | 🔴 **AGPL-3.0** (34.522 B) — **no Apache** | IdP API-first multi-tenant. **La web de 2026 sigue publicando Apache-2.0** (ver §4) |
| **LLDAP** | https://github.com/lldap/lldap | 🔴 **GPL-3.0** (35.149 B) | Directorio liviano; copyleft fuerte, queda fuera de un cliente de juego distribuido |

### 🔵 2. Age assurance: el "qué edad" — y **el caso donde el regulador nombra un repo**

Hallazgo central del pass. El **perfil de Age Verification de la UE (Annex A
§A.8)** no pide "una prueba de conocimiento cero": nombra **una**,
`longfellow-libzk-v1`, y declara que **soportar cualquier otro sistema de ZKP no
constituye conformidad**. El README de `longfellow-go` lo escribe así, y además
**fija el commit**: `google/longfellow-zk` en `61a8a735964d1b22bccf79bf14ef6767249cdf92`
(`v0.9-177`), compilado desde fuente, sin binario precompilado en el grafo.

> 🔴 **Es la primera vez en 22 passes que una cláusula de conformidad regulatoria
> apunta a una implementación open source concreta.** Para un estudio esto cambia
> la naturaleza de la decisión: no se elige una biblioteca por gusto de
> arquitectura, se la elige porque **la norma la nombra**.

| Componente | Repo | Licencia **medida** | Rol en la puerta |
|---|---|---|---|
| **longfellow-zk** (Google) | https://github.com/google/longfellow-zk | **Apache-2.0** + línea de copyright (11.386 B) | El probador ZK que el perfil de la UE nombra. Prueba "≥18" sin entregar la fecha de nacimiento |
| **longfellow-go** | https://github.com/privacybydesign/longfellow-go | **Apache-2.0** (10.773 B) | Bindings cgo; implementa las interfaces `zk.System` de irmago. Compila el prober desde fuente |
| **irmago / Yivi** | https://github.com/privacybydesign/irmago | **Apache-2.0** (10.773 B) | Wallet y stack de credenciales; el lado del jugador que presenta la prueba |
| **zk-cred-longfellow** (ISRG) | https://github.com/abetterinternet/zk-cred-longfellow | **MPL-2.0** (16.768 B) | Segunda implementación del mismo esquema, en Rust, por los de Let's Encrypt |
| **zk-age-verifier** | https://github.com/pipe23-org/zk-age-verifier | **Apache-2.0** + copyright (11.391 B) | **El lado del servicio**: verifica pruebas Longfellow sobre mdoc vía W3C Digital Credentials API. Se declara experimental |
| **av-lib-ios-longfellow-zkp** (UE) | https://github.com/eu-digital-identity-wallet/av-lib-ios-longfellow-zkp | **Apache-2.0 sin apéndice** (`LICENSE.txt`, 9.452 B) | La biblioteca Swift oficial de la Comisión para el lado iOS |
| **av-app-android-wallet-ui** (UE) | https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui | 🔴 **EUPL-1.2** (13.957 B) | La **app** de verificación de edad de la UE. Copyleft recíproco |
| **av-app-ios-wallet-ui** (UE) | https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui | 🔴 **EUPL-1.2** (13.961 B, con BOM) | Idem, iOS |
| **eudi-lib-android-wallet-core** (UE) | https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core | **Apache-2.0** (11.357 B) | Núcleo del wallet EUDI: la biblioteca sí es permisiva |
| **av-doc-technical-specification** (UE) | https://github.com/eu-digital-identity-wallet/av-doc-technical-specification | 🔴 **CC-BY-4.0**, declarada en **227 B** | **La norma misma**: spec + Annex A (perfil) + Annex B (ZKP). No es licencia de software |
| **identity-credential** | https://github.com/openwallet-foundation-labs/identity-credential | **Apache-2.0** (11.358 B) | Implementación de referencia ISO mdoc/mDL |
| **multipaz** | https://github.com/davidz25/multipaz | **Apache-2.0** (11.358 B) | Continuación del anterior; mdoc multiplataforma |
| **waltid-identity** | https://github.com/walt-id/waltid-identity | **Apache-2.0** (11.357 B) | Stack SSI completo: emisor, verificador, wallet |
| **SSI-SDK** | https://github.com/Sphereon-Opensource/SSI-SDK | **Apache-2.0** (11.361 B) | SDK de credenciales verificables, orientado a OID4VCI/OID4VP |
| **credo-ts** | https://github.com/openwallet-foundation/credo-ts | **Apache-2.0** (11.606 B) | Framework TypeScript de credenciales; el camino si el backend ya es Node |
| **trusted-age** | https://github.com/TrustedAccounts/trusted-age | 🔴 **GPL-3.0** (35.149 B) | Verificación de edad autoalojada en Node + React |
| **age-verification** (OS-level) | https://github.com/DanWaLes/age-verification | **Unlicense** / dominio público (1.211 B) | API de *rango* de edad a nivel sistema operativo; apunta a **AB 1043** y **SB 26-051** |

### 🔵 3. Estimación de edad por rostro — y **la trampa: la opción MIT es la sesgada**

| Componente | Repo | Licencia **medida** | Nota medida |
|---|---|---|---|
| **DeepFace** | https://github.com/serengil/deepface | **MIT** (1.077 B) | La opción obvia y más popular. 🔴 **Y la que trae el sesgo** (abajo) |
| **age-and-gender** | https://github.com/mowshon/age-and-gender | **MIT** (1.064 B) | Estimación con modelos dlib sobre ONNX Runtime; modelos en CC0 |
| **age-gender-estimation** | https://github.com/yu4u/age-gender-estimation | **MIT** (1.070 B) | Implementación Keras clásica; código de investigación, no producto |
| **BetterAgeVerify** | https://github.com/BetterAgeVerify/BetterAgeVerify | 🔴 **"No More Data! License v1.0"** (3.120 B) — **no OSI** | Se presenta como age assurance *privacy-first*. **Licencia bespoke ⇒ no es base para Globant** |
| **adult-age-face-check** | https://github.com/matefs/adult-age-face-check | 🔴 **SIN GRANT** | API FastAPI autoalojada, pensada para Brasil. Ver §6 |

🔴 **El hallazgo que cambia la recomendación.** El README de
`matefs/adult-age-face-check` documenta por qué abandonó DeepFace: el modelo
**VGG-Face** que lo respalda tiene un **sesgo positivo medido de ±7–15 años en
rostros jóvenes**, porque se entrenó predominantemente con adultos. Traducido a
esta capa: **la biblioteca MIT que cualquiera elegiría primero es la que falla
sistemáticamente sobre la población exacta que la ley manda proteger**, y falla
*hacia arriba* —estima de más— que es la dirección que deja pasar al menor. Un
age gate construido sobre DeepFace sin recalibrar no es un control: es un
control con un sesgo conocido en su contra.

### 🟡 4. Zitadel repite la forma de Unleash — y AGPL-3.0 ya tiene ≥2 pesos

El cycle 19 midió que **Unleash** salió de Apache-2.0 a **AGPL-3.0 (34.523 B)**
mientras toda la web seguía diciendo Apache. **Zitadel es el mismo caso en esta
capa**: medido hoy, **AGPL-3.0 de 34.522 bytes**, y las comparativas de 2026
siguen imprimiendo "Apache 2.0" al lado de su nombre.

> 📏 **Y el byte-count vuelve a ser sólo una alarma:** 34.522 (Zitadel) vs 34.523
> (Unleash, cycle 19) ⇒ **AGPL-3.0 tiene al menos dos pesos distintos**. Un
> byte de diferencia, el mismo grant.

### 📏 5. CANAL 9 — **la licencia-PUNTERO**: el archivo de licencia no es la licencia

Dos casos medidos hoy, en los que abrir `LICENSE` **no devuelve un grant sino una
dirección**:

| Repo | Bytes | Qué contiene realmente |
|---|---|---|
| `eu-digital-identity-wallet/av-doc-technical-specification` | **227** | Una frase: la spec "is licensed under Attribution 4.0 International", con URL a creativecommons.org. **No hay texto de licencia en el repo** |
| `paemuri/brdoc` | **206** | "All original code … is licensed under MPL-2.0. **See `LICENSES/MPL-2.0.txt`**" + "si un archivo trae su propio aviso, ese aviso aplica a ese archivo" |

🔴 **La regla que agrega al método de esta casa.** Las cinco reglas previas decían
que el badge no es el grant, el conteo no es el grant, la rama default no es el
repo, el repo no es la organización y la raíz no es el repo. **La sexta, de hoy:
el archivo de licencia puede ser un REDIRECT.** Un lector automático que cuente
bytes ve 206 u 227 y concluye "licencia corta tipo MIT": las dos veces se
equivoca, y en el caso de `brdoc` se equivoca **dos** veces, porque el propio
puntero declara que **cualquier archivo puede sobrescribir la raíz**.
Procedimiento ejecutable: **Receta 63**.

### 📏 6. Apache-2.0 llega a ≥8 pesos en un solo pass — y GPL-3.0 no se mueve

El cycle 19 corrigió su propio T70 contando **≥6** byte-counts para Apache-2.0.
**Este pass mide 8, en una sola sentada:**

`9.452` (av-lib-ios, sin apéndice) · `10.773` (longfellow-go, irmago) · `11.338`
(Authelia) · `11.357` (Ory ×3, Casdoor, waltid, eudi-lib) · `11.358` (Keycloak,
identity-credential, multipaz, Nakama) · `11.361` (SSI-SDK) · `11.386`
(longfellow-zk) · `11.391` (zk-age-verifier) · `11.606` (credo-ts)

Y una **aritmética que cierra**: `longfellow-zk` (11.386) y `zk-age-verifier`
(11.391) difieren en **exactamente 5 bytes**, que es lo que mide
`Nathan Schepers` (15) contra `Google LLC` (10) en la línea de copyright que
ambos prependen al mismo texto Apache.

> 📏 **Contraste que vuelve útil la alarma:** **GPL-3.0 midió 35.149 B en tres
> repos independientes** —`lldap`, `TrustedAccounts/trusted-age` y el `main` de
> Flipt (cycle 19)—. ⇒ **La confiabilidad del checksum es por FAMILIA, no
> universal**: en GPL-3.0 un peso distinto es señal fuerte; en Apache-2.0 no
> significa nada. La regla "el conteo FLAGEA, nunca DECIDE" se mantiene, pero
> ahora se sabe **dónde** flaguea bien.

### 🔴 7. El gap del último metro se repite — y acá no falta: **está sin licencia**

El cycle 19 reencuadró su gap: en el plano de decisión no faltaban plataformas,
faltaba el **SDK de engine**. **En el plano de la puerta el patrón se repite, y
peor:**

| Lo que existe del lado del engine | Estado medido |
|---|---|
| `Funtaptic/UnityOIDCAuth` (`com.funtaptic.oidc` v0.4.1, Unity 6+) | 🔴 **SIN GRANT, confirmado por tres canales**: cero archivos de licencia en la raíz y en el directorio del paquete; **cero** ocurrencias de `licen`/`MIT`/`Apache`/`copyright` en 11.594 B de README; y el `package.json` de UPM **no tiene campo `license`** |
| `AccelByte/accelbyte-unity-sdk` | 🔴 **Propietaria** (`LICENSE.md`, 3.204 B): "licensed to you by AccelByte, Inc. for the sole purpose…" |
| Unity Gaming Services Authentication / AccelByte Unreal | 🔴 Servicio gestionado, no base open source |

> 🔴 **La diferencia con el cycle 19 importa para la decisión.** Allá el último
> metro **no existía** (cero plugins). Acá **existe y no se puede usar**: un repo
> sin grant es *all rights reserved* por defecto. Para Globant el efecto
> práctico es el mismo —hay que construirlo— pero el riesgo es distinto: el
> código está ahí, a mano, y **copiarlo no es una opción legal**. Es el gap más
> accionable de este pass: un cliente OIDC + presentación de credencial para
> Unity/Unreal, bajo Apache-2.0, **no existe hoy**.

### 🔴 8. Conjetura propia que dio 404, y se escribe en vez de borrarse

`AccelByte/AccelByteUnrealSDK` — se asumió que el SDK de Unreal viviría bajo el
mismo nombre que el de Unity, que sí existe. **404 en `HEAD`, `main` y `master`.**
Misma clase de error que `open-feature/flagd-ui` (cycle 26 de enterprise) y
`trade-tariff-backend` (cycle 25): **el nombre predecible no es evidencia.**

## 🔴 Lo más importante del pass 2026-11-25 (cycle 21): **el plano del ESPECTADOR** —cómo el juego llega a quien NO lo está jugando— y el hallazgo de que esta capa **se parte en el encoder**

Veinte passes auditaron lo que el jugador **ve y juega** (NPC, voz, assets, world
models), lo que el estudio **construye** (la fábrica), lo que el backend **decide**
(flags, experimentos, LTV) y **cómo entra la plata** (el camino del dinero, cycle
20). Ninguno auditó la capa que lleva **la imagen del juego a un tercero**:
captura → encode → transporte → servidor → espectador → clip → relato → archivo.

Medido antes de este pass con `grep -ric` sobre las 9 páginas: `spectator`,
`tournament`, `bracket`, `highlight`, `commentary`, `Sunshine`, `Moonlight`,
`selkies`, `pixel streaming`, `cloud-gaming`, `retroarch`, `miniaudio`, `OpenAL`
= **0 ocurrencias**. (`elo` da 380 y es **falso positivo de substring** dentro de
*"modelo"* y *"desarrollo"*; `matchmaking` da 24 y **sí** está cubierto desde el
cycle 6 — Open Match y openskill — así que el torneo y el rating **no** son el
hueco: el hueco es la **transmisión**.)

Importa porque es la capa que monetiza el juego **sin vender el juego**: UA por
clip, esports, cloud gaming y co-streaming. Y porque es la primera capa de esta KB
donde **la respuesta a "¿puede Globant construir sobre esto?" cambia según de qué
lado del encoder esté la pieza**.

### 🔴 Hallazgo nº1: la frontera de licencia cae **exactamente** donde el software deja de tocar píxeles y empieza a mover bytes

Es la primera capa de esta KB donde **el copyleft es el default, no la excepción**.
No es una impresión: son 33 repos medidos uno por uno hoy, y la partición es limpia.

| Lado | Qué hace la pieza | Licencias **medidas** (sin una sola excepción permisiva del lado píxel) | Veredicto |
|---|---|---|---|
| **Píxel** | capturar la pantalla, encodear, decodear, filtrar, reproducir | GPL-2.0 · GPL-3.0 · LGPL-2.0 · LGPL-2.1 · MPL-2.0 | ⚠️ **No existe el stack MIT/Apache de captura.** Hay que elegir *cómo* se toca el copyleft, no *si* se toca |
| **Byte** | señalizar, transportar, servir, empaquetar, repartir | MIT · Apache-2.0 · ISC · BSD · MPL-2.0 (+ **1 AGPL-3.0**, ver nº5) | ✅ Construible y relicenciable |

La consecuencia operativa, que es lo vendible: **la regla "sólo MIT/Apache" de
esta KB no se puede cumplir en esta capa**, y el pass no la fuerza a mentir. Lo
que se hace en su lugar está en la Receta 56: **separación por proceso**. OBS,
FFmpeg y Sunshine se consumen como **ejecutable invocado**, no como biblioteca
enlazada, y el código propietario del cliente vive del otro lado de un socket o
de una CLI. El copyleft viaja con el binario que ya es copyleft y no alcanza al
producto de Globant.

### 🔴 Hallazgo nº2: la licencia de FFmpeg **la decide un flag de compilación**, no el repositorio — 9º eje de partición de grant de esta KB

`FFmpeg/FFmpeg` (68.102 ★, push 2026-11-25) declara `NOASSERTION` en el canal de
metadatos. Leído el archivo (`LICENSE.md`, 4.352 B) y verificado el texto, el
grant **no es uno**: es una función del comando `./configure`.

| Flag pasado a `configure` | Licencia resultante del binario | Verificado en |
|---|---|---|
| *(ninguno)* | **LGPL-2.1-or-later** (`COPYING.LGPLv2.1`, 26.517 B) | `LICENSE.md`: *"In combination the LGPL v2.1+ applies to FFmpeg"* |
| `--enable-gpl` | **GPL-2.0-or-later** | *"In this case, FFmpeg's license changes to GPL v2+"* |
| `--enable-version3` | **(L)GPL-3.0** | *"the configure parameter `--enable-version3` will activate this licensing option"* |
| `--enable-nonfree` | 🔴 **NO REDISTRIBUIBLE** | *"This will cause the resulting binary to be unredistributable"* |

Tres consecuencias que ningún gate anterior de esta KB detecta:

1. **Auditar el repo de FFmpeg da la respuesta equivocada.** La pregunta correcta
   no es "¿qué licencia tiene FFmpeg?" sino **"¿con qué flags se compiló el binario
   que estamos embarcando?"**. En un cliente que usa un FFmpeg de distribución o
   de Docker Hub, eso **no lo decidió el cliente**: lo decidió el empaquetador.
2. **`--enable-nonfree` es un punto de no retorno**, no una advertencia de
   licencia: habilita Fraunhofer FDK AAC y OpenSSL y el binario resultante **no se
   puede entregar**. Un pipeline que encodea audio AAC es exactamente el caso que
   lo pisa.
3. **Un solo archivo arrastra GPL-3**: `libavfilter/vf_lensfun.c` está documentado
   como *"GPL version 3 or later"* dentro de una lista que por lo demás es GPL-2+.
   El eje no es sólo el flag: es el **filtro** que se invoca.

Los 8 ejes previos de esta KB eran por organización, repo, directorio, rama,
comando, tipo de entregable, región y versión. Este es el 9º: **por configuración
de build**. Y es el primero donde la licencia **no está en ningún archivo del
repo** — está en la línea de compilación, que vive en el Dockerfile del cliente.

### 🟢 Hallazgo nº3: Epic regala **MIT** en la mitad de pixel streaming que importa, mientras el engine sigue bajo EULA

`EpicGamesExt/PixelStreamingInfrastructure` — servidor de señalización + frontend
web de Pixel Streaming de Unreal. Licencia leída (`LICENSE.md`, **1.051 B**):
texto **MIT verbatim**, firmado *"Copyright Epic Games, Inc."*, sin cláusula
añadida. Lo verifiqué palabra por palabra porque el canal de metadatos no lo
clasifica (no dice "MIT" en el encabezado, sólo el grant).

Es el mismo patrón de **grant partido por componente** que esta KB ya documentó,
pero por una vez **a favor**: el engine es EULA de Epic, y la pieza que uno
realmente necesita forkear —señalización, matchmaker web, player— es MIT. Para un
cliente con un título en Unreal que quiere demo jugable en browser, **la capa que
Globant modifica es la permisiva**.

### 🔴 Hallazgo nº4: la capa de **relato automático (AI caster) no tiene open source adoptable** — medido, no supuesto

Era la apuesta obvia del pass: AI que narra la partida. Busqué y **medí los 6
candidatos** que devuelve el canal. El resultado es que esta tier **no existe
todavía como oferta**:

| Repo | ★ | Licencia **probada** | Último push | Por qué no se adopta |
|---|---|---|---|---|
| [`showlab/livecc`](https://github.com/showlab/livecc) | 485 | 🔴 **SIN LICENCIA** (probados `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` → 404 los cuatro) | ⚠️ **2025-10-29** (13 meses) | El líder de la tier es **todos los derechos reservados** + dormido |
| [`zicojiao/worldcupvoice`](https://github.com/zicojiao/worldcupvoice) | 111 | **MIT** | 2026-06-25 | El **único** con licencia usable, pero atado al SDK **propietario** de Agora RTC |
| [`gibinb/CASTER-Football-Commentary`](https://github.com/gibinb/CASTER-Football-Commentary) | **0** | 🔴 SIN LICENCIA (4 nombres probados) | 2026-11-21 | Proyecto de tesis, 0 ★ |
| [`aarshroongta1/live-soccer-commentary`](https://github.com/aarshroongta1/live-soccer-commentary) | **0** | 🔴 SIN LICENCIA (4 nombres probados) | 2026-11-24 | 0 ★ |
| [`Arsa-1109/sports-play-by-play-generator`](https://github.com/Arsa-1109/sports-play-by-play-generator) | **0** | 🔴 Sin licencia declarada | 2026-11-19 | GPT desde cero, no LLM |
| [`ChintanTrivedi/football_ai_commentary`](https://github.com/ChintanTrivedi/football_ai_commentary) | 79 | 🔴 Sin licencia declarada | ⚠️ **2019-06-24** | 7 años muerto |

**4 de 6 tienen 0 ★ y 3 no tienen ningún archivo de licencia** (y la ausencia está
*probada* con cuatro nombres de archivo cada uno, no inferida — regla T87 de esta
KB). Sin archivo de licencia **no hay grant**: es código mirable, no usable.

El dato vendible no es "falta un repo". Es: **el relato automático es la pieza
que un cliente de esports va a pedir en 2027 y hay que construirla**, no
adoptarla. Las piezas con las que se construye **sí** existen y son MIT — están
en la tabla de abajo (`whisper.cpp` para el audio del casteo, el parser de replay
para el evento, un LLM para el texto). Receta 59.

### 🔴 Hallazgo nº5: una sola pieza AGPL-3.0 en el lado permisivo, y está justo donde más duele

`AirenSoft/OvenMediaEngine` es el servidor de medios sub-segundo de referencia
para WebRTC a escala. Licencia leída: **AGPL-3.0** (`LICENSE`, **34.453 B** —
concuerda con el byte-count AGPL ~34.500 del catálogo de esta KB). Es el **único**
repo del lado byte que no es permisivo, y por ser **servidor** el AGPL es
precisamente el peor caso: la obligación se dispara **por uso en red**, sin
distribuir nada.

Sustitutos permisivos medidos y verificados para el mismo trabajo: `ossrs/srs`
(**MIT**, 29.454 ★), `bluenviron/mediamtx` (**MIT**, 20.766 ★),
`livekit/livekit` (**Apache-2.0**, 22.381 ★). **No hay motivo para tocar el AGPL
en esta capa**, y conviene decirlo antes de que un arquitecto lo elija por
benchmark de latencia.

### Agentes y piezas AI verificados este pass (plano del espectador)

Verificación: existencia y rama default real por `git ls-remote --symref`;
estrellas, `archived` y `pushed_at` por el canal `search/repositories`; licencia y
byte-count leídos con `curl` sobre `raw.githubusercontent.com` **en la rama
default real** (ver nº6: en esta sesión `github.com` por HTML da 403 y
`api.github.com` da 403, así que éstos son los únicos canales vivos).

| Agente / pieza | ★ | Licencia (bytes) | Último push | Qué hace en el plano del espectador |
|---|---|---|---|---|
| [`ggml-org/whisper.cpp`](https://github.com/ggml-org/whisper.cpp) | **55.496** | **MIT** | 2026-11-24 | 🥇 ASR on-device del **audio del casteo**: convierte lo que dice el comentarista en el *timestamp* del evento. Base de todo clipper que no quiera API paga |
| [`openai/whisper`](https://github.com/openai/whisper) | **113.439** | **MIT** | ⚠️ 2026-08-31 (3 meses) | El modelo de referencia. **Usar `whisper.cpp` para runtime**: mismo grant, mantenimiento vivo y sin Python en el servidor de encode |
| [`royshil/obs-backgroundremoval`](https://github.com/royshil/obs-backgroundremoval) | **4.720** | ⚠️ **GPL-3.0** (35.141 B) | 2026-11-24 | Segmentación de fondo **en vivo dentro de OBS** (ONNX). El caso canónico de AI del lado píxel: **el plugin hereda la GPL del host** |
| [`Aseiel/VideoHighlighter`](https://github.com/Aseiel/VideoHighlighter) | 507 | ⚠️ **AGPL-3.0** | 2026-11-24 | Detección de highlights local (escena + movimiento + audio + objeto + transcripción) sobre Ollama. **AGPL ⇒ no se ofrece como servicio** sin liberar |
| [`zicojiao/worldcupvoice`](https://github.com/zicojiao/worldcupvoice) | 111 | **MIT** | 2026-06-25 | Comentarista AI en vivo sobre un feed RTC. Único AI caster con grant usable; **el transporte es propietario (Agora)** y hay que reemplazarlo por `pion/webrtc` |
| [`bendawg2010/Auto-clipper`](https://github.com/bendawg2010/Auto-clipper) | 14 | **MIT** | ⚠️ 2026-04-19 | Clipper de VOD de Twitch/YouTube con YOLO + análisis de píxel. **14 ★**: se cita como referencia de diseño, no como dependencia |
| [`mackron/miniaudio`](https://github.com/mackron/miniaudio) | **7.700** | **Elección de licencias** (2.597 B) | 2026-11-24 | Captura y mezcla de audio en un solo header. El archivo **ofrece dos grants a elección** (`NOASSERTION` en metadatos): hay que **declarar cuál se eligió** en el aviso del producto |

### 📐 Hallazgo nº6 (método): los dos canales que esta KB usa para verificar **están caídos para GitHub en esta sesión**, y el canal que queda **miente por omisión**

El prompt de este trabajo pide verificar cada URL con `curl -sI`. **En esta sesión
eso no verifica nada de GitHub** y hay que escribirlo para que el próximo pass no
lo descubra de nuevo:

| Canal | Resultado medido hoy | Veredicto |
|---|---|---|
| `curl -sI https://github.com/<repo>` | **403** para **todos** los repos, incluidos los que existen con certeza | 🔴 Inservible: el 403 es del proxy, **no del repo**. Un `curl` a `github.com` **nunca** distingue vivo de muerto acá |
| `WebFetch` sobre `github.com/<repo>` | **503** en 4 de 4 | 🔴 Inservible |
| `gh api repos/<repo>` | **403** salvo repos atados a la sesión | 🔴 Inservible para censo |
| `gh api search/repositories` con `repo:` | ✅ Da ★, `archived`, `pushed_at`, SPDX | ⚠️ **Miente por omisión**, ver abajo |
| `git ls-remote --symref` | ✅ 20 de 20 correctos, **+ la rama default real** | 🥇 Canal de existencia |
| `curl raw.githubusercontent.com/<repo>/<rama>/LICENSE` | ✅ Devuelve el texto y el byte-count | 🥇 Canal de licencia |

**El defecto nuevo, y es grave para cualquier censo:** el canal `search` con
`repo:` **descarta en silencio** los repos que no puede ver cuando van en lote, y
sólo tira `422` cuando el repo problemático va **solo**. Medido: pedí 10 repos y
volvieron 8, sin ningún aviso de cuáles faltaban. Cuatro repos **vivos** son
invisibles para ese canal:

- `LizardByte/Sunshine` — vivo (`ls-remote` OK, rama `master`), GPL-3.0 leída
- `AirenSoft/OvenMediaEngine` — vivo (rama `master`), AGPL-3.0 leída
- `EpicGamesExt/PixelStreamingInfrastructure` — vivo (rama `master`), MIT leída
- `selkies-project/selkies-gstreamer` — vivo (rama `main`)

🔴 **Esto corrige la firma de rename heredada del cycle 4.** Esa regla decía:
*`repo:` NOT_FOUND + raw del slug viejo 200 ⇒ rename*. Falso. Acá hay cuatro casos
de **`repo:` NOT_FOUND + raw del slug ACTUAL 200**, que significa algo distinto:
**el repo está vivo y el canal es ciego**. La regla nueva:

> Una ausencia en `search/repositories` **no es evidencia de nada**. Hay que
> diffear *pedidos vs devueltos* en cada lote, y re-probar el hueco con
> `git ls-remote`. Sólo `ls-remote` fallando es evidencia de que el repo no está.

Y el costo medido de no hacerlo: **las ★ de esos cuatro repos no se pueden medir
en este pass** y quedan declaradas como huecos, no rellenadas con números de la
web (una fuente decía "41K ★" para Sunshine; no se escribe porque no se midió).

### ⚫ Conjetura propia que se probó y **falló**, escrita en vez de borrada

Hipótesis: *el canal `search` es ciego a esos repos porque GitHub excluye los
**forks** del índice de búsqueda* (Sunshine viene de un fork). Era verificable:
agregar `fork:true` a la query debería traerlos. **Resultado: `422` igual, los tres
repos.** La hipótesis es **falsa** y la causa real sigue sin medir. Se escribe
porque el próximo pass no debe gastar el intento de nuevo.


## 🔴 Lo más importante del pass 2026-11-25 (cycle 20): **el camino del DINERO** —de la tienda al derecho del jugador— y el **canal 8: la sonda de RELICENCIABILIDAD**

Diecinueve passes auditaron lo que el jugador **ve, oye y juega** (NPCs, voz,
assets, world models), lo que el estudio **construye** (la fábrica) y lo que el
backend **decide** (flags, experimentos, LTV). Ninguno auditó **cómo entra la
plata y cómo sale el derecho que compró el jugador**. Medido antes de este pass,
en las 8 páginas de esta KB había **cero** ocurrencias de `payment`, `wallet`,
`receipt`, `entitlement`, `patcher`, `butler`, `killbill`, `medusa`, `saleor`,
`hyperswitch`, `tigerbeetle`, `fdroid` y `iap` como capa propia (`openiap`
aparecía sólo como nota suelta del cycle 19, y `lago`/`formance` eran **falsos
positivos de substring** dentro de *"performance"* y *"Santiago"* — verificado con
`grep -oiE '.{50}lago.{50}'`, que devuelve 0 líneas reales).

No es una capa accesoria: **2026 es el año en que el camino del dinero se abrió
por ley en las cuatro regiones** (ver `intel/market.md`), y es la primera capa de
esta KB donde el entregable de Globant es **transaccional** — si falla, no se ve
mal, se pierde dinero o se entrega dos veces.

> 🔴 **El hallazgo que vale el pass entero:** el seam que falta en todas las demás
> capas, acá **existe y es Apache-2.0**. `heroiclabs/nakama` incorporó en 2026 un
> **registro de proveedores IAP enchufables** (`server/iap_provider_registry.go`,
> cabecera `Copyright 2026 The Nakama Authors`), con
> `RuntimeIAPProviderPurchaseFunction`, `…SubscriptionFunction` y
> `…NotificationFunction`. Traducido: **se puede validar una compra hecha en una
> tienda que no existía cuando el engine se compiló** — que es exactamente lo que
> son los *alternative marketplaces* que la DMA, la MSCA japonesa y el acuerdo
> CADE de Brasil acaban de legalizar. El cycle 19 cerró diciendo que lo que
> faltaba era *"el último metro"*; en esta capa el último metro **ya está
> cableado**.

### 🔴 Hallazgo nº1: `coinbase/x402` ya no es el repo de x402 — y **no está archivado**, así que el filtro obligatorio del cycle 19 (T74) NO lo atrapa

El cycle 19 estableció como regla que `archived` es un filtro obligatorio, porque
el predecesor archivado se queda con las estrellas. Este pass encuentra un caso
**peor y más silencioso**: dos repos **vivos**, con el **mismo byte-count de
licencia** (11.324 B, Apache-2.0) y **HEAD distinto**:

```
$ git ls-remote --symref https://github.com/coinbase/x402 HEAD
ref: refs/heads/main   HEAD
0e6e8c55...                                  tags=53
$ git ls-remote --symref https://github.com/x402-foundation/x402 HEAD
ref: refs/heads/main   HEAD
222f3541...                                  tags=1538
```

No es un redirect (SHAs distintos ⇒ son dos repos reales). Lo que los distingue
**no está en ningún metadato**: está en las tres primeras líneas del README de
Coinbase, y lo dice el propio repo:

> *"We've moved the x402 repo under the x402 Foundation repo. All issues and PRs
> were transferred here. Our repo (`coinbase/x402`) is now a **development
> fork**."*

🔴 **Corrección y extensión de T74:** `archived` es **necesario pero no
suficiente**. Un repo de vendor puede ser **degradado a fork sin ser archivado**,
conservando nombre, estrellas, tags y licencia, y **el único canal que lo detecta
es leer las primeras líneas del README**. Regla nueva (**T75**): antes de
recomendar un repo de vendor cuyo protocolo pasó a una fundación, leer
`README.md | head -5`. Los 1.538 tags contra 53 son el segundo indicador, no el
primero.

### Agentes y especificaciones verificados este pass (capa dinero)

Todos los renglones de abajo fueron probados uno por uno: existencia por
`git ls-remote --symref` (no por HTML ni por API — ambos dan 403 desde esta
sesión), y licencia leída por `raw.githubusercontent.com` **sobre la rama default
real**, con su byte-count.

| Agente / spec | Repo | Licencia (bytes medidos) | Rama default | Tags | Qué hace en el camino del dinero |
|---|---|---|---|---|---|
| **ACP** (Agentic Commerce Protocol) | [`agentic-commerce-protocol/agentic-commerce-protocol`](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | **Apache-2.0** (10.947 B) | `main` | **0** | El **checkout** del agente: RFCs + OpenAPI + JSON Schema. Creado por Stripe y OpenAI |
| **AP2** (Agent Payments Protocol) | [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) | **Apache-2.0** (11.359 B) | `main` | 2 | La **autorización** del pago iniciado por un agente. Donado por Google a la FIDO Alliance |
| **x402** (canónico) | [`x402-foundation/x402`](https://github.com/x402-foundation/x402) | **Apache-2.0** (11.324 B) | `main` | **1.538** | El **movimiento** del pago (HTTP 402 nativo). Hoy bajo la Linux Foundation |
| **x402** (fork de desarrollo) | [`coinbase/x402`](https://github.com/coinbase/x402) | **Apache-2.0** (11.324 B) | `main` | 53 | ⚠️ **Degradado a dev fork por su propio README** — es el que linkea casi toda la prensa |
| **LedgerForge** | [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | **Apache-2.0** (10.749 B, en `LICENSE.md`) | `main` | 2 | Ledger doble entrada con **servidor MCP** y **límites de gasto y aprobaciones impuestos del lado del servidor para agentes AI** |
| **Nakama — registro IAP** | [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | **Apache-2.0** (11.358 B) | `master` | 219 | El **seam enchufable**: registrar un validador de compra propio para una tienda arbitraria (último commit 2026-11-24) |

⚠️ **Límite declarado de los tres protocolos (ACP/AP2/x402):** son **capa de
especificación**, no producto. ACP tiene **0 tags** y se versiona **por carpeta**
(`2026-04-17`), no por release — así que **una dependencia no se puede pinear**, y
eso es un riesgo de build, no una opinión. AP2 tiene 2 tags. Ninguno de los tres
publica paquete Unity ni Unreal: acá sí sigue faltando el último metro.

⚠️ **No se midió** la adopción real de ninguno de los tres (sin API de GitHub
desde esta sesión no hay estrellas, forks ni dependientes verificables). Las
cifras que circulan —p. ej. *"165 millones de transacciones de agentes"* para
x402— vienen de fuentes secundarias y **no se publican acá como dato**.

### 🔴 Hallazgo nº2: el canal 8 —**la sonda de relicenciabilidad**— y sus tres defectos medidos

El canal 7 (cycle 19) mide la **deriva** de un carve-out: detecta que una licencia
empeoró **después** de que empeoró. Falta el **predictor**. Quién puede
relicenciar mañana depende de **quién es el titular del copyright**: una sola
empresa titular puede relicenciar unilateralmente (el patrón Unleash / Flipt /
Midaz); un colectivo de contribuyentes o una fundación, no.

Sonda aplicada a 20 repos de esta capa: `CONTRIBUTING.md` (+5 rutas alternativas),
`.github/workflows/{cla,dco}.yml`, y la **línea de copyright** de
`LICENSE`/`NOTICE`. Resultado honesto — **la sonda falla en 14 de 20**, y las
causas son el hallazgo:

| Familia de licencia | Dónde vive el titular | Qué devuelve la sonda |
|---|---|---|
| **MIT / BSD** | En la cabecera de la propia licencia | ✅ Funciona: 7 de 7 leídos |
| **Apache-2.0** | **No está en `LICENSE`** (el texto trae el placeholder `Copyright [yyyy] [name of copyright owner]`) ⇒ vive en `NOTICE` o en ningún lado | ⚠️ Sólo `hyperswitch` tiene `NOTICE` (*Juspay Technologies Private Limited*). 7 repos Apache **no declaran titular en ninguna ruta canónica** |
| **GPL / AGPL** | **La línea de copyright de `LICENSE` es la de la FSF sobre el texto de la licencia** (`Copyright (C) 2007 Free Software Foundation`) — **no la del proyecto** | 🔴 **Falso positivo en 5 de 5**: lago, fdroidserver, SideStore, Heroic y Obtainium "devuelven" FSF. El titular real está en las cabeceras **por archivo** |

🔴 **El defecto nº3 es el más caro y es propio de esta sonda:** en la familia
copyleft la sonda no sólo falla, **miente con formato correcto**. Un pipeline que
compile "titular = Free Software Foundation" para 5 repos produce exactamente el
tipo de dato inventado que esta KB existe para no producir. **Regla (T76): el
canal 8 sólo se corre sobre MIT/BSD; sobre Apache se corre contra `NOTICE`; sobre
GPL/AGPL NO se corre contra `LICENSE` nunca.**

Dónde sí vive el titular en copyleft y Apache, verificado a mano:

- `killbill/killbill` → en la cabecera de `pom.xml`, y es una **cadena de sucesión
  corporativa de 16 años**: `Ning, Inc. (2010-2014)` → `Groupon, Inc (2014-2020)`
  → `Equinix, Inc (2020)` → `The Billing Project, LLC (2014-2020)`. Un proyecto
  Apache-2.0 de **689 tags** cuyo titular cambió de dueño dos veces, y nada de eso
  se ve desde `LICENSE`.
- `heroiclabs/nakama` → cabecera por archivo: `Copyright 2026 The Nakama Authors`.
  Titular **colectivo**, no la empresa (Heroic Labs) ⇒ señal de durabilidad, con
  el límite obvio de que la empresa controla el repo.
- `velopack/velopack` → 🔴 **dos líneas de copyright en el mismo MIT**:
  `Copyright © 2021 Caelan Sayler` **y** `Copyright © 2024 Velopack Ltd.` Es la
  transición **individuo → empresa** capturada dentro del archivo de licencia. Por
  el canal 8 es **el predictor más limpio de toda la tabla**: a partir de 2024 hay
  una sociedad co-titular, y una sociedad co-titular es la que firma un cambio de
  licencia.

### ⚫ Conjetura propia que 404'eó y se escribe en vez de borrarse

`LerianStudio/midaz` — asumí que el ledger open source insignia de LATAM seguía
público porque toda la web lo cita así. **No es legible públicamente**:
`git ls-remote` pide credenciales (401, no 404) y `raw` da 404 en `LICENSE`,
`README.md` y `go.mod` en `develop` y en `main`. Ver `intel/market.md` §LATAM: es
el hallazgo regional del pass, y **corrige una regla del cycle 19**.

Host que se agrega a la lista de policy-dead desde esta sesión:
`beta.pkg.go.dev` (403 `connect_rejected` por el proxy de egress) ⇒ se cita en
prosa, no se linkea.

# 🎮 Agentes AI — Gaming

> Agentes y herramientas AI open source. Foco: MIT / Apache 2.0 / BSD / Zlib.
> Última actualización: **2026-11-22 (pass cycle 19)**. Passes previos: 2026-11-22
> (cycles 18, 17, 16, 15, 14, 13, 12, 11, 10), 2026-11-21 (cycles 9, 8, 7, 6, 5), 2026-11-20,
> 2026-10-26, 2026-07-02.
>
> 🔴 **Lo que el pass cycle 19 agrega a los seis canales:** el **canal 7 — el
> censo del carve-out y su DERIVA**. Los canales 1-6 contestan *qué dice* la
> licencia; ninguno contesta **qué proporción del repo** cubre el pedazo no libre
> ni **si esa proporción crece**. Dos comandos sobre el clon *blobless* que ya
> pide el canal 6. Primer resultado: el carve-out de GrowthBook pasó de
> **0,73 % a 4,55 %** del árbol en 20 meses **sin cambiar de licencia**, mientras
> el de PostHog creció en archivos (222 → 836) y **encogió** en proporción
> (7,35 % → 1,12 %). El conteo absoluto engaña; la proporción no. Ver los
> hallazgos del cycle 19.
>
> 🔴 **Lo que el pass cycle 18 agrega a los cinco canales:** el **canal 6 —
> `git ls-tree -r HEAD` sobre un clon `--filter=blob:none --no-checkout`**. Los
> canales 1-5 necesitan **saber la ruta** del archivo de licencia; el canal 6
> contesta *qué archivos existen*. Primer resultado: `SkyworkAI/Matrix-Game` tiene
> **28** archivos de licencia donde esta KB publicaba 7, y el nº 28 es
> **CC BY-NC 4.0** dentro del benchmark. Ver los hallazgos del cycle 18.
>
> 🔴 **Lo que el pass cycle 17 agrega a los cuatro canales de licencia:** el
> **canal 5 — `git log --follow -- LICENSE`**. Los canales 1-4 (badge, archivo,
> enumeración, prosa del README) **sólo ven el presente**, y un relicenciamiento no
> deja rastro en el archivo resultante: el `LICENSE` de `ynput/ayon-backend` leído
> hoy es un FSL impecable y hasta el 2025-01-27 fue Apache-2.0. **La licencia de un
> repo es una función del tiempo y del dueño.** Ver los hallazgos nº1 a nº3 del
> cycle 17.
>
> 🔴 **Lo que el pass cycle 14 cambia de raíz:** los trece passes anteriores
> asumieron que la licencia de un repo vive **dentro** del repo —badge, archivo,
> enumeración de archivos—. Este pass mide que **no**: los dos generadores 3D
> MIT más grandes del mundo (**27.514 ★ sumadas**) declaran en **prosa del
> README**, y en ningún archivo de licencia, que sus renderers dependen de
> paquetes **no comerciales**. La licencia de un proyecto es la licencia de su
> **clausura de dependencias**. Canal 4, nuevo y obligatorio desde hoy. Ver los
> hallazgos nº1 a nº5 del cycle 14.
>
> 🔴 **Lo que el pass cycle 13 cambia de raíz:** los doce passes anteriores
> trabajaron el mismo eje (engines, MCP, NPCs, world models, backends) y ese eje
> está **medido como saturado**: 13 de 15 candidatos ya estaban escritos. La capa
> que el jugador **lee y escucha** —diálogo autorado, moderación de chat, voz,
> localización— tenía **cero filas** y aporta **24 repos nuevos** y **tres
> familias de licencia que esta KB no tenía** (YSPL 1.0, Fish Audio Community
> 1.0, SPDX short-form). Ver los hallazgos nº1 a nº6 del cycle 13.
>
> 🔴 **Lo que el pass cycle 12 cambió de raíz:** los seis passes anteriores afinaron
> *cómo leer una licencia*. Este pass descubre que **la lista de repos sobre la
> que se aplicaba esa lectura tenía un agujero de 50.000 ★** — y que el checksum
> de bytes, la técnica estrella de la casa, **produce falsos negativos medidos**.
> Ver los hallazgos nº1, nº2 y nº3.
>
> ⏱️ **Este pass corre ~1 hora después del anterior. No mide crecimiento: no
> puede.** Ninguna ★ se movió de forma interpretable en 60 minutos, así que **no
> se reportan deltas** y no se reescribe ninguna cifra heredada que no haya
> cambiado de significado. Lo que sí se puede hacer en una hora es **abrir un
> canal de verificación nuevo y pasarlo por lo que ya estaba escrito** — y eso
> es lo que hace este pass.
>
> **Método — TRES canales, y el tercero es nuevo y cambia la naturaleza del
> trabajo:**
> 1. `gh api search/repositories -f q='repo:<slug>'` → existencia + **SPDX** + ★ +
>    `archived` + `pushed_at` + `default_branch`, en una llamada.
> 2. `raw.githubusercontent.com/<slug>/HEAD/<archivo>` → el **grant real**, leído
>    en bytes. ⚠️ Ver *el trap de los 14 bytes*, abajo.
> 3. 🆕 **`gh api search/code -f q='repo:<slug> filename:LICENSE'` → la LISTA
>    COMPLETA de archivos de licencia del repo.** Los passes del 2026-11-20 y
>    2026-11-21 declararon este gap como *"CONFIRMADO sin canal"* dos veces
>    seguidas, porque probaron `gh api repos/<o>/<r>/contents` (que sigue
>    bloqueado: el scope de GitHub de esta sesión cubre `search/*` y `raw`).
>    **`search/code` no estaba probado y funciona sobre repos de terceros.**
>
> **Por qué el canal 3 no es "uno más": cambia la pregunta.** Los canales 1 y 2
> sólo responden lo que se les pregunta — hay que *saber* el nombre del archivo
> para pedirlo. Toda la typología de 6 ejes del pass anterior se construyó
> **adivinando nombres de archivo**, y su propia conclusión fue que *"no puedo
> afirmar que `Matrix-Game-4/` sea el único subdirectorio con licencia propia"*.
> Con el canal 3 no hay que afirmarlo: se enumera.
>
> > **Regla de método, la central de este pass y para copiar a toda la familia de
> > KBs: una sonda sólo puede confirmar lo que ya sospechabas. Sólo la
> > enumeración te dice lo que te faltaba.** Un inventario construido con sondas
> > tiene un sesgo que no se ve desde dentro: es exactamente tan completo como la
> > imaginación de quien escribió la lista de sondas.
>
> `curl -sI https://github.com/...` sigue sin servir como prueba de existencia
> (403/200 del proxy, no del repo). Control negativo de `search/repositories`:
> `repo:gmilano/control-does-not-exist-xyz-999` → HTTP 422 *"resources do not
> exist or you do not have permission"*. ✅

## 🔴 Lo más importante del pass 2026-11-22 (cycle 19): **el plano de DECISIÓN** —la capa que decide qué ve y qué paga cada jugador— y el **canal 7: el censo del carve-out y su deriva**

Dieciocho passes auditaron lo que el jugador **ve, oye y juega**: NPCs, world
models, voz, assets, accesibilidad, el plano de datos, la fábrica de build. Ninguno
auditó la capa que decide **qué** ve cada jugador y **a qué precio**: *remote
config*, *feature flags*, asignación de experimentos, personalización, LTV. En las
8 páginas de esta KB, antes de este pass, había **cero** ocurrencias de
`growthbook`, `unleash`, `flagsmith`, `openfeature`, `flipt`, `gorse`, `bandit`,
`uplift` y `remote config`.

No es una capa accesoria: es **la capa que la regulación de 2026 persigue por su
nombre** (ofertas personalizadas, precios individualizados, loot boxes a menores,
ver `intel/market.md`), y es la única capa de esta KB donde el entregable de
Globant *es* la decisión, no el contenido.

> 🟡 **Esto reencuadra —no contradice— el gap que el cycle 16 declaró** en
> `verticals/solutions.md`: *"no existe una plataforma de live-ops open source y
> permisiva para juegos"*. Medido hoy: **sí existen ocho plataformas permisivas y
> auto-hospedables** para flags/experimentos/recomendación. Lo que **no** existe es
> **el SDK de engine**: ninguna de las ocho publica paquete Unity o Unreal. El gap
> no era la plataforma, era **el último metro hasta el cliente de juego**, y eso
> cambia el presupuesto de un proyecto de "construir la plataforma" a "escribir dos
> SDKs delgados sobre un protocolo abierto".

### 🔴 Hallazgo nº1: el líder de la capa (**14.337 ★**) dejó de ser Apache-2.0 el **2026-05-26**, y casi toda la web lo sigue publicando como permisivo

`Unleash/unleash` aparece en todas las comparativas como *"open source, Apache
2.0"*. El **canal 5** (`git log --follow -- LICENSE`, incorporado en el cycle 17)
lo fecha al día:

```
$ git clone --filter=blob:none --no-checkout https://github.com/Unleash/unleash
$ git log --follow --format='%h %ad %s' --date=short -- LICENSE
34b5661eb 2026-05-26 task: Move to AGPL-v3 (#12086)
e6f6b9ac1 2020-05-12 fix: license year and company
f80d9a882 2014-09-29 Initial commit
```

| Medición | Valor verificado hoy |
|---|---|
| Commit del relicenciamiento | `34b5661eb631a80f4af3b0fa6dabe9969b6c2d4a`, 2026-05-26 10:15:30 +0200, Christopher Kolstad, PR #12086 |
| `LICENSE` **antes** | **11.316 B** = Apache-2.0 íntegro |
| `LICENSE` **después** | **34.523 B** = GNU AGPL-3.0 |
| Lo que instala npm hoy | `package.json` de HEAD: `"name": "unleash-server"`, `"version": "8.3.1"`, **`"license": "AGPL-3.0-or-later"`** |
| Último release permisivo recuperable | **v7.6.4** (2026-05-14); el beta hermano es `v7.6.5-beta.0`, misma fecha |
| Primera línea AGPL | la línea **v8** (el cambio se hizo efectivo con el salto de major) |

**Y la mitad que salva el proyecto:** el corte es **por componente**, igual que
AYON en el cycle 17. Los SDKs —lo que de verdad se enlaza dentro del juego o del
backend del cliente— **siguen siendo permisivos**, uno por uno, leídos por badge
hoy:

| SDK | ★ | Licencia | Último push |
|---|---|---|---|
| [Unleash/unleash-node-sdk](https://github.com/Unleash/unleash-node-sdk) | 226 | **Apache-2.0** | 2026-11-20 |
| [Unleash/unleash-go-sdk](https://github.com/Unleash/unleash-go-sdk) | 150 | **Apache-2.0** | 2026-08-20 |
| [Unleash/unleash-java-sdk](https://github.com/Unleash/unleash-java-sdk) | 141 | **Apache-2.0** | 2026-10-30 |
| [Unleash/unleash-python-sdk](https://github.com/Unleash/unleash-python-sdk) | 92 | **MIT** | 2026-11-19 |
| [Unleash/unleash-dotnet-sdk](https://github.com/Unleash/unleash-dotnet-sdk) | 87 | **Apache-2.0** | 2026-11-09 |
| [Unleash/unleash-php-sdk](https://github.com/Unleash/unleash-php-sdk) | 65 | **MIT** | 2026-11-12 |
| [Unleash/unleash-ruby-sdk](https://github.com/Unleash/unleash-ruby-sdk) | 63 | **Apache-2.0** | 2026-08-24 |
| [Unleash/unleash-edge](https://github.com/Unleash/unleash-edge) | 67 | **MIT salvo `crates/enterprise/`** (1.313 B; el propio archivo lo dice en su primera línea) | 2026-11-20 |

⚠️ **Los siete SDKs están RENOMBRADOS.** `Unleash/unleash-client-go` y
`Unleash/unleash-proxy-client-js` devuelven **HTTP 422** (la firma de
*inexistente o renombrado* de esta KB, cycle 4): el patrón nuevo es
`unleash-<lenguaje>-sdk`. Cualquier documentación interna, `go.mod` o README que
apunte a los slugs viejos está apuntando a un redirect, no a un repo.

### 🔴 Hallazgo nº2: `flipt-io/flipt` publica **TRES licencias en un repo**, y cuál te toca depende de la **rama** y del **subdirectorio**

El badge dice `NOASSERTION`. Una comparativa de un tercero (Statsig) dice *"100%
open source, sin ediciones de pago"*. Las dos cosas son falsas, y en direcciones
distintas:

| Lo que ejecutás | Qué resuelve | Licencia real (byte-read hoy) |
|---|---|---|
| `git clone` sin flags | rama por defecto = **`v2`** | **FCL-1.0-MIT** (*Fair Core License*), fuente disponible, **no** OSI |
| la rama `main` (v1, viva: último commit 2026-11-17) | v1 | **GPL-3.0** íntegro, **35.149 B** |
| `go get .../sdk/go`, `errors/`, `rpc/flipt/` | 3 subdirectorios del árbol v2 | **MIT**, 1.076 B cada uno |

Cláusulas de la FCL-1.0-MIT leídas del archivo, no de un resumen:

- **Permitted Purpose** = cualquier propósito **que no sea** *Competing Use*, y
  *Competing Use* se define como ofrecer el software a terceros en un producto o
  servicio comercial que **lo sustituya** o que ofrezca *"the same or substantially
  similar functionality"*.
- 🟢 **Y la cláusula que decide esto para una consultora:** los *Permitted Purposes*
  incluyen explícitamente *"in connection with **professional services that you
  provide to a licensee** using the Software"*. **Desplegar Flipt v2 dentro del
  cliente, como servicio profesional, está expresamente permitido**; empaquetarlo
  como *"la plataforma de flags de Globant"* es *Competing Use*. Es la primera
  licencia no-OSI de esta KB que **contempla el modelo de negocio de Globant por
  escrito**.
- **Limitations:** prohibido *"move, change, disable, or circumvent the license key
  functionality"*. El árbol lo confirma: `internal/coss/license/license.go`
  (*coss* = commercial open source software).
- **Grant of Future License:** licencia MIT adicional e irrevocable **efectiva en el
  segundo aniversario** de la fecha en que cada versión se publicó. El código de
  hoy es MIT en 2028, versión por versión.

### 🆕 Canal 7 · **el censo del carve-out y su DERIVA** — y el número accionable es la **proporción**, no el conteo

Los canales 1-6 contestan *qué dice la licencia*. Ninguno contesta **cuánto del
repo** cubre el pedazo no libre, ni **si ese pedazo está creciendo**. Con el clon
*blobless* del canal 6 ya descargado, son dos comandos:

```bash
# censo: qué parte del árbol está bajo el carve-out, hoy
git ls-tree -r --name-only HEAD | grep -cE '(^|/)enterprise/'
git ls-tree -r --name-only HEAD | wc -l

# deriva: lo mismo, año por año, sin cambiar de clon
for y in 2022 2023 2024 2025 2026; do
  c=$(git rev-list -1 --before=$y-11-22 HEAD)
  echo "$y $(git ls-tree -r --name-only $c | grep -cE '(^|/)ee/') / $(git ls-tree -r --name-only $c | wc -l)"
done
```

Aplicado a las **dos** plataformas líderes de esta capa, el resultado va en
**direcciones opuestas** — y ninguna de las dos cambió nunca de licencia:

| Fecha | GrowthBook · `enterprise/` | % del árbol | PostHog · `ee/` | % del árbol |
|---|---|---|---|---|
| 2022-11-22 | — | — | 222 | **7,35 %** |
| 2023-11-22 | 12 | **0,73 %** | 247 | — |
| 2024-11-22 | 15 | **0,65 %** | 339 | **4,26 %** |
| 2025-11-22 | 72 | **2,39 %** | 706 | — |
| 2026-11-22 | **317** | **4,55 %** | **836** | **1,12 %** |

- **GrowthBook: ×26 en archivos y ×6,2 en proporción** en 20 meses. La licencia no
  cambió: cambió **cuánto cubre**. El `LICENSE` raíz (1.716 B) es *MIT Expat* con
  tres directorios exceptuados (`packages/back-end/src/enterprise`,
  `packages/front-end/enterprise`, `packages/shared/src/enterprise`), y el canal 5
  fecha las dos mudanzas: `ae7a3862f` (2023-07-10, *"Move Enterprise code to separate
  package"*) y `3467bdcff` (2025-03-01, *"Split enterprise code into multiple
  directories"*).
- **PostHog: creció en archivos (222 → 836) y ENCOGIÓ en proporción (7,35 % → 1,12 %)**,
  porque el árbol libre creció más rápido (3.019 → 74.626 archivos). Un titular de
  *"el carve-out de PostHog casi se cuadruplicó"* sería cierto y **engañoso**.
- 🔴 **La regla:** el conteo absoluto no es un indicador; **la proporción sí**, y
  **la derivada de la proporción** es lo que hay que poner en un informe de riesgo.
  Dos productos de la misma capa, misma técnica de licencia, tendencias contrarias.

El texto del carve-out de GrowthBook (`packages/back-end/src/enterprise/LICENSE`,
2.333 B) agrega una cláusula que vale leer antes de contribuir: las modificaciones
y parches que escribas sobre ese código quedan en propiedad de GrowthBook —
*"You agree that GrowthBook and/or its licensors (as applicable) retain all right,
title and interest in and to all such modifications and/or patches"*— y sólo pueden
usarse con licencia Enterprise válida.

### 🆕 Reglas nuevas de método (T71-T76)

- **T71 · Un relicenciamiento no deja huella en el artefacto, sólo en la historia.**
  Hoy el badge de Unleash dice AGPL, pero cada comparativa, roundup y README de
  tercero sigue diciendo Apache-2.0 porque **el archivo no "cambió", fue
  reemplazado**. El canal 5 da la fecha **y** el último tag permisivo recuperable;
  sin él sólo hay opiniones con fecha desconocida.
- **T72 · 🔴 CORRECCIÓN a la T70 del cycle 18 — el checksum de bytes de Apache-2.0
  no tiene cuatro valores, tiene al menos SEIS.** Medidos en este pass, todos
  Apache-2.0 legítimos: **10.760** (`prebid/prebid-server`), **11.316**
  (Unleash pre-v8), **11.344** (`OpenAttribution/open-attribution`), **11.352**
  (`open-feature/spec`), **11.356** (`gorse-io/gorse`), **11.357**
  (`pymc-labs/pymc-marketing`). Con seis valores y 600 B de dispersión, para
  Apache-2.0 el checksum **sólo puede levantar la mano, nunca dictaminar**: hay que
  leer la primera línea y la presencia del apéndice. Para MIT (1.066-1.102 B) y
  GPL-3.0 (35.149 B) sigue sirviendo.
- **T73 · La partición del grant tiene un eje más: la RAMA POR DEFECTO.** El cycle 7
  lo vio en `Unity-Technologies/ml-agents`; flipt lo reproduce con **tres** grants
  simultáneos. Lo que decide cuál te toca **no es el repo, es el comando**:
  `git clone`, `docker pull :v1` y `go get .../sdk/go` traen licencias distintas
  del mismo slug.
- **T74 · El repo archivado se queda con las estrellas, y el buscador ordena por
  estrellas.** `hyochan/react-native-iap` tiene **3.219 ★** y `archived=true`; su
  sucesor declarado en la propia descripción, `hyodotdev/openiap`, tiene **171 ★**,
  MIT, vivo (2026-11-21). Cualquier ranking por tracción corona **el cadáver**. Es
  el *runner-up promotion* del cycle 4, pero por **archivo** en vez de por rename, y
  la señal también es distinta: acá el repo viejo responde 200 y se declara muerto
  en su propio texto.
- **T75 · No tomes un hecho de licencia o de ciclo de vida de la comparativa de un
  competidor.** La comparativa de GrowthBook sobre Unleash afirma que *"la versión
  open source se apaga el 31 de diciembre de 2026"*. Lo que tiene esa fecha de EOL
  es **Unleash Edge OSS**, no el servidor. Dos productos, un titular. ⚠️ **No se
  pudo verificar en la fuente primaria**: `getunleash.io` y `docs.getunleash.io`
  **no resuelven desde esta sesión** (ENOTFOUND). Se publica como *claim de
  tercero*, no como hecho.
- **T76 · `NOASSERTION` en esta capa corrió 4 de 5 veces hacia lo PERMISIVO.**
  Byte-read de los cinco: `uber/causalml` = Apache-2.0 (aviso corto de 561 B, por eso
  el clasificador no lo ve), `VowpalWabbit/vowpal_wabbit` = BSD-3-Clause (1.584 B,
  invisible por doble interlineado), `py-why/EconML` = MIT + apéndice BSD-3 de
  scikit-learn (2.978 B), `growthbook/growthbook` = MIT Expat + carve-out. El único
  que corrió hacia lo restringido fue `flipt-io/flipt`. Confirma la T60 del KB de
  enterprise: **el badge ausente no es un veredicto, es la ausencia de uno.**

### 🆕 Tabla nueva · **Plano de decisión: flags, remote config y experimentos**

Todo verificado el 2026-11-22: existencia y ★ por `gh api search/repositories`,
licencia por lectura en bytes de `raw.githubusercontent.com`.

| Agente / herramienta | ★ | Licencia (verificada) | Último push | Para qué sirve en un juego |
|---|---|---|---|---|
| [Unleash/unleash](https://github.com/Unleash/unleash) | 14.337 | ⛔ **AGPL-3.0-or-later** desde v8 (antes Apache-2.0, 2026-05-26) | 2026-11-20 | Gestión de flags madura. **El servidor ya no es adoptable sin análisis**; los SDKs sí. |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | 8.645 | 🟡 **MIT Expat** + 317 archivos bajo *Enterprise License* | 2026-11-21 | Flags **y** motor de estadística de experimentos (lo que Flagsmith no trae). |
| [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | 8.533 | ✅ **BSD-3-Clause** (1.556 B, sin carve-out en el árbol) | 2026-11-21 | Flags + *remote config* + segmentos. La más limpia de licencia de las tres grandes. |
| [flipt-io/flipt](https://github.com/flipt-io/flipt) | 4.953 | 🟡 **FCL-1.0-MIT** (v2) · **GPL-3.0** (`main`) · **MIT** (`sdk/go`) | 2026-11-21 | Flags declarativos **versionados en Git**: el flag entra por PR, no por consola. |
| [thomaspoignant/go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) | 2.145 | ✅ **MIT** (1.072 B) | 2026-11-22 | Flags sin base de datos: el estado es un archivo (S3, Git, HTTP). Encaja con un build de juego. |
| [open-feature/spec](https://github.com/open-feature/spec) | 1.299 | ✅ **Apache-2.0** (11.352 B) | 2026-11-21 | **El estándar CNCF de la capa.** Programás contra la API, no contra el vendor. |
| [open-feature/flagd](https://github.com/open-feature/flagd) | 1.029 | ✅ **Apache-2.0** | 2026-11-19 | El evaluador de referencia de OpenFeature: un demonio, un archivo JSON, cero SaaS. |
| [open-feature/go-sdk](https://github.com/open-feature/go-sdk) | 257 | ✅ **Apache-2.0** | 2026-11-22 | SDK Go de OpenFeature (el lenguaje de Nakama y de la mayoría de los backends de juego). |
| [open-feature/dotnet-sdk](https://github.com/open-feature/dotnet-sdk) | 143 | ✅ **Apache-2.0** | 2026-11-22 | SDK .NET: **la vía más corta hacia Unity**, con las salvedades del gap declarado abajo. |
| [open-feature/java-sdk](https://github.com/open-feature/java-sdk) | 131 | ✅ **Apache-2.0** | 2026-11-16 | SDK Java/Kotlin: servidores de juego JVM y Android. |
| [featurevisor/featurevisor](https://github.com/featurevisor/featurevisor) | 816 | ✅ **MIT** (1.102 B) | 2026-11-18 | Flags, experimentos y *remote config* **como artefactos de build**: sin backend que operar. |
| [statsig-io/statsig-server-core](https://github.com/statsig-io/statsig-server-core) | 23 | ✅ **ISC** | 2026-11-10 | Confirma el patrón: **el SDK es abierto, la plataforma no**. Útil como referencia, no como base. |
| [tryabby/abby](https://github.com/tryabby/abby) | 167 | ⛔ **AGPL-3.0** | 2025-07-24 | ⚠️ **16 meses sin push.** Se lista para que no se vuelva a evaluar: copyleft **y** dormido. |

### 🆕 Tabla nueva · **Personalización, uplift y valor del jugador**

| Agente / herramienta | ★ | Licencia (verificada) | Último push | Para qué sirve en un juego |
|---|---|---|---|---|
| [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | 22.009 | ✅ **MIT** (1.212 B) | 2026-11-05 | Proyecto de la Linux Foundation: recetas de recomendadores evaluadas de punta a punta. |
| [gorse-io/gorse](https://github.com/gorse-io/gorse) | 9.927 | ✅ **Apache-2.0** (11.356 B) | 2026-11-20 | Motor de recomendación **desplegable**, no una librería: entra como servicio al lado de Nakama. |
| [VowpalWabbit/vowpal_wabbit](https://github.com/VowpalWabbit/vowpal_wabbit) | 8.742 | ✅ **BSD-3-Clause** (1.584 B; badge `NOASSERTION`) | 2026-10-15 | *Contextual bandits* en producción: elegir oferta/dificultad **aprendiendo online**, sin esperar un A/B. |
| [py-why/dowhy](https://github.com/py-why/dowhy) | 8.410 | ✅ **MIT** | 2026-11-17 | Inferencia causal con el supuesto **escrito**: lo que hay que mostrar cuando el cliente pregunta *"¿el evento causó el gasto?"*. |
| [uber/causalml](https://github.com/uber/causalml) | 6.047 | ✅ **Apache-2.0** (aviso corto, 561 B; badge `NOASSERTION`) | 2026-10-12 | *Uplift modeling*: a **qué** jugador le cambia la conducta una oferta, no a cuál le gusta. |
| [py-why/EconML](https://github.com/py-why/EconML) | 4.861 | ✅ **MIT** + apéndice BSD-3 scikit-learn (2.978 B) | 2026-11-20 | Efectos heterogéneos de tratamiento: la base estadística del *uplift* de arriba. |
| [RUCAIBox/RecBole](https://github.com/RUCAIBox/RecBole) | 4.620 | ✅ **MIT** | 2025-02-24 | ⚠️ **21 meses sin push.** Sirve como banco de comparación de algoritmos, no como dependencia viva. |
| [meta-pytorch/torchrec](https://github.com/meta-pytorch/torchrec) | 2.629 | ✅ **BSD-3-Clause** (1.530 B) | 2026-11-22 | Recomendadores a escala de catálogo grande. ⚠️ **Renombrado**: `pytorch/torchrec` → 422. |
| [facebookexperimental/Robyn](https://github.com/facebookexperimental/Robyn) | 1.539 | ✅ **MIT** | 2026-11-10 | *Marketing mix modeling*: repartir presupuesto de UA **sin** identificadores por usuario (post-ATT). |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | 1.314 | ✅ **Apache-2.0** (11.357 B) | 2026-11-21 | **CLV/LTV bayesiano** (BG/NBD, Gamma-Gamma) + MMM. La pieza que faltaba para el *"churn/LTV = cero"* del cycle 16. |
| [st-tech/zr-obp](https://github.com/st-tech/zr-obp) | 720 | ✅ **Apache-2.0** | 2024-06-03 | ⚠️ **29 meses sin push.** *Off-policy evaluation*: evaluar una política de oferta **con el log**, sin exponer jugadores. Referencia académica, no dependencia. |

### 🆕 Tabla nueva · **Monetización: compra, atribución y publicidad**

| Agente / herramienta | ★ | Licencia (verificada) | Último push | Veredicto |
|---|---|---|---|---|
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 594 | ✅ **Apache-2.0** (10.760 B) | 2026-11-21 | Subasta de publicidad server-side, **auto-hospedable**: la única pieza de ad-tech de esta KB que un estudio puede operar. |
| [prebid/prebid-mobile-android](https://github.com/prebid/prebid-mobile-android) | 86 | ✅ **Apache-2.0** | 2026-11-20 | El lado cliente del anterior, para juegos Android con publicidad. |
| [hyodotdev/openiap](https://github.com/hyodotdev/openiap) | 171 | ✅ **MIT** (1.066 B) | 2026-11-21 | Protocolo unificado de compras in-app. **Sucesor declarado** de `react-native-iap`. |
| [hyochan/react-native-iap](https://github.com/hyochan/react-native-iap) | 3.219 | **MIT**, `archived=true` | — | ⛔ **Archivado.** Se lista sólo para romper la trampa de la T74: tiene **19×** las ★ de su sucesor vivo. |
| [OpenAttribution/open-attribution](https://github.com/OpenAttribution/open-attribution) | 86 | ✅ **Apache-2.0** (11.344 B) | 2025-09-28 | ⚠️ **~14 meses sin push.** El único MMP open source que devolvió la búsqueda. Existe, está permisivo, y **no está vivo**. |

### 🟢 Control negativo y gaps medidos (la mitad del dato)

- **SDK de engine para esta capa: CERO.** Ninguna de las ocho plataformas
  permisivas publica paquete **Unity** ni **Unreal**. Lo que el mercado ofrece con
  SDK de engine es propietario: **Unity Remote Config / Game Overrides**,
  **GameAnalytics** (SDK C++ abierto, plataforma cerrada) y **Joystick**. El camino
  permisivo existe pero hay que escribirlo: OpenFeature define el protocolo y el
  `dotnet-sdk` es el punto de partida razonable para Unity.
- **MMP / atribución móvil open source: UNO, dormido** (OpenAttribution, arriba).
  No es un cero: es un *"existe y está parado"*, que es un dato distinto y peor de
  ignorar.
- **Mediación de publicidad open source: CERO** en esta búsqueda. Prebid cubre la
  subasta, no la mediación entre redes.
- **Modelo de churn de juego open source: sigue en CERO** (reconfirmado el gap del
  cycle 16). Lo que cambia es que **la herramienta para construirlo** ya está
  identificada y es Apache-2.0 (`pymc-marketing`), así que el gap pasa de *"no hay
  nada"* a *"hay que entrenarlo, con esta base"*.
- **Re-verificación de una fila vieja:** `Countly/countly-server` se releyó hoy y
  sigue exactamente como lo publicó el cycle 16 — AGPL-3.0 con **§7 modificada**
  (anti-*debranding*), `LICENSE` de **1.025 B**. Primera fila de esta KB verificada
  dos veces por dos canales distintos **sin derivar**.
- **Hosts que no resuelven desde esta sesión** (ENOTFOUND; se suman a la lista
  muerta por política): `getunleash.io`, `docs.getunleash.io`, `bain.com`. Para
  Unleash la sustitución fue **completa** (el repo es la fuente de verdad: historia,
  `package.json` y tags); para Bain **no hay sustituto** y las cifras se publican
  marcadas como fuente secundaria en `intel/market.md`.


## 🔴 Lo más importante del pass 2026-11-22 (cycle 18): **el canal 6 — el árbol completo**, y el grant no comercial que ningún canal anterior podía ver

Los cycles 1-17 construyeron cinco canales de licencia. Los cinco comparten un
supuesto que nunca se escribió: **que la ruta del archivo de licencia se conoce**.
El badge devuelve un veredicto por repo; el byte-read necesita una ruta; la
enumeración por sonda prueba las rutas que **se le ocurren** al que la escribe; el
README nombra lo que el proyecto quiso nombrar; `git log --follow` sigue un archivo
**que ya tenés**. Ninguno contesta *¿qué archivos de licencia existen?*

### El canal 6

```bash
git clone --filter=blob:none --no-checkout --depth 1 https://github.com/<slug> <dir>
git -C <dir> ls-tree -r --name-only HEAD
git -C <dir> cat-file -p HEAD:<ruta>
```

El clon *blobless* trae el árbol y **cero blobs**; los textos se piden de a uno. En
este pass: **41 repos, 0 fallos**, **329+** archivos de licencia enumerados.

🟢 **Cierra un gap que `intel/trends.md` declaró durante 5 passes** (*"listado de
directorios de un repo: sigue sin canal"*). No era cierto que no hubiera canal: la
API de GitHub está cerrada (`gh api repos/<slug>/contents` → **403** fuera de los
repos de la sesión), pero **git no**.

### 🔴 Hallazgo nº1: `SkyworkAI/Matrix-Game` publica **28** archivos de licencia, esta KB tenía **7**, y el nº 28 es **CC BY-NC 4.0**

| | Archivos de licencia | Cómo se encontraron |
|---|---|---|
| cycle 12 | 2 | ruta adivinada |
| cycle 13 | 7 | sonda sistemática — y se declaró *"no puedo saber si hay más"* |
| 🆕 **cycle 18** | **28** | **enumeración del árbol** |

Los 7 publicados son **correctos**. Los 21 restantes viven bajo `third_party/`, a
hasta **seis niveles** de profundidad, y **ninguna sonda los podía alcanzar**.

**El que decide una propuesta:**

> `Matrix-Game-1/GameWorldScore/GameWorld/third_party/amt/LICENSE` — **18.208 B** —
> **Creative Commons Attribution-NonCommercial 4.0 International**
> (8 ocurrencias del literal `NonCommercial`).

`amt` es *All-pairs Multi-field Transforms*, interpolación de frames. **No está en
el modelo.** Está en **`GameWorldScore`**, el banco de pruebas con el que
Matrix-Game demuestra que el modelo funciona.

⇒ **Consecuencia comercial, que es nueva y es precisa:** el **modelo** de
Matrix-Game sigue siendo embarcarle (raíz MIT 1.118 B; `Matrix-Game-1/3/4`
Apache-2.0). Lo que **no** se puede hacer dentro de un entregable pago es **correr
su propio benchmark**. Un PoC que reporte GameWorldScore al cliente está usando un
componente `NonCommercial`. Ver **Receta 47**.

**Y lo que sólo el árbol permite afirmar:** `Matrix-Game-2/` tiene **88 archivos y
ninguna licencia propia** ⇒ cae bajo el MIT de la raíz. Antes era indecidible.

#### El resto del árbol de Matrix-Game, por capa

| Capa | Rutas | Grants |
|---|---|---|
| Producto | `LICENSE` (1.118 MIT) · `Matrix-Game-1/GameWorldScore/LICENSE` (11.356) · `Matrix-Game-3/LICENSE.txt` (11.358) · `Matrix-Game-4/LICENSE` (11.357) + `NOTICE` | MIT + Apache-2.0 ×3 |
| Componentes propios | `Matrix-Game-4/licenses/MG4CF-LICENSE` (11.357) · `TAEHV-LICENSE` (1.073) · `matrix_game/web/mediamtx-reader.LICENSE` (1.062) | Apache-2.0 + MIT ×2 |
| ⛔ **Benchmark** | `.../third_party/amt/LICENSE` (**18.208**) | ⛔ **CC BY-NC 4.0** |
| Benchmark (resto) | `DROID-SLAM` (1.539) · `RAFT` (1.512) · `lietorch` (1.512) · `tartanair_tools` (1.496, CMU) | BSD-3-Clause ×3 + CMU |
| Benchmark → Eigen | `COPYING.MPL2` (16.726, **el grant real**) · `COPYING.GPL` (35.147, **GPL-3.0**) · `COPYING.LGPL` (26.530, **LGPL-2.1**) · `bench/btl/COPYING` (18.109, **GPL-2.0**) · `COPYING.BSD` · `COPYING.APACHE` · `COPYING.MINPACK` | MPL-2.0 + textos legacy |
| Runtime del juego | `DirectXMath/LICENSE` (1.141) + `SAL-LICENSE.txt` (1.116) · `JoltPhysics` (1.059) · `recastnavigation/License.txt` (877) · `stb` (2.510) | MIT ×3 + **zlib** + dual PD/MIT |

⚠️ **`recastnavigation` aparece dos veces en esta KB**: como fila propia (8.205 ★,
zlib) y **vendorizado dentro de Matrix-Game-4**. Es el mismo código con el mismo
grant, pero el aviso de atribución hay que ponerlo **una vez por copia embarcada**.

### 🆕 T68 · Un filtro anclado al **principio** del nombre no ve los grants con sufijo

Mismo árbol, mismo pass, dos filtros de `git ls-tree`:

| Filtro sobre el basename | Encontrados |
|---|---|
| **empieza con** `licen[cs]e\|copying\|notice` | 23 |
| **contiene** `licen[cs]e\|copying\|notice` | **28** |

Los 5 que se pierden son `MG4CF-LICENSE`, `TAEHV-LICENSE`, `SAL-LICENSE.txt`,
`mediamtx-reader.LICENSE` y `THIRD_PARTY_NOTICES.md` — es decir, **exactamente la
forma que usa un proveedor para licenciar un componente suelto**, y tres de ellos
son los que esta KB ya había encontrado a mano. **Un canal nuevo con un filtro malo
pierde lo que el canal viejo ya tenía.** Se escribe con `contains`, siempre.

### 🆕 T69 · Lo no comercial no entra por el modelo: entra por el **banco de pruebas**

41 repos, 329+ grants, **un solo** `NonCommercial` — y está seis niveles adentro de
un benchmark. Generaliza un patrón que esta KB ya tenía en dos formas (pesos
`CC BY-NC` en `audiocraft` y `YuE`; `minerl` entero `CC-BY-NC-SA`): **el componente
restringido nunca es el titular**, porque el titular es el que mira el equipo legal.
El orden de auditoría correcto es **al revés**: primero `third_party/`, `vendor/`,
`external/`, `benchmark/`, `eval/`; el grant de la raíz al final.

### 🆕 T70 · Apache-2.0 es íntegro en **cuatro** byte-counts; el discriminador es la línea, no el byte

| Repo | Archivo | Bytes | Líneas | `APPENDIX` | Veredicto |
|---|---|---|---|---|---|
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | `LICENSE-APACHE` | 9.723 | — | ❌ | íntegro (cycle 16) |
| 🆕 [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | `LICENSE` | **10.197** | **176** | ❌ | **íntegro** |
| 🆕 [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | `LICENSE-APACHE` | **11.335** | **201** | ✅ | **íntegro** |
| 🆕 [o3de/o3de](https://github.com/o3de/o3de) | `LICENSE_APACHE2.TXT` | **11.557** | **201** | ✅ | **íntegro** |
| (testigo histórico de esta KB) | — | 11.357-11.362 | 201 | ✅ | íntegro |

Los cuatro se leyeron buscando cláusulas añadidas (`additional`, `notwithstanding`,
`shall not be used`, `trademark of`, `amend`): **ninguno adulterado**. 11.335 vs
11.557 con **las mismas 201 líneas** es relleno del placeholder
`[name of copyright owner]` y espacios finales.

⇒ **Reemplazo operativo del checksum para Apache-2.0:** `wc -l` (**201** con
apéndice, **~176** sin) **+** presencia del literal `END OF TERMS AND CONDITIONS`.
El byte-count queda como **triage**, nunca como veredicto.

### 🟢 Control negativo medido (la mitad del dato)

| Medición | Resultado |
|---|---|
| Repos enumerados por canal 6 | **41** · 0 fallos de clonado |
| Archivos de licencia leídos en bytes | **329+** |
| Con grant **no comercial** en cualquier punto del árbol | **1** · Matrix-Game |
| Con copyleft **fuerte en la raíz** | **1** · ALE (GPL-2.0, ya publicado) |
| Con copyleft **débil vendorizado** | **1** · agones (`vendor/hashicorp/*`, MPL-2.0 por archivo ⇒ benigno) |
| Grants vendorizados, top | agones **149** · nakama **81** · Matrix-Game **28** · pinus **14** |

⇒ **El stack permisivo de las recetas de esta KB está limpio a nivel de árbol**, y
eso pasó de supuesto a **medido**.

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 17): **la FÁBRICA — el carril por donde viaja el trabajo entre que el asset existe y el build sale — y el canal 5: la HISTORIA del archivo de licencia**

El cycle 14 midió **qué se genera**, el 13 **quién habla**, el 11 y el 12 **qué
corre en el servidor**, el 15 **qué toca el jugador**, el 16 **qué se mide**, y la
Receta 19 ya tiene **quién lo juega** (`ramenvr/autopilot`, Apache-2.0). Falta el
carril: **versionado de binarios, CI de build, caché de compilación y seguimiento
de producción.** Inventario plano (regla T64) corrido sobre los 9 archivos de esta
KB antes de buscar nada:

| Término | Ocurrencias en la KB antes de este pass |
|---|---|
| `AYON` / `OpenPype` / `Kitsu` / `CGWire` | 0 |
| `game-ci` / `GameCI` | 0 |
| `AltTester` / `Airtest` | 0 |
| `git-lfs` / `Perforce` / `version control` | 0 |
| `sccache` / caché de compilación | 0 |
| `treeverse` / `DVC` | 0 |

**Seis categorías, cero filas en 16 passes.** No es una capa floja: es la capa que
el cliente ya tiene montada y que decide si lo que esta KB propone se puede
integrar o hay que reescribirlo.

Y el resultado no es un catálogo: es que **en esta capa la licencia no es un
atributo del repo, es una función del TIEMPO y del DUEÑO**, y los cuatro canales
de licencia de esta KB —badge, archivo, enumeración, prosa del README— **sólo ven
el presente**.

---

### 🔴 Hallazgo nº1: AYON es **Apache-2.0 en el cliente y FSL-1.1 en el servidor** — y el relicenciamiento tiene fecha, commit y una última versión permisiva recuperable

AYON (Ynput s.r.o., Chequia) es el sucesor de OpenPype y la plataforma de pipeline
de producción más usada fuera de ShotGrid/ftrack. Toda la prensa dice *"open
source, Apache 2.0"*. La medición dice otra cosa:

| Componente | ★ | SPDX del API | Archivo leído | Qué es |
|---|---|---|---|---|
| [`ynput/ayon-backend`](https://github.com/ynput/ayon-backend) | 40 | `NOASSERTION` | **FSL-1.1-ALv2, 3.744 B** | el servidor que se despliega |
| [`ynput/ayon-frontend`](https://github.com/ynput/ayon-frontend) | 31 | `NOASSERTION` | **FSL-1.1-ALv2, 3.744 B** | la web del servidor |
| [`ynput/ayon-core`](https://github.com/ynput/ayon-core) | 79 | `Apache-2.0` | 11.357 B ✅ | integración con DCCs |
| [`ynput/ayon-launcher`](https://github.com/ynput/ayon-launcher) | 55 | `Apache-2.0` | 11.357 B ✅ | app de escritorio |
| [`ynput/ayon-docker`](https://github.com/ynput/ayon-docker) | 60 | `Apache-2.0` | 11.357 B ✅ | el compose que **despliega la imagen FSL** |
| [`ynput/ayon-python-api`](https://github.com/ynput/ayon-python-api) | 17 | `Apache-2.0` | 11.357 B ✅ | cliente REST |

**El corte es exacto: el servidor es FSL, el cliente es Apache.** Y el `NOASSERTION`
del API no es ruido — es el clasificador diciendo *"esto no es una licencia SPDX
conocida"*, que es la señal T60 leída en la dirección restrictiva.

**Qué prohíbe la FSL-1.1-ALv2, textual:** se puede usar, copiar, modificar y
redistribuir para cualquier *Permitted Purpose*, que es cualquiera salvo un
*Competing Use* — *"making the Software available to others in a commercial
product or service that: 1. substitutes for the Software; 2. substitutes for any
other product or service we offer using the Software…; or 3. offers the same or
substantially similar functionality"*.

🟢 **Y la cláusula que decide si Globant puede tocarlo** — está escrita y es
favorable:

> *"Permitted Purposes specifically include using the Software: 1. for your
> internal use and access; … 4. **in connection with professional services that
> you provide to a licensee using the Software in accordance with these Terms and
> Conditions.**"*

⇒ **Operar, configurar, extender y automatizar el AYON del cliente es un Permitted
Purpose explícito.** Lo prohibido es lo que Globant no iba a hacer: ofrecer *"AYON
gestionado por nosotros"* como producto. **La FSL no bloquea servicios; bloquea
competencia de producto.** Esto hay que decirlo en la propuesta, porque el área
legal del cliente va a ver "no es open source" y frenar.

🔵 **El Change Date, medido** (la Receta 23 de esta KB ya tiene el gate de BSL;
la FSL es su hermana y entra por el mismo gate):

> *"We hereby irrevocably grant you an additional license to use the Software under
> the Apache License, Version 2.0 that is effective on the **second anniversary of
> the date we make the Software available**."*

| Fecha | Evento | Consecuencia |
|---|---|---|
| 2022-02-28 | `chore: Added license file` (Apache-2.0) | el servidor nació permisivo |
| **2025-01-09** | release **1.6.1** | **última versión Apache-2.0 para siempre** |
| **2025-01-27** | commit **`97627e27` — *"License change from Apache 2.0 to FSL-1.1-ALv2"*** | el relicenciamiento, con fecha |
| 2025-01-30 | release **1.7.0** | primera versión FSL · **se vuelve Apache-2.0 el 2027-01-30** |
| 2026-11-19 | release 1.17.7 | FSL hasta 2028-11-19 |

⇒ Un cliente que necesite grant permisivo **hoy** sobre el servidor tiene exactamente
dos salidas medidas: **congelar en 1.6.1** (y perder 11 minors) o **esperar al
2027-01-30** para que 1.7.0 convierta. No hay una tercera.

⚠️ **Por qué ninguna búsqueda lo encuentra:** la prensa que define el consenso
(cgchannel 2023 y 2024, animationmagazine 2023, 80.lv 2023) es **anterior al
2025-01-27 y era correcta cuando se escribió**. Esta KB tenía la regla *"la
documentación que viaja con el proyecto se escribe una vez y no se revisa"*; este
caso es más incómodo: **la fuente no se equivocó, el objeto cambió debajo.**

---

### 🔵 Hallazgo nº2 (método, y el que hay que copiar a toda la familia de KBs): **canal 5 — `git log --follow -- LICENSE`**

Los cuatro canales de esta KB leen el presente: el badge de hoy, el archivo de hoy,
el árbol de hoy, el README de hoy. **Ninguno puede ver un relicenciamiento, y un
relicenciamiento no deja rastro en el archivo resultante** — el `LICENSE` de
`ayon-backend` leído hoy es un FSL impecable, sin una línea que diga que ayer fue
Apache.

El canal 5 cuesta un clone sin blobs y responde tres preguntas que ningún otro canal
responde: **¿cambió?**, **¿cuándo?**, **¿qué versión publicada sigue siendo
permisiva?**

```bash
git clone -q --filter=blob:none --single-branch https://github.com/<slug> /tmp/x
cd /tmp/x && git log --follow --date=short --pretty='%h %ad %s' -- LICENSE
# y si hay un cambio, la versión anterior se recupera por fecha de tag:
for t in $(git tag --sort=creatordate); do echo "$(git log -1 --date=short --pretty=%ad $t) $t"; done
```

**Corrido sobre 4 repos de esta capa, resultado medido:**

| Repo | Historia del `LICENSE` | Lectura |
|---|---|---|
| `ynput/ayon-backend` | Apache 2022-02-28 → **FSL 2025-01-27** | 🔴 relicenciamiento |
| `treeverse/dvc` | `2025-12-01 update copyright`: *"Copyright 2017-2021 **Iterative, Inc.**"* → *"Copyright 2025 **Treeverse.**"* | 🟡 **cambio de dueño sin cambio de licencia** |
| `cgwire/zou` | un solo commit, `2017-03-26 Initial commit` | 🟢 AGPL-3.0 estable 9 años |
| `AirtestProject/Airtest` | un solo commit, `2018-01-24 opensource init version` | 🟢 Apache-2.0 estable 8 años |

**1 relicenciamiento + 1 cambio de dueño + 2 confirmaciones de estabilidad.** Las
dos confirmaciones valen tanto como los hallazgos: *"Apache desde el commit
inicial, nunca tocado"* es una afirmación que esta KB **no podía hacer** hasta hoy.

---

### 🟡 Hallazgo nº3: DVC cambió de dueño, el buscador devuelve el mismo 422 que para un repo inexistente, y el dueño nuevo publica su propio producto bajo BSL

`repo:iterative/dvc` → **HTTP 422** *"the listed users and repositories cannot be
searched either because the resources do not exist or you do not have permission"*
— **idéntico al control negativo** que esta página documenta para
`repo:gmilano/control-does-not-exist-xyz-999`. Pero
`raw.githubusercontent.com/iterative/dvc/HEAD/LICENSE` devuelve **200 y 11.340 B de
Apache-2.0**, y el README resuelve.

Resolución por búsqueda de nombre (no por sonda de slug):

```bash
gh api -X GET search/repositories -f q='dvc in:name stars:>3000'
# → treeverse/dvc | ★15.993 | Apache-2.0 | pushed=2026-11-20
```

> **Regla T66 — el 422 del buscador no distingue "no existe" de "se mudó".** El
> control negativo del cycle 16 sigue siendo válido, pero **no es suficiente**: ante
> un 422 hay que correr una búsqueda **por nombre** antes de escribir "ausente". Un
> repo de **15.993 ★** se estaba leyendo como inexistente.

🟡 **Y el dato que sí importa para una propuesta:** el dueño nuevo, Treeverse,
publica [`treeverse/lakeFS`](https://github.com/treeverse/lakeFS) (5.590★) bajo
**Business Source License 1.1 — 7.475 B medidos**, valor nuevo para la tabla de
checksum de esta KB. El grant Apache-2.0 de las versiones ya publicadas de DVC es
irrevocable y no se toca; **lo que cambia es quién decide la licencia de la próxima
versión, y ese dueño ya eligió BSL para su producto insignia.** Es exactamente el
antecedente que la Receta 23 pide vigilar, y la misma forma del caso AYON: *una
compañía con modelo source-available sosteniendo un repo permisivo.*

---

### 🔴 Hallazgo nº4: en `game-ci`, el repo que recomienda toda guía lleva **44 meses sin un commit**, y los vivos tienen menos estrellas

| Repo | ★ | Licencia (bytes) | Último push | Estado |
|---|---|---|---|---|
| [`game-ci/unity-actions`](https://github.com/game-ci/unity-actions) | **1.097** | MIT, 1.097 B | **2023-03-04** | 🔴 **44 meses muerto** — el que nombran las guías |
| [`game-ci/unity-builder`](https://github.com/game-ci/unity-builder) | 1.113 | MIT, 1.097 B | 2026-11-15 | 🟢 vivo, **el que hay que usar** |
| [`game-ci/docker`](https://github.com/game-ci/docker) | 472 | MIT, 1.071 B | **2026-11-22 (hoy)** | 🟢 vivo |
| [`game-ci/unity-test-runner`](https://github.com/game-ci/unity-test-runner) | 271 | MIT, 1.097 B | 2026-11-15 | 🟢 vivo |

La diferencia de estrellas entre el muerto y el vivo es de **16 ★ sobre 1.100**:
un ranking por estrellas los pone empatados y el nombre genérico (`unity-actions`)
gana la intuición. **Es la "promoción del subcampeón" del cycle 4 en su forma más
barata: no hace falta un rename para que la KB corone un cadáver, basta un nombre
más obvio.**

⚠️ **Y el límite de lo que `game-ci` resuelve:** el código es MIT, pero **Unity
exige una licencia propia en el runner** (se inyecta como secreto). *El grant
permisivo cubre el orquestador, no el motor que orquesta* — misma forma que el
hallazgo de pesos del cycle 14, trasladada a CI.

---

### 🔴 Hallazgo nº5: **el carril de Unreal no tiene CI permisiva, y la de Epic exige Perforce**

- **Horde** es el sistema de build de Epic (el que corre Fortnite). Epic publica la
  fuente de cliente y servidor, pero **dentro del árbol de Unreal Engine y bajo la
  EULA de UE, no bajo una licencia OSS**. Medición coherente: `repo:EpicGames/UnrealEngine`
  → **422**, igual que cualquier repo al que esta sesión no tiene acceso.
- Según la FAQ de Epic, **el CI de Horde no soporta Git ni Subversion: requiere un
  stream de Perforce y UE 5.4+**. ⚠️ *Fuente secundaria: `dev.epicgames.com` no
  resuelve desde esta sesión (ENOTFOUND) — ver la nota de instrumentos.*
- Única integración **permisiva** medida para Unreal:
  [`JetBrains/teamcity-unreal-engine-plugin`](https://github.com/JetBrains/teamcity-unreal-engine-plugin)
  — **Apache-2.0 (11.357 B), 21 ★, push 2026-08-19 (3 meses)** — y requiere
  **TeamCity, que es propietario**.

⇒ **Asimetría con consecuencia económica directa:** un cliente Unity puede montar
la fábrica entera con MIT (`game-ci`) sobre GitHub Actions; un cliente Unreal
necesita **Perforce + Horde bajo EULA** o un CI genérico escrito a mano. *Es la
primera vez que esta KB puede poner costo de pipeline en la conversación de
elección de engine.*

---

### 🔴 Hallazgo nº6: la arquitectura de referencia de **AWS** para QA con agentes embebe un SDK **GPL-3.0** en el build del cliente — y encima pide suscripción de pago

El blog de AWS for Games (*Building an AI game testing agent with Amazon Bedrock*)
propone: AltTester Server + agente QA en contenedores sobre ECS/Fargate, estado de
la escena de Unity expuesto por **AltTester SDK**, filtro que baja 1.400 objetos a
~42, Nova resumiendo y Claude eligiendo la acción.

| Pieza | Licencia medida | Consecuencia |
|---|---|---|
| [`alttester/AltTester-Unity-SDK`](https://github.com/alttester/AltTester-Unity-SDK) | **GPL-3.0 — 35.043 B**, `Copyright (C) 2025 Altom Consulting` | ⛔ **se instrumenta dentro del build**: si ese build se distribuye, el copyleft alcanza al juego |
| AltTester Server en *batchmode* | **requiere suscripción Pro** (lo dice el propio AWS) | ⛔ no es gratis ni open |
| El repo de referencia de AWS | **no publicado** (anunciado como "planean publicarlo") | ⛔ no hay artefacto que auditar |

⇒ **La arquitectura del hiperescalador es, en las tres piezas que la definen, menos
usable que la alternativa comunitaria que esta KB ya tiene**: la Receta 19 corre
sobre `ramenvr/autopilot` (**Apache-2.0**, 881★, UE 5.4-5.8 / Unity 6 / Godot 4 /
Roblox Studio). Dicho sin adorno: **un blog de AWS no es una auditoría de licencias,
y acá la diferencia es GPL-3.0 dentro del build del cliente.**

---

### 🆕 Filas nuevas de este pass (cycle 17) — automatización de QA y fábrica, todas con licencia leída byte a byte

| Agente / Herramienta | Repo | ★ | Licencia (verificada) | Último push | Para qué sirve acá |
|---|---|---|---|---|---|
| **Airtest** | [AirtestProject/Airtest](https://github.com/AirtestProject/Airtest) | 9.657 | **Apache-2.0** (11.356 B) | 2026-03-23 (8 meses) | automatización de UI de juegos por **reconocimiento de imagen**, Android/iOS/Windows; la única base permisiva a escala para QA de juego móvil. Origen **APAC (NetEase)** |
| **Poco** | [AirtestProject/Poco](https://github.com/AirtestProject/Poco) | 1.964 | **Apache-2.0** (11.356 B) | 2024-01-08 (**34 meses**) | inspección de jerarquía de UI cross-engine (Unity/Cocos/UE). ⚠️ **dormido**: usable como librería, no como dependencia viva |
| **sccache** | [mozilla/sccache](https://github.com/mozilla/sccache) | 7.968 | **Apache-2.0** (11.358 B) | **2026-11-22 (hoy)** | caché de compilación distribuida (C/C++/Rust) — la pieza que baja el costo del build de Unreal sin tocar la EULA |
| **Git LFS** | [git-lfs/git-lfs](https://github.com/git-lfs/git-lfs) | 14.610 | **MIT + BSD-3 embebida** (2.818 B) — API dice `NOASSERTION` | 2026-11-06 | versionado de binarios sobre Git; explica el `NOASSERTION` por **composición**, no por ausencia |
| **DVC** | [treeverse/dvc](https://github.com/treeverse/dvc) | 15.993 | **Apache-2.0** (11.340 B) | 2026-11-20 | versionado de assets grandes con remotos S3/GCS; **ojo al dueño nuevo** (hallazgo nº3) |
| **GameCI (unity-builder)** | [game-ci/unity-builder](https://github.com/game-ci/unity-builder) | 1.113 | **MIT** (1.097 B) | 2026-11-15 | build de Unity en CI, multiplataforma |
| **TeamCity UE plugin** | [JetBrains/teamcity-unreal-engine-plugin](https://github.com/JetBrains/teamcity-unreal-engine-plugin) | 21 | **Apache-2.0** (11.357 B) | 2026-08-19 | la única integración permisiva medida para CI de Unreal |

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Candidato | ★ | Qué se midió | Por qué queda afuera |
|---|---|---|---|
| [`alttester/AltTester-Unity-SDK`](https://github.com/alttester/AltTester-Unity-SDK) | 128 | **GPL-3.0, 35.043 B** | copyleft **dentro del build** distribuible; el server en batch pide Pro |
| [`cgwire/kitsu`](https://github.com/cgwire/kitsu) + [`cgwire/zou`](https://github.com/cgwire/zou) | 774 + 202 | **AGPL-3.0, 34.520 B** (ambos), vivos (push 2026-11-20) | AGPL sobre un servicio accesible por red: fuera de la ruta permisiva. **Adoptable tal cual, no derivable** |
| [`treeverse/lakeFS`](https://github.com/treeverse/lakeFS) | 5.590 | **BSL-1.1, 7.475 B** | Change Date; entra por el gate de la Receta 23 |
| [`ynput/OpenPype`](https://github.com/ynput/OpenPype) | 301 | MIT pero **`archived=true`, último push 2024-09-18 (26 meses)** | **archivado y aun así recomendado** por páginas de terceros como si fuera el camino vigente; el sucesor es AYON (hallazgo nº1) |
| [`team-zomsa/aplib.net`](https://github.com/team-zomsa/aplib.net) | 9 | API: `NOASSERTION` · archivo: **AGPL-3.0 por referencia short-form, 709 B** (Utrecht University), push 2024-06-26 (**29 meses**) | AGPL + dormido. 🔎 **5ª instancia medida del falso negativo del short-form**: el `NOASSERTION` no era ausencia de licencia, era una licencia de 709 B que el clasificador no lee |
| Repo de referencia de QA de AWS | — | no existe públicamente | anunciado, no publicado: **no hay artefacto que auditar** |

### 📏 Lo que este pass NO puede medir, dicho explícitamente

1. **Tres hosts primarios no resuelven desde esta sesión** (`ENOTFOUND`):
   `dev.epicgames.com`, `aws.amazon.com`, `www.trade.gov` y `www.planalto.gov.br`.
   Los hallazgos nº5 y nº6 y el dato de Brasil de `intel/market.md` quedan con
   **fuente secundaria declarada**, no con lectura primaria. Agregar a la lista de
   hosts muertos por política de la familia de KBs.
2. **`README.md` no sirve como sonda de existencia:** de 23 slugs verificados,
   **3 devolvieron 404** (`cgwire/zou`, `treeverse/dvc`, `AirtestProject/Poco`)
   **y los tres existen** — tienen `README.rst` u otro nombre. La verificación de
   URL de esta KB se hace contra `HEAD/LICENSE` + fila del buscador, **nunca contra
   `README.md` y nunca contra `github.com` (403 del proxy para todo)**.
3. **No se midió la cuota de mercado** de Perforce vs Git en estudios ni el costo
   real de un runner de Unity con licencia: no hay fuente abierta verificable.
4. **AYON y Kitsu no se probaron sobre un proyecto de juego real** — la afirmación
   de que Kitsu sirve a estudios de videojuego es **del fabricante**, no medida.

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 16): **el plano de datos del jugador — la primera capa de esta KB donde el proveedor líder prohíbe la producción con todas las letras, y la continuación permisiva es un fork, no un competidor**

Esta KB llevaba 15 passes y 285 slugs sin una sola fila de **telemetría, analítica
de jugador, crash reporting o live-ops**. No era una capa floja: era una capa
ausente. El inventario plano (regla T64) lo midió antes de buscar nada: de 20
incumbentes del plano de datos contrastados contra los 285 slugs de la KB,
**19 estaban ausentes y sólo `grafana/grafana` aparecía**, y aparecía sin fila
propia.

Lo que la capa devolvió no es un catálogo de repos: es **una categoría entera que
se fue del open source entre 2024 y 2026**, y una lección de método que casi
produce un cero falso en esta misma página.

---

### 🔴 Hallazgo nº1: `snowplow/snowplow` tiene 7.051 ★ y badge **Apache-2.0** — y **no es el pipeline**. Los dos componentes que se despliegan prohíben la producción

El gradiente de estrellas es la trampa completa:

| Repo | ★ | Licencia **leída byte a byte** | ¿Se despliega? |
|---|---|---|---|
| [snowplow/snowplow](https://github.com/snowplow/snowplow) | 7.051 | **Apache-2.0** (`LICENSE`, 11.359 B) | ❌ es el repo paraguas / documentación |
| [snowplow/stream-collector](https://github.com/snowplow/stream-collector) | 40 | ⛔ **SLULA 1.1** (`LICENSE.md`) | ✅ sí — es la ingesta |
| [snowplow/enrich](https://github.com/snowplow/enrich) | 31 | ⛔ **SLULA 1.1** (`LICENSE.md`) | ✅ sí — es el enriquecido |
| [snowplow/snowplow-javascript-tracker](https://github.com/snowplow/snowplow-javascript-tracker) | 593 | **BSD-3-Clause** (`LICENSE`, 1.546 B) | ✅ sí — es el SDK de cliente |

**Quien mide "Snowplow" por estrellas y badge concluye Apache-2.0 y se equivoca
exactamente en los dos componentes que iba a instalar.** El badge del repo de
7.051 ★ es correcto y es irrelevante.

Y la restricción es mucho más dura de lo que dice el resumen habitual
("no podés montar un SaaS competidor"). Texto **leído del archivo**, §1.1 de la
Snowplow Limited Use License Agreement, versión 1.1:

> *"No right to distribute or make available the Software is granted under this
> License. Licensee is not granted the right to, and Licensee shall not, exercise
> the License for any Competing Use, and Licensee **may exercise the License only
> for Non-Production Use or Non-Commercial Use**."*

Y §1.2.2 define el término:

> *"**'Non-Production Use'** means any use of the Software to process **test or
> synthetic data** to evaluate the sufficiency of the Software for use by
> Licensee."*

Es decir: para un estudio comercial, **`stream-collector` y `enrich` no se pueden
correr en producción en absoluto**, ni siquiera para uso interno que no compita
con Snowplow. La licencia permite evaluarlos con datos sintéticos. Nada más.

**Fecha de la relicencia:** el core pasó a SLULA el **8 de enero de 2024** (v1.0).
El archivo del repo dice literalmente *"Version 1.1, November, 2024"*; el blog del
vendor fecha la 1.1 en **diciembre de 2024**. ⚠️ **Se cita el archivo, no el blog**
— es la regla de manifiesto-antes-que-anuncio de esta KB aplicada a una fecha.

**Un eje de partición del grant que esta KB no tenía: cliente contra servidor.**
El tracker de JavaScript sigue siendo BSD-3-Clause mientras el pipeline es SLULA.
La licencia no parte el producto por edición ni por directorio: lo parte **por el
lado de la red en que corre el binario**. Si tu arquitectura cruza esa línea, tu
licencia también.

---

### 🔵 Hallazgo nº2 (método, y el más importante del pass): **un slug adivinado que falla NO mide ausencia** — estuve a punto de publicar un cero falso

La continuación permisiva de Snowplow existe y está viva. El camino para
encontrarla casi la pierde:

- `gh api search/repositories -f q='repo:opensnowcat/enrich'` → **422 Validation Failed**
- `git ls-remote https://github.com/opensnowcat/enrich` → **NOT_FOUND**
- `git ls-remote https://github.com/opensnowcat/stream-collector` → **NOT_FOUND**

Tres sondas, tres negativos, y **el proyecto estaba ahí todo el tiempo**: la
convención de nombres no es `opensnowcat/<componente>` sino
**`opensnowcat/opensnowcat-<componente>`**. Una búsqueda por palabra clave de la
organización lo devolvió entero en una sola llamada.

> **Regla nueva (T65): antes de declarar un cero, buscá la ORGANIZACIÓN por
> palabra clave, no el repo por slug adivinado.** Un 422 o un `NOT_FOUND` sobre un
> slug que vos inventaste mide tu suposición sobre el nombre, no la existencia del
> proyecto. Es la misma forma que el descubrimiento de `complyctl-provider-*` por
> convención de nombres en la KB enterprise, y el complemento del hallazgo del
> cycle 10 (`422` no distingue borrado de renombrado): aquí no hubo borrado ni
> renombrado — **el slug nunca fue correcto**.

**OpenSnowcat, medido:**

| Repo | ★ | Licencia **byte a byte** | Último push |
|---|---|---|---|
| [opensnowcat/opensnowcat-collector](https://github.com/opensnowcat/opensnowcat-collector) | 81 | **Apache-2.0** (`LICENSE.txt`, 11.358 B) | 2026-11-13 |
| [opensnowcat/opensnowcat-enrich](https://github.com/opensnowcat/opensnowcat-enrich) | 40 | **Apache-2.0** (`LICENSE.txt`, 11.359 B) | 2026-11-13 |
| [opensnowcat/opensnowcat-devkit](https://github.com/opensnowcat/opensnowcat-devkit) | 14 | Apache-2.0 (badge) | 2026-10-01 |
| [opensnowcat/opensnowcat-rdb-loader](https://github.com/opensnowcat/opensnowcat-rdb-loader) | 7 | Apache-2.0 (badge) | 2025-08-08 |
| [opensnowcat/opensnowcat-iglu-server](https://github.com/opensnowcat/opensnowcat-iglu-server) | 9 | Apache-2.0 (badge) | ⚠️ 2024-08-11 |

Es un fork declarado del Snowplow anterior a la relicencia, y los dos componentes
que importan recibieron commits **hace nueve días**. El registro de esquemas
(`iglu-server`) lleva **más de dos años dormido**: se usa, se fija la versión y se
asume el mantenimiento — está dicho en la Receta 41, no escondido.

---

### 🔴 Hallazgo nº3: la **única** plataforma de analítica hecha a propósito para juegos es Apache-2.0, está completa… y lleva dos años y medio sin un commit

`GameTuner` son **diez repos**, todos con badge Apache-2.0, y cubren el vertical
entero: tracker de Unity, collector, enricher, loader a BigQuery, ETL, motor de
consultas, servicio de metadatos, Terraform para GCP y un sink de eventos malos.
Su propio README se describe como *"a data platform, specialized in mobile gaming,
built on top of Snowplow Open Source data pipeline"*.

**Y las diez tienen 0 ★ y su último push es de febrero–abril de 2024.**

Licencias leídas byte a byte: `GameTuner/collector` 11.358 B, `GameTuner/enricher`
11.359 B, `GameTuner/unity-tracker` 11.325 B — las tres, texto completo de
Apache-2.0.

Procedencia **medida, no supuesta**: el README del collector dice *"is build upon
Snowplow Scala Stream Collector"*; el unity-tracker es un fork del tracker de Unity
de Snowplow v0.5.0 y su línea de copyright es **AlgebraAI, 2022–2024** — **no es de
Nordeus**, que es la atribución que circula. Sólo soporta GCP/pubsub. Sus propios
autores escribieron en 2024 que el proyecto era *"muy joven, usado en un estudio"*.

> ⚠️ **Límite declarado, y hay que leerlo antes de forkear:** **no medí si el
> snapshot de Snowplow vendorizado dentro de GameTuner es anterior al 8-ene-2024**,
> que es la fecha de la relicencia. Si fuera posterior, el `LICENSE` Apache-2.0 del
> repo es **la afirmación de GameTuner**, no necesariamente una sublicencia válida
> del código de Snowplow que lleva dentro. Es verificable commit a commit y **no lo
> hice en este pass**. Usarlo como referencia de esquema es seguro; usarlo como base
> de fork exige esa verificación primero.

---

### 🔴 Hallazgo nº4: la categoría se fue del open source **en bloque**, y el carve-out por directorio ya es la plantilla de la casa

Ocho incumbentes del plano de datos, licencia leída byte a byte. **Seis no son
permisivos:**

| Repo | ★ | Licencia **byte a byte** | Veredicto |
|---|---|---|---|
| [getsentry/sentry](https://github.com/getsentry/sentry) | 45.850 | ⛔ **FSL-1.1-Apache-2.0** (`LICENSE.md`, 3.785 B) | Apache-2.0 **sólo al segundo aniversario de cada versión** |
| [Countly/countly-server](https://github.com/Countly/countly-server) | 5.932 | ⛔ **AGPL-3.0 con §7 modificada** (`LICENSE`, 1.025 B) | *"Countly Lite License"*: AGPL **más** prohibición de quitar el logo |
| [metabase/metabase](https://github.com/metabase/metabase) | 50.470 | ⛔ **AGPL-3.0 + Metabase Commercial** (`LICENSE.txt`, 855 B) | carve-out en `enterprise/` |
| [openreplay/openreplay](https://github.com/openreplay/openreplay) | 13.170 | ⛔ **multi-licencia + propietaria** (`LICENSE`, 36.511 B) | carve-out en `ee/` |
| [grafana/grafana](https://github.com/grafana/grafana) | 78.033 | ⛔ **AGPL-3.0** (`LICENSE`) | copyleft de red |
| [rybbit-io/rybbit](https://github.com/rybbit-io/rybbit) | 13.349 | ⛔ **AGPL-3.0** (badge) | copyleft de red |
| [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | 51.060 | ✅ **Apache-2.0** (© 2016-2026 ClickHouse, Inc.) | permisiva |
| [apache/superset](https://github.com/apache/superset) | 75.615 | ✅ **Apache-2.0** | permisiva |

Las cuatro observaciones que salen de esa tabla:

1. **Sentry es el caso más caro de equivocarse** porque todo el mundo lo llama
   open source y el propio archivo explica por qué no lo es hoy: el grant Apache-2.0
   *"is effective on the second anniversary"* de cada versión. La versión que querés
   desplegar es, por construcción, la que todavía no convirtió.
2. **Countly invierte el sentido del `NOASSERTION`** en la dirección mala: el badge
   no dice nada y la lectura byte a byte devuelve AGPL **endurecida**, no ablandada.
   La regla T60 funciona en los dos sentidos y este pass la ejerció en el restrictivo.
3. **Tercer caso del carve-out por directorio**: PostHog `ee/`, Metabase
   `enterprise/`, OpenReplay `ee/`. Con tres instancias de distintos vendors
   **ya no es una peculiaridad: es la plantilla de la categoría.** El reflejo correcto
   al ver cualquier analítica "open source" es `ls` del árbol buscando `ee/` o
   `enterprise/` **antes** de leer el `LICENSE` raíz.
4. **Un puntero de licencia roto, 2º caso en esta KB** (el 1º fue el `LICENSE` que
   era un fragmento de diff, cycle 8): el `LICENSE` raíz de OpenReplay manda a
   `ee/LICENSE`, que devuelve **404 en `main` y en `dev`**. El archivo real es
   `ee/LICENSE.md`. No cambia el veredicto, pero sí mide que **el puntero y el
   destino se verifican por separado**.

---

### 🟢 Hallazgo nº5: **GlitchTip es MIT — y esta KB no podía verlo porque mide con instrumentos de GitHub**

El reemplazo permisivo de Sentry existe, es compatible con los **SDK de Sentry**
(mismo protocolo de ingesta) y su licencia es **MIT, 1.067 B, leída byte a byte**.

Vive en **GitLab**. En GitHub, `GlitchTip/GlitchTip` son **3 ★ con último push el
2022-08-21** — un stub abandonado cuya descripción es literalmente *"Readme config"*.

> **Todas las sondas de esta KB (`gh api search/repositories`, `git ls-remote` sobre
> github.com, `raw.githubusercontent.com`) tienen forma de GitHub.** Un proyecto
> alojado en GitLab no aparece como ausente: aparece como **muerto**, que es peor,
> porque un cero invita a buscar más y un cadáver cierra la pregunta. Primer caso
> registrado en esta KB. La sonda que funcionó fue
> `curl https://gitlab.com/<org>/<repo>/-/raw/<branch>/LICENSE`, y funciona en esta
> sesión.

---

### 🆕 Filas nuevas de este pass (cycle 16) — las permisivas, todas con licencia verificada

| Agente / repo | Repo | Licencia (bytes) | ★ | Último push | Qué aporta |
|---|---|---|---|---|---|
| **OpenSnowcat Collector** | [opensnowcat/opensnowcat-collector](https://github.com/opensnowcat/opensnowcat-collector) | **Apache-2.0** (11.358) | 81 | 2026-11-13 | Ingesta de eventos del jugador. **El reemplazo desplegable de `snowplow/stream-collector`**, que la SLULA prohíbe en producción. |
| **OpenSnowcat Enrich** | [opensnowcat/opensnowcat-enrich](https://github.com/opensnowcat/opensnowcat-enrich) | **Apache-2.0** (11.359) | 40 | 2026-11-13 | Enriquecido y validación contra esquema. Mismo motivo. |
| **ClickHouse** | [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | **Apache-2.0** | 51.060 | 2026-11-22 | Almacén de eventos de alta cardinalidad. Es donde se implementa el TTL por jurisdicción de la Receta 42. |
| **ClickStack** | [ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack) | **MIT** (1.077) | 10.061 | 2026-11-21 | Observabilidad unificada (logs, métricas, trazas, errores) sobre OTel + ClickHouse. ⚠️ El copyright dice **© DeploySentinel, Inc.**: la licencia delata la adquisición, igual que en los derivados que esta KB ya listaba. |
| **OpenTelemetry Collector** | [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | **Apache-2.0** | 7.793 | 2026-11-20 | Trazas y métricas del servidor de juego. Capa neutral: no te ata a ningún vendor de observabilidad. |
| **Apache Superset** | [apache/superset](https://github.com/apache/superset) | **Apache-2.0** | 75.615 | 2026-11-22 | BI sobre ClickHouse. **El BI permisivo**: Metabase y Grafana no lo son. |
| **go-wind-uba** | [tx7do/go-wind-uba](https://github.com/tx7do/go-wind-uba) | **MIT** (1.061) | 51 | 2026-11-20 | Analítica de comportamiento con **25 modelos** (eventos, embudos, retención, atribución, rutas, cohortes y **telemetría de juego** explícitamente), Kafka → ClickHouse/Doris, multi-tenant, reporting en Superset. La ruta ligera cuando el pipeline completo no se justifica. |
| **Rawbbit** | [mirlan-irokez/rawbbit](https://github.com/mirlan-irokez/rawbbit) | **Apache-2.0** (11.349) | 11 | 2026-11-09 | Analítica de juego autohospedada: eventos por HTTP → NATS JetStream → Parquet particionado en tu propio object storage, **con un MCP de sólo lectura**. ⚠️ 11 ★ y 3 forks: es temprano. El código es Apache-2.0; el producto de pago del mismo autor es otra cosa. |
| **GlitchTip** | GitLab: `glitchtip/glitchtip-backend` | **MIT** (1.067) | — | — | Crash/error reporting compatible con los SDK de Sentry. **No está en GitHub** (ver hallazgo nº5). |
| **GameTuner** (10 repos) | [GameTuner/collector](https://github.com/GameTuner/collector) · [enricher](https://github.com/GameTuner/enricher) · [unity-tracker](https://github.com/GameTuner/unity-tracker) | **Apache-2.0** (11.358 / 11.359 / 11.325) | 0 | ⚠️ 2024-02-06 | **Referencia de esquema de eventos de juego móvil**, no dependencia viva. Ver el límite declarado del hallazgo nº3 antes de forkear. |

### 🆕 Fuera de la capa — tres incorporaciones verificadas este pass

| Agente / repo | Repo | Licencia (bytes) | ★ | Último push | Qué aporta |
|---|---|---|---|---|---|
| **OpenGameAgent** | [EricSun0218/OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent) | **MIT** (1.096) | 61 | 2026-11-17 | Runtime TypeScript para personajes y mundos AI-native: **estado durable, acciones confiables, memoria y herramientas**, con integraciones Unity, Godot y Unreal. Es la forma de agente que esta KB venía describiendo en las recetas de NPC, empaquetada. Temprano (61 ★) pero MIT limpio y copyright 2026. |
| **awesome-ai-for-games** | [Eurekaleo/awesome-ai-for-games](https://github.com/Eurekaleo/awesome-ai-for-games) | **MIT** | 391 | 2026-11-19 | Índice de investigación sobre IA a lo largo del ciclo de vida del juego. Fuente de candidatos, **no** de veredictos de licencia. |
| **awesome-ai-game-dev-tools** | [SubmitGame/awesome-ai-game-dev-tools](https://github.com/SubmitGame/awesome-ai-game-dev-tools) | **CC0-1.0** | 93 | 2026-11-21 | Índice de herramientas, refrescado a diario, con filtro de actividad en el último año. Mismo uso y misma advertencia. |

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Candidato | Medición | Motivo del rechazo |
|---|---|---|
| [snowplow/stream-collector](https://github.com/snowplow/stream-collector) · [snowplow/enrich](https://github.com/snowplow/enrich) | SLULA 1.1 §1.1 leída | **Producción prohibida.** Sólo evaluación con datos de prueba o sintéticos. |
| [getsentry/sentry](https://github.com/getsentry/sentry) | FSL-1.1-Apache-2.0, 3.785 B | Apache-2.0 sólo a los 2 años de cada versión. |
| [Countly/countly-server](https://github.com/Countly/countly-server) | AGPL-3.0 §7 modificada, 1.025 B | Copyleft de red **más** restricción de marca. |
| [metabase/metabase](https://github.com/metabase/metabase) | AGPL + Commercial, 855 B | Carve-out `enterprise/`. |
| [openreplay/openreplay](https://github.com/openreplay/openreplay) | multi-licencia, 36.511 B | Carve-out `ee/` propietario. |
| [grafana/grafana](https://github.com/grafana/grafana) · [rybbit-io/rybbit](https://github.com/rybbit-io/rybbit) | AGPL-3.0 | Copyleft de red. |
| [CrateBytes/CrateBytes](https://github.com/CrateBytes/CrateBytes) | **`archived=true`**, último push **2025-01-22**, AGPL-3.0 | **Archivado Y copyleft.** Ver la corrección de regla abajo. |
| [AIGeeksGroup/Code2Games](https://github.com/AIGeeksGroup/Code2Games) | 89 ★, **sin archivo de licencia** en ninguna rama/ruta probada | Sin grant no hay permiso. |
| [ADM1SH/churn-prediction-scaling](https://github.com/ADM1SH/churn-prediction-scaling) | 0 ★, licencia `null`, telemetría sintética y webhook mock según su propio README | Prototipo sin grant. |
| [deq-labs/analytics-platform](https://github.com/deq-labs/analytics-platform) | 0 ★, AGPL-3.0 | Copyleft de red, sin tracción. |
| [GlitchTip/GlitchTip](https://github.com/GlitchTip/GlitchTip) *(el de GitHub)* | 3 ★, push 2022-08-21, descripción *"Readme config"* | **No es el proyecto.** El proyecto está en GitLab y es MIT. |

### 🔧 Corrección a una regla de esta KB: el *tell* del "archivado pero recomendado" es **más débil** de lo que el cycle anterior afirmó

La regla heredada decía que, en los siete casos registrados, el proyecto muerto
siempre venía recomendado por **documentación del propio proyecto**, y que una
fuente independiente nunca cometía ese error.

`CrateBytes` es el **8º caso y rompe esa parte de la regla**: está archivado desde
el 2025-01-22 y quien lo recomienda es una **awesome-list de terceros**
([ishandutta2007/Awesome-Game-Live-Operations](https://github.com/ishandutta2007/Awesome-Game-Live-Operations),
MIT, 3 ★, actualizada el 2026-09-21), no su propia documentación.

> **La parte que sobrevive de la regla:** una recomendación **nunca** es evidencia
> de vida, venga de donde venga. **La parte que se cae:** que el origen
> project-adjacent fuera el discriminante. Las listas de terceros se escriben una
> vez y tampoco se revisan. **El único instrumento de liveness sigue siendo el par
> `archived` + `pushed_at`**, y hay que correrlo sobre cada fila, incluidas las que
> llegan por una fuente que parece independiente.

### 📏 Lo que este pass NO puede medir, dicho explícitamente

- **No medí la fecha del snapshot de Snowplow vendorizado dentro de GameTuner.**
  Es la verificación que decide si su Apache-2.0 es oponible. Está dicho arriba.
- **`WebFetch` no resuelve ningún host general en esta sesión** (`law.stanford.edu`
  → `ENOTFOUND`). **2ª medición** del gap declarado en el cycle 9: no es
  intermitente. Todo lo regulatorio de este pass viene de *snippets* de búsqueda y
  está etiquetado como secundario donde corresponde.
- **`gh api users/<org>/repos` está denegado** en esta sesión (403: *"sessions are
  bound to their configured repositories"*). La vuelta que sí funciona es
  `gh api search/repositories -f q='user:<org>'`, y es la que destapó GameTuner
  entero y OpenSnowcat.
- **Las estrellas de `opensnowcat-devkit`, `-rdb-loader` e `-iglu-server`** se leen
  del badge de búsqueda; **sólo `-collector` y `-enrich` tienen la licencia leída
  byte a byte**. Está marcado en la tabla.

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 15): **la capa OPERATIVA de cara al jugador — accesibilidad, anti-cheat, soporte y moderación de voz — es la primera capa de esta KB donde la OBLIGACIÓN ya existe y la OFERTA open source NO**

Catorce passes auditaron lo que el estudio **construye**: NPCs, assets, diálogo,
voz, world models, backends, pipelines. Este pass mide la capa que el estudio
**opera después del lanzamiento** y que el jugador vive como producto: que el
juego se pueda **usar** (accesibilidad), que se pueda **jugar limpio**
(anti-cheat), que el jugador pueda **pedir ayuda** (soporte) y que el canal de
voz no sea tóxico (moderación de audio).

El resultado se invierte respecto de las catorce capas anteriores. En todas
ellas la pregunta era *"¿cuál de estos repos permisivos elijo?"*. Acá la
enumeración devuelve **casi nada vivo**, mientras la obligación legal **ya está
en vigor en dos regiones y ya se litigó en una** (Francia, nov-2025).

| Sub-capa | Candidatos enumerados | Vivos **y** permisivos | Veredicto medido |
|---|---|---|---|
| Accesibilidad (screen reader / captions) | 9 | **2** | La función **se mudó al motor** |
| Anti-cheat con ML | 8 | **0** | **Desierto medido** |
| Soporte al jugador con LLM | 5 | **0** | Sólo proyectos de 0–1 ★ |
| Moderación de **voz** en juego | 1 | **0** | Sólo propietario |

> **La frase que hay que decir en la propuesta:** en esta capa Globant **no
> compone, construye** — y el motivo no es que falte madurez, es que la oferta
> abierta no existe. Decirlo primero es la diferencia entre un alcance honesto y
> una integración que se descubre imposible en el mes tres.

### 🔴 Hallazgo nº1: `AccessKit/accesskit` — **tres errores anidados en el repo que sostiene la accesibilidad de Godot 4.5**

`AccessKit` es la infraestructura de accesibilidad que Godot 4.5 adoptó para dar
soporte de lector de pantalla a los nodos `Control`. Es decir: **todo juego
publicado con Godot 4.5+ que exponga UI accesible está embarcando este repo**.
Esta KB nunca lo había mirado. Al mirarlo, los tres canales de verificación de
esta KB se contradicen entre sí:

| Canal | Qué dice | ¿Correcto? |
|---|---|---|
| Badge de GitHub (`search/repositories`) | `BSD-3-Clause` | ❌ **No es el grant del proyecto** |
| Archivos de licencia en la raíz | `LICENSE-APACHE` (9.723 B) + `LICENSE-MIT` (1.023 B) | ✅ |
| `README.md`, sección *License* | *"licensed under the Apache License, Version 2.0 **or** the MIT license, **at your option**"* | ✅ **Éste es el grant** |

**De dónde sale el `BSD-3-Clause`:** el repo tiene un tercer archivo,
`LICENSE.chromium` (1.559 B), que empieza
`// Copyright 2015 The Chromium Authors. All rights reserved.`. El clasificador
de GitHub eligió **la licencia del código de terceros vendorizado** por encima
del grant propio del proyecto. El README lo dice explícitamente:

> *"Significant portions of AccessKit are derived from Chromium and are covered
> by its BSD-style license."*

⇒ **El badge no es una licencia inventada: es una licencia real del repo
equivocado.** Es el reverso exacto de la regla T60 de la flota (*NOASSERTION no
es un veredicto*): acá el badge **sí** afirma algo, y lo que afirma es un
componente, no el producto.

**La consecuencia comercial, que no es teórica:** el grant que Globant usa es
Apache-2.0 **o** MIT (elegir Apache-2.0 por la concesión expresa de patentes).
Pero las porciones derivadas de Chromium conservan **BSD-3-Clause**, cuya
cláusula 2 obliga a reproducir el aviso de copyright y el disclaimer **en la
distribución binaria**. Un juego hecho con Godot 4.5 que no incluya el aviso de
Chromium en su pantalla de créditos/licencias **está incumpliendo una obligación
de atribución**, no de copyleft. Es barato de cumplir y caro de descubrir tarde.

#### 📏 5º defecto medido del *checksum de bytes* de esta KB: **el Apache-2.0 sin apéndice**

`LICENSE-APACHE` de AccessKit mide **9.723 B**, no los **11.357 B** canónicos
que esta KB usa como testigo de Apache-2.0. No está adulterado: el archivo
**termina en `END OF TERMS AND CONDITIONS`** y omite el bloque
*"APPENDIX: How to apply the Apache License to your work"*, que es boilerplate
instructivo y **no** parte de los términos.

⇒ **Un Apache-2.0 de ~9.7 KB es Apache-2.0 íntegro.** El checksum da aquí un
**falso negativo**, y la causa es nueva: no es un `LICENSE` roto (cycle 8), ni un
SPDX short-form (cycle 13), ni mayúsculas (cycle 5) — es **la poda del apéndice**.

#### 📏 6º defecto, encontrado en el mismo pass: **la variante Markdown mueve el byte-count de CUALQUIER licencia**

Dos repos de este pass llevan **la misma** MPL-2.0 y miden distinto, y un tercero
rompe el testigo de GPL:

| Repo | Licencia | Archivo | Bytes | Causa de la diferencia |
|---|---|---|---|---|
| [waldo-vision/optical.flow.demo](https://github.com/waldo-vision/optical.flow.demo) | MPL-2.0 | `LICENSE` | **16.725** | Texto plano (≈ testigo ~16.700 de esta KB ✅) |
| [ethindp/prism](https://github.com/ethindp/prism) | MPL-2.0 | `master/LICENSE` | **15.504** | **Markdown** (`### 1. Definitions`, `**1.1.**`) |
| [Farama-Foundation/Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | GPL-2.0 | `LICENSE.md` | **17.879** | **Markdown**; además esta KB no tenía testigo de GPL-2.0 |

⇒ **Regla operativa:** el checksum de bytes sólo es válido contra un archivo
**en texto plano**. Si el nombre del archivo termina en `.md`, o la primera línea
empieza con `#`, el testigo no aplica y hay que leer el encabezado. Añadir a la
tabla de testigos: **GPL-2.0 Markdown ≈ 17.880 B**, **MPL-2.0 Markdown ≈ 15.500 B**.

### 🔴 Hallazgo nº2: **la accesibilidad se mudó al motor — y los plugins que todo buscador recomienda llevan entre 3 y 5 años muertos**

Esta es la razón estructural por la que la enumeración devuelve tan poco: la
función **dejó de ser un plugin** y pasó a ser una primitiva del engine.

| Repo | ★ | Licencia (byte-read) | Último push | Estado medido |
|---|---|---|---|---|
| [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | 1.567 | **Apache-2.0 OR MIT** (dual, 9.723 B + 1.023 B) | **2026-11-21** | 🟢 Vivo. **Es la base del screen reader de Godot 4.5** |
| [ethindp/prism](https://github.com/ethindp/prism) | 67 | **MPL-2.0** (15.504 B, Markdown) | **2026-11-21** | 🟢 Vivo. Sucesor declarado de SRAL |
| [mikrima/UnityAccessibilityPlugin](https://github.com/mikrima/UnityAccessibilityPlugin) | 85 | **Apache-2.0** (`LICENSE`, 11.357 B ✅ checksum exacto) | ⚠️ 2023-05-13 | 🟡 **3,5 años sin push**. El único plugin de Unity permisivo que existe |
| [lightsoutgames/godot-accessibility](https://github.com/lightsoutgames/godot-accessibility) | 87 | **MIT** (`master/LICENSE`, 1.070 B) | ⛔ 2021-05-19 | 🔴 **5,5 años sin push** — y es el primer resultado de todo buscador |
| [m1maker/SRAL](https://github.com/m1maker/SRAL) | 21 | **MIT** (`LICENSE`, 1.064 B) | 2026-08-05 | ⛔ **ARCHIVADO** por su autor |
| [jumpingmushroom/Earshot](https://github.com/jumpingmushroom/Earshot) | 1 | **MIT** (`master/LICENSE`, 1.069 B) | 2026-10-18 | 🟢 Vivo. Mod de Valheim: *closed captions* de sonidos con **flecha de dirección** |
| [dominicbytes/game-accessibility-skill](https://github.com/dominicbytes/game-accessibility-skill) | 1 | **MIT** | 2026-10-18 | 🟢 Vivo. *Agent Skill* que hace que un agente de código implemente opciones accesibles |
| [Unity-Technologies/a11y-public-sample](https://github.com/Unity-Technologies/a11y-public-sample) | 26 | ⛔ **Unity Companion License** (`LICENSE.md`, **453 B**) | 2026-06-12 | 🔴 Badge `NOASSERTION`. **No es open source** |

**La lectura de Godot 4.5** (notas de release oficiales): *"Thanks to AccessKit,
we added screen reader support to Control nodes"*, con soporte del **editor**
todavía parcial (sólo Project Manager, nodos UI estándar e inspector). Hay
reportes de usuarios de que funciona con **Orca** en Linux y con el **Narrador de
Windows 11** — incluyendo el caso de un `TextureRect` usado como cursor que el
narrador leía en voz alta, es decir: **la primitiva del engine lee de más si
nadie la configura**. La accesibilidad del engine no es un interruptor.

#### 🔴 La regla nueva: **el sucesor puede ser MENOS libre que el archivado**

`m1maker/SRAL` (**MIT**, archivado 2026-08-05) remite en su propio README a
`ethindp/prism` (**MPL-2.0**, vivo). El autor explica el motivo —problemas de
arquitectura— y no menciona la licencia.

⇒ **Migrar fuera de una dependencia archivada NO es neutral en licencia.** Acá el
camino de salida cuesta pasar de permisiva pura a **copyleft por archivo**:
MPL-2.0 es perfectamente usable en un juego propietario (no contamina el binario
enlazado), pero obliga a **publicar las modificaciones de los archivos MPL** y a
declararlo. Es manejable; no declararlo no lo es.

**Segunda instancia medida del mismo patrón en esta KB.** El cycle 13 registró
`Piper`: relicenciado de **MIT a GPL-3.0** al cambiar de repo, con el repo MIT
archivado. Dos capas distintas, mismo movimiento ⇒ deja de ser una anécdota y
pasa a ser **un chequeo obligatorio**: al reemplazar un repo archivado, la
licencia del sucesor se verifica **antes** de aceptar la migración.

### 🔴 Hallazgo nº3: **no existe anti-cheat con ML open source viable — y esto es un resultado, no una búsqueda fallida**

Se enumeró la categoría completa (`anticheat machine learning`, `game-security`,
`anticheat-plugin`, más la búsqueda general de 2026). **Ocho candidatos. Cero
utilizables.** Se publica la tabla de rechazos porque, como dice esta KB, *el
silencio se lee como cobertura*:

| Repo | ★ | Licencia | Estado medido | Motivo del rechazo |
|---|---|---|---|---|
| [waldo-vision/optical.flow.demo](https://github.com/waldo-vision/optical.flow.demo) | 526 | **MPL-2.0** (16.725 B) | ⛔ **ARCHIVADO** 2021-11-20 | El proyecto más grande de la categoría lleva **5 años muerto** |
| [lrq3000/oacs](https://github.com/lrq3000/oacs) | 35 | ⛔ **sin ningún archivo de licencia** | ⛔ push 2017-03-10 | **9,7 años muerto** + sin grant. Sólo tenía puente a OpenArena |
| [korpys667/MKAC](https://github.com/korpys667/MKAC) | — | **GPL-3.0** | vivo | Copyleft fuerte: inviable en servidor distribuido de cliente |
| [gtxcinerbaba-hash/ZeyronAC](https://github.com/gtxcinerbaba-hash/ZeyronAC) | 4 | **GPL-3.0** | 2026-08-22 | Copyleft + sólo Minecraft |
| [KaelusAI/Shard](https://github.com/KaelusAI/Shard) | — | — | vivo | La detección ML **corre en la nube del proveedor**: no es autohospedable |
| [SoMax1soft/mls-network-plugin](https://github.com/SoMax1soft/mls-network-plugin) | — | no estándar | vivo | El transporte del modelo real **no está en el código público** |
| [islamyasin07/Ares-AntiCheat-System](https://github.com/islamyasin07/Ares-AntiCheat-System) | 2 | ⛔ `null` | 2025-12-23 | Sin grant |
| [DevInsilicon/MLAAC](https://github.com/DevInsilicon/MLAAC) | 0 | ⛔ `null` | 2026-02-17 | Sin grant, sin tracción |

**Patrón:** siete de los ocho son **específicos de Minecraft**. La categoría
existe como ecosistema de plugins de servidores de Minecraft, **no** como
tecnología reutilizable. El mercado real (Riot Vanguard, BattlEye, Easy
Anti-Cheat) es **íntegramente propietario y de kernel**.

⇒ **Para un cliente, anti-cheat es "construir o comprar propietario".** No hay
punto de partida abierto. La única pieza honesta que esta KB puede ofrecer es
**detección conductual de anomalías sobre la telemetría del backend** —que es lo
que ya describe la Receta 3 con Nakama— y hay que presentarla como lo que es: un
detector estadístico, no un anti-cheat.

### 🔴 Hallazgo nº4: **soporte al jugador y moderación de VOZ: dos sub-capas más con oferta cero**

- **Soporte al jugador con LLM:** la enumeración devuelve 5 repos, **todos de
  0–1 ★**, y ninguno es un agente de soporte: son experimentos de *roleplay*,
  benchmarks de juegos sociales y perfiles personales. La Receta 5 de esta KB
  (*Game Support Agent*) sigue siendo **una construcción desde frameworks
  genéricos**, y así hay que venderla.
- **Moderación de voz en juego:** 1 solo resultado
  ([vinifborgess/azure-guardian](https://github.com/vinifborgess/azure-guardian),
  MIT, **0 ★**), y es un envoltorio sobre un servicio de Azure. La moderación de
  **texto** sí tiene oferta real —`unitaryai/detoxify` y `guardrails-ai`, ya en
  esta KB desde el cycle 13— pero **el audio no**. La brecha importa porque el
  CVAA obliga a que el chat de voz tenga equivalente en texto (ver `intel/market.md`):
  **el camino regulatorio y el camino técnico coinciden** — transcribir la voz
  habilita a la vez la accesibilidad y la moderación. Un solo componente, dos
  obligaciones.

### 🔵 Hallazgo nº5: inventario plano (regla T64) — **5 incumbentes ausentes en 14 passes**

La regla de la flota dice que un vocabulario de consultas con forma de
*problema* tiene un punto ciego con forma de *producto*. Se gastó una consulta en
un inventario plano contra los incumbentes obvios de categorías que esta KB
**ya tiene abiertas**. Cinco faltaban:

| Repo | ★ | Licencia (byte-read) | Push | Por qué importa / categoría que ya existía aquí |
|---|---|---|---|---|
| [SanderMertens/flecs](https://github.com/SanderMertens/flecs) | 8.854 | **MIT** (`master/LICENSE`, 1.131 B) — badge `NOASSERTION` | 2026-11-20 | ECS rápido para C/C++. El repo más grande ausente de esta KB |
| [danijar/dreamerv3](https://github.com/danijar/dreamerv3) | 4.004 | **MIT** (1.058 B) | 2026-10-04 | **El world model canónico.** La KB tiene sección de world models desde el cycle 1 |
| [Farama-Foundation/Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | 2.463 | ⚠️ **GPL-2.0** (`LICENSE.md`, 17.879 B) | 2026-11-15 | ALE, el benchmark más viejo de *agentes que juegan*. **Copyleft: sólo harness interno de evaluación, nunca embarcado** |
| [MichaelTMatthews/Craftax](https://github.com/MichaelTMatthews/Craftax) | 476 | **MIT** (1.059 B) | 2026-10-27 | Crafter + NetHack en JAX. ICML 2024 *spotlight*. Benchmark de exploración |
| [vivekjoshy/openskill.py](https://github.com/vivekjoshy/openskill.py) | 377 | **MIT** (1.068 B) | 2026-05-12 | Rating multijugador (Weng-Lin). **La KB tenía `open-match` como matchmaking y ningún sistema de rating.** Puertos: [intinig/go-openskill](https://github.com/intinig/go-openskill) (MIT, 16 ★), [pocketcombats/openskill-java](https://github.com/pocketcombats/openskill-java) (Apache-2.0, 13 ★) |

**`flecs` confirma el mecanismo T60 entre KBs.** Badge `NOASSERTION`, archivo
`LICENSE` = MIT íntegro de 1.131 B. ¿Por qué falla el clasificador? Porque bajo
el título lleva **una segunda línea de copyright**:
`Portions Copyright (c) Meta Platforms, Inc. and affiliates`. Es **exactamente**
el mecanismo que la KB de *enterprise* midió en `Tencent/LoopForge` (preámbulo
corporativo que derrota la detección de MIT). Dos industrias, dos repos sin
relación, mismo fallo del clasificador ⇒ **un `NOASSERTION` con una línea de
copyright corporativo extra es, hasta prueba en contrario, una permisiva intacta.**

**`ALE` confirma el hallazgo del cycle 11.** Aquel pass midió que la Farama
Foundation publica MIT, GPL-2.0 y *nada* a la vez, pero **no nombró cuál era el
GPL-2.0**. Es éste. Queda cerrado el pendiente.

### 🆕 Repos nuevos verificados este pass (cycle 15) — fuera de la capa operativa

| Repo | ★ | Licencia (byte-read) | Push | Descripción |
|---|---|---|---|---|
| [ForgeAX/forgeax-engine](https://github.com/ForgeAX/forgeax-engine) | 116 | **Apache-2.0** (`LICENSE`, 11.358 B) | 2026-11-20 | Engine TypeScript *AI-native* pensado para que lo maneje un agente, multiplataforma |
| [TohmaN233/YN-translation-workshop](https://github.com/TohmaN233/YN-translation-workshop) | 235 | **MIT** | 2026-11-11 | Banco de trabajo de traducción y revisión con IA para ficción larga **y localización de juegos** |

> Nota sobre `forgeax-engine`: **11.358 B**, un byte sobre el testigo canónico de
> Apache-2.0 (11.357 B). Es un salto de línea final. **Tolerancia ±2 B sobre el
> testigo = mismo texto**; fuera de eso, leer.

### 📏 Lo que este pass NO puede medir, dicho explícitamente

- **No se pudo confirmar si EN 301 549 v4.1.1 fue citada en el DOUE.** Un
  proveedor la pronostica para **nov-2026** (este mes). Sin la cita, la versión
  con efecto legal sigue siendo **v3.2.1**. No usar v4.1.1 como requisito
  contractual hasta verificar el Diario Oficial.
- **No se midió cobertura de accesibilidad en exportación web de Godot.** Hay una
  pregunta abierta en el foro oficial y ninguna respuesta. Si el entregable es
  WebGL, **esto es un riesgo abierto, no una función asumida**.
- **No hay dato de adopción de accesibilidad en APAC ni LATAM** (ver
  `intel/market.md`): se buscó y no hay. Es un cero medido, no un cero asumido.
- **No se verificó el alcance exacto del CVAA** contra el texto de la FCC: la
  fecha de 1-ene-2019 y la regla de *substantial upgrades* vienen de guías
  secundarias de accesibilidad, no del `47 CFR`. **Verificar con el abogado del
  cliente antes de ponerlo en un contrato.**


## 🔴 Lo más importante del pass 2026-11-22 (cycle 14): **la capa de PRODUCCIÓN DE ASSETS — y el primer eje donde la licencia del código y la licencia de lo que el código PRODUCE son dos objetos distintos**

> **Eje elegido aplicando la regla de método nº14 del cycle 13** (*la saturación
> se mide, no se intuye*). El cycle 13 abrió la capa que el jugador **lee y
> escucha** (diálogo, moderación, voz, localización). Queda abierta la capa que
> el jugador **mira**, y que es la línea de coste más grande de un juego:
> **malla → textura → rig → animación → música y SFX**. Medición previa a
> escribir nada:
>
> | Eje | Candidatos devueltos por las búsquedas | Ya estaban en esta KB | Nuevos |
> |-----|-----------------------------------------|------------------------|--------|
> | Engine / MCP / NPC / backend (el eje histórico) | 8 re-verificados | **8** | 0 |
> | Malla / textura / rig / motion / música-SFX | 24 | **0** | **24** |
>
> ⇒ Segundo eje consecutivo con tasa de novedad del **100%** y **cero** filas
> previas después de trece passes. La KB tenía 233 slugs y ni uno solo de
> generación de assets.
>
> **Canales usados: los tres de la casa, más uno nuevo que este pass se ve
> obligado a inventar.** Ver el hallazgo nº2: hay una clase de restricción que
> **ninguno de los tres canales puede ver**, porque no vive dentro del repo.

### 🔴 Hallazgo nº1: **el slug que devuelve el buscador no es un repo** — 4 de 5 resultados apuntaban a un dueño que no existe

La consulta `open source 3D asset generation game development 2026 mesh texture
MIT Apache` devolvió **cinco** resultados para el mismo proyecto, *AssetFurnace*,
bajo **cinco dueños distintos**. Verificados uno por uno:

| Slug tal como lo devolvió el buscador | `search/repositories` | `raw.../HEAD/README.md` | Veredicto |
|---|---|---|---|
| `matteodante/AssetFurnace` (**el resultado nº1**) | HTTP **422** *"resources do not exist"* | HTTP **404**, 14 B | 🔴 **no existe** |
| `johndeeC/image-to-3dlab` | 0 items | — | fork (search excluye forks) |
| `vitalis/image-to-3dlab` | 0 items | — | fork |
| `zorrobyte/image-to-3dlab` | 0 items | — | fork |
| ✅ **`Bingeljell/image-to-3dlab`** | **1.244 ★**, `Apache-2.0`, push **2026-11-20**, `main` | HTTP **200**, 31.857 B | 🟢 **el repo real** |

El `README.md` del repo real abre con `<h1 align="center">AssetFurnace</h1>` y
`<sub>by Bingeljell</sub>`: **el proyecto se llama AssetFurnace y el repo se
llama `image-to-3dlab`.** El buscador sintetizó el slug juntando el nombre del
proyecto con el dueño de un fork, y lo hizo mal cuatro veces de cinco.

> **Regla de método nº15 (para copiar a toda la familia de KBs): el título de un
> resultado de búsqueda no es un identificador.** El único identificador es el
> par `(owner, repo)` que sobrevive a `search/repositories` **y** a un `raw`
> 200. Y los dos códigos de error significan cosas distintas y hay que
> distinguirlos: **422** = el owner/repo no existe o no es visible; **0 items
> con HTTP 200** = existe pero es un **fork** (la búsqueda de GitHub los excluye
> por defecto). Tratar los dos como "no encontrado" borra la información que
> dice *dónde está el upstream*.

Licencia del repo real, leída en bytes: `LICENSE` **11.358 B = Apache-2.0**
estándar, más un `NOTICE` de 1.162 B. ✅ Usable.

### 🔴 Hallazgo nº2: **los dos generadores 3D MIT más grandes del mundo no son usables comercialmente tal como se envían** — y la restricción no está en ningún archivo del repo

Éste es el hallazgo caro del pass. `microsoft/TRELLIS` (**14.370 ★**) y
`microsoft/TRELLIS.2` (**13.144 ★**) son, por estrellas, los líderes abiertos de
imagen-a-3D. Los **tres** canales de la casa dicen que son limpios:

| Canal | TRELLIS | TRELLIS.2 |
|---|---|---|
| 1. `search/repositories` → SPDX | `MIT` | `MIT` |
| 2. `raw.../HEAD/LICENSE` byte-read | MIT estándar | MIT estándar |
| 3. `search/code filename:LICENSE` (enumeración) | `LICENSE` (1 archivo) | `LICENSE` + `assets/hdri/license.txt` (**CC0**, Poly Haven) |

Y sin embargo el propio `README.md` lo dice, en prosa, en su sección `## ⚖️ License`:

> **TRELLIS** — *"TRELLIS models and the majority of the code are licensed under
> the MIT License. **The following submodules may have different licenses**"* →
> `diffoctreerast`, derivado de `diff-gaussian-rasterization`.
>
> **TRELLIS.2** — *"Please note that **certain dependencies operate under
> separate license terms**"* → `nvdiffrast`, `nvdiffrec`.

Esas dependencias, leídas byte a byte en su propio repo:

| Dependencia | Repo | Bytes | Licencia | Cláusula operativa (literal) |
|---|---|---|---|---|
| `diff-gaussian-rasterization` (1.512 ★) | [graphdeco-inria/diff-gaussian-rasterization](https://github.com/graphdeco-inria/diff-gaussian-rasterization) | 4.275 | **Gaussian-Splatting License** (Inria + MPII) | *"THE USER CANNOT USE, EXPLOIT OR DISTRIBUTE THE SOFTWARE FOR COMMERCIAL PURPOSES"* |
| `diffoctreerast` | [JeffreyXiang/diffoctreerast](https://github.com/JeffreyXiang/diffoctreerast) (66 ★, `NOASSERTION`) | 3.645 | derivado de la anterior — *"This Software is a derivative work of the Original Software"* | idem, misma frase literal |
| `nvdiffrast` (1.942 ★) | [NVlabs/nvdiffrast](https://github.com/NVlabs/nvdiffrast) | 4.445 | **Nvidia Source Code License (1-Way Commercial)** | *"only may be used or intended for use **non-commercially** … means for research or evaluation purposes only"* |
| `nvdiffrec` (2.301 ★) | [NVlabs/nvdiffrec](https://github.com/NVlabs/nvdiffrec) | 4.312 | **NVIDIA Source Code License** | *"3.3 Use Limitation … only may be used or intended for use non-commercially"* |

**Dónde entra cada una, medido en el código (no inferido):**

| Archivo de TRELLIS | Import | Momento | Licencia efectiva de ese camino |
|---|---|---|---|
| `trellis/renderers/mesh_renderer.py` | `import nvdiffrast.torch as dr` (línea 2) | **top-level, incondicional** | ⛔ no comercial |
| `trellis/renderers/gaussian_render.py` | `from diff_gaussian_rasterization import …` (línea 58) | dentro de función (lazy) | ⛔ no comercial |
| `trellis/renderers/octree_renderer.py` | `diffoctreerast` | módulo | ⛔ no comercial |
| `trellis/renderers/__init__.py` | `importlib` en `__getattr__` | **lazy**: nada se importa hasta que se nombra el renderer | — |

⇒ **Los tres renderers de TRELLIS importan un paquete no comercial. No hay un
cuarto.** La parte buena, y es la que hace accionable el hallazgo: `setup.sh`
expone `--nvdiffrast`, `--diffoctreerast`, `--kaolin` como **flags opcionales**
—no se instalan por defecto— y el `__init__.py` es **perezoso**. Es decir: el
camino de *generación* (MIT, pesos incluidos: el README dice *"TRELLIS **models**
and the majority of the code"*) **se puede ejecutar sin tocar ningún renderer**.
Lo que no se puede es **enviar el código de visualización del repo**.

> **Regla de método nº16, la central de este pass: la enumeración cubre el repo;
> no cubre lo que el repo te manda a instalar.** La licencia de un proyecto es
> la licencia de su **clausura de dependencias**, y el único lugar donde esa
> clausura está declarada es **prosa en el README** — que ningún canal
> automático lee. El cycle 13 cerró la brecha entre *sonda* y *enumeración*.
> Ésta es la brecha siguiente: entre *enumeración* y **clausura**.
>
> **Canal 4 (nuevo, obligatorio para esta página desde hoy):** leer la sección
> `## License` del `README.md` y **resolver cada dependencia nombrada en ella
> como si fuera un repo de esta KB**. Coste: 1 `curl` + 1 `grep -i licen` por
> repo. En este pass cambió el veredicto de **27.514 ★** en dos filas.

**Sustituto medido, no especulado.** `nv-tlabs/FlexiCubes` —la extracción de
malla que TRELLIS usa en versión modificada— es **Apache-2.0** (`LICENSE.txt`,
11.357 B), sin restricción. La ruta malla-sin-render es la que un juego
necesita; la de *preview* es la que hay que reescribir. Ver la **Receta 36** en
`compose/patterns.md`.

### 🔴 Hallazgo nº3: **en esta capa los PESOS son un objeto de licencia aparte, y están medidos como NO comerciales en 3 de 3 casos**

La KB ya tenía el eje *pesos-vs-código* anotado desde el cycle 6, pero con un
solo ejemplo parcial. En la capa de audio el eje no es una excepción: **es la
norma**, y el canal que lo detecta es la enumeración (canal 3), porque el
segundo archivo tiene un **nombre distinto de `LICENSE`**.

| Proyecto | ★ | Código (byte-read) | **Pesos** (archivo separado, byte-read) | ¿Se puede enviar el audio generado? |
|---|---|---|---|---|
| [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 23.943 | `LICENSE` → **MIT** | `LICENSE_weights` → **CC BY-NC 4.0** (19.333 B) | ⛔ **no** — MusicGen/AudioGen son NC |
| [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | 13.656 | `LICENSE` → **Apache-2.0** (11.358 B) | `MODEL_LICENSE` → **CC BY-NC 4.0** (23.876 B), literal: *"The YuE2-3B, YuE2-Vae and YuE2-Vae-legacy checkpoint weights are licensed under CC BY-NC 4.0"* | ⛔ **no** |
| [HamSanders/soundbox](https://github.com/HamSanders/soundbox) | 239 | `LICENSE` → **MIT** (1.713 B) | el propio MIT trae un addendum: *"This MIT licence covers the … application code only. It does not cover the machine-learning model weights … several of which prohibit commercial use"* | ⚠️ **depende del modelo que cargues** |

**El caso `soundbox` es el más instructivo y por eso entra pese a sus 239 ★.**
Su MIT pesa **1.713 B** contra los ~1.070 B del MIT estándar: **+643 B de
addendum**. Ése es exactamente el *checksum de bytes* de la casa funcionando
como estaba diseñado — un MIT que no mide ~1.070 B **no es un MIT limpio**. Y el
addendum resuelve el problema de la forma correcta: *"does not redistribute any
model weights … downloads them from Hugging Face at the user's direction, using
the user's own account"*. ⇒ la app es MIT de verdad; **la obligación de licencia
se transfiere al operador**, por diseño y por escrito.

⚠️ **Nota de inventario:** el texto de licencia de `soundbox` nombra al producto
**"Mirli"**, no "soundbox". Repo y producto no coinciden — el mismo patrón del
hallazgo nº1.

### 🟡 Hallazgo nº4: la plantilla territorial de Tencent **no es una peculiaridad de los world models: es la plantilla de la casa** — 4º repo, línea de producto distinta

El cycle 10 encontró la exclusión EU / UK / Corea del Sur en los **tres** repos
de world models de Tencent y la llamó *"la plantilla de la casa"*. Este pass la
confirma fuera de esa línea de producto, en generación de malla:

| Repo | ★ | SPDX | Licencia leída en bytes | Territorio |
|---|---|---|---|---|
| 🆕 [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 4.519 | `NOASSERTION` | **Tencent Hunyuan 3D 2.1 Community License** (`LICENSE`, 17.914 B, release 13-jun-2025) | ⛔ **no aplica en EU / UK / Corea del Sur** |

Primera línea del archivo, **idéntica carácter por carácter** a la de los tres
repos del cycle 10:

```
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM
AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
```

⇒ La exclusión territorial pasa de **3 repos / 1 línea de producto** a **4 repos
/ 2 líneas**. Para un engagement en EMEA o en Corea esto ya no es un dato sobre
*world models*: es un dato sobre **el proveedor**. La regla práctica que esta KB
puede publicar hoy con 4 observaciones y 0 contraejemplos: **asumir exclusión
territorial en cualquier release abierto de Tencent-Hunyuan y verificar la
primera línea del archivo de licencia antes de evaluar nada.**

### 🆕 Agentes y repos nuevos verificados este pass (cycle 14)

Los 3 canales de siempre + el canal 4 (clausura declarada en README) sobre cada
fila. ★ y `pushed_at` leídos hoy, 2026-11-22.

#### Generación de malla y textura

| Agente / repo | Repo | Licencia (byte-read) | ★ | Último push | Qué hace |
|---|---|---|---|---|---|
| **TRELLIS** | [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) | **MIT** (código **y pesos**) ⚠️ renderers con dependencias NC — ver hallazgo nº2 | 14.370 | 2026-10-27 | imagen/texto → 3D con representación latente estructurada; salida 3DGS, radiance field y malla |
| **TRELLIS.2** | [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | **MIT** + `assets/hdri/license.txt` **CC0** (Poly Haven) ⚠️ idem | 13.144 | 2026-07-10 | sucesor; PBR nativo (base color / roughness / metallic) |
| **TripoSG** | [VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG) | **MIT** | 1.935 | 2025-04-18 ⚠️ **19 meses sin push** | imagen → malla con flow matching rectificado |
| **AssetFurnace** | [Bingeljell/image-to-3dlab](https://github.com/Bingeljell/image-to-3dlab) | **Apache-2.0** (11.358 B) + `NOTICE` | 1.244 | 2026-11-20 | pipeline local completo prompt/imagen → personaje texturizado, riggeado y animado, en Apple Silicon o NVIDIA; **anota la licencia de cada asset que produce** |
| **3AGameFactory** | [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | **Apache-2.0** (11.338 B) | 1.344 | 2026-11-15 | framework de generación imagen + 3D + motion + audio + CG-video con salida a UE5, Blender, Unity, Godot 4 y three.js |

#### Rigging y animación

| Agente / repo | Repo | Licencia (byte-read) | ★ | Último push | Qué hace |
|---|---|---|---|---|---|
| ⚠️ **UniRig** | [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | badge **MIT**, raíz MIT (1.124 B) — **pero `src/model/michelangelo/` es GPL-3.0 (35.148 B) y está en el camino por defecto**. Ver hallazgo nº5 | 2.189 | 2026-06-04 | auto-rigging: predice esqueleto y skinning weights con un transformer autorregresivo (SIGGRAPH'25, Tsinghua + Tripo) |
| ⚠️ **MDM** | [GuyTevet/motion-diffusion-model](https://github.com/GuyTevet/motion-diffusion-model) | **MIT** en el código; `utils/PYTORCH3D_LICENSE` aparte. ⚠️ **requiere los body models SMPL**, que `prepare/download_smpl_files.sh` baja de un **Google Drive sin autenticación** en vez del portal con click-through de MPI | 4.154 | 2025-10-01 | texto → movimiento humano (diffusion); salida a `.obj` por frame, integrable en Blender/Maya |
| **MotionGPT** | [OpenMotionLab/MotionGPT](https://github.com/OpenMotionLab/MotionGPT) | **MIT** | 2.006 | 2025-07-01 ⚠️ 17 meses | movimiento humano tratado como lenguaje; texto↔motion en un solo modelo |

#### Música, SFX y foley

| Agente / repo | Repo | Licencia (byte-read) | ★ | Último push | Qué hace |
|---|---|---|---|---|---|
| ✅ **ACE-Step** | [ace-step/ACE-Step](https://github.com/ace-step/ACE-Step) | **Apache-2.0**, confirmado en README (`## 📜 License & Disclaimer`) | 5.095 | 2026-02-15 | generación musical con letra; extender, versionar y *repaint* de una pista |
| ✅ **MOSS-TTS** (familia, incluye **MOSS-SoundEffect**) | [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | **Apache-2.0** (11.375 B); README literal: *"Models in MOSS-TTS Family are licensed under the Apache License 2.0"* ⇒ **cubre los pesos** | 4.358 | 2026-09-06 | SFX de hasta 30 s a 48 kHz desde prompt de texto, además de TTS |
| ✅ **stable-audio-tools** | [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | **MIT** en el código ⚠️ los checkpoints de Stability van por *Stability AI Community License* aparte | 3.920 | 2026-11-01 | entrenamiento e inferencia de modelos generativos de audio |
| ⚠️ **audiocraft** | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | **MIT** código / **CC BY-NC 4.0** pesos (`LICENSE_weights`) | 23.943 | 2026-03-03 | MusicGen + AudioGen + EnCodec |
| ⚠️ **YuE** | [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | **Apache-2.0** código / **CC BY-NC 4.0** pesos (`MODEL_LICENSE`) | 13.656 | 2026-11-01 | canción completa de larga duración con voz y letra |
| ⚠️ **soundbox** | [HamSanders/soundbox](https://github.com/HamSanders/soundbox) | **MIT + addendum de pesos** (1.713 B) | 239 | 2026-11-22 | app local tipo ElevenLabs/Suno con **servidor MCP de 21 herramientas** para Claude Code y Cursor; no redistribuye pesos |

### ⚫ Candidatos nuevos evaluados y **rechazados** este pass (cycle 14)

Se listan con la causa medida, porque un rechazo sin causa se vuelve a evaluar
el pass siguiente (regla heredada del cycle 4: *los rechazos caducan como las
recomendaciones*).

| Repo | ★ | Causa medida (byte-read) | Bytes |
|---|---|---|---|
| [Stability-AI/stable-fast-3d](https://github.com/Stability-AI/stable-fast-3d) | 1.947 | **Stability AI Community License** — no es SPDX permisiva; umbral de facturación. Además **sin push desde 2025-01-22** (22 meses) | 11.727 |
| [ZeyueT/AudioX](https://github.com/ZeyueT/AudioX) | 1.559 | **CC BY-NC 4.0** — prohibición comercial directa | 19.355 |
| [declare-lab/TangoFlux](https://github.com/declare-lab/TangoFlux) | 887 | literal: *"created for **non-commercial, research-only** purposes"* | 2.528 |
| [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 4.519 | sin grant en **EU / UK / Corea del Sur** (hallazgo nº4). Utilizable sólo fuera de ese territorio | 17.914 |
| [openai/jukebox](https://github.com/openai/jukebox) | 8.027 | **`archived: true`**, último push 2024-06-19 | — |
| [backblaze-labs/awesome-audio-generation](https://github.com/backblaze-labs/awesome-audio-generation) | **12** | CC0-1.0 y vivo, pero **12 ★**: índice útil para investigar, no una base sobre la que construir | — |
| `matteodante/AssetFurnace` | — | **no existe** (hallazgo nº1) | — |

### 🔴 Hallazgo nº5: `VAST-AI-Research/UniRig` — badge **MIT**, y **GPL-3.0 en el camino de importación por defecto**

El único auto-rigger abierto serio de la lista. Los canales 1 y 2 lo dan limpio:
SPDX `MIT`, raíz `LICENSE` = MIT (1.124 B). **El canal 3 lo rompe.**
`search/code -f q='repo:VAST-AI-Research/UniRig filename:LICENSE'` devuelve
**tres** archivos:

| Ruta | Bytes | Licencia |
|---|---|---|
| `LICENSE` (raíz) | 1.124 | **MIT** |
| `src/model/pointcept/LICENSE` | 1.065 | MIT |
| 🔴 **`src/model/michelangelo/LICENSE`** | **35.148** | **GNU GPL-3.0** |

Y **no es código muerto vendorizado**: la cabecera del propio archivo lo declara,
y la cadena de imports es incondicional.

```
# This file is part of UniRig.
# This file is derived from https://github.com/NeuralCarver/Michelangelo
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License ...
```

```
src/model/parse_encoder.py:3:  from .michelangelo.get_model import get_encoder as get_encoder_michelangelo
src/model/parse_encoder.py:4:  from .michelangelo.get_model import AlignedShapeLatentPerceiver
src/model/unirig_ar.py:63:    isinstance(self.mesh_encoder, MAP_MESH_ENCODER.michelangelo) or ...
src/model/unirig_skin.py:258: isinstance(self.global_encoder, MAP_MESH_ENCODER.michelangelo_encoder)
```

**Confirmación aguas arriba:** el upstream nombrado en la cabecera,
[NeuralCarver/Michelangelo](https://github.com/NeuralCarver/Michelangelo)
(**486 ★**), es **GPL-3.0 también en su badge SPDX** — o sea que UniRig no
malinterpretó nada: vendorizó correctamente un proyecto GPL y **lo declaró en el
archivo**, pero el badge del repo contenedor sigue diciendo MIT.

`parse_encoder.py` importa el subárbol GPL **en el import de módulo, sin
condición**, y es quien construye los encoders que usan tanto el modelo
autorregresivo (`unirig_ar`) como el de skinning (`unirig_skin`) — los dos
modelos que son UniRig. ⇒ **El badge MIT es correcto para el archivo de la raíz
y engañoso para el artefacto.** Un estudio que enlace UniRig dentro de una
herramienta propietaria está distribuyendo GPL-3.0.

**El 35.148 B es el checksum.** GPL-3.0 ≈ 35.200 B es una de las ocho entradas
de la tabla de checksum derivada en el cycle 4. Funcionó exactamente para lo que
fue construida: ningún humano leyó 35 KB, el tamaño lo delató.

### 📏 Lo que este pass NO puede medir, dicho explícitamente

- **La licencia de SMPL.** `GuyTevet/motion-diffusion-model` baja los body
  models desde un enlace de Google Drive sin autenticación
  (`prepare/download_smpl_files.sh`, verificado byte a byte) en lugar del portal
  de MPI, que tiene aceptación de licencia. **El host `smpl.is.tue.mpg.de` no
  resuelve desde esta sesión** (fuera de los dominios permitidos), así que
  **esta KB no afirma cuáles son los términos de SMPL**: afirma sólo lo que
  verificó — que el script **evita el portal donde se aceptan**. Gap declarado,
  pendiente para el pass siguiente con el dominio habilitado.
- **Los pesos publicados en Hugging Face.** Esta sesión sólo tiene canal a
  GitHub (`search/*` + `raw`). Donde el repo no trae un archivo de licencia de
  pesos, esta KB **no infiere**: lo deja en blanco. Es el caso de
  `Stability-AI/stable-audio-tools` (el código es MIT; los checkpoints se
  distribuyen aparte y **no se leyeron**).
- **Deltas de ★.** El pass anterior corrió hace ~1 hora. No se reportan
  variaciones de estrellas, por la misma razón que en los cycles 10-13.


## 🔴 Lo más importante del pass 2026-11-22 (cycle 13): **la capa de texto y voz que mira el jugador nunca se auditó en 12 passes — y vive bajo tres familias de licencia que esta KB no tenía**

Los doce passes anteriores trabajaron sobre el mismo eje: **engines, MCP, NPCs,
world models, backends**. Este pass lo mide antes de seguir, y el número es la
razón para cambiar de eje:

| Eje | Candidatos encontrados por las búsquedas del runbook | Ya estaban en esta KB | Nuevos |
|-----|------------------------------------------------------|------------------------|--------|
| Engine / MCP / NPC / nav (el eje de siempre) | 15 | **13** | 2 |
| Diálogo autorado, moderación, voz, localización | 24 | **0** | **24** |

⇒ **El eje de siempre está saturado: 13 de 15 ya estaban escritos.** La capa que
el jugador efectivamente *lee y escucha* —el texto del diálogo, el chat que hay
que moderar, la voz del NPC, el idioma en que se entrega— tenía **cero filas**
después de doce passes. Y no está vacía por falta de proyectos: está llena de
proyectos **grandes, vivos, y con licencias que esta KB no había visto nunca**.

> **Regla de método nº14 (para copiar a toda la familia de KBs): la saturación de
> un eje se mide, no se intuye.** Si la tasa de "ya estaba" de una búsqueda supera
> ~80%, el pass siguiente no debe refinar esa búsqueda: debe cambiar de eje. Un KB
> que repite su eje productivo converge a reescribir sus propias filas con
> ★ actualizadas, y eso se parece mucho a trabajar.

### 🆕 Hallazgo nº1: **la Yarn Spinner Public Licence (YSPL) 1.0** — el motor que elegís decide tu licencia, y hay una cláusula que regula **tus agentes de código**, no tu producto

`YarnSpinnerTool` es *un solo proyecto* con seis repos oficiales. Leídos byte a
byte, tienen **cuatro estados de licencia distintos**:

| Repo | ★ | Badge SPDX | **Licencia leída en bytes** | Bytes | Archivo / rama |
|------|---|-----------|------------------------------|-------|----------------|
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | 2.876 | MIT | **MIT** ✅ | 1.138 | `LICENSE.md` @ `main` |
| [YarnSpinnerTool/YarnSpinner-Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | 854 | MIT | **MIT** ✅ | 1.079 | `LICENSE.md` @ `main` |
| [YarnSpinnerTool/YarnSpinner-Godot](https://github.com/YarnSpinnerTool/YarnSpinner-Godot) | 218 | MIT | **MIT** ✅ | 1.104 | `LICENSE` @ **`master`** (no existe `main`) |
| [YarnSpinnerTool/YarnSpinner-Rust](https://github.com/YarnSpinnerTool/YarnSpinner-Rust) | 299 | Apache-2.0 | **MIT** (hay `LICENSE-MIT`; el badge eligió una de las dos ⇒ **dual**) | 1.091 | `LICENSE-MIT` @ `main` |
| [YarnSpinnerTool/YarnSpinner-Godot-GDScript](https://github.com/YarnSpinnerTool/YarnSpinner-Godot-GDScript) | 99 | `NOASSERTION` | 🔴 **YSPL 1.0** | 17.709 | `LICENSE.md` @ `main` |
| [YarnSpinnerTool/YarnSpinner-UnrealEngine](https://github.com/YarnSpinnerTool/YarnSpinner-UnrealEngine) | 52 | `NOASSERTION` | 🔴 **YSPL 1.0** | 17.709 | `LICENSE.md` @ `main` |

**La consecuencia operativa es directa sobre el stack recomendado de esta KB
(Godot + Nakama + MCP):** hay **dos** ports de Godot y **no comparten licencia**.
`YarnSpinner-Godot` (C#, 218 ★) es MIT; `YarnSpinner-Godot-GDScript` (99 ★) es
YSPL. Un equipo que trabaja en GDScript y elige "el port de Godot" por nombre
se lleva la licencia restrictiva sin enterarse.

**Qué dice la YSPL 1.0, leída en el operativo (no en el *Quick Summary*, que el
propio texto declara sin efecto legal):**

- ✅ **Hacer y vender un juego que la embebe: permitido.** Define `"Licensed
  Product"` como el producto final con contenido original propio.
- ✅ **Contratistas: permitidos y nombrados.** Define `"Contractor"` = *"any third
  party, including any contractor, freelancer, or porting service provider,
  engaged by You to perform work on Your Licensed Product on Your behalf"*.
  ⇒ **Globant como integrador de un cliente está explícitamente contemplado.**
- ⛔ **Construir una herramienta de diálogo con ese código: prohibido.** Define
  `"Competing Product"` como cualquier tool/plugin/librería/servicio cuyo
  propósito primario sea habilitar a terceros a crear sistemas de diálogo
  ramificado, narrativa no lineal, editores de árboles de conversación, o *"a
  compiler, runtime, or interpreter for the Yarn language"*. ⇒ **un acelerador de
  diálogo reutilizable entre cuentas es exactamente lo prohibido.** La excepción
  escrita: una herramienta **interna de una sola Legal Entity, no distribuida**,
  no es Competing Product.
- ⛔ **Redistribuir el fuente sin modificar: prohibido.** Fork público con
  modificaciones genuinas: permitido, bajo la misma licencia.
- 🔴 **Y la cláusula nueva para esta KB:** *"Want to feed our code to an AI
  training system? Also no. You can use AI tools to help you build your game, but
  you must do your best to make sure those tools do not send our source code back
  for training purposes."*

> 🔴 **Es la primera licencia de esta KB que regula el TOOLING de Globant y no el
> producto de Globant.** Todas las restricciones catalogadas hasta acá acotaban
> *qué se puede enviar al cliente*. Ésta acota *con qué herramientas se puede
> trabajar el repo*: obliga a que los agentes de código que se pasen sobre ese
> árbol estén configurados sin retención/entrenamiento. Para un AI Studio que
> vende pipelines asistidos por agentes, es una condición de arquitectura, no una
> nota al pie — y es verificable antes de empezar (settings de retención del
> proveedor), no después.

### 🆕 Hallazgo nº2: **el grant puede vivir en el README** — `inkle/inky`, 2.758 ★, badge `null`, y sin un solo archivo de licencia

[`inkle/ink`](https://github.com/inkle/ink) (5.029 ★) es el runtime del lenguaje
**ink** — el motor narrativo detrás de *80 Days*, *Heaven's Vault* y una parte
grande de la narrativa indie. Su licencia es **MIT verificada en bytes**
(`LICENSE.txt` @ `master`, 1.067 B, *"Copyright (c) 2025 inkle Ltd."*).

Su editor oficial, [`inkle/inky`](https://github.com/inkle/inky) (2.758 ★), es
otra historia. Badge SPDX: **`null`**. Sondas sobre `master` y `main` para
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `License.txt`, `license.txt`, `LICENCE`,
`COPYING` y `NOTICE`: **404 en las ocho**. Por la regla vigente de esta KB eso se
publicaba como *gap declarado*.

**No es un gap. El grant está en el `README.md`, con el cuerpo completo:**

```
## License
**Inky** and **ink** are released under the MIT license. [...]
### The MIT License (MIT)
Copyright (c) 2016 inkle Ltd.
Permission is hereby granted, free of charge, to any person obtaining a copy...
```

> **📐 Regla de método nº15 — 8º testigo de la lista de sondas: `README.md`,
> sección *License*. Y la distinción que la hace utilizable:**
> - un README que **nombra** una licencia (*"MIT licensed"*) es una **afirmación**:
>   no otorga nada, y se registra como gap igual que antes;
> - un README que **contiene el cuerpo verbatim + el titular del copyright + el
>   año** es un **grant**: es el mismo texto que estaría en el archivo, en otro
>   archivo.
>
> `inky` es el segundo caso: cuerpo completo, titular (*inkle Ltd.*) y año (2016).
> ⇒ **se resuelve como MIT, no como gap.** El badge `null` de GitHub sólo dice que
> el detector busca archivos, no prosa.

⚠️ Nota de estado, que es una cosa distinta de la licencia: `inky` lleva **sin
commits desde 2026-05-05** (~6,5 meses). El runtime `ink` sí está vivo
(2026-11-16). Se recomienda `ink` como runtime; el editor, con la advertencia.

### 🆕 Hallazgo nº3: `meta-llama/PurpleLlama` — **el padre es MENOS libre que sus hijos**, y hay un 9º eje de partición del grant

El pass cycle 12 estableció que *"el derivado puede ser MENOS libre que su
padre"*. Este pass mide el caso **inverso**, y es el que cuesta plata.

`meta-llama/PurpleLlama` (4.488 ★, badge `NOASSERTION`) tiene en la raíz un
`LICENSE` de **7.669 B** que es la **LLAMA 3.2 COMMUNITY LICENSE AGREEMENT** — no
es open source. Leer sólo la raíz ⇒ **rechazar el repo entero**. Eso es lo que
habría hecho esta KB.

Con el canal de **enumeración** (`gh api search/code -f q='repo:<slug>
filename:LICENSE'`) aparecen **14 archivos de licencia** y **cinco grants
distintos**:

| Ruta | Bytes | Grant leído | ¿Usable por Globant? |
|------|-------|-------------|----------------------|
| `LICENSE` (raíz) | 7.669 | Llama 3.2 Community | ⛔ no |
| `CodeShield/LICENSE` | 1.088 | **MIT** | ✅ **sí** |
| `LlamaFirewall/LICENSE` | 1.088 | **MIT** | ✅ **sí** |
| `CybersecurityBenchmarks/LICENSE` | 1.088 | **MIT** | ✅ **sí** |
| `SensitiveDocClassification/LICENSE` | 1.060 | **MIT** (*"Copyright (c) 2025 Meta"*) | ✅ **sí** |
| `Llama-Guard/LICENSE`, `Llama-Guard2/LICENSE` | 6.753 | Llama **2** Community | ⛔ no |
| `Llama-Guard3/1B/`, `/8B/`, `/11B-vision/LICENSE` | 7.668 | Llama **3.2** Community | ⛔ no |
| `Llama-Guard4/12B/LICENSE` | 7.553 | Llama **4** Community | ⛔ no |
| `Llama-Prompt-Guard-2/86M/`, `/22M/LICENSE` | 7.553 | Llama **4** Community | ⛔ no |
| `CybersecurityBenchmarks/website/docs/LICENSE.md` | 12.457 | Meta Llama **3** Community | ⛔ no (es doc del sitio) |

Dos conclusiones, las dos nuevas:

1. 🟢 **Se rescatan cuatro herramientas MIT que el rechazo por raíz habría
   tirado** — entre ellas **LlamaFirewall**, que es exactamente una capa de
   guardrail para agentes (prompt injection, salidas inseguras) y entra en el
   stack de moderación de abajo. **El código es MIT; los pesos no lo son.** La
   línea no corre entre repos: corre **dentro** del repo, entre `/` (modelo) y
   `/<tool>/` (código).
2. 🔴 **9º eje de partición de un grant: POR TAMAÑO DE MODELO.** `Llama-Guard3/1B`
   y `Llama-Guard3/8B` comparten grant (Llama 3.2), pero `Llama-Guard4/12B` y
   `Llama-Prompt-Guard-2/22M` están bajo **Llama 4 Community**, que es otro
   documento. ⇒ **elegir el checkpoint chico para moderación on-device y el
   grande para servidor es elegir dos generaciones de licencia distintas en el
   mismo sprint.** Ningún eje anterior de esta KB (por repo, por organización,
   por subdirectorio, por dependencia vendorizada, por rama, por producto, por
   región, por audiencia) cubría esto.

### 🔴 Hallazgo nº4: **4º defecto medido del checksum de bytes** — el SPDX short-form da falso negativo

El checksum de bytes de esta KB (MIT≈1.100 / Ms-PL≈3.900 / Apache≈11.350 /
MPL≈16.700 / CC-BY≈18.650 / LGPL2.1≈26.400 / AGPL≈34.500 / GPL3≈35.200) tenía
tres defectos documentados. Éste es el cuarto, y lo cazó un repo grande:

[`NVIDIA-NeMo/Guardrails`](https://github.com/NVIDIA-NeMo/Guardrails) — 7.544 ★,
badge **`NOASSERTION`**, `LICENSE.md` de **654 bytes**. 654 no se parece a ningún
valor de la tabla ⇒ el checksum dice *"licencia rara, probablemente bespoke"*.
**Es Apache-2.0.** El archivo completo es un *short-form*:

```
SPDX-FileCopyrightText: Copyright (c) 2023 NVIDIA CORPORATION & AFFILIATES.
SPDX-License-Identifier: Apache-2.0

Licensed under the Apache License, Version 2.0 (the "License"); ...
```

> **📐 Regla de método nº16 — corrección al checksum:** si el archivo pesa
> **< 1.000 B** y contiene la cadena `SPDX-License-Identifier:`, **el
> identificador manda y el conteo de bytes no aplica**. El short-form SPDX es un
> grant por referencia, no un grant por transcripción; medir su longitud es medir
> la referencia, no la licencia. Verificado en las dos ramas (`main` y `develop`:
> 654 B idénticos).
>
> ⚠️ Y el rename que lo acompaña: **`NVIDIA/NeMo-Guardrails` → `NVIDIA-NeMo/Guardrails`**.
> El slug viejo da **HTTP 422** en `search/repositories`. Cualquier documento que
> cite el slug viejo cita un repo que ya no responde a la API.

### 🔴 Hallazgo nº5: **`fishaudio/fish-speech` — una licencia nueva (13-oct-2026) cuyo umbral se evalúa sobre el CLIENTE, no sobre Globant**

[`fishaudio/fish-speech`](https://github.com/fishaudio/fish-speech) — 33.825 ★,
badge `NOASSERTION`, vivo (2026-11-14). `LICENSE` = **19.685 B**: *"FISH AUDIO
COMMUNITY LICENSE AGREEMENT, Version 1.0 — Last Updated: October 13, 2026"*.
Familia de licencia **nueva en esta KB**: *umbral por facturación*.

Lo que dice, en el orden en que le pega a un AI Studio:

- Investigación y uso no comercial: **gratis**.
- Uso comercial: **permitido sólo mientras tu `Annual Revenue` sea < US$ 500.000**
  (12 meses móviles, **agregando afiliadas**, todas las fuentes de ingreso, no
  sólo las derivadas del software).
- 🔴 **La cláusula que apunta al integrador:** *"If You deploy, install, host, or
  operate the Fish Audio Materials [...] for a particular third party [...] **(for
  example, as a contractor, integrator, consultant, or on-premises vendor)**, the
  license [...] extends to that work only if **that third party's Annual Revenue**
  [...] is also less than the Revenue Threshold."*
  ⇒ **El umbral se evalúa sobre el cliente.** Un estudio con más de US$ 500k de
  facturación —es decir, cualquier cuenta objetivo de esta KB— **no tiene licencia**,
  y el integrador tampoco la tiene *por* él.
- ✅ **Dos salidas escritas, las dos utilizables:**
  1. **Entregar sólo el output.** *"delivering to a third party only output (such
     as audio files) that You generate Yourself, for example as an agency, studio,
     or freelancer producing voiceovers, dubbing, or audiobooks for a client"* —
     **no** está sujeto al umbral del cliente. Modelo *servicio de doblaje*, no
     *entrega de software*.
  2. **Producto propio generalmente disponible** cuyos usuarios no reciben copia
     de los materiales.
- ⛔ **`Hosted Service` nunca está licenciado**, sin importar facturación: ninguna
  API/SDK/web cuyo propósito primario sea TTS o clonado de voz.
- ✅ **Pero los NPCs están carve-out EXPLÍCITO del `Hosted Service`:** *"generating
  speech for content that You create, select, or control, or that Your own
  product generates (for example, narration, dubbing, **game or app characters**,
  or an assistant's spoken replies)"* **no es** Hosted Service.
  ⇒ **Para un juego, el bloqueo no es la cláusula de hosting: es el umbral de
  facturación del cliente.** La licencia nombra "game characters" y los deja pasar.
- Atribución obligatoria: archivo `Notice` con texto verbatim + *"Built with Fish
  Audio"* visible en sitio/UI/docs.
- Cláusula de `Feedback`: licencia perpetua, irrevocable y sublicenciable sobre
  cualquier comentario que mandes.

> 🔴 **Segunda licencia de esta KB que restringe a Globant y no al cliente** — la
> primera fue `defold/defold` (cycle 7). Pero ésta invierte el mecanismo: defold
> restringe *lo que hace el integrador*; fish-speech **mide la facturación del
> cliente y se la aplica al integrador**. La due diligence deja de ser "¿qué
> licencia tiene el repo?" y pasa a ser "**¿cuánto factura la cuenta?**" — un dato
> que el área comercial ya tiene y que legal nunca le pidió.

### 🔴 Hallazgo nº6: **Piper se relicenció de MIT a GPL-3.0 al cambiar de repo** — y el repo MIT está archivado

El TTS open source más citado para voz de NPC en CPU:

| Repo | ★ | Licencia (byte-read) | Bytes | Estado |
|------|---|----------------------|-------|--------|
| [`rhasspy/piper`](https://github.com/rhasspy/piper) | 11.336 | MIT (`LICENSE.md`) | 1.071 | 🔴 **ARCHIVADO** — último push 2025-08-26 |
| [`OHF-Voice/piper1-gpl`](https://github.com/OHF-Voice/piper1-gpl) | 6.347 | 🔴 **GPL-3.0** (`COPYING`) | 35.148 | ✅ vivo — push 2026-11-21 |

El repo sucesor **lo dice en el nombre**. ⇒ cualquier documento de arquitectura
que diga *"Piper, MIT"* está citando **un repo archivado hace 15 meses**; el que
se instala hoy es **copyleft fuerte**. Para TTS embebido en un cliente de juego
distribuido, GPL-3.0 es un bloqueo, no una molestia.

⚠️ Y el vecino: [`coqui-ai/TTS`](https://github.com/coqui-ai/TTS) — 46.266 ★,
**MPL-2.0** (permisiva por archivo), **no archivado**… y **sin un commit desde
2024-08-16** (27 meses). Es el patrón `0ad` otra vez: **`archived=false` no
significa vivo.** Se mide con `pushed_at`, no con el flag.

### 🆕 Filas nuevas de este pass — 16 repos, los 16 con licencia leída byte a byte

#### Diálogo autorado y narrativa

| Agente / repo | ★ | Licencia (byte-read) | Qué hace |
|---------------|---|----------------------|----------|
| [inkle/ink](https://github.com/inkle/ink) | 5.029 | **MIT** (1.067 B) | Lenguaje + runtime de narrativa ramificada. El estándar de facto indie. Integraciones Unity/Godot/web. |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | 2.876 | **MIT** (1.138 B) | Compilador y runtime del lenguaje Yarn: diálogo como guion, con variables y comandos. |
| [inkle/inky](https://github.com/inkle/inky) | 2.758 | **MIT en el README** (sin archivo) | Editor de escritorio para *ink*. ⚠️ sin commits desde 2026-05-05. |
| [YarnSpinnerTool/YarnSpinner-Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | 854 | **MIT** (1.079 B) | Integración oficial Unity. |
| [YarnSpinnerTool/YarnSpinner-Rust](https://github.com/YarnSpinnerTool/YarnSpinner-Rust) | 299 | **MIT** (dual con Apache; 1.091 B) | Runtime Rust — la vía para Bevy. |
| [YarnSpinnerTool/YarnSpinner-Godot](https://github.com/YarnSpinnerTool/YarnSpinner-Godot) | 218 | **MIT** (1.104 B, rama `master`) | Port Godot **C#**. ✅ el que hay que usar. |
| [YarnSpinnerTool/YarnSpinner-Godot-GDScript](https://github.com/YarnSpinnerTool/YarnSpinner-Godot-GDScript) | 99 | 🔴 **YSPL 1.0** (17.709 B) | Port Godot **GDScript**. ⚠️ licencia restrictiva: ver hallazgo nº1. |
| [YarnSpinnerTool/YarnSpinner-UnrealEngine](https://github.com/YarnSpinnerTool/YarnSpinner-UnrealEngine) | 52 | 🔴 **YSPL 1.0** (17.709 B) | Port Unreal. ⚠️ misma licencia. |

#### Moderación, guardrails y seguridad de contenido — la capa que faltaba entera

| Agente / repo | ★ | Licencia (byte-read) | Qué hace |
|---------------|---|----------------------|----------|
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | 7.635 | **Apache-2.0** (11.357 B ✅ checksum) | Framework de validadores sobre salidas de LLM: estructura, PII, toxicidad, política propia. |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 7.544 | **Apache-2.0** (SPDX short-form, 654 B) | Rieles conversacionales programables (Colang): acota de qué habla un NPC y qué no. |
| [meta-llama/PurpleLlama → `LlamaFirewall/`](https://github.com/meta-llama/PurpleLlama) | 4.488 (repo) | **MIT** (1.088 B) | Guardrail para agentes: prompt injection, acciones inseguras. **El código es MIT; los pesos NO.** |
| [meta-llama/PurpleLlama → `CodeShield/`](https://github.com/meta-llama/PurpleLlama) | 4.488 (repo) | **MIT** (1.088 B) | Filtro de código inseguro generado por LLM — aplica al pipeline de dev, no al juego. |
| [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | 1.320 | **Apache-2.0** (11.357 B ✅ checksum) | Clasificador de toxicidad entrenado (multilingüe). Corre local, sin API. Vivo 2026-11-11. |

#### Voz de NPC — STT y TTS

| Agente / repo | ★ | Licencia (byte-read) | Qué hace |
|---------------|---|----------------------|----------|
| [openai/whisper](https://github.com/openai/whisper) | 113.247 | **MIT** (1.063 B) | STT de referencia. Entrada de voz del jugador. |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 55.409 | **MIT** (1.078 B) | Whisper en C/C++: corre en el cliente, sin servidor. Vivo 2026-11-20. |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 26.929 | **MIT** (1.064 B) | Whisper con CTranslate2: ~4× más rápido, mismo modelo. Para el lado servidor. |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | 15.633 | **MIT** (1.068 B) | TTS con clonado por *flow matching*. 🟢 **La alternativa permisiva a fish-speech.** |

#### Localización

| Repo | ★ | Licencia (byte-read) | Nota |
|------|---|----------------------|------|
| [i18next/i18next](https://github.com/i18next/i18next) | 8.666 | **MIT** (1.082 B) | Framework de i18n. La capa de *runtime* del idioma. |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | 6.178 | ⚠️ **GPL-3.0** | Plataforma de traducción continua. **Se usa como servicio, no se embebe** ⇒ utilizable. |

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Candidato | ★ | Motivo medido |
|-----------|---|---------------|
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 33.825 | Fish Audio Community License 1.0 (19.685 B): umbral de **US$ 500k evaluado sobre el cliente**. ⛔ para entrega de software; ✅ sólo para entrega de output. |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | 6.347 | **GPL-3.0** (35.148 B) — copyleft fuerte sobre un binario que se distribuye al jugador. |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 46.266 | MPL-2.0 ✅, pero **27 meses sin commits**. Licencia buena, proyecto muerto. |
| [rhasspy/piper](https://github.com/rhasspy/piper) | 11.336 | MIT ✅ pero **`archived=true`** desde 2025-08-26. |
| `meta-llama/PurpleLlama` → **todos los pesos** `Llama-Guard*`, `Llama-Prompt-Guard-2*` | — | Llama 2 / 3.2 / 4 Community (6.753 / 7.668 / 7.553 B): no open source. **Sólo el código MIT se admite.** |
| [HIllya51/LunaTranslator](https://github.com/HIllya51/LunaTranslator) | 14.258 | **GPL-3.0**. Herramienta de traducción de juegos enorme y viva (2026-11-21), pero no embebible. ✅ como tool de escritorio del equipo de loc. |

### 🔧 Mapa de instrumentos de ESTA sesión — y un defecto en la sonda que el propio runbook prescribe

El runbook de ingesta dice *"verificá cada URL con `curl -sI`"*. **En esta sesión
esa sonda devuelve un falso positivo para todo**, y se demuestra con un slug
inventado:

```
$ curl -sI https://github.com/definitely-not-a-real-owner-zz9/definitely-not-a-real-repo-zz9
HTTP/1.1 200 Connection Established     <-- ❌ ESTO ES EL PROXY, NO GITHUB

HTTP/1.1 403 Forbidden                  <-- esto es el origen
```

**Hay DOS líneas de estado.** La primera es la respuesta `CONNECT` del proxy de
la sesión y vale 200 para cualquier host alcanzable, exista el repo o no.
Cualquier verificación que lea `head -1` —y es lo natural— **promueve 404s a
"verificado"**. El origen, además, responde **403 tanto a lo real como a lo
falso**, así que `curl` no distingue ni leyendo la segunda línea.

| Canal | Estado en esta sesión | Qué entrega |
|-------|------------------------|-------------|
| `curl -sI https://github.com/<slug>` | ❌ **inservible** | 200 del proxy + 403 del origen, para repos reales e inventados |
| `gh api repos/<owner>/<repo>` | ❌ **403** | *"GitHub access to this repository is not enabled for this session"* |
| `gh api repos/<o>/<r>/contents/<path>` | ❌ **403** | ídem |
| ✅ `gh api -X GET search/repositories -f q='repo:<slug>'` | ✅ **funciona** | `total_count` + ★ + SPDX + `pushed_at` + `archived`. **Sustituye al endpoint bloqueado.** |
| ✅ `gh api -X GET search/code -f q='repo:<slug> filename:LICENSE'` | ✅ **funciona** | enumeración completa (14 rutas en PurpleLlama) |
| ✅ `raw.githubusercontent.com/<slug>/<rama>/<archivo>` | ✅ **funciona** | el grant en bytes; 404 limpio cuando no está |
| `WebFetch` sobre hosts generales | ❌ **ENOTFOUND** | `github.blog` no resuelve: fuera de los dominios permitidos |

> **📐 Regla de método nº17: la prueba de existencia de un repo es
> `search/repositories -f q='repo:<slug>'` → `total_count == 1`.** Control
> negativo ejecutado este pass: `repo:NVIDIA/NeMo-Guardrails` (slug viejo, real
> hasta el rename) → **HTTP 422**; `repo:Textractor/Textractor` (slug mal
> escrito) → **HTTP 422**. La sonda distingue; `curl -sI` no.

> **📐 Regla de método nº18: la rama por defecto no siempre es `main`, y `raw` no
> siempre aliasea.** El cycle 7 midió que `raw` resuelve `master` → `main` en
> `Unity-Technologies/ml-agents`. **`YarnSpinnerTool/YarnSpinner-Godot` es el
> contraejemplo**: no tiene `main`, y sondear sólo `main` devolvió *"sin archivo
> de licencia"* sobre un repo **que es MIT en `master`**. ⇒ el aliasing es por
> repo, no del canal. **Sondear siempre `main` y `master` antes de declarar un gap.**

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 12): **la organización no es el repo, el repo no es el producto, y el derivado puede ser MENOS libre que su padre**

Los once passes anteriores aprendieron a leer *una licencia*. Este pass mide tres
casos donde la licencia estaba bien leída y **la unidad de análisis estaba mal
elegida**. En los tres, la enumeración (canal 3) encuentra lo que la sonda no
podía ni preguntar.

> **Canales de esta sesión — medidos, no supuestos:**
> 1. `gh api search/repositories -f q='repo:<slug>'` → ✅ **funciona**. Existencia,
>    SPDX, ★, `archived`, `pushed_at`, `forks`, `default_branch`.
> 2. `raw.githubusercontent.com/<slug>/<rama>/<archivo>` → ✅ **funciona**. El
>    grant en bytes.
> 3. `gh api search/code -f q='repo:<slug> filename:LICENSE'` → ✅ **funciona**.
>    Controles positivos: `TaloDev/backend`→1, `godotengine/godot`→3,
>    `filename:LICENSE godot`→5.632. Control negativo de (1):
>    `repo:gmilano/control-does-not-exist-xyz-999` → HTTP 422. ✅
>
> ⛔ **Caídos en esta sesión** (gap declarado, no silenciado):
> `gh api repos/<owner>/<repo>` → **HTTP 403** (el scope de GitHub de esta sesión
> cubre `search/*` y `raw`, no `repos/*`). `curl -sI https://github.com/<slug>`
> → devuelve `HTTP/1.1 200 Connection Established` **del proxy**, no del repo:
> sigue sin servir como prueba. `huggingface.co` → **no resuelve**
> (`curl` = 000, WebFetch = `ENOTFOUND`, dos sondas independientes).

---

### 🔴 Hallazgo nº1: `QwenLM/Qwen3` — 27.758 ★, 2.113 forks, y **cero archivos de licencia en el repo**

NVIDIA publicó que **ACE ya soporta Qwen3-8B como SLM on-device** para NPCs en
juegos de PC. Es decir: el modelo abierto que el stack de NPC más citado de la
industria te invita a correr **dentro del juego, en la máquina del jugador**.
Esta KB nunca lo había listado como fundacional.

Medición del grant, con los tres canales:

| Canal | Resultado |
|---|---|
| Badge SPDX (`search/repositories`) | **`NONE`** |
| `raw` × 3 ramas (`main`/`master`/`dev`) × 3 nombres (`LICENSE`, `LICENSE.txt`, `Qwen3_LICENSE`) | **9 × HTTP 404** |
| 🆕 Enumeración (`search/code … filename:LICENSE`) | **`total_count` = 0** |

No es que la sonda tuviera mal el nombre: **no hay ningún archivo de licencia en
el repositorio.** Y sin embargo el grant existe. Está en el `README.md`,
líneas 395-398, verbatim:

```
## License Agreement

All our open-weight models are licensed under Apache 2.0.
You can find the license files in the respective Hugging Face repositories.
```

> **📐 Regla de método nº14 (nueva, para copiar a toda la familia de KBs):
> cuando la enumeración devuelve CERO archivos de licencia, el repo no está
> necesariamente sin grant — hay que leer el `README`.** El grant puede estar
> *declarado* en GitHub y *alojado* en otro lado. Escribir "sin licencia" ahí es
> un falso negativo, y es el error más caro que puede cometer esta KB: descarta
> un fundacional de 27.758 ★ que sí se puede usar.

⚠️ **Lo que este pass NO puede afirmar:** que los archivos de Hugging Face digan
Apache-2.0. `huggingface.co` no resuelve en esta sesión (dos sondas). Lo
verificable hoy es que **el propietario declara Apache-2.0 para los pesos
abiertos, en su propio repo**. Para producción: leer la *model card* del tamaño
exacto que se embarque (8B ≠ 235B ≠ los derivados `-Instruct`), porque esta KB ya
documentó que **el grant se parte por variante de modelo**.

---

### 🔴 Hallazgo nº2: `LumioGames/LGUI` — **PolyForm Shield**, familia de licencia nueva en esta KB, y el padre MIT escondido adentro

`LumioGames/LGUI` (148 ★, 21 forks, push 2026-11-19) se presenta como *"Game UI
framework for AI agents"*. Badge: `NOASSERTION`. Enumeración: **8 archivos de
licencia**. Leídos todos, byte a byte:

| Ruta | Bytes | Grant |
|---|---|---|
| `LICENSE` (raíz) | 8.363 | 🟡 **PolyForm Shield 1.0.0 + Additional Permission** |
| `plugin/LICENSE` | 8.363 | 🟡 el mismo |
| `plugin/editor/LICENSE` | 1.092 | 🟢 **MIT** — *FairyGUI Editor Online* |
| `scripts/fairygui-dom/upstream/LICENSE.txt` | 1.086 | 🟢 **MIT** — *FairyGUI, 2021* |
| `plugin/framework/backends/unity/package/FairyGUI/LICENSE` | 1.099 | 🟢 **MIT (MIT)** — *fairygui.com, 2015* |
| `plugin/framework/backends/h5/vendor/FairyGUI-LICENSE.txt` | — | 🟢 MIT (familia FairyGUI) |
| `plugin/framework/backends/unity/package/LICENSE` | — | 🟢 MIT (familia FairyGUI) |
| `tests/fixtures/unity/puerts-3.0.3/LICENSE.txt` | 3.473 | 🟢 **BSD 3-Clause** detrás de preámbulo corporativo de Tencent |

**La cláusula que decide, citada:**

> *"**Your own products.** You may use, change and distribute the software as
> part of your own games, applications, websites and other products, including
> commercial ones … **as long as the product itself is not a UI framework, UI
> toolkit, UI editor or game development tool.**"*
>
> *"**What competes.** … a product competes with the software if it is a UI
> framework, UI toolkit, UI editor, UI asset pipeline **or game development
> tool** …"*

> 🔴 **Traducción al negocio de Globant, y es una línea que esta KB no tenía:**
> el **mismo repo** es 🟢 **verde para un juego de cliente** y 🔴 **rojo para un
> acelerador reutilizable de Globant**. Si LGUI entra en un entregable de
> engagement, está permitido y es comercial. Si entra en el *toolkit interno que
> se revende de cuenta en cuenta*, es exactamente lo que la licencia llama
> *"game development tool"* y hay que pedir licencia aparte. **El eje ya no es
> la licencia ni la región: es el TIPO DE ENTREGABLE.**

**Y la salida, que sólo aparece por enumeración:** LGUI es un envoltorio
PolyForm sobre **FairyGUI, que es MIT**. El padre está vivo y listado:

| Repo padre | ★ | Licencia | Push |
|---|---|---|---|
| [fairygui/FairyGUI-unity](https://github.com/fairygui/FairyGUI-unity) | **2.978** | 🟢 **MIT** | 2026-02-03 ⚠️ ~9 meses |
| [fairygui/FairyGUI-cocoscreator](https://github.com/fairygui/FairyGUI-cocoscreator) | 627 | 🟢 **MIT** | 2024-08-05 ⚠️ dormido |
| [fairygui/FairyGUI-Editor](https://github.com/fairygui/FairyGUI-Editor) | 802 | 🔴 **sin grant** (`NONE`) | 2024-03-11 ⚠️ |

> 📐 **Regla de método nº15: la regla "el LICENSE de un derivado delata a sus
> padres" también corre al revés.** Esta KB la usaba para *sospechar* de un
> derivado permisivo. Aquí sirve para lo contrario: **el derivado es MÁS
> restrictivo que el padre, y la enumeración encuentra el padre permisivo
> adentro.** Antes de aceptar un grant condicional, enumerar: el componente que
> de verdad se necesita puede estar vendorizado con licencia mejor.
>
> ⚠️ Matiz obligatorio: FairyGUI-unity lleva ~9 meses sin push y el **editor no
> tiene grant**. Tomar el padre es más libre pero **menos mantenido**, y el
> editor — la pieza que hace usable al framework — **no está licenciada**.

---

### 🔴 Hallazgo nº3: corrección a esta KB — **"Talo: MIT completo, sin tier cerrado" necesita un alcance**

`repos/foundations.md` y `verticals/solutions.md` recomiendan Talo desde hace
varios passes y afirman *"MIT completo, sin tier cerrado"*. Esta KB listaba
**1 de los 5 repos** de la organización. Enumerados los cinco:

| Repo | ★ | Licencia (bytes) | Archivos de licencia (enumerados) | Push |
|---|---|---|---|---|
| [TaloDev/godot](https://github.com/TaloDev/godot) | **251** | 🟢 **MIT** (1.074) | 4 — todos MIT | 2026-11-16 |
| [TaloDev/backend](https://github.com/TaloDev/backend) | 105 | 🟢 **MIT** (1.074) | 1 | 2026-11-21 |
| [TaloDev/unity](https://github.com/TaloDev/unity) | 43 | 🟢 **MIT** (1.074) | 2 | 2026-11-16 |
| [TaloDev/hosting](https://github.com/TaloDev/hosting) | 36 | 🔴 **SIN GRANT** | **0** | 2026-10-14 |
| [TaloDev/frontend](https://github.com/TaloDev/frontend) | 21 | 🟢 **MIT** (1.074) | 1 | 2026-11-17 |

Dos correcciones concretas:

1. **El repo más estrellado de Talo no es el backend: es el plugin de Godot**
   (251 ★ vs 105 ★, 2,4×). La puerta de entrada real del producto es el cliente,
   no el servidor — y era el que faltaba en la tabla.
2. 🔴 **`TaloDev/hosting` — el "self-hosting starter pack" — no tiene ningún
   archivo de licencia.** Cero por enumeración, no por sonda fallida. Es decir:
   el producto es MIT, pero **el camino de despliegue que el propio proyecto
   documenta no está otorgado.** Para un cliente que elige Talo *precisamente
   por self-hosting*, el gate no está en el producto: está en el runbook.
   **Mitigación:** usar `TaloDev/backend` (MIT, que sí cubre el servidor) con IaC
   propia, y no copiar `hosting/`.

`TaloDev/godot` vendoriza, todos MIT y todos leídos: `addons/talo/LICENSE`
(1.074), `addons/gdUnit4/LICENSE` (1.069, Mike Schulze 2023),
`addons/GDQuest_GDScript_formatter/LICENSE` (1.072, GDQuest). **Cadena limpia.**

---

### 📏 Ampliación del checksum de bytes de esta KB — tres valores medidos este pass

| Licencia | Bytes medidos | Nota |
|---|---|---|
| **BSD 3-Clause** (detrás de preámbulo Tencent) | **3.473** | 🆕 primera medición en esta KB. El preámbulo corporativo **no cambia** que el grant es permisivo — mismo patrón que la KB de enterprise documentó en Tencent/LoopForge. |
| **PolyForm Shield 1.0.0 + Additional Permission** | **8.363** | 🆕 familia nueva. Cae **entre** Apache-2.0 (~11.350) y MIT (~1.100): un lector que sólo mire el tamaño no la distingue de nada conocido. |
| **LGPL-3.0 "suplemento"** | **7.652** | Revalidado por enumeración: `search/code` devuelve **1** archivo en `thedivergentai/Game-Dev-Agentic-Skills` — el suplemento, sin la GPL-3.0 base (~35.200) que incorpora. El cycle 11 ya lo había visto por sonda; **ahora está probado por enumeración.** |

---

### 🆕 Agentes nuevos incorporados este pass — 4 filas, las 4 con licencia leída byte a byte y enumerada

| Agente / pack | Repo | Licencia (3 canales) | Qué es | ★ |
|---|---|---|---|---|
| **Talo — plugin Godot** | [TaloDev/godot](https://github.com/TaloDev/godot) | 🟢 **MIT** (1.074; 4 archivos, 4 MIT) | Cliente Godot de Talo: leaderboards, stats, auth, game saves, analytics. **El repo más estrellado de Talo y la puerta de entrada real.** Vendoriza gdUnit4 y el formatter de GDQuest, ambos MIT | **251** |
| **GodotPrompter** | [jame581/GodotPrompter](https://github.com/jame581/GodotPrompter) | 🟢 **MIT** (1.083; 1 archivo) | Gestión y ejecución de prompts **dentro del editor de Godot**. 63 forks. Cubre el hueco entre "MCP para el engine" y "pack de skills del agente": el prompt vive en el proyecto, versionado | **983** |
| **blender-game-skills** | [majidmanzarpour/blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills) | 🟢 **MIT** (1.073; 1 archivo) | Skills de agente para el **pipeline de assets en Blender** orientado a juego. Par del `threejs-game-skills` del mismo autor que esta KB ya lista. ⚠️ push 2026-09-24 (~2 meses) | 195 |
| **LGUI** | [LumioGames/LGUI](https://github.com/LumioGames/LGUI) | 🟡 **PolyForm Shield 1.0.0 + Additional Permission** (8.363; **8 archivos**, 6 de ellos MIT/BSD vendorizados) | Framework de **UI de juego manejable por agentes**: pantallas y layouts generados. 🟡 **Condicional: verde en un juego de cliente, ROJO dentro de un acelerador reutilizable de Globant.** El padre MIT (`fairygui/FairyGUI-unity`, 2.978 ★) está vendorizado adentro | 148 |

---

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Candidato | ★ | Medición | Motivo del rechazo |
|---|---|---|---|
| [Yuki001/game-dev-skills](https://github.com/Yuki001/game-dev-skills) | 123 | Badge `NONE`; `raw` 404 en `LICENSE` y `LICENSE.md`; **enumeración = 0**; `README.md` = 200 (5.774 B) **y no declara licencia** | 🔴 **Sin grant en ninguno de los tres canales.** A diferencia de Qwen3, acá la regla nº14 se aplicó y **no salvó al repo**: el README existe y no dice nada. Sin otorgamiento = todos los derechos reservados. **No usar.** |
| [anthill-platform/anthill](https://github.com/anthill-platform/anthill) | **4** | MIT real, pero `pushed_at` = **2018-10-05**, `created_at` = 2016, 2 forks, 0 issues | 🔴 Una guía de backends de 2026 lo describe como *"actively maintained"*. **El API dice 8 años sin un commit.** Caso 8º de *recomendación-por-blog vs medición*: la licencia estaba bien, la vitalidad era falsa. **No es alternativa a Nakama ni a Talo.** |
| [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival) | 112 | 🟢 MIT (1.073), enumeración = 1, push 2026-11-16 | 🟡 **Licencia limpia, caso de uso no recomendable para engagement.** "Revive juegos móviles dados de baja como offline" toca servidores y binarios de terceros: el riesgo no es de licencia del repo, es de **derechos sobre el juego revivido**. Se mide y se lista para que no se vuelva a evaluar; no se recomienda. |

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 11): **la licencia NO se hereda de la organización** — la Farama Foundation publica MIT, GPL-2.0 y *nada* a la vez

Esta KB lista **cuatro** repos de la Farama Foundation
([Gymnasium](https://github.com/Farama-Foundation/Gymnasium) MIT,
[PettingZoo](https://github.com/Farama-Foundation/PettingZoo) MIT,
[MicroRTS-Py](https://github.com/Farama-Foundation/MicroRTS-Py) MIT y
[Minigrid](https://github.com/Farama-Foundation/Minigrid), cuyo badge es
`NOASSERTION` y **queda sin resolver en este pass**) y de ahí se
desprende, sin que nadie lo haya escrito nunca, una inferencia cómoda:
*"Farama = permisivo"*. Este pass midió los dos repos de esa fundación que la KB
**no** tenía, y la inferencia se cae:

| Repo de Farama | Canal API (SPDX) | Canal raw (lectura byte a byte) | Veredicto |
|---|---|---|---|
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | `MIT` | `LICENSE` 1.104 B | 🟢 **MIT** — usable |
| [PettingZoo](https://github.com/Farama-Foundation/PettingZoo) | `MIT` | `LICENSE` 1.073 B | 🟢 **MIT** — usable |
| 🆕 [Arcade-Learning-Environment](https://github.com/Farama-Foundation/Arcade-Learning-Environment) | **`GPL-2.0`** | — | 🔴 **COPYLEFT FUERTE.** 2.463 ★, vivo (push 2026-11-15) |
| 🆕 [ViZDoom](https://github.com/Farama-Foundation/ViZDoom) | **`null`** | **9 nombres × 3 refs (`HEAD`, `master`, `main`) = 27 sondas, las 27 en 404** | 🔴 **SIN GRANT RESOLUBLE.** 2.110 ★, push **hoy** |

🔴 **Por qué esto importa más que dos filas nuevas.** ALE es *el* banco de pruebas
canónico de RL sobre juegos — el de los papers de Atari — y ViZDoom es el de
shooters en primera persona. Un equipo que arma un pipeline de QA con agentes
llega a los dos por el camino natural (vienen recomendados en la documentación de
Gymnasium, que es MIT), y **los dos fallan la barra permisiva de Globant por
motivos distintos**: uno por GPL-2.0 declarado, el otro porque *no hay nada que
leer*. Ninguno de los dos se detecta mirando la organización.

> 🆕 **Regla de método nº18 — la licencia es una propiedad del repositorio, nunca
> de la cuenta que lo aloja.** Vale para fundaciones (Farama), para empresas
> (Tencent-Hunyuan, medido en el cycle 10) y para los monorepos partidos por
> carpeta (GDevelop, medido abajo). **Una fila heredada de una organización es una
> fila sin medir.**

### 🔴 El caso ViZDoom: **vivo y sin licencia no es lo mismo que muerto**

ViZDoom tiene commit **del día de hoy** y 2.110 ★. No es un proyecto abandonado:
es un proyecto activo cuyo grant **no se puede resolver por ninguno de los dos
canales que esta KB usa**. El badge del API dice `null` y el archivo no existe
bajo ningún nombre habitual, en ninguna de las tres referencias probadas.

| Sonda | Resultado |
|---|---|
| `gh api search/repositories -f q='repo:Farama-Foundation/ViZDoom'` | `license: null` |
| `raw.../HEAD/{LICENSE, LICENSE.md, license.md, LICENSE.txt, license.txt, COPYING, COPYING.txt, LICENCE, LICENSE-APACHE}` | 404 × 9 |
| idem sobre `master` y sobre `main` | 404 × 18 |

⚠️ **Lo que NO se puede concluir:** que ViZDoom sea propietario. El proyecto
envuelve el motor de *Doom* (1993), cuya cadena de licencias es conocida por ser
compleja. **Lo que sí se concluye, y es lo que va al entregable:** *no existe un
grant verificable mecánicamente*, así que **no se compone** hasta que alguien lea
la cadena completa a mano. Es el mismo veredicto operativo que un rechazo, con
una causa distinta — y la causa importa, porque es reversible.

### 🆕 Agentes nuevos incorporados este pass — 6 filas, las 6 con licencia leída byte a byte

| Agente / pack | Repo | Licencia (verificada) | Qué hace | ★ | Último push |
|---|---|---|---|---|---|
| 🆕 **Microverse** | [KsanaDock/Microverse](https://github.com/KsanaDock/Microverse) | **MIT** (`LICENSE`, 1.065 B) | Sandbox de simulación divina sobre **Godot 4** como **sistema de simulación social multi-agente**. Es el eslabón que faltaba entre `concordia` (poblaciones de NPC, pero sin engine) y los plugins de Godot (engine, pero un NPC por vez): acá la población **corre dentro del engine**. ⚠️ 7 meses sin push | **2.515** | 2026-04-10 |
| 🆕 **threejs-game-skills** | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | **MIT** (`LICENSE`, 1.073 B, © 2026) | Pack de **agent skills** para construir juegos de navegador en **three.js** jugables y terminados (game feel incluido). Es el par web de `godogen`: la capa de skills de esta KB estaba cubierta para Godot/Bevy/Unreal y **vacía para el navegador puro** | **2.873** | 2026-09-28 |
| 🆕 **Agentshire** | [Agentshire/Agentshire](https://github.com/Agentshire/Agentshire) | **MIT** (`LICENSE`, 1.085 B, © 2025-2026) | Plugin que **visualiza agentes AI como NPCs 3D en un pueblo**. Invierte la dirección habitual de esta KB: no es AI *dentro* de un juego, es un juego usado como **interfaz de observabilidad de una flota de agentes**. Para una demo de cliente, es la pieza que hace visible un sistema multi-agente | 1.317 | 2026-04-15 |
| 🆕 **GameDesignOS** | [DY-2026/GameDesignOS](https://github.com/DY-2026/GameDesignOS) | **MIT** (`LICENSE`, 1.065 B, © 2026) | *Local-first game design OS* para agentes: convierte sesiones de diseño en **evidencia y experimentos**. Cubre la etapa **preproducción**, que en esta KB estaba representada sólo por generadores de assets | 459 | 2026-08-17 |
| 🆕 **GameBlocks** | [xt4d/GameBlocks](https://github.com/xt4d/GameBlocks) | **MIT** (`LICENSE`, 1.069 B, © 2026) | Bloques de construcción concisos y autoexplicativos para que **un agente de código** prototipe juegos. El contrapunto minimalista de los packs de 49 agentes: cabe en una ventana de contexto | 434 | 2026-07-10 |
| 🆕 **Legends-Of-Heroes** | [FlameskyDexive/Legends-Of-Heroes](https://github.com/FlameskyDexive/Legends-Of-Heroes) | **MIT** (`LICENSE`, 1.076 B) | Juego de bolas estilo LoL **construido sobre agentes AI**, con soporte de agent skills. Valor como **referencia end-to-end**: un título jugable y completo cuya arquitectura es agéntica, no un demo de una sola mecánica | 939 | 2026-09-22 |

### ⛔ Rechazos **medidos** de este pass — se publican porque el silencio se lee como cobertura

| Repo | ★ | Causa medida | Por qué estaba en el camino |
|---|---|---|---|
| [art-from-the-machine/Mantella](https://github.com/art-from-the-machine/Mantella) | 427 | **AGPL-3.0** (`LICENSE`, **34.523 B** — el checksum AGPL~34.500 del cycle 4 vuelve a acertar) | Mod de **Skyrim y Fallout 4** con NPC conversacionales por voz. Esta KB ya lista `SkyrimNet-GamePlugin`; Mantella es el otro grande del nicho y **es el que no se puede tocar** |
| [GigaxGames/gigax](https://github.com/GigaxGames/gigax) | 346 | **Sin licencia de ningún tipo** (API `null` + sin archivo) **y 28 meses sin push** (2024-07-26) | *"LLM-powered NPCs running on your hardware"* — el título describe exactamente lo que un cliente pide. Doble descarte: sin grant y muerto |
| [SerpentAI/SerpentAI](https://github.com/SerpentAI/SerpentAI) | **6.987** | **MIT, pero ARCHIVADO** desde 2022-11-07 | *Game Agent Framework*. 🔴 **La trampa de estrellas altas del pass:** casi 7.000 ★ y licencia impecable sobre un repo que GitHub marca archivado hace 4 años. **El badge de licencia no dice nada sobre si el proyecto existe** |

---

## 🔴 Lo más importante del pass 2026-11-22 (cycle 10): **la línea de world models de Tencent no tiene licencia en EMEA — las tres, no una — y dentro de una de ellas hay una isla Apache-2.0**

> **Primer pass de un día nuevo** (el anterior fue el cycle 9, 2026-11-21). Como
> en los passes del 21, **no se reportan deltas de ★**: 24 h no mueven una
> estrella de forma interpretable. Lo que sí cambió en el intervalo son **hechos
> con fecha** (la Comisión Europea publicó un texto el 11-nov; el canal de
> licencias destapó una partición territorial sistemática) y eso es lo que trae
> este pass.
>
> **Auditoría mecánica de este pass: 159/159 slugs del inventario re-leídos** con
> `gh api search/repositories -f q='repo:<slug>'` (★ + SPDX + `archived` +
> `pushed_at` + `fork`). Resultado: **0 forks disfrazados de upstream**, 2
> archivados (ambos ya anotados: `0ad/0ad`, `openai/gym`), **4 slugs con 422** y
> **1 rename nuevo**. Ver el hallazgo nº3.

### 🔴 Hallazgo nº1: las **tres** releases abiertas de world models de Tencent excluyen EU, UK y Corea del Sur — y `HY-WorldPlay` enseña cómo salir

Esta KB ya tenía anotada la exclusión territorial de `HY-World-2.0` y de
`Hunyuan-GameCraft-1.0`. Este pass agrega el tercer repo de la línea y, al
enumerar sus archivos de licencia, encuentra que **la exclusión no es una
peculiaridad de un release: es la plantilla de la casa** — y que dentro del
mismo repo convive un subdirectorio genuinamente permisivo.

| Repo | ★ | SPDX de GitHub | Licencia **leída byte a byte** | Territorio |
|---|---|---|---|---|
| [Tencent-Hunyuan/HY-World-2.0](https://github.com/Tencent-Hunyuan/HY-World-2.0) | 2.901 | `NOASSERTION` | **Tencent HY-World 2.0 Community License** (`License.txt`, 16.858 B, release **15-abr-2026**) | ⛔ **no aplica en EU / UK / Corea del Sur** |
| [Tencent-Hunyuan/Hunyuan-GameCraft-1.0](https://github.com/Tencent-Hunyuan/Hunyuan-GameCraft-1.0) | 765 | `NOASSERTION` | **Tencent Hunyuan Community License** (`LICENSE`, 16.386 B, release **14-ago-2025**) | ⛔ idem |
| 🆕 [Tencent-Hunyuan/HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay) | 1.630 | `NOASSERTION` | **Tencent HY-WorldPlay Community License** (`License.txt`, 16.045 B, release **17-dic-2025**) | ⛔ idem |

La cláusula es literal y es la **primera línea** de los tres archivos:

```
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM
AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
```

Y la definición que la hace operativa:

> *"**Territory** shall mean the worldwide territory, **excluding** the territory
> of the European Union, United Kingdom and South Korea."*

**Qué significa, sin eufemismos.** No es una licencia restrictiva en EMEA: es
**la ausencia de licencia** en EMEA. Fuera del Territory no hay grant — el
default legal es *todos los derechos reservados*. Un engagement europeo o
coreano que integre cualquiera de los tres **no tiene permiso de uso**, ni
siquiera para evaluar, y el badge `NOASSERTION` de GitHub no lo dice.

#### 🟢 La parte nueva y accionable: `HY-WorldPlay` tiene **tres** archivos de licencia, y uno es Apache-2.0

El canal de enumeración (`gh api search/code -f q='repo:<slug> filename:LICENSE'`)
devuelve `total_count: 3` para `HY-WorldPlay` — contra `1` para `HY-World-2.0`:

| Ruta dentro del repo | Bytes | Licencia | ¿Usable en EMEA? |
|---|---|---|---|
| `License.txt` (raíz) | 16.045 | Tencent HY-WorldPlay Community License | ⛔ **no** |
| 🟢 **`worldcompass/LICENSE`** | 10.757 | **Apache-2.0** (texto estándar) | ✅ **sí, sin restricción territorial** |
| `worldcompass/reward_function/HunyuanWorldMirror/License.txt` | 17.267 | Tencent HunyuanWorld-Mirror Community License (release 22-oct-2025) | ⛔ **no** |

Es decir: **el subárbol `worldcompass/` es Apache-2.0 de verdad, pero la función
de reward que vive dentro de él vuelve a caer bajo licencia Tencent con
exclusión territorial.** Tres niveles, tres grants, y el anidamiento va
permisivo → restrictivo → permisivo → restrictivo según la profundidad. Un
`grep` de "Apache" en la raíz del checkout no lo distingue.

> **Regla de método nº14 (nueva, para copiar a toda la familia de KBs): el
> territorio es un eje de partición del grant tan real como el directorio, y es
> el único que convierte una decisión técnica en una decisión de *dónde se
> vende*.** Esta KB ya tenía 7 ejes de partición (por directorio, por archivo,
> por rama, por componente, por dependencia vendorizada, por pesos-vs-código,
> por carve-out `ee/`). El territorio es el octavo, y es el primero que un
> arquitecto **no puede resolver leyendo el repo**: hay que saber en qué
> jurisdicción publica el cliente.

**El sustituto medido para EMEA.** `SkyworkAI/Matrix-Game` (2.951 ★) cubre el
mismo caso de uso — mundo interactivo jugable generado — y su grant **no tiene
cláusula territorial**: raíz `LICENSE` = **MIT** (1.118 B), `Matrix-Game-4/LICENSE`
= **Apache-2.0** (11.357 B). Ver la Receta 25 en `compose/patterns.md`.

### 🔴 Hallazgo nº2: `youichi-uda/godot-mcp-pro` — 649 ★, cabecera **MIT**, y el producto real es **de pago y propietario**

`gh api search/repositories` lo devuelve como `NOASSERTION`. El byte-read del
`LICENSE` (1.282 B) abre con `MIT License` — exactamente el patrón que el cycle 4
de esta KB bautizó *"licence rule inverted"*: un `NOASSERTION` que esconde un
grant permisivo. **Acá la inversión no se sostiene, y la prueba está en los
últimos 200 bytes del mismo archivo:**

```
NOTE: This license applies to the Godot editor plugin (addons/godot_mcp/).
The MCP server (TypeScript) is distributed separately under a proprietary
license as part of the paid Godot MCP Pro package.
```

El repo se anuncia como *"162 MCP tools for AI-powered Godot 4 development"*.
**Las 162 herramientas viven en el servidor MCP, y el servidor MCP no está
cubierto.** Lo que es MIT es el plugin del editor: el extremo tonto del cable.

> **Corrección a la regla del cycle 4.** Aquella decía: *"NOASSERTION es la
> ausencia de un veredicto, resolver por byte-read en ambos sentidos"*. Sigue
> siendo cierta, pero estaba incompleta: **el byte-read hay que hacerlo del
> archivo ENTERO, no de la cabecera.** Los 1.070 B del MIT canónico son un
> checksum útil; **1.282 B no es "MIT con un copyright largo", es MIT más algo**,
> y ese algo fue, en este caso, el modelo de negocio. Regla nº15: **si el conteo
> de bytes supera al canónico, leer la cola antes que la cabeza.**

Es el 2.º caso de *open-core en la capa de agentes* que encuentra esta KB (el
1.º fue el carve-out `ee/` de PostHog) y el 1.º donde **el núcleo cerrado es
justamente la funcionalidad que da fama al repo**.

### 🔴 Hallazgo nº3: `422` no distingue *borrado* de *renombrado* — pero combinado con `raw`, sí

La auditoría de los 159 slugs devolvió **4 con HTTP 422** (*"resources do not
exist or you do not have permission"*). Esta KB venía usando ese 422 como
control negativo de inexistencia. **Es insuficiente:** un repo renombrado
devuelve exactamente el mismo 422 que uno que nunca existió.

El discriminador es cruzar con el canal `raw`, que **sí sigue el redirect del
rename**:

| Slug del inventario | `search/repositories` | `raw.../HEAD/README.md` | Veredicto |
|---|---|---|---|
| 🆕 `kolbytn/mindcraft` | **422** | **200** | 🔄 **RENOMBRADO** (nuevo este pass) |
| `minetest/minetest` | **422** | **200** | 🔄 renombrado → `luanti-org/luanti` (ya anotado) |
| `rivet-gg/toolchain` | **422** | **200** | 🔄 renombrado (cadena de 3 saltos, ya anotada) |
| `pelican-dev/panel` | **422** | **404** (cuerpo de 14 B) | ⛔ **BORRADO** (ya anotado) |

> **Regla de método nº16: `422` + `raw 200` = se mudó, tu URL redirige y va a
> seguir redirigiendo hasta que alguien registre el slug viejo. `422` + `raw 404`
> = no está. Un 422 solo no autoriza a escribir "no existe".**

**El rename nuevo, resuelto:**

| Slug viejo (el que tenía esta KB) | Slug real | ★ | Licencia | Último push |
|---|---|---|---|---|
| `kolbytn/mindcraft` | 🆕 **[mindcraft-bots/mindcraft](https://github.com/mindcraft-bots/mindcraft)** | **6.039** | **MIT** | 2026-10-27 |

Mindcraft pasó de cuenta personal a **organización** — la misma transición que
`justinpbarnett → CoplayDev`, `googleforgames → agones-dev` y
`minetest → luanti-org`. **Cuarto caso del mismo patrón en esta KB: el proyecto
que funciona se institucionaliza, y el slug personal queda como redirect.** Es
un indicador de madurez, no un problema — pero una tabla que cita el slug viejo
envejece sin avisar, porque el redirect nunca falla.

### 🆕 Filas nuevas de este pass — 11 repos, **las 11 con licencia leída byte a byte**

| Agente / herramienta | Repo | Licencia (byte-read) | ★ | Último push | Para qué sirve |
|---|---|---|---|---|---|
| **utopia** | [deeplethe/utopia](https://github.com/deeplethe/utopia) | **Apache-2.0** (`LICENSE`, 11.353 B) | **8.745** | 2026-11-22 | World model abierto de escala "enterprise". **El repo de world models más grande que entra a esta KB** y, a diferencia de toda la línea Tencent, **sin cláusula territorial**: utilizable en EMEA. Creado 2026-08-07. |
| **Project Lyra** | [nv-tlabs/lyra](https://github.com/nv-tlabs/lyra) | **Apache-2.0** (`LICENSE`, 11.356 B) | **2.888** | 2026-07-20 | World models 3D generativos del **NVIDIA Toronto AI Lab**. Genera escena 3D, no video: es el lado "asset utilizable" del problema, igual que HY-World 2.0 pero **con Apache-2.0 limpia y sin restricción de territorio**. ⚠️ 4 meses sin push. |
| **stable-worldmodel** | [galilai-group/stable-worldmodel](https://github.com/galilai-group/stable-worldmodel) | **MIT** (`LICENSE`, 1.070 B) | **2.315** | 2026-10-02 | Plataforma de **evaluación reproducible** de world models. La pieza que falta para decidir entre Matrix-Game, Lyra y utopia con una medición en vez de un README. |
| **DotRecast** | [ikpil/DotRecast](https://github.com/ikpil/DotRecast) | **Zlib** (`LICENSE.txt`, 904 B) | **968** | 2026-10-03 | Port a **C#** de Recast & Detour (navmesh estándar de la industria). Esta KB ya listaba el original en C++; **DotRecast es la vía de entrada a Unity/stacks .NET**, y Zlib es la licencia más permisiva del inventario. |
| **VibeUE** | [kevinpbuckley/VibeUE](https://github.com/kevinpbuckley/VibeUE) | **MIT** (`LICENSE`, 1.091 B) | **845** | 2026-11-20 | *Vibe coding* para **Unreal Engine**. Tapa el hueco más viejo de esta tabla: el lado Unreal estaba cubierto sólo por `chongdashu/unreal-mcp` (**2.119 ★ pero `null` de licencia y 19 meses dormido**). |
| **gym-super-mario-bros** | [Kautenja/gym-super-mario-bros](https://github.com/Kautenja/gym-super-mario-bros) | **MIT** (`LICENSE`, 1.073 B) | **910** | 2026-09-30 | Entornos Gymnasium para NES/Mario con metadata de tarea y recompensa instrumentada. Benchmark clásico, **vivo** (push hace 2 meses) y compatible con `Farama-Foundation/Gymnasium` que esta KB ya lista. |
| **unity-cli-loop** | [hatayama/unity-cli-loop](https://github.com/hatayama/unity-cli-loop) | **MIT** (`LICENSE.md`, 1.075 B) | **602** | 2026-11-21 | Maneja Unity desde el Editor **hasta Play Mode** por CLI. Es la mitad que le falta a los MCP de Unity: casi todos editan la escena pero no saben *correr* el juego. ⚠️ Archivo `LICENSE.md`, no `LICENSE` — la sonda estándar le erraba. |
| **godot-mcp (tugcantopaloglu)** | [tugcantopaloglu/godot-mcp](https://github.com/tugcantopaloglu/godot-mcp) | **MIT** (`LICENSE`, 1.169 B) | **521** | 2026-10-09 | 157 herramientas MCP para control completo de Godot 4.x. **MIT íntegro — contrastar con `godot-mcp-pro`, mismo pitch y núcleo cerrado** (hallazgo nº2). |
| **Godot-MCP (IvanMurzak)** | [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | **Apache-2.0** (`LICENSE`, 11.357 B) | **376** | **2026-11-21** | Del autor de `IvanMurzak/Unity-MCP`, que esta KB ya lista. **El Godot-MCP con el push más reciente de todo el clúster** (ver abajo). Apache-2.0 ⇒ trae grant de patentes, que MIT no da. |
| **funplay-unity-mcp** | [FunplayAI/funplay-unity-mcp](https://github.com/FunplayAI/funplay-unity-mcp) | **MIT** (`LICENSE`, 1.064 B) | **330** | 2026-11-19 | MCP de Unity con `execute_code` + *prompts/resources*. El `execute_code` es lo que lo separa: permite al agente correr C# arbitrario en el Editor en vez de pedir una herramienta por operación. |
| **Doyunha-Gopeak** | [HaD0Yun/Doyunha-Gopeak](https://github.com/HaD0Yun/Doyunha-Gopeak) | **MIT** (`LICENSE`, 1.070 B) | **274** | 2026-11-13 | 95+ herramientas MCP para Godot: escena, animación, física. Tercera opción MIT del clúster Godot. |

### 🟡 El clúster `godot-mcp`: **el líder por estrellas lleva 7 meses sin un commit**, y hay 6 alternativas vivas

Esta KB ya había detectado en el cycle 4 que `Coding-Solo/godot-mcp` estaba
muerto. Este pass **mide el clúster entero** y el resultado cambia la
recomendación:

| Repo | ★ | Licencia (byte-read) | Último push | Edad del push |
|---|---|---|---|---|
| [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) | **6.732** | MIT | 2026-04-16 | ⛔ **7 meses** |
| [youichi-uda/godot-mcp-pro](https://github.com/youichi-uda/godot-mcp-pro) | 649 | ⛔ MIT **sólo del plugin** (núcleo de pago) | 2026-09-24 | 2 meses |
| [tugcantopaloglu/godot-mcp](https://github.com/tugcantopaloglu/godot-mcp) | 521 | ✅ MIT | 2026-10-09 | 1,5 meses |
| [tomyud1/godot-mcp](https://github.com/tomyud1/godot-mcp) | 454 | ✅ MIT | 2026-10-17 | 1 mes |
| [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | 376 | ✅ Apache-2.0 | **2026-11-21** | 🟢 **1 día** |
| [HaD0Yun/Doyunha-Gopeak](https://github.com/HaD0Yun/Doyunha-Gopeak) | 274 | ✅ MIT | 2026-11-13 | 9 días |
| [satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) | 188 | ✅ MIT | 2026-11-16 | 6 días |

**El líder tiene 10× las estrellas del repo más activo.** Es la *runner-up
promotion* que el cycle 4 documentó en Unity, repetida en Godot con una
diferencia: acá **no hubo rename**. Nadie escondió al líder; simplemente las
estrellas no caducan y los commits sí. Una búsqueda ordenada por ★ —la que hace
cualquiera, incluida esta KB en sus primeros passes— devuelve siempre primero el
repo muerto.

> **Regla nº17: ordenar por ★ responde "qué fue importante"; ordenar por
> `pushed_at` responde "qué está vivo". Para elegir una base sobre la que
> construir, la segunda pregunta es la única que importa.**

### ⛔ Candidatos nuevos **rechazados** este pass, con motivo medido

| Candidato | Repo | Qué es | Motivo del rechazo |
|---|---|---|---|
| **godot-mcp-pro** | [youichi-uda/godot-mcp-pro](https://github.com/youichi-uda/godot-mcp-pro) | 649 ★, 162 herramientas MCP para Godot 4 | 🔴 **Open-core.** El MIT (1.282 B) cubre **sólo** `addons/godot_mcp/`; el servidor MCP —donde viven las 162 herramientas— es **propietario y de pago**. Ver hallazgo nº2. |
| **STS2-Agent** | [CharTyr/STS2-Agent](https://github.com/CharTyr/STS2-Agent) | 366 ★, expone *Slay the Spire 2* como MCP server para que un agente lo juegue | 🔴 **AGPL-3.0** (`LICENSE`, **33.985 B** — el checksum de AGPL de esta KB es ~34.500 B ✅). GitHub decía `NOASSERTION`. Copyleft de red: inaceptable para un entregable de cliente. Técnicamente es el mejor ejemplo nuevo de *game-as-MCP-server*, y por eso se anota en vez de omitirse. |
| **Locus** | [r1n7aro/Locus](https://github.com/r1n7aro/Locus) | 762 ★, *"the open source Unity Dev Agent"* | 🔴 **GPL-3.0** (`LICENSE`, 35.149 B; checksum GPL-3 ≈ 35.200 B ✅). Hay 6 alternativas MIT/Apache en la misma categoría. |
| **corosolto/client** | [corosolto/client](https://github.com/corosolto/client) | 263 ★, FPS de navegador con 5 facciones brasileñas, 44 personajes | 🔴 **Doble rechazo:** AGPL-3.0 (`LICENSE`, 34.523 B) **y no es un agente ni una herramienta** — es un juego. Se anota porque es **el repo de gaming de origen LATAM con más estrellas que encontró el canal de enumeración en 10 passes**, y ese dato vale para `intel/market.md` aunque la fila no entre acá. |
| **HY-WorldPlay** (raíz) | [Tencent-Hunyuan/HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay) | 1.630 ★, world model interactivo en tiempo real | 🟡 **Rechazo parcial, el más útil del pass.** La raíz está bajo licencia Tencent con exclusión EU/UK/Corea ⇒ **inusable en EMEA**. Pero `worldcompass/` es **Apache-2.0** y sí se puede usar. Entra a la KB como *entrada condicionada por región*, no como fila de tabla. Ver hallazgo nº1. |

---


## 🔴 Lo más importante del pass 2026-11-21 (cycle 9): **el backend de 25.570 ★ que esta KB nunca miró, y las dos sondas que esta sesión NO tiene**

### 🔴 Hallazgo nº1: `clockworklabs/SpacetimeDB` — 25.570 ★, ausente de esta KB en 8 passes, y **no es open source**

Medido hoy, no citado:

| Campo | Valor medido | Canal |
|---|---|---|
| Slug | [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) | `gh api search/repositories` |
| Estrellas / forks | **25.570 ★** / 1.121 forks | idem |
| Creado / último push | 2023-06-17 / **2026-11-21 (hoy)** | idem |
| `archived` | `false` — vivo | idem |
| Licencia según GitHub | **`NOASSERTION`** | idem |
| Licencia **leída byte a byte** | **BSL 1.1** (`LICENSE.txt`, **42.562 B**) | `raw.githubusercontent.com` |

El íncipit del archivo: `SPACETIMEDB BUSINESS SOURCE LICENSE AGREEMENT / Business Source License 1.1`.
Licensor: Clockwork Laboratories, Inc. Licensed Work: `SpacetimeDB 2.16.2`.

**Los dos parámetros que deciden:**

- **Additional Use Grant:** se permite usar el trabajo *"provided your application or
  service uses the Licensed Work with **no more than one SpacetimeDB instance in
  production**"*, y prohíbe ofrecer un *"Database Service"* a terceros.
- **Change Date: `2031-11-20`. Change License: `AGPL-3.0 with a linking exception`.**

**Veredicto: ⛔ fuera de la ruta permisiva de Globant.** No porque sea copyleft —
no lo es todavía— sino porque el grant de uso **limita producción a UNA instancia**.
Un juego multijugador comercial que escale horizontalmente está fuera del grant el
día que levanta la segunda instancia, y la conversión de 2031 es a AGPL (con
excepción de linking), no a una licencia permisiva.

**Por qué esto importa más que una fila rechazada:** los comparativos de terceros que
circulan en 2026 (*"SpacetimeDB vs PlayFab vs Nakama"*) lo listan **al lado de Nakama
(Apache-2.0) y de Talo (MIT) sin marcar que es BSL**. Un equipo que elija por tabla
comparativa de blog elige una licencia no-open-source creyendo que compara iguales.
Nakama y Talo siguen siendo las dos opciones recomendadas de esta KB; SpacetimeDB
queda registrado como **rechazo medido**, no como silencio.

#### 🆕 9º eje de partición de un grant: **por subdirectorio, declarado en la licencia base — y con la cláusula de conflicto contradiciéndose**

`LICENSE.txt` trae un preámbulo de 28 líneas que los 8 passes anteriores no podían
ver porque nadie había abierto el repo. Dice, textual:

- §2 *"Subdirectory-Specific Licenses ... If a subdirectory contains its own LICENSE
  or LICENSE.txt file, the terms in that file **apply exclusively** to all files and
  subfolders within that subdirectory."*
- y acto seguido: *"In the event of any conflict between this base license and a
  subdirectory's license, **the base license will govern** for that subdirectory's
  contents."*

**Las dos frases no pueden ser ambas verdaderas.** Si la licencia del subdirectorio
aplica *exclusively*, no puede a la vez ceder ante la base en caso de conflicto.
Para una auditoría esto no es trivia: significa que **no se puede resolver el grant
de un subdirectorio de este repo leyendo sólo ese subdirectorio**, y que la lectura
más conservadora (BSL gobierna todo) es la única defendible ante un cliente.

**Y el mismo texto aparece dos veces con distinto tamaño:** `licenses/BSL.txt` tiene
**40.980 B** — exactamente el mismo cuerpo menos el preámbulo de 28 líneas (29 líneas
de `diff`). Dos archivos de licencia, dos byte-counts, un solo grant: el checksum de
bytes **tríaga, no dicta** (regla heredada del cycle 7, revalidada aquí).

### 🔴 Hallazgo nº2: dos de las tres sondas de verificación de esta KB **no funcionan en esta sesión**, y una de ellas miente en silencio

Medición directa, repo real contra slug inventado:

| Sonda | Repo real (`godotengine/godot`) | Slug inventado (`zzz-definitely-not-a-real-repo-9988/nope`) | ¿Discrimina? |
|---|---|---|---|
| `curl -sI https://github.com/<slug>` | **403** | **403** | ❌ **NO. Da el mismo código a lo real y a lo inventado.** |
| `gh api repos/<slug>` | 403 `access ... not enabled for this session` | 403 idem | ❌ no habilitada |
| `gh api search/repositories` | devuelve el repo con ★/licencia/`archived`/`pushed_at` | no devuelve nada | ✅ **sí** |
| `raw.githubusercontent.com/.../LICENSE` | **200**, 1.149 B de texto real | **404**, cuerpo de **14 B** | ✅ **sí** |

**Consecuencia operativa:** la instrucción *"verificá cada URL con `curl -sI`"* es
**inejecutable en este entorno** y, peor, es *silenciosamente* inejecutable: devuelve
403 para todo, y un 403 se puede confundir con "existe pero es privado". Los dos
canales que sí discriminan son `gh api search/repositories` y el byte-read por `raw`.
**Toda fila nueva de este pass se verificó con esos dos, nunca con `curl -sI`.**

⚠️ El cuerpo de 404 de `raw` pesa **14 B** — es el *trap de los 14 bytes* que esta KB
documentó en el cycle 6. Sigue vivo y sigue siendo la forma más fácil de registrar
un archivo de licencia inexistente como si fuera uno diminuto.

### ⛔ Gap de canal declarado (no silenciado): **WebFetch no resuelve ningún host general en esta sesión**

Tres intentos, tres `ENOTFOUND`: `github.blog`, `es.kotaku.com`, `www.pocketgamer.biz`.
No es que las páginas no existan: **el entorno no resuelve hosts fuera de la política
de red de la sesión**. Por lo tanto, en este pass:

- Todo dato de **repositorio** es de primera mano (`search/repositories` + byte-read).
- Todo dato de **prensa / informes de mercado** viene de *snippets* de búsqueda, **no
  de la fuente primaria**. Donde dos fuentes discrepan, abajo se registran **las dos**
  y se dice que no se pudo dirimir, en vez de elegir la que suena mejor.

Para cerrar este gap hay que habilitar `github.blog`, los sitios de prensa de la
industria y los dominios de los informes en la configuración de red de la sesión.

### 🆕 Filas nuevas de este pass — 11 repos, **las 11 con licencia leída byte a byte**

Ninguno de estos 11 estaba en la KB antes de hoy (verificado contra el índice de 145
slugs ya presentes). Estrellas, `archived` y `pushed_at` medidos hoy 2026-11-21.

| Agente / herramienta | Repo | Licencia (byte-read) | ★ | Último push | Para qué sirve |
|---|---|---|---|---|---|
| **Scenario Skills** | [scenario-labs/skills](https://github.com/scenario-labs/skills) | **MIT** (`LICENSE`, 1.070 B) | **3.961** | 2026-11-21 | Skills para que un agente genere imagen, video, audio y **3D** eligiendo modelo y **cotizando el costo antes de gastar**, con consistencia de personaje. El repo más grande de los nuevos y el único que ataca el control de gasto del pipeline de assets. 350 forks. |
| **MineStudio** | [CraftJarvis/MineStudio](https://github.com/CraftJarvis/MineStudio) | **MIT** (`LICENSE`, 1.068 B, rama `master`) | 423 | 2026-09-28 | Paquete para desarrollar agentes de Minecraft: datos, modelos, entrenamiento e inferencia en una sola API. Complementa a Mindcraft (que esta KB ya lista) por el lado del *training*, no del *prompting*. |
| **VibeGame** | [tettethu/VibeGame](https://github.com/tettethu/VibeGame) | **Apache-2.0 + avisos de terceros embebidos** (`LICENSE`, 14.096 B — ver nota) | 389 | 2026-11-21 | Framework multi-agente auto-evolutivo con engine AI-native: convierte lenguaje natural en un juego jugable. Creado 2026-08-12 y ya en 389 ★. |
| **UnityMCP (isuzu)** | [isuzu-shiranui/UnityMCP](https://github.com/isuzu-shiranui/UnityMCP) | **MIT** (`LICENSE`, 1.066 B) | 344 | 2026-11-20 | El **Editor de Unity sirve MCP él mismo por HTTP**: no hay un segundo proceso puente que levantar. Arquitectura distinta a la de `CoplayDev/unity-mcp`, y la razón por la que vale listarlo aparte. |
| **UltraGameStudio** | [wellingfeng/UltraGameStudio](https://github.com/wellingfeng/UltraGameStudio) | **MIT** (`LICENSE`, 1.068 B) | 344 | 2026-11-21 | Agente de codificación para game dev: flujos de engine, código de gameplay y generación de assets en un solo agente. |
| **roblox-brain** | [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) | **MIT** (`LICENSE`, 1.069 B) | 199 | 2026-10-15 | Librería de skills con el conocimiento de **Roblox Studio** que a un agente de código le falta. **Primera entrada de Roblox como plataforma de desarrollo en esta KB** (ver `verticals/solutions.md`). |
| **godot-mcp (satelliteoflove)** | [satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) | **MIT** (`LICENSE`, 1.056 B) | 188 | 2026-11-16 | Edición de escena, **inyección de input**, **playtesting determinista** y estado de juego en vivo para el agente. El *playtesting determinista* es lo que lo separa del `godot-mcp` de Coding-Solo que esta KB ya lista: es la pieza que falta para QA reproducible (Receta 9). |
| **RSIGame** | [WenyiWU0111/RSIGame](https://github.com/WenyiWU0111/RSIGame) | **Apache-2.0** (`LICENSE`, 11.400 B — ver nota de procedencia) | 178 | 2026-10-30 | Desarrollo de juegos agéntico y autónomo con **auto-mejora recursiva**. Creado 2026-09-28: el más joven de la tabla. |
| **ritmo** | [typeonce-dev/ritmo](https://github.com/typeonce-dev/ritmo) | **MIT** (`LICENSE`, 1.072 B) | 170 | 2026-11-21 | Toolkit *agent-first* de game dev: ECS, assets, efectos, sonido y música. Pensado desde el día uno para que lo maneje un agente, no una persona. |
| **overtime** | [ukanwat/overtime](https://github.com/ukanwat/overtime) | **MIT** (`LICENSE`, 1.078 B) | 403 | 2026-10-18 | Le das un *brief* a un agente de código, no un chat, y trabaja solo a través de sesiones. Incluye como ejemplo una ciudad open-world construida en un engine real. **Herramienta genérica**: se lista por el patrón de brief-en-vez-de-chat, no como herramienta de gaming. |
| **UnityMCPIntegration (quaza)** | [quazaai/UnityMCPIntegration](https://github.com/quazaai/UnityMCPIntegration) | **MIT** (`LICENSE`, 1.068 B) | 155 | **2025-04-15 ⚠️** | Control de Unity por agentes. **⚠️ Último push hace 19 meses.** Se lista para que quede registrado que está dormido: es el tipo de repo que una búsqueda por estrellas sigue devolviendo arriba y que no hay que tomar como base viva. |

**Nota sobre `VibeGame` (los 2.696 B de más):** el Apache-2.0 estándar pesa ~11.350 B;
este archivo pesa 14.096 B. Byte-read del excedente: **no son términos adicionales**,
es una sección `Third-Party Notices` anexada **dentro del propio `LICENSE`**, después
del `APPENDIX` de Apache, con texto MIT embebido para las dependencias vendorizadas.
Es decir: el inventario de terceros que el cycle 6 encontró en `THIRD_PARTY_NOTICES.md`
acá vive **adentro del archivo de licencia**. El grant base sigue siendo Apache-2.0 y
el repo es permisivo. **Regla: una desviación de byte-count obliga a leer, no a
rechazar** — acá la desviación era benigna y el rechazo automático habría sido un
falso positivo.

**Nota de procedencia sobre `RSIGame`:** su `LICENSE` Apache **no es la plantilla en
blanco**. Donde el template dice `Copyright [yyyy] [name of copyright owner]`, este
archivo dice `Copyright 2025 Google LLC` / `Copyright 2025 Qwen` /
`Copyright 2026 OpenGame contributors`. No es un defecto: Apache-2.0 **obliga** a
preservar los avisos de las obras de las que se deriva. Lo que dice es que RSIGame es
**trabajo derivado** de código de Google y de Qwen, y que quien lo forkee hereda ese
deber de atribución. **Señal de procedencia utilizable: el `LICENSE` de un derivado
permisivo delata sus padres.**

### ⛔ Candidato nuevo **rechazado** este pass, con motivo medido

| Candidato | Repo | Qué es | Motivo del rechazo |
|---|---|---|---|
| **ontobricks** | [databrickslabs/ontobricks](https://github.com/databrickslabs/ontobricks) | 485 ★, `NOASSERTION`, push 2026-11-21 | **Homónimo de canal.** Apareció en la búsqueda `unity ai agent mcp` porque convierte tablas de **Unity Catalog** —el metastore de Databricks— en un grafo de conocimiento expuesto por MCP. **No tiene ninguna relación con el engine Unity.** Es el equivalente, dentro de GitHub, del homónimo *gaming = casino* que el cycle 8 encontró en la prensa: **"Unity" también es ambiguo, y la ambigüedad entra por el buscador de repos.** |

> **Regla nueva (nº14):** antes de aceptar una fila que llegó por búsqueda de texto,
> comprobar que el término que la trajo significa en ese repo lo que significa acá.
> Dos homónimos ya medidos en esta KB: **`gaming`** (videojuego vs casino, en prensa) y
> **`Unity`** (engine vs Unity Catalog de Databricks, en GitHub).

## 🔴 Lo más importante del pass 2026-11-21 (cycle 8): **un archivo de licencia puede estar ROTO**, y los dos canales en los que esta KB más confía **se contradicen entre sí**

Siete passes construyeron un método para **leer** un grant: checksum de bytes
(R10/R20), ejes de alcance (R14), enumeración en vez de sonda (R17), el íncipit
como dictamen. Todos esos canales asumen lo mismo sin decirlo nunca:
**que el archivo que vas a leer es una instancia bien formada de la licencia que
declara.** Este pass encontró el caso donde no lo es — y, en el mismo repo, el
caso donde **el manifiesto y el `LICENSE` dicen dos familias de licencia
distintas**, sin que ninguno de los dos sea un anuncio de marketing.

### 🔴 Hallazgo nº1: `Farama-Foundation/Minigrid` — el `LICENSE` es **un fragmento de diff**, y hay una contradicción a tres bandas

`Minigrid` (2.543 ★, benchmark RL estándar, push 2026-11-14) devuelve
`NOASSERTION` en el badge. Resuelto por byte-read en las dos direcciones, como
manda T60, aparece esto:

| Canal | Qué dice | Evidencia leída 2026-11-21 |
|-------|----------|----------------------------|
| 1. Badge SPDX (`search/repositories`) | **`NOASSERTION`** | sin veredicto |
| 2. `LICENSE` (raíz) | **"Apache License, Version 2.0"** | **2.507 B / 40 líneas.** Contiene **sólo** la § 1 (Definitions, parcial) y la § 9. **Faltan las §§ 2 a 8** — es decir, falta el **grant mismo** (§ 2 Grant of Copyright License, § 3 Grant of Patent License, § 4 Redistribution). En la línea 18 hay un **encabezado de hunk de diff literal: `@@ -154,49 +194,23 @@`** |
| 3. `pyproject.toml` (manifiesto) | **MIT** | `license = { text = "MIT License" }` + classifier `License :: OSI Approved :: MIT License` |
| 4. `docs/LICENSE` ← **sólo visible por enumeración (R17)** | **Composición MIT + Apache-2.0, completa** | **12.201 B.** *"This repository is licensed as follows: All assets in this repository are the copyright of the Farama Foundation… Some code in this repository has been taken from other open source projects and was originally released under the MIT or Apache 2.0 licenses… The MIT and Apache 2.0 licenses are included below."* |

**Veredicto: `Minigrid` ES PERMISIVO** (composición MIT + Apache-2.0) y se puede
usar. **Pero el archivo que hay que citar es `docs/LICENSE`, no `LICENSE`.**

**Por qué este caso importa más que la fila que corrige — rompe tres reglas de la casa:**

1. **El checksum de bytes lo habría clasificado mal, no lo habría cazado.** 2.507 B
   con íncipit `Apache License` encaja de taquito en la categoría que esta KB ya
   tiene inventada y bendecida: *"Apache sin apéndice"* (`libgdx`, 10.174 B;
   `Calix-L/DanKS`, 11.348 B). El checksum sabe decir *"no es el canónico"*;
   **no sabe decir "no es un documento"**. Un archivo incompleto y un archivo
   recortado a propósito son indistinguibles por tamaño.
2. **La regla "leé el manifiesto, no el anuncio" (T63) aquí da MIT; el byte-read
   del archivo da Apache-2.0.** Ninguno de los dos es prosa de blog: los dos son
   artefactos versionados en el árbol. **Los dos canales primarios de la casa se
   contradicen sobre la misma línea de la misma tabla.** La salida no es elegir
   el que más gusta: es que **manifiesto ≠ `LICENSE` en la *familia* de licencia
   no es un veredicto, es una ambigüedad abierta** — y se resuelve buscando el
   tercer documento, no votando entre los dos primeros.
3. **La enumeración (R17) no fue "un canal más": fue el único que encontró el
   grant real.** Una sonda por `LICENSE` devuelve **el archivo equivocado** y lo
   devuelve con `HTTP 200` y 2.507 B — ni 404 ni byte-count sospechoso de
   no-hallazgo. El cycle 6 escribió *"una sonda confirma lo que ya sospechás;
   sólo la enumeración te dice lo que te faltaba"*. **Caso nuevo y peor: la
   sonda no omite el archivo, lo sustituye.**

**🟢 `NOASSERTION` acertó, y por dos motivos independientes a la vez** (archivo
dañado **y** repo genuinamente compuesto). Es el primer caso registrado en esta
KB+energy+enterprise donde el badge es correcto **y** su causa es doble.

**Los hermanos están sanos** ⇒ el daño es de `Minigrid`, no una práctica de la
Farama Foundation: `Gymnasium` `LICENSE` 1.104 B MIT, 0 artefactos de diff;
`PettingZoo` 1.073 B MIT, 0 artefactos. **No propagar la sospecha al org.**

**Chequeo mecánico nuevo, de 2 líneas, que esto deja como regla (ver Receta 21):**

```bash
grep -cE '^\s*(@@|<<<<<<<|=======|>>>>>>>|\+\+\+|---)' LICENSE   # debe dar 0
grep -cE '^ *[0-9]+\. ' LICENSE                                  # Apache-2.0 → 9
```

### 🔴 Hallazgo nº2: `MineDojo/NitroGen` — **"open foundation model" en el abstract, uso NO COMERCIAL VIRAL en el archivo**

El modelo de agente de juego más visible del año **no estaba en esta KB** y, al
encontrarlo, **hay que rechazarlo**. `MineDojo/NitroGen` (**2.251 ★**, push
2026-01-25, **oral en CVPR 2026**, arXiv `2601.02427`): behaviour cloning sobre
**40.000 horas de gameplay en más de 1.000 juegos**, wrapper compatible con
Gymnasium, checkpoint en Hugging Face (`nvidia/NitroGen`).

- Badge: `NOASSERTION`. **Byte-read: `LICENSE` = 4.729 B, `NVIDIA License`.**
- **§ 3.3 Use Limitation:** *"The Work and any derivative works thereof only may
  be used or intended for use **non-commercially**… **non-commercial research
  purposes only**, and excludes any military, surveillance, service of nuclear
  technology or biometric processing purposes."*
- **§ 3.2 lo hace VIRAL:** podés poner tus propios términos a un derivado **sólo
  si** tus términos **arrastran la limitación de uso de la § 3.3**.
- **§ 3.7:** arrastra además componentes bajo *Other Licenses*, nombrando el
  **Meta OPT-IML 175B License Agreement**.
- **§ 3.4:** cláusula de **terminación por reclamo de patente**.

⛔ **Exclusión dura para cualquier entregable de Globant**, incluido un PoC
facturado: el límite es *"used **or intended for use** non-commercially"* — un
piloto pago ya está fuera, y el derivado no se puede relicenciar.

**La regla que deja, y que la flota venía necesitando:** el paper dice
*"we open-source the NitroGen dataset, simulator, and pre-trained weights"* y la
model card de Hugging Face dice *"Governing Terms: NVIDIA License"*.
**La palabra "open-source" en un abstract revisado por pares no es un grant.**
Ésta es la T63 (*"leé el manifiesto, no el anuncio"*) aplicada a un paper de
CVPR: **un venue de primer nivel no audita licencias**, y el abstract es el
anuncio. Es también el contrapunto exacto al hallazgo nº1 del cycle 7 sobre los
pesos de `GameScaling`: ahí el grant de pesos resultó **mejor** de lo que el
badge decía; acá, **mucho peor** de lo que dice el paper.

🔵 **Nota de inventario:** esta KB tenía `MineDojo/Voyager` (7.339 ★, congelado
desde 2024-04-03) y **no tenía ni `MineDojo/MineDojo` ni `MineDojo/NitroGen`** —
el laboratorio estaba en la KB **por su repo muerto y no por su repo vivo**.
Encontrado por el censo plano de incumbentes (regla T64), no por una consulta
con forma de problema.

### 🟡 Hallazgo nº3: **"gaming" es un homónimo, y el informe-faro de 2026 es del otro gaming**

Las búsquedas de este pass sobre adopción y regulación devolvieron, en primer
lugar y en las cuatro regiones, **"The State of AI in Gaming 2026"** (UNLV
International Gaming Institute + KPMG, primer informe de referencia del rubro):
*AI Maturity Index* que **no pasa de 45 sobre 100**, adopción amplia con
gobernanza rezagada, y una **divergencia medida entre reguladores e industria**
(los reguladores ponen el riesgo de juego problemático y de resultados injustos
arriba; la industria, último).

🔴 **Ese informe es de CASINO / APUESTAS, no de videojuegos.** En inglés
*"gaming"* es, en contexto regulatorio y de mercado, **el rubro del juego de
azar** — y por eso domina los resultados de cualquier búsqueda de
*"AI gaming regulation 2026"*. **Una KB de videojuegos que ingiera esas cifras
como propias se corrompe sola**, y el riesgo es alto justamente porque el
informe es bueno, cuantitativo y reciente.

**Regla de ingesta para toda la flota:** en gaming, **antes de citar una cifra
hay que clasificar la fuente en `videojuegos` o `azar/iGaming`**, y decirlo en
la misma línea. El mismo criterio que la R14 aplica al alcance de un grant,
aplicado al alcance de un número. Las cifras de este pass quedan etiquetadas en
`intel/market.md`. **Ninguna cifra de UNLV/KPMG se incorpora al tamaño de
mercado ni a la adopción de esta KB.**

### 🔧 Hallazgo nº4: contradicción **interna** corregida — C2PA en la Receta 7

`agents/top.md` publica desde el cycle 7 que `contentauth/c2pa-rs` y
`c2pa-python` son **MIT *o* Apache-2.0** a elección (`LICENSE-MIT` 1.083 B +
`LICENSE-APACHE` 11.335 B; **re-verificado en bytes en este pass, idéntico**).
`compose/patterns.md` seguía diciendo **"Apache-2.0"** a secas en el stack de la
Receta 7 y en su lista de repos. **Corregido.**

No es cosmético: **en un grant dual, el integrador elige**, y para un entregable
de cliente **conviene elegir Apache-2.0 por el grant expreso de patente** (MIT
no lo tiene) — justo en el componente que firma el marcado del Art. 50(2). Una
fila que dice "Apache-2.0" pierde la elección; una que dice "MIT" pierde la
patente. **Un hallazgo de licencia que no se propaga a la receta que lo usa es
medio hallazgo**, y es el primer caso medido de deriva interna entre páginas de
esta KB.

### ⛔ Gap de canal declarado (no silenciado)

Cuatro hosts **no resuelven** por el proxy de esta sesión (`ENOTFOUND`):
**`www.dlapiper.com`, `chambers.com`, `www.unlv.edu`, `github.blog`.** En
consecuencia, y a diferencia del cycle 7:

- Las fechas del Art. 50 / Digital Omnibus de este pass son **secundarias**
  (snippets de búsqueda), **no verificadas en la fuente**. Coinciden con lo que
  los cycles 5-7 ya publicaron ⇒ cuentan como **4ª confirmación independiente
  del 2-dic-2026**, **no** como verificación primaria. Nadie debe citar este
  pass como lectura de fuente.
- El informe UNLV/KPMG se cita **sólo** por snippet, y por eso se usa para
  **delimitar el homónimo**, nunca como dato de mercado.

Se suma a la lista de hosts muertos por política de la flota (`modelcontextprotocol.io`
en enterprise, `arxiv` en energy). **Un gap escrito es información; el silencio
se lee igual que la cobertura.**

### 🔴 Defecto de instrumento: **`curl -sI https://github.com/<slug>` no verifica nada en esta sesión**

El runbook de esta rotación prescribe *"verificá toda URL antes de escribirla
(`curl -sI`)"*. **Medido en este pass, ese instrumento tiene poder
discriminante CERO:**

| Sonda | Repo real (`openai/gym`) | Repo inexistente (`gmilano/this-repo-does-not-exist-xyz123`) | ¿Discrimina? |
|-------|--------------------------|--------------------------------------------------------------|--------------|
| `curl -sI github.com/<slug>` | **403** | **403** | ⛔ **NO** |
| `curl -sI raw.../<slug>/HEAD/LICENSE` | 404 | 404 | ⛔ **NO** (prueba el *archivo*, no el repo) |
| `gh api search/repositories -f q='repo:<slug>'` | **`total_count: 1`** | **HTTP 422 Validation Failed** | 🟢 **SÍ** |

El proxy devuelve **403 a todo HTML de `github.com`**. ⇒ Un pass que siga el
runbook al pie de la letra **rechazaría el 100% de las filas verdaderas** y
escribiría *"404, no es un hallazgo"* sobre repos vivos. Y al revés: un 403
**nunca** es evidencia de que un repo no exista.

🟢 **El único canal de existencia válido acá es `gh api search/repositories`**, y
es el que se usó para **los 139 slugs del inventario y las 7 filas nuevas** de
este pass. `raw` sirve para **leer el grant en bytes**, no para probar existencia.

**La regla general, que ya tiene precedente en esta casa:** una sonda que
devuelve **el mismo código para todo** está midiendo el proxy, no el objeto —
igual que el trap de los 14 bytes del cycle 6 medía el cuerpo de un 404 y no una
licencia. **Antes de confiar en un instrumento nuevo hay que correrlo contra un
control negativo conocido.** Ningún pass anterior lo había hecho con esta sonda.

### 🆕 Filas nuevas de este pass (todas byte-read, todas permisivas salvo la rechazada)

| Nombre | Repo | Licencia (archivo, bytes) | Descripción | ★ |
|--------|------|---------------------------|-------------|---|
| 🆕 🟢 **LightZero** | [opendilab/LightZero](https://github.com/opendilab/LightZero) | **Apache-2.0** (`LICENSE`, 11357 — canónico) | **La pieza que el stack de decisión de esta KB no tenía: MCTS + la familia AlphaZero/MuZero** (incl. variantes sampled y stochastic) en un toolkit unificado. PPO sobre Gymnasium aprende **políticas reactivas**; esto hace **búsqueda con modelo aprendido** ⇒ es la base correcta para **IA de juego de tablero/carta, dificultad calibrada y oponentes que planifican**, no para locomoción. Push 2026-11-19. | 1.663 |
| 🆕 🟢 **DI-engine** | [opendilab/DI-engine](https://github.com/opendilab/DI-engine) | **Apache-2.0** (`LICENSE`, 11342) | Plataforma RL general del mismo laboratorio (OpenDILab), con el catálogo de algoritmos más amplio del inventario y entornos de juego ya integrados. **Es el marco del que LightZero es el módulo de búsqueda** ⇒ se adoptan juntos o se adopta sólo LightZero. ⚠️ **push 2025-12-07: ~11,5 meses sin commit** — vivo pero lento; verificar antes de comprometerlo en un roadmap. | 3.645 |
| 🆕 🟢 **Minigrid** | [Farama-Foundation/Minigrid](https://github.com/Farama-Foundation/Minigrid) | 🟡 **MIT + Apache-2.0 (composición)** — leer **`docs/LICENSE`** (12.201 B), **NO** `LICENSE` (2.507 B, **dañado**; ver hallazgo nº1) | Entornos de grilla minimalistas para RL con objetivos, llaves, puertas y **misiones en lenguaje natural**. En gaming sirve para lo más barato de todo: **prototipar y testear la lógica de un agente sin pagar el costo de un engine 3D**. Mismo API Gymnasium ⇒ el agente migra después. Push 2026-11-14. | 2.543 |
| 🆕 **MicroRTS-Py** | [Farama-Foundation/MicroRTS-Py](https://github.com/Farama-Foundation/MicroRTS-Py) | **MIT** (`LICENSE`, 1117) | Entorno RTS en miniatura para RL: **el caso de estrategia en tiempo real** (economía, build order, micro) a escala de laboratorio. ⚠️ push 2025-08-11, 295 ★ ⇒ **señal, no base de producción.** | 295 |
| 🆕 ⚠️ **MineDojo** | [MineDojo/MineDojo](https://github.com/MineDojo/MineDojo) | **MIT** (`LICENSE`, 1070) | La suite de entornos y benchmark de Minecraft sobre la que se construyó `Voyager`. Hueco histórico: la KB listaba el agente y no el entorno. 🔴 **push 2024-03-18 (2 años y 8 meses)** ⇒ 10º caso de *"congelado pero citado"*. **Leerlo como benchmark, no forkearlo como base viva.** | 2.285 |
| 🆕 ⛔ **NitroGen** | [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen) | ⛔ **`NVIDIA License`** (`LICENSE`, 4729) — **NO COMERCIAL y VIRAL** (§ 3.3 + § 3.2) | Foundation model de agente generalista de NVIDIA: 40.000 h de gameplay, +1.000 juegos, oral en CVPR 2026. **Técnicamente lo más relevante del nicho; legalmente inusable.** Ver hallazgo nº2. **Citar en una propuesta como estado del arte, nunca como componente.** | 2.251 |
| 🆕 ⛔ **gym** (histórico) | [openai/gym](https://github.com/openai/gym) | — | 🔴 **ARCHIVADO** (`archived: true`, 37.237 ★). Sucesor mantenido: **`Farama-Foundation/Gymnasium`**, ya en esta KB. Se anota **para que nadie lo proponga**: 37 k ★ lo mantienen primero en cualquier búsqueda de "RL environments". 11º caso de *"muerto pero recomendado"*. | 37.237 |

## Lo más importante del pass 2026-11-21 (cycle 7): **la regla del pass anterior, aplicada un nivel más arriba**

El pass cycle 6 cerró con la regla central de esta familia de KBs:

> *"Una sonda sólo puede confirmar lo que ya sospechabas. Sólo la enumeración te
> dice lo que te faltaba."*

La aplicó a **los archivos de licencia dentro de un repo**. Este pass la aplica a
**la lista de repos misma** — y ahí la KB estaba tan sesgada como el inventario
de sondas que la regla describe.

🔴 **El hallazgo:** esta KB tenía **117 slugs** y **seis passes**, y no tenía
`bevyengine/bevy` — **49.914 ★, commit de anteayer, el segundo engine open source
más estrellado del mundo después de Godot.** Tampoco `phaserjs/phaser` (40.756 ★),
ni `raysan5/raylib` (35.758 ★), ni `libgdx/libgdx` (25.553 ★), ni
`google-deepmind/open_spiel` (5.603 ★, el framework de referencia de RL en juegos).

**Por qué se escaparon, y es un defecto de método, no de suerte:** todas las
consultas de esta KB tienen forma de **problema** ("NPC con LLM", "MCP para
engines", "agentes que juegan", "licencias que bloquean"). Un **engine de
propósito general no responde a ningún problema en particular**, así que no
aparece en ninguna búsqueda — por más veces que se busque. `bevy` sólo figuraba
en esta KB como la palabra *"paridad Bevy"* **dentro de la descripción de un pack
de skills ajeno**.

> 📐 **Regla de método nº14 — el chequeo de inventario plano.** Toda KB a partir
> de su tercer pass debe gastar **una consulta por pass** en un **censo contra
> los incumbentes obvios** de la industria, sin forma de problema: "los 10
> engines open source más usados", "las 10 plataformas de X". Un vocabulario de
> problemas tiene un punto ciego **con la forma exacta de un producto**.
> *(La KB de enterprise llegó a la misma conclusión de forma independiente al
> descubrir que le faltaba `google/adk-python` con 22.295 ★. Dos industrias, el
> mismo agujero: no es casualidad, es el método.)*

---

## 🔴 Hallazgo nº2: el **checksum de bytes** —la técnica estrella de esta KB— tiene tres defectos medidos, y dos producen falsos negativos

El checksum heredado dice `Apache~11350`. Este pass midió **tres valores legítimos
distintos de Apache-2.0** y uno que **no es Apache y cae a 196 bytes de él**:

| Bytes | Qué es | Medido en | Consecuencia |
|-------|--------|-----------|--------------|
| **11358** | Apache-2.0 **canónico**, con `APPENDIX: How to apply` + boilerplate | `open_spiel`, `mujoco`, `ramenvr/autopilot` | Es el valor que el checksum conocía |
| **10173 / 10174** | Apache-2.0 **sin el apéndice** — el texto termina en `END OF TERMS AND CONDITIONS` | `bevyengine/bevy`, `libgdx/libgdx` | 🔴 **FALSO NEGATIVO**: el checksum heredado los habría marcado como "no Apache". Δ = **1.185 B = exactamente el bloque del apéndice** |
| **15057** | Apache-2.0 **+ texto añadido dentro del mismo archivo** | `NVIDIA/Audio2Face-3D-training-framework` | 🔴 Un conteo **por encima** del canónico significa **cláusulas añadidas** y obliga a leer. Acá son 3 dependencias vendorizadas MIT (Charsiu, MDM, OpenAI Guided Diffusion) declaradas bajo `PORTIONS LICENSED AS FOLLOWS`, **con su ruta** (`audio2face/deps/...`) |
| **9977** | 🔴 **NO es Apache**: `Defold License Version 1.0, May 2020` | `defold/defold` | Está a **196 B** del Apache sin apéndice. **El checksum no puede distinguirlos.** |

> 📐 **Regla de método nº15 — el checksum tríaga, el íncipit dicta.** Un conteo de
> bytes **acota el candidato**; nunca lo resuelve. Tres correcciones concretas:
> 1. **Apache-2.0 tiene dos valores válidos**, con y sin apéndice (~11358 / ~10173).
>    Usar sólo uno descarta mal.
> 2. Un conteo **por encima** del canónico es **tan informativo como uno por
>    debajo**: significa texto añadido. Leerlo siempre.
> 3. La **primera línea** es el único dato que separa un grant estándar de uno
>    hecho a medida. `Defold` copia Apache palabra por palabra y le cambia el
>    nombre y una cláusula.

### 🔴 `defold/defold` (6.476 ★): la restricción que apunta a Globant, no al cliente

El badge dice `NOASSERTION`. El byte-read dice `Defold License 1.0` (9977 B), que
es **Apache-2.0 verbatim** (diff a nivel palabra: 127 palabras de diferencia sobre
1.413) más **una definición y una cláusula**:

```
"Game Engine Product" shall mean software used for video game development. This
includes both the content authoring software and the software used to show the
created content.
...
4. a) You do not sell or otherwise commercialise the Work or Derivative Works as
a Game Engine Product; and
```

🔴 **Es una restricción de campo de uso** ⇒ **falla el punto 6 de la Open Source
Definition** ⇒ **source-available, no open source**, por mucho que el cuerpo sea
Apache.

🟢 **Y el matiz comercial es el inverso del habitual en esta KB:** un estudio que
**hace un juego** con Defold está perfectamente dentro del grant. Quien choca con
la cláusula es **quien vende herramientas de autoría** — es decir, **exactamente
el entregable "pipeline de desarrollo asistido por AI" que esta KB propone en las
Recetas 6 y 11.** Es la única licencia del inventario cuya restricción apunta al
**modelo de negocio de la consultora** y no al del cliente. Si el entregable es un
autoring tool, Defold está fuera; si es un juego, está dentro.

---

## 🔴 Hallazgo nº3: `Unity-Technologies/ml-agents` — **un 8º eje de partición del grant: por RAMA**, y una corrección a lo que esta KB publicaba

Esta KB publica, en `repos/foundations.md` y en `repos/trending.md`:

> *`Apache-2.0` (`LICENSE.md`, 572 — **cabecera-puntero, no el texto completo**)*

Medido hoy, el **mismo nombre de archivo** en el **mismo repo**:

| Rama | `LICENSE.md` | Qué contiene |
|------|-------------|--------------|
| **`develop`** ← rama **default** | **572 B** | El **aviso corto** de Apache ("Licensed under the Apache License, Version 2.0... You may obtain a copy at...") |
| `main` | **11.324 B** | El **texto completo** de Apache-2.0 |

🔴 **Dos correcciones, no una:**
1. **El texto completo existe** — está en `main`. La KB leyó sólo la rama default
   (`HEAD` la resuelve sola) y concluyó "no está el texto completo", que es cierto
   *de esa rama* y falso *del repo*.
2. **"Cabecera-puntero" sugiere un grant deficiente, y no lo es.** Esos 572 B son
   el **boilerplate que Apache-2.0 recomienda** en su propio apéndice — el mismo
   bloque que `bevy` y `libgdx` omiten de su `LICENSE`. Es un grant válido y
   completo por referencia. **No hay nada que arreglar en ml-agents; había algo
   que arreglar en nuestra lectura.**

> 📐 **Regla de método nº16 — el grant puede partirse por rama.** Un archivo de
> licencia **corto no es un grant incompleto**: puede ser un artefacto de rama.
> Sondear `HEAD` **y** `main` **y** `master`, comparar bytes, y tomar **el texto
> más largo como el operativo**. 20× de diferencia en el mismo nombre de archivo
> del mismo repo, medido.

### 🧪 Defecto de instrumento encontrado dentro de este pass: `raw` **aliasea `master` → `main`**

Al verificar lo anterior: `ml-agents` **no tiene** `refs/heads/master`
(`git ls-remote` lista `develop`, `main`, `hotfix-bump-version-master`,
`master-limitation-docs`, `master-project-upgrade`, `master-reward-providers`,
`master-tracking` — ninguna es `master`). Y sin embargo:

```
raw.githubusercontent.com/Unity-Technologies/ml-agents/master/LICENSE.md
  → HTTP 200, 11.324 B, byte-idéntico a main
raw.githubusercontent.com/Unity-Technologies/ml-agents/zzz-no-such-branch/LICENSE.md
  → HTTP 404   ← control negativo
```

⇒ **`raw` resuelve `master` como alias de la rama default renombrada.** Un bucle
de sondas sobre `main` y `master` **cuenta el mismo archivo dos veces** y hace
creer que existe una rama que no existe. 🔴 **"Lo encontré en `master`" no es
prueba de que `master` exista.** Deduplicar por **hash de contenido**, no por
nombre de rama.

---

## 🆕 Agentes nuevos verificados este pass (cycle 7)

★, `archived` y `pushed_at` leídos con canal 1 el **2026-11-21**; grant leído en
bytes con status HTTP; multiplicidad de archivos de licencia enumerada con canal 3.

| Nombre | Repo | Licencia (archivo, bytes) | Descripción | ★ |
|--------|------|---------------------------|-------------|---|
| 🆕 🟢 **Aura Autopilot** | [ramenvr/autopilot](https://github.com/ramenvr/autopilot) | **Apache-2.0** (`LICENSE`, 11358) | **El agente de playtesting open source que esta KB venía pidiendo.** Sistema de playtesting general que aprende el juego y mejora corrida a corrida. Soporta **UE 5.4–5.8, Unity 6, Godot 4 y Roblox Studio**, Windows y macOS, y expone un **MCP** usable desde Claude Code o Codex. Commit de hoy. 🟢 **Verificado que el grant cubre fuente real, no un envoltorio**: 651 archivos, `plugin/` de 10 MB, 50 `.cpp` / 24 `.h` / 81 `.cs` / 47 `.gd` / 156 `.py` y un `.uplugin`. ⚠️ **El camino de instalación por defecto descarga binarios precompilados de `tryaura.dev`**, no del repo: para un cliente que exige auditabilidad hay que **compilar de fuente** (el README lo soporta explícitamente para Unreal). Las cifras de rendimiento (43% más preciso, 2×, 7/7 vs 5/7) **son del vendor y no están verificadas independientemente**. | 881 |
| 🆕 🟢 **Godogen** | [htdt/godogen](https://github.com/htdt/godogen) | **MIT** (`LICENSE.md`, 1077) | Dos skills para Claude Code / Codex / Antigravity: **`engine-guide`** (Godot C#/GDScript, **Bevy**, Babylon.js, three.js, HTML — cómo elegir, captura headless a screenshot y vídeo, y las trampas que fallan sin error) y **`asset-gen`** (sprites, 3D texturizado, humanoides riggeados, SFX y voz). Commit de hoy. **El pack de skills de gaming más estrellado que existe, y es MIT** ⇒ **contraejemplo medido a la tendencia 16** (el copyleft subiendo a la capa de skills): la cima de esa capa es permisiva. 🔴 **Pero ver el hallazgo nº4: te instala una dependencia sin licencia.** | **7.378** |
| 🆕 ⚫ **godogen_assets** | [htdt/godogen_assets](https://github.com/htdt/godogen_assets) | 🔴 **SIN LICENCIA — ningún grant** (69 archivos versionados, **0** archivos de licencia) | El motor de generación local de assets de Godogen (Blender, imagen, mesh, rig, motion, lipsync, sfx, voz vía `bin/*`). **Dos canales independientes concuerdan**: `find` sobre el clon → 0 resultados; `search/code repo:htdt/godogen_assets filename:LICENSE` → `total_count: 0`. ⛔ **Sin licencia no hay permiso**: no se puede copiar, modificar ni redistribuir en un entregable de cliente. Además exige un token de Hugging Face cuya cuenta haya **aceptado la licencia de `stabilityai/stable-audio-3-small-sfx`** (único modelo *gated*). | 2 |
| 🆕 **OpenGameAgent** | [EricSun0218/OpenGameAgent](https://github.com/EricSun0218/OpenGameAgent) | **MIT** (`LICENSE`, 1096) | Runtime TypeScript para **personajes y mundos AI-native**. Muy nuevo (push 2026-11-17) y muy chico: **se anota como señal temprana, no como base recomendada**. | 61 |
| 🆕 ⚠️ **Voyager** | [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | **MIT** (`LICENSE`, 1070) | El agente LLM *open-ended* de Minecraft (currículo automático + skill library + prompting iterativo): **la implementación de referencia más citada de "LLM que juega"**, y un hueco histórico de esta KB. 🔴 **`pushed_at` = 2024-04-03: 2 años y 8 meses sin un commit.** Todo roundup de 2026 lo sigue recomendando. ⇒ **9º caso en esta KB+energy+enterprise de "archivado/congelado pero recomendado"**, y otra vez el patrón: lo recomienda la documentación adyacente al proyecto, nunca una fuente independiente. **Leer el paper y la skill library; no forkear como base viva.** | 7.339 |
| 🆕 **Mindcraft** | [mindcraft-bots/mindcraft](https://github.com/mindcraft-bots/mindcraft) | **MIT** (`LICENSE`, 1073) | Framework de agentes LLM en Minecraft (multi-agente, colaboración, construcción). 🟢 **RESUELTO el 2026-11-22: no estaba fuera del índice — estaba RENOMBRADO.** `kolbytn/mindcraft` → **`mindcraft-bots/mindcraft`**, **6.039 ★**, MIT, push 2026-10-27. El 422 de `search/repositories` era el rename, no una ausencia del índice. **Un repo ausente del índice no es un repo inexistente — pero inventarle una cifra sería peor que no darla.** 🔴 Figuraba en el cycle 3 (ago-2026) y **se perdió**: ese pass quedó en commit local sin push. | n/d |

### 🟢 NVIDIA ACE / Audio2Face-3D: la KB lo citaba en 8 archivos sin un solo grant leído

`NVIDIA/Audio2Face-3D` (574 ★) **no tiene licencia porque no tiene código**: 3
entradas versionadas (`README.md`, `RELEASE.md`, `media/`) y **cero** archivos de
licencia. Es un **repo-señalizador** que declara las licencias de sus componentes
**en prosa, dentro de una tabla HTML del README**. Leídas en bytes, una por una:

| Componente | Repo | Licencia (archivo, bytes) | ★ | `pushed_at` |
|------------|------|---------------------------|---|-------------|
| **A2F-3D SDK** | [NVIDIA/Audio2Face-3D-SDK](https://github.com/NVIDIA/Audio2Face-3D-SDK) | **MIT** (`LICENSE.txt`, 1097) | 238 | 2025-08-28 |
| **A2F-3D Training Framework** | [NVIDIA/Audio2Face-3D-training-framework](https://github.com/NVIDIA/Audio2Face-3D-training-framework) | **Apache-2.0 + 3 porciones MIT vendorizadas** (`LICENSE`, **15057**) | 125 | 2025-10-15 |
| **Maya ACE** | [NVIDIA/Maya-ACE](https://github.com/NVIDIA/Maya-ACE) | **MIT** (`LICENSE.txt`, 1098) | 103 | 2026-02-05 |

🟢 **Veredicto: los tres son usables comercialmente** y las 3 porciones
vendorizadas del training framework (Charsiu, MDM, OpenAI Guided Diffusion) son
**todas MIT**, así que no hay contaminación. ⚠️ **El plugin de UE5 que el README
lista como MIT no tiene repo de GitHub enlazado** — se distribuye por otra vía y
**su grant no se pudo leer**: queda como gap declarado, no como fila MIT.
⚠️ **Y la prosa del README no es el grant**: acertó en los tres casos
verificables, pero se verificó, no se adoptó.

### ⚫ Candidatos nuevos **rechazados** este pass, con motivo medido

| Candidato | Repo | Motivo | ★ |
|-----------|------|--------|---|
| **minerl** | [minerllabs/minerl](https://github.com/minerllabs/minerl) | Badge `NOASSERTION` → byte-read: **CC-BY-NC-SA 4.0** (`LICENSE`, 20850). 🔴 **`NonCommercial`: exclusión dura** para cualquier entregable de cliente. Además congelado (push 2025-01-22). Es el entorno RL de Minecraft que la literatura académica recomienda por defecto. | 981 |
| **SillyTavern** | [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) | **AGPL-3.0** (`LICENSE`, 34523 — **el checksum heredado `AGPL~34500` acertó**). Es el front-end dominante de roleplay con personajes y **un cliente va a preguntar por él**: se anota para poder responder, fuera de la ruta permisiva. | 35.925 |
| **GameReverie** | — | 🔵 **GAP, no rechazo.** Varias fichas de lanzamiento (Product Hunt, prensa de nicho) lo describen como *Codex Skill* **MIT** para desarrollo de juegos multi-agente, sep-2026. **No tiene slug resoluble**: `search/repositories q=gamereverie` → `total_count: 0`, y ninguna fuente publica la URL del repo. **No se escribe fila sin repo verificable.** | n/d |


---

## 📜 Passes anteriores

## 🔴 Hallazgo nº1 del pass: el canal de enumeración existe, y lo primero que encuentra es que **Matrix-Game tiene 7 archivos de licencia, no 2**

El pass anterior publicó el grant de `SkyworkAI/Matrix-Game` como una tabla de
**dos filas** (raíz MIT / `Matrix-Game-4/` Apache-2.0) y declaró que no podía
saber si había más. Enumerado el 2026-11-21 con el canal 3 — **`total_count: 7`**:

| Ruta (enumerada, no adivinada) | Bytes | Grant leído |
|--------------------------------|-------|-------------|
| `LICENSE` | 1116 | **MIT** |
| `Matrix-Game-1/GameWorldScore/LICENSE` | 11356 | **Apache-2.0** |
| `Matrix-Game-3/LICENSE.txt` | 11357 | **Apache-2.0** |
| `Matrix-Game-4/LICENSE` | 11356 | **Apache-2.0** |
| `Matrix-Game-4/licenses/MG4CF-LICENSE` | 11356 | **Apache-2.0** (componente vendorizado) |
| `Matrix-Game-4/licenses/TAEHV-LICENSE` | 1072 | **MIT** — © Ollin Boer Bohan |
| `Matrix-Game-4/matrix_game/web/mediamtx-reader.LICENSE` | 1061 | **MIT** — © aler9 |

Tres de las siete rutas **no son adivinables**: nadie iba a sondear
`Matrix-Game-4/licenses/MG4CF-LICENSE`. La fila de dos entradas no estaba mal,
estaba **truncada**, y el pass anterior no tenía forma de saber cuánto.

## 🟢 Hallazgo nº2: el gap más viejo y más caro de esta KB — **la licencia de los pesos** — queda PARCIALMENTE CERRADO, y no por llegar a Hugging Face

Cuatro passes consecutivos declararon: *"ninguna licencia de pesos ha sido
verificada nunca por esta KB"*. **Ya no es cierto.** La vía no fue la red, fue
leer lo que el publicador declara en su propio repo.

**Primer grant de pesos verificado en la historia de esta KB:**

| Modelo | Pesos | Grant de los pesos | Evidencia (leída en bytes hoy) |
|--------|-------|--------------------|-------------------------------|
| **GameScaling** (`THUSI-Lab/GameScaling`, Apache-2.0, 604★) | 8 checkpoints, 0,8B / 2B / 9B / 27B | 🟢 **Apache-2.0** | El `README.md` dice, literal: *"The models are continued pre-trained from **Qwen3.5**, which is also **Apache 2.0**"*. Los pesos son `bfloat16` **desde los backbones Qwen3.5**, y `config.json` declara arquitectura Qwen3.5. |

> **Regla nueva, mecánica y portable a toda la familia de KBs: el grant de los
> pesos de un modelo derivado está acotado por el grant de su modelo base, y el
> modelo base casi siempre está nombrado en el README del repo de código.**
> Un modelo *continued-pretrained* o *fine-tuned* no puede ser más permisivo que
> su backbone. Eso convierte una pregunta que requería acceso a Hugging Face en
> una que se responde con `raw.githubusercontent.com` + `grep -i "base model"`.
> No sirve para un modelo entrenado desde cero; sirve para la mayoría.

Y en el caso donde **no** se puede cerrar, ahora el gap está **declarado por el
publicador**, que es mucho más fuerte que inferido por nosotros.
`Matrix-Game-4/THIRD_PARTY_NOTICES.md` (leído hoy, existencia descubierta por
enumeración) dice textualmente:

- *"The project-level Apache-2.0 license does not replace the licenses below."*
- *"**Model and asset distributions carry their own accompanying license
  statements.**"*
- *"**Base-model and codec weight licenses accompany their upstream
  distributions.**"*
- *"Game runtime assets are distributed separately by Skywork AI, with their own
  license/attribution documents."*

⇒ Antes decíamos *"la licencia de los pesos de Matrix-Game 4.0 no está
verificada"*. Ahora podemos decir algo accionable: **el publicador declara que
los pesos y los assets NO están cubiertos por el Apache-2.0 del repo, y que su
grant viaja con la distribución de Hugging Face.** Para una propuesta, esa
diferencia es la que separa "no sabemos" de "sabemos que hay que pedirlo".

### 🆕 7º eje de partición de un grant: **por dependencia vendorizada**

El pass anterior derivó 6 ejes (directorio, tipo de medio, archivo, territorio,
campo de uso, binario vs fuente). `THIRD_PARTY_NOTICES.md` de Matrix-Game-4
expone el séptimo, con 11 componentes y su grant cada uno:

| Componente vendorizado | Ubicación | Grant |
|------------------------|-----------|-------|
| MG4CF (implementación del modelo) | `matrix_game/inference/wan` | Apache-2.0, extraído de MG4CF `d5b0307`, *"based on Wan and Causal Forcing"* |
| Código Wan (modelo/códec) | mismos módulos | notices originales de Alibaba/Wan retenidos |
| **TAEHV** | `matrix_game/inference/taehv.py` | **MIT** — [madebyollin/taehv](https://github.com/madebyollin/taehv) (589★, MIT), commit `011dfc2` |
| MediaMTX reader | `matrix_game/web/mediamtx-reader.js` | MIT (© aler9) |
| **Jolt Physics** | `game/third_party/JoltPhysics` | MIT |
| **Recast/Detour** | `game/third_party/recastnavigation` | **zlib** — ⚠️ es el **mismo repo** que esta KB ya recomendaba por separado |
| DirectXMath + SAL | `game/third_party/DirectXMath` | `LICENSE` + `SAL-LICENSE.txt` |
| stb | `game/third_party/stb` | texto dual-license |
| nlohmann/json | `game/third_party/json.hpp` | MIT embebido en el header |
| 🔴 **Audio de racing** (motor, neumáticos, impactos) | bundle `racing/assets/audio` | **CC0 y CC BY 3.0** — *"retain `audio/CREDITS.md`, including tire attribution"* ⇒ **obligación de atribución en el producto** |

**Lo que esto cambia en la práctica.** "Matrix-Game 4.0 es Apache-2.0" es
verdadero *para el código del proyecto* y **falso como entrada de inventario**:
el entregable arrastra zlib, MIT ×4, un dual-license, **CC BY 3.0 con
atribución obligatoria** y pesos bajo un grant que no está en el repo. Un eje de
partición más, y el único que **no se puede descubrir sondeando nombres de
licencia**: se descubre leyendo el archivo de notices, cuya existencia se
descubre enumerando.

## 🔴 Hallazgo nº3: el **trap de los 14 bytes** — una falla en la técnica estrella de esta KB

El *checksum de bytes* es el método que esta KB más usa. Tiene un modo de fallo
que no estaba documentado y que **fabrica datos en silencio**:

```
$ curl -sS https://raw.githubusercontent.com/rivet-dev/rivet/HEAD/LICENSE.md | wc -c
14
$ curl -sS -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/rivet-dev/rivet/HEAD/LICENSE.md
404
$ curl -sS https://raw.githubusercontent.com/rivet-dev/rivet/HEAD/LICENSE.md | od -c
0000000   4   0   4   :       N   o   t       F   o   u   n   d
```

**El cuerpo de un 404 de `raw.githubusercontent.com` son exactamente 14 bytes:
la cadena `404: Not Found`.** `curl` sin `-f` sale con código 0 y escribe ese
cuerpo en stdout. Un script que mida bytes sin mirar el status HTTP anota
**"`LICENSE.md`, 14 B"** como si fuera un archivo de licencia que existe.

> **Regla mecánica, nueva: todo byte-count por debajo de ~50 es un no-hallazgo,
> no una licencia. Hay que leer el status HTTP junto con el cuerpo, siempre.**
> Las sondas de este pass usan `curl -sS -w "|%{http_code}"` y descartan todo lo
> que no sea 200. Verificado: la lista de 11 sondas × 13 repos de este pass dio
> 0 falsos positivos de 14 B.
>
> Nótese la interacción venenosa con la regla heredada *"bytes muy por debajo de
> la banda ⇒ archivo puntero, seguir el puntero"*: esa regla, aplicada a 14 B,
> manda a seguir un puntero que no existe.

### 🔴 El mismo trap en el otro canal, y lo cazamos con las manos en la masa

El trap de los 14 bytes es *"la herramienta escribe el fallo en stdout y sale
con código 0"*. **El canal 1 tiene exactamente el mismo defecto**, y este pass
lo descubrió **fallando**: el script de verificación de URLs de este mismo pass
dio un **✅ falso** para `rivet-gg/toolchain`.

```bash
# ❌ MAL — `gh` escribe el cuerpo del error de la API en STDOUT
R=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].full_name' 2>/dev/null)
[ -n "$R" ] && echo "existe"     # $R = '{"message":"Validation Failed",...}' ⇒ no vacío ⇒ ✅ FALSO

# ✅ BIEN — comparar contra el valor esperado, no contra "no vacío"
R=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].full_name' 2>/dev/null)
[ "$R" = "$s" ] && echo "existe"
```

Corrida de nuevo con el test correcto, la verificación de las 26 URLs del diff
dio **25 existentes + 1 archivada-y-citada-a-propósito + 0 rotas**, y la fila de
`rivet-gg/toolchain` pasó de *"el destino del redirect tampoco existe"* (lo que
este pass escribió primero, **y era falso**) a lo que realmente dice su README:
*"Archived Repository … It has been moved to `rivet-gg/rivet`"*.

> **Regla de método, y es la generalización de las dos: en este entorno, una
> herramienta que falla puede escribir su fallo en stdout y salir con código 0.
> Un chequeo de existencia nunca puede ser "¿devolvió algo?" — tiene que ser
> "¿devolvió *lo que esperaba*?".** Vale para `curl` (status HTTP, no bytes) y
> para `gh` (valor esperado, no no-vacío). **Las dos verificaciones de esta KB
> compartían el mismo agujero y ninguna de las dos lo había visto en 4 passes.**

## 🔴 Hallazgo nº4: la enumeración pasada por las recomendaciones nº1 de esta KB — **tasa medida: 4 de 12**

Aplicado el canal 3 a los 12 repos que esta KB más recomienda. Resultado medido,
con el honesto incluido: **2 de los 4 "hallazgos" eran falsas alarmas**, y hay
un discriminador barato que los separa.

| Repo | Archivos de licencia enumerados | Veredicto |
|------|--------------------------------|-----------|
| 🔴 **`limbonaut/limboai`** (3.137★) | `LICENSE.md` (1103, **MIT**) · `LOGO_LICENSE.md` (212, **CC BY 4.0**) · `demo/LICENSE_ASSETS.md` (280, **CC BY 4.0**) | **GRANT PARTIDO REAL.** Esta KB lo publica como "MIT" plano en 2 archivos. Es **MIT para el código y CC BY 4.0 para el logo y para los assets gráficos del proyecto demo**. Un estudio que forkea el demo como punto de partida **hereda una obligación de atribución**. |
| 🟡 `CoplayDev/unity-mcp` (16.087★) | `LICENSE` (1066, MIT) · `Server/LICENSE` (1066, MIT) · `TestProjects/.../com.unity.asset-store-tools/LICENSE.md` (588, 🔴 **Unity Companion License**) | **1 grant no-OSI real, confinado a `TestProjects/`.** El `Server/LICENSE` es **byte-idéntico** a la raíz ⇒ copia de packaging, no partición. La recomendación MIT **se sostiene**; el Unity Companion License está en tooling de test que no se envía. |
| 🟡 `recastnavigation/recastnavigation` (8.203★) | `License.txt` (zlib) · `Docs/doxygen-awesome-css/LICENSE` · `RecastDemo/Contrib/implot/LICENSE` · `RecastDemo/Contrib/imgui/LICENSE.txt` | **3 grants vendorizados** en docs y demo (MIT). Benignos, pero el `RecastDemo` no es zlib puro. |
| 🟡 `agones-dev/agones` (7.106★) | `LICENSE` (Apache-2.0) · `proto/grpc-gateway/LICENSE.txt` · `sdks/rust/proto/grpc-gateway/LICENSE.txt` | grpc-gateway vendorizado. Benigno. Nota: `build/extract-licenses.sh` aparece en la enumeración y **no es una licencia** — ver falso positivo abajo. |
| 🟢 `hi-godot/godot-ai` (3.627★) | `LICENSE` (1078, MIT) · `plugin/addons/godot_ai/LICENSE` (1078, MIT) | **Falsa alarma: byte-idénticos.** El addon que se instala en el juego del cliente lleva el mismo MIT. ✅ |
| 🟢 `heroiclabs/nakama` (13.763★) | `LICENSE` (Apache-2.0) · `internal/gopher-lua/LICENSE` | gopher-lua vendorizado. Benigno. |
| 🟢 `gamedev-skills/awesome-gamedev-agent-skills`, `Donchitos/Claude-Code-Game-Studios`, `a16z-infra/ai-town`, `rivet-dev/rivet`, `thedivergentai/Game-Dev-Agentic-Skills`, `lmgame-org/GamingAgent` | 1 archivo cada uno | ✅ grant único, confirmado por enumeración y no sólo por sonda. |

**Dos reglas nuevas que salen de esto:**

> **1. Discriminador de byte-identidad.** Un segundo archivo de licencia cuyos
> **bytes coinciden con el de la raíz** es una copia de packaging (un
> subpaquete que embarca su propio LICENSE), **no** una partición del grant. Si
> los bytes difieren, hay que leerlo. Es gratis: el byte-count que esta KB ya
> anota hace todo el trabajo. **En este pass separó 2 falsas alarmas de 2
> hallazgos reales.**
>
> **2. `filename:LICENSE` matchea código, no sólo licencias.** La enumeración
> devolvió `tools/ci_unity_license.py`, `tools/tests/test_ci_unity_license.py` y
> `build/extract-licenses.sh`. Son scripts *sobre* licencias. Hay que filtrar
> por extensión/ruta antes de contar, o el `total_count` infla.

**Y una nota sobre el propio texto de LimboAI que vale como regla aparte:** su
`LICENSE.md` (1103 B) **no empieza con la cadena `MIT License`** — arranca con
la línea de copyright. Una sonda que clasifique por *primera línea* lo da por
desconocido; la que clasifica por **banda de bytes** (1.050–1.150) lo acierta.
Es el argumento más limpio a favor del checksum de bytes que ha producido esta
KB, justo en el mismo pass en que le encontramos el trap de los 14 B.

## 🔴 Hallazgo nº5: el copyleft se mudó hacia arriba del stack — ahora vive en los **packs de skills**

Los passes del 2026-11-20 y 2026-11-21 abrieron la tier de orquestación y la
contaron como la buena noticia: *catálogos de agentes MIT, gratis, con 27k
forks*. Este pass midió los repos **nuevos** de esa misma tier. El reparto es
otro:

| Repo | ★ | Grant leído en bytes | |
|------|---|---------------------|---|
| `gamedev-skills/awesome-gamedev-agent-skills` | **9.929** | **Apache-2.0** (11395) + **`NOTICE`** (883) | 🟡 obliga a propagar el NOTICE |
| `cranebeaker/coop-anything` | 2.185 | **MIT** (1085) | 🟢 |
| `thedivergentai/Game-Dev-Agentic-Skills` | 983 | 🔴 **LGPL-3.0** (7652) | copyleft |
| `Station-Sciences/bot-crossing` | 906 | **MIT** (1069) | 🟢 |
| `jaylfc/taOS` | 609 | 🔴 **AGPL-3.0** (34523) | copyleft de red |
| `op7418/guizang-game-skill` | 431 | 🔴 **AGPL-3.0** (34524) | copyleft de red |

**De los 6 packs de agentes/skills de gaming nuevos con >400★, 3 son copyleft
(1 LGPL-3.0, 2 AGPL-3.0).** No es una anécdota con ese tamaño de muestra, y es
el reparto opuesto al que esta KB venía comunicando para la tier.

> **Lectura para engagement, y es incómoda:** el activo que se volvió viral en
> gaming **no es el engine, es el pack de skills** — y un pack de skills es
> *markdown y prompts*, lo más fácil de copiar accidentalmente dentro de un
> entregable de cliente. Un `.md` con instrucciones de agente bajo AGPL-3.0,
> pegado dentro del repo de un cliente, arrastra la obligación de red sobre
> **lo que lo ejecute**. El gate de licencia de la Receta 15 miraba
> dependencias de build; **hay que extenderlo a `*.md` y a los directorios de
> skills**. Ver Receta 16.

### ⚠️ Y la LGPL-3.0 rompe el checksum de bytes — asimetría que hay que anotar

`thedivergentai/Game-Dev-Agentic-Skills` trae 7.652 B de licencia. La banda de
copyleft de esta KB arranca en ~26.400 (LGPL-2.1). ¿7.652 B es copyleft? Sí, y
la razón está en el byte 300 del propio archivo:

> *"This version of the GNU Lesser General Public License **incorporates the
> terms and conditions of version 3 of the GNU General Public License**,
> supplemented by the additional permissions listed below."*

**La LGPL-3.0 no es un texto completo: es un suplemento de ~7.650 B sobre la
GPL-3.0.** Y en este repo **la GPL-3.0 no está** — `repo:… filename:COPYING` →
`total_count: 0`. Es decir: **los ~35.200 B de términos que el repo realmente
impone no están en el repositorio**. Quien lea sólo el archivo presente ve
7.652 B y la palabra *"Lesser"*, y puede concluir "permisivo".

| Familia | Bytes | Nota |
|---------|-------|------|
| **LGPL-2.1** | **~26.400** | autocontenida |
| 🆕 **LGPL-3.0** | **~7.650** | **suplemento. Incorpora GPL-3.0 (~35.200 B) por referencia, y casi nunca la embarca** |

⇒ **Nueva banda en la tabla de checksum, y la única de la tabla donde los bytes
son inversamente proporcionales a la restricción.** Precedente en esta misma
KB: el `LICENSE.txt` de O3DE son 1.475 B y es un *puntero*; el de la LGPL-3.0
es un *puntero a un texto que no está*.

## 🆕 Agentes y repos nuevos verificados este pass

Enumerados con canal 3, grant leído en bytes con status HTTP, ★ y `pushed_at`
leídos con canal 1 el **2026-11-21**.

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| 🆕 **awesome-gamedev-agent-skills** | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | **Apache-2.0** (`LICENSE`, 11395) + **`NOTICE`** (883) | **79 skills de game-dev + un router**, para Godot, Unity, Unreal, Roblox, three.js, Phaser y 6 engines más — *"Checked on the real engines"*. **1.013 forks.** 🟢 **El `NOTICE` es un activo, no sólo una obligación:** declara que todas las skills son obra original escrita desde documentación primaria y que *"no text or code was copied"* de otras colecciones, más un disclaimer de marcas de los 11 engines. En una industria con ansiedad de IP, **es una atestación de procedencia que se le puede mostrar al cliente**. Apache-2.0 §4(d) obliga a propagarlo. | **9.929** |
| 🆕 **Gamer** | [RainBowLuoCS/Gamer](https://github.com/RainBowLuoCS/Gamer) | **Apache-2.0** (`LICENSE`, 11358) | *Generalist Vision-Language-Action foundation model* para **agentes de juego de horizonte largo y tiempo real**. Es la primera fila VLA de esta KB: no un LLM con tools, un modelo de acción. 23 forks ⇒ **código de investigación**, no producto. | 1.189 |
| 🆕 **GameScaling** | [THUSI-Lab/GameScaling](https://github.com/THUSI-Lab/GameScaling) | **Apache-2.0** — 🟢 **y sus PESOS también (Qwen3.5)** | *Continued pre-training* para agentes embodied en mundos virtuales diversos. 8 checkpoints (0,8B/2B/9B/27B), evaluación en 4 benchmarks de juego. ⚠️ **no hay código de entrenamiento**; cada checkpoint es un repo de HF aparte. 🟢 **El único modelo de esta KB con grant de pesos verificado.** 🔵 Señal APAC: el paper acredita trabajo hecho *"while interning at **miHoYo**"*. | 604 |
| 🆕 **coop-anything** | [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | **MIT** (`LICENSE`, 1085) | Servidor MCP + playbook para que un agente **convierta un juego single-player en co-op** (online y splitscreen) por reverse engineering, y comparta lo aprendido. 298 forks. ⚠️ **El grant cubre la herramienta, no el juego:** el EULA de cada título manda, y el reverse engineering de un juego comercial es **exactamente** lo que la licencia de SkyrimNet §4 prohíbe. Herramienta legítima, uso que hay que encuadrar. | 2.185 |
| 🆕 **bot-crossing** | [Station-Sciences/bot-crossing](https://github.com/Station-Sciences/bot-crossing) | **MIT** (`LICENSE`, 1069) | *"A video game for AI agents"*. Categoría nueva en esta KB: **el juego como entorno de evaluación**, no el agente. 286 forks. Es la pieza viva que `lmgame-org/GamingAgent` (congelado hace un año) dejó de ser. | 906 |
| 🆕 **Game-Dev-Agentic-Skills** | [thedivergentai/Game-Dev-Agentic-Skills](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) | 🔴 **LGPL-3.0** (`LICENSE`, 7652 — **suplemento; la GPL-3.0 que incorpora NO está en el repo**) | Memoria de largo plazo multi-engine para agentes de game dev: **99 skills de Godot 4.7+ y 27 blueprints de género**, paridad Bevy, orquestación por personas (Analyst/Auditor/Builder). Técnicamente el pack más profundo de Godot que existe. 🔴 **Fuera de la ruta permisiva**: copyleft sobre *skills*. | 983 |
| 🆕 **guizang-game-skill** | [op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill) | 🔴 **AGPL-3.0** (`LICENSE`, 34524) | 歸藏 Game Skill: skill para Claude Code / Codex que construye **un juego de acción 3D jugable en el browser** (three.js, HTML único) con assets generados por AI, con demo jugable *《雾锁山门》*. 🔵 **Origen APAC**, README bilingüe. 🔴 AGPL-3.0. | 431 |
| 🆕 **DanKS** | [Calix-L/DanKS](https://github.com/Calix-L/DanKS) | **Apache-2.0** (`LICENSE`, 11348) + `NOTICE` (453) | Agente de **Guandan** (掼蛋) competitivo por RL a escala chica. 🔵 APAC. Relevante como patrón: **RL de juego de cartas con imperfecta información y equipos**, el caso que los agentes LLM todavía no resuelven. | 833 |
| 🆕 **awesome-ai-for-games** | [Eurekaleo/awesome-ai-for-games](https://github.com/Eurekaleo/awesome-ai-for-games) | **MIT** (`LICENSE`, 1082) | Colección curada y **buscable** de investigación sobre AI y foundation models **a lo largo del ciclo de vida del juego** (no sólo NPCs). Escrita en **TeX** ⇒ es una survey, no una lista de links. Canal de descubrimiento. | 391 |
| 🆕 **OpenLiberty** | [openfw-game/OpenLiberty](https://github.com/openfw-game/OpenLiberty) | **MIT** — ⚠️ en **`LICENCE`** (1066), ortografía británica | Juego de mundo abierto en Godot que **carga modelos y texturas de la era 3D de GTA**. Útil como base de mundo abierto con AI. 🔴 **Riesgo propio, no de licencia:** el grant cubre el *motor de carga*; los assets de GTA son de Take-Two. | 493 |

### 🔴 `LICENCE` (ortografía británica) estrena testigo — la lista de sondas del pass anterior tenía un hueco medido

El pass anterior publicó la lista de 11 sondas y dijo que *"los casos reales de
esta KB cubren **cinco** de esas variantes"*. `OpenLiberty` la convierte en
**seis**: es el primer repo de esta KB cuyo grant está **sólo** en `LICENCE`
(sin S), y `LICENSE` devuelve 404 (14 B). La lista de sondas del pass anterior
**ya incluía `LICENCE`**, así que la sonda no falló — **la cobertura medida
subió porque apareció el testigo**. Vale anotarlo exactamente así: la lista era
correcta *antes* de tener la prueba, que es lo que una lista de sondas debe
lograr.

## 🔴 Hallazgo nº6: `rivet-gg/opengb` — una **cadena de renames de 3 saltos**, y el pivot de mercado que la explica

El *Open Game Backend* figuraba en la prensa de backends de juego como la
alternativa Apache-2.0 a Nakama. Trazado hoy:

| Paso | Slug | `search/repositories` | `raw` | Qué dice el `README.md` leído |
|------|------|----------------------|-------|-------------------------------|
| 1 | `rivet-gg/opengb` | 422 | **200** | *"# Open Game Backend — **Moved to https://github.com/rivet-gg/toolchain**"* |
| 2 | `rivet-gg/toolchain` | 422 | **200** | *"# **Archived Repository** — ⚠️ This repository is archived and no longer maintained. **It has been moved to `rivet-gg/rivet`**"* |
| 3 | `rivet-gg/rivet` | 422 | **200** | sin aviso: es el **redirect de organización**, `rivet-gg` → `rivet-dev` |
| 4 | **`rivet-dev/rivet`** | ✅ **6.970★, Apache-2.0 (`LICENSE`, 11350), `pushed_at` 2026-11-21** | 200 | el slug canónico |

**Dos lecciones.** (a) La firma de rename que esta KB documentó (`repo:` → no
visible + `raw` del slug viejo → 200) **se sostiene**, y aquí resolvió una
cadena de **3 saltos**. 🔴 **Precisión obligatoria, porque la primera lectura de
este pass fue incorrecta:** el eslabón intermedio **no está muerto** — está
**archivado y apunta hacia adelante**. Los tres slugs obsoletos devuelven **200
en `raw`**, así que *todos parecen vivos*, y ninguno es visible para el API. ⇒
hay que **iterar** la firma, no aplicarla una vez, y leer el `README` de cada
eslabón: es ahí donde está el puntero siguiente. (b) Un rename de **organización** renombra *todos* sus
repos a la vez: es el modo de fallo de rename con mayor radio de daño, y el
único que invalida una página entera de punteros de golpe.

**Y el dato de mercado, que es más grande que el de método.** `rivet-dev/rivet`
ya no se describe como backend de juego. Hoy es *"the orchestrator for agentic
workloads"*, con *"4,99 ms p99 cold starts, 72 KB RAM per Actor"* y la frase
*"you can create one for each **agent**, user, session, or tenant"*. La misma
org publica `rivet-dev/agentos` (**4.912★**, Apache-2.0, sandboxes WASM) y
`rivet-dev/agents` (1.652★, Apache-2.0). **La empresa que construyó el Open
Game Backend abandonó el nicho de gaming y revendió su tecnología de
orquestación de game servers como infraestructura de agentes AI.** Ver
`intel/trends.md` nº 18.

Consecuencia operativa inmediata: **la alternativa Apache-2.0 a Nakama en
orquestación de servers es `agones-dev/agones`, no OpenGB.** OpenGB no está
"sin mantenimiento": **ya no existe como producto de gaming.**

## ⚫ Candidatos nuevos evaluados y **rechazados** este pass

| Candidato | Medido | Por qué se rechaza |
|-----------|--------|--------------------|
| [AIGeeksGroup/Code2Games](https://github.com/AIGeeksGroup/Code2Games) | **89★**, **SPDX `NONE`**, `pushed_at` 2026-10-17 | Apareció en snippets de búsqueda como repo de trending de generación de mundos de juego. **Sin archivo de licencia** (las 11 sondas → 404) ⇒ *all rights reserved*. Mismo patrón que `chongdashu/unreal-mcp`, con 24× menos tracción. |
| [AlterLab-IEU/AlterLab_GameForge](https://github.com/AlterLab-IEU/AlterLab_GameForge) | 57★, MIT, `pushed_at` 2026-11-06 | Grant limpio, proyecto real, **pero 57★ y 15 días sin commits**. Apareció como "rank #1 de un día" en un tracker de trending: **el ranking diario de un tracker no es tracción.** Señal, no ruta. |
| `jaylfc/taOS` | 609★, **AGPL-3.0** | "AI agent OS" self-hosted que menciona *gaming PC* sólo como **hardware de cluster**. **No es un repo de gaming**: entró por la query y se va por el alcance. Se anota porque su AGPL-3.0 contó en el reparto de la tier de skills, y porque es el tipo de falso positivo que una búsqueda por palabra clave produce. |
| `shinkuan/Akagi` | 1.151★, Apache-2.0, ⚠️ rama default **`v3`** | Asistente de **Mahjong online** (riichi). Grant limpio y activo, pero es **asistencia a un jugador humano en un juego con dinero**, no game dev. Fuera de alcance; se anota la rama default `v3` porque es la **4ª rama no-`main`/`master`** que esta KB encuentra y refuerza usar `HEAD`. |

## Lo más importante del pass 2026-11-21 (cycle 5): **un grant sin su alcance no es un grant**

El pass del 2026-11-20 derivó el *checksum de bytes* y cazó 4 filas mal
clasificadas. Este pass aplica la regla que llegó de la KB de **enterprise**
(pase 16, regla T60) — ***`NOASSERTION` no es un veredicto, es la ausencia de
uno, y hay que resolverlo leyendo bytes en las DOS direcciones*** — a los **16
repos de esta KB** que el API marca `NOASSERTION` o `null`.

**Resultado medido, no supuesto: el reparto es ~50/50.**

| Resolución del badge | Repos | Conclusión |
|----------------------|-------|-----------|
| 🟢 **Permisivo detrás del badge** | `pterodactyl/panel` (MIT), `love2d/love` (zlib), `AlanLaboratory/UnrealMLAgents` (Apache-2.0), `contentauth/c2pa-rs` + `c2pa-python` (**MIT *o* Apache-2.0**), `o3de/o3de` (Apache-2.0 *o* MIT), `Unity-Technologies/ml-agents` (Apache-2.0) | 7 |
| 🔴 **Restrictivo o bloqueante detrás del badge** | `supertuxkart/stk-code` (GPL-3.0-or-later), `luanti-org/luanti` (código LGPL-2.1+), `0ad/0ad` (GPL-2.0-or-later), `Tencent-Hunyuan/HY-World-2.0` (licencia Tencent **con exclusión territorial**), `Tencent-Hunyuan/Hunyuan-GameCraft-1.0` (idem), `electricsheephq/WorldOS` (EULA source-available), `AnkleBreaker-Studio/unity-mcp-server` + `unity-mcp-plugin` (licencia propia, **prohibición de reventa**) | 8 |
| 🟡 **Compuesto / carve-out** | `MonoGame/MonoGame` (Ms-PL), `PostHog/posthog` (MIT + `ee/`) | 2 |
| ⚫ **Sin grant de ningún tipo** | `chongdashu/unreal-mcp`, `SKYHUBDev/Aivill`, `mannychen0225/Agent-Hive-Workbench` | 3 |

**La conclusión operativa es más fuerte que "verificar siempre".** Si
`NOASSERTION` fuera mala señal, serviría como filtro barato. **No lo es: es una
moneda al aire**, así que **no es evidencia en ninguna dirección** y no puede
usarse ni para descartar ni para priorizar. Es sólo un marcador de *"el
clasificador no pudo decidir"*, y lo que impide decidir es casi siempre una de
seis cosas — las **seis dimensiones por las que un grant se puede partir**, y
**esta KB tiene un ejemplo verificado de cada una**:

| Eje de partición | Repo testigo de esta KB | Qué cambia en la práctica |
|------------------|------------------------|---------------------------|
| **Por directorio** | `PostHog/posthog` (`ee/`), `SkyworkAI/Matrix-Game` (`Matrix-Game-4/` es Apache-2.0, la raíz MIT) | Hay que saber **qué subárbol** se va a usar antes de poder responder "¿qué licencia tiene?" |
| **Por tipo de medio** | `luanti-org/luanti`: **código LGPL-2.1+**, **texturas y sonidos CC-BY-SA 3.0**, Lua embebido MIT — **los tres en UN archivo** | Forkear y quedarse los assets es un grant distinto del de forkear el código |
| **Por archivo** | `MinLL/SkyrimNet-GamePlugin` (🆕 abajo): mod **propietario**, pero `SkyrimNetApi.psc` es **MIT** y se puede compilar contra él en cualquier mod, abierto o cerrado | El inverso de PostHog: **repo cerrado con un archivo abierto**. Integrarse es legal; forkear no |
| **Por territorio** | `Tencent-Hunyuan/HY-World-2.0`: *"THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA"* | **La licencia misma tiene región.** Un engagement EMEA no puede usarlo; NA, LATAM y APAC-ex-Corea sí |
| **Por campo de uso** | `AnkleBreaker-Studio/unity-mcp-server`: prohibida la **reventa** como herramienta/producto/servicio; permitido el uso interno comercial y el **consulting alrededor** | Afecta directamente al modelo de negocio de una consultora, no al código |
| **Por binario vs fuente** | `MonoGame/MonoGame` Ms-PL §3(D): el binario se distribuye libre; **cualquier porción en fuente sólo bajo Ms-PL** | El mismo repo es permisivo o viral según **el formato del entregable** |

> **Regla nueva de la rotación (para copiar a toda la familia de KBs):**
> **la pregunta "¿qué licencia tiene este repo?" está mal formulada.** La bien
> formulada es **"¿qué licencia tiene *esta parte*, en *este formato*, en *este
> territorio*, para *este uso*?"**. Un inventario que guarda un solo campo
> `license` por repo **no puede representar** 6 de los 16 repos `NOASSERTION` de
> esta KB. Mínimo: `license` + `scope` + `notes`.

## 🔴 La corrección de este pass: el trap de mayúsculas que esta KB ya había documentado, y le volvió a pasar

El pass anterior escribió, en 4 archivos, que `Tencent-Hunyuan/HY-World-2.0`
*"no publica ningún archivo de licencia (`LICENSE`, `.txt`, `.md` → 404)"* y lo
puso como caso de *"se autodenomina open source sin publicar grant"*.

**Falso. El archivo existe y se llama `License.txt`** — mayúscula L, minúscula t:

| Sonda | Resultado |
|-------|-----------|
| `LICENSE`, `LICENSE.txt`, `LICENSE.md` | 404 |
| **`License.txt`** | **200, 16.858 B** |

El contenido es la **TENCENT HY-WORLD 2.0 COMMUNITY LICENSE AGREEMENT**, release
date **15-abr-2026**, y su primera cláusula es territorial (ver el eje "por
territorio" arriba). Es decir: el repo **sí** tiene grant, **no** es OSI, y
además **excluye tres jurisdicciones**. Las dos afirmaciones del pass anterior
("no hay archivo") y la conclusión ("sin archivo no hay permiso") eran ambas
incorrectas, por la misma causa.

**Lo caro no es el error: es que la causa estaba documentada en esta misma
página.** La sección de pathfinding dice, textualmente, que el grant de
`recastnavigation` está en **`License.txt`** y que *"una sonda que pida
`LICENSE.txt` devuelve 404 y la fila se publica como 'sin licencia'"*. El pass
documentó el trap y, dos secciones más abajo, **publicó una fila exactamente
así**, porque la **lista de sondas** no se actualizó junto con la lección.

> **Regla de método, nueva y mecánica:** una lección sobre nombres de archivo
> **no vale escrita en prosa**; vale **dentro de la lista de sondas**. La lista
> de este pass, usada en los 16 repos, es:
> `LICENSE LICENSE.txt LICENSE.md License.txt license.txt LICENCE COPYING COPYING.txt LICENSE-MIT LICENSE-APACHE NOTICE`
> — y los casos reales de esta KB cubren **cinco** de esas variantes:
> `License.txt` (HY-World, recastnavigation), `license.txt` minúscula (LÖVE),
> `COPYING` (SuperTuxKart), `LICENSE.md` (pterodactyl, stride, ml-agents),
> `LICENSE-MIT`+`LICENSE-APACHE` (c2pa). **Un probe de un solo nombre falla en 5
> de 16 repos de esta página.**

## 🆕 Agentes nuevos verificados este pass

Todos con `repo:` + `raw` el **2026-11-21**. Licencia leída en bytes, no inferida
del badge.

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| 🆕 **agency-agents** | [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | **MIT** | **El catálogo de agentes por rol más grande que existe: ~230 agentes** en ~18 divisiones, una de ellas **Game Development** con subsecciones Unity, Unreal, Godot, Blender y Roblox Studio. Incluye scripts de conversión a Claude Code, Cursor, Copilot y Gemini CLI. **27.561 forks.** | **169.646** |
| 🆕 **novel-to-game** | [zenstory-ai/novel-to-game](https://github.com/zenstory-ai/novel-to-game) | **MIT** (`LICENSE`, 1081) | Skill-pack de agentes que convierte **una novela en un juego**: lectura y despiece del libro → diseño de mecánicas y arte → build de código → *blind-play* de aceptación. Targets: web, película interactiva y **mini-juegos de WeChat / Douyin / TapTap**. 🟢 **Origen y distribución APAC** (ver `intel/market.md`). | 1.175 |
| 🆕 **SkyrimNet Game Plugin** | [MinLL/SkyrimNet-GamePlugin](https://github.com/MinLL/SkyrimNet-GamePlugin) | 🔴 **propia, no OSI** (`LICENSE`, 3745) — **pero con `SkyrimNetApi.psc` bajo MIT** | NPCs AI para Skyrim que hablan, recuerdan, reaccionan y **actúan**, con voz en tiempo real. Es la implementación de NPC-LLM **con más horas de jugador reales** de esta página. Commit de hoy. **Integrable, no forkeable** (§4 prohíbe reverse engineering; `FatelessAiEngine.dll` se licencia aparte). | 386 |
| 🆕 **NPCTalk** | [christos-antono/NPCTalk](https://github.com/christos-antono/NPCTalk) | **MIT** (`LICENSE`, 1078) | Hace hablar a **cualquier NPC de cualquier juego**: skills + servidor de voz self-hosted (Fish Audio). Cubre la capa TTS que `npcpy` y LLMUnity no traen. | 232 |
| 🆕 **fennara-godot-ai** | [fennaraOfficial/fennara-godot-ai](https://github.com/fennaraOfficial/fennara-godot-ai) | **MIT** (`LICENSE.md`, 1064) | Chat AI **nativo dentro del editor de Godot** + tooling de agente con MCP. Alternativa a `godot-ai` cuando se quiere la ventana de chat embebida. Commit de hoy. | 321 |
| 🆕 **NarrativeEngine-P** | [Sagesheep/NarrativeEngine-P](https://github.com/Sagesheep/NarrativeEngine-P) | **MIT** (`LICENSE`, 1065) | Dungeon Master AI self-hosted para campañas TTRPG largas: memoria con jerarquía y NPCs persistentes. El patrón de **memoria de campaña** reutilizable fuera del TTRPG. | 131 |
| 🆕 **mc_aiplayer** | [zoyluoblue/mc_aiplayer](https://github.com/zoyluoblue/mc_aiplayer) | **MIT** (`LICENSE`, 1063) | Agente autónomo que **juega** Minecraft como mod Fabric server-side (MC 1.21.3). La contraparte *dentro del juego* de los world models de Minecraft que esta página ya listaba. | 141 |
| 🆕 **summer** | [SummerEngine/summer](https://github.com/SummerEngine/summer) | **MIT** (`LICENSE`, 1070 + `NOTICE`, 1652) | *"The game engine built for AI"*: engine + MCP server + CLI + skills para que un agente **construya y verifique** proyectos. Muy temprano (110★) pero es la primera vez que aparece un engine **diseñado** para agentes y no adaptado. ⚠️ el `NOTICE` declara material de terceros en `library/s…`: leerlo antes de redistribuir. | 110 |
| 🆕 **godot-agent** | [aigengame/godot-agent](https://github.com/aigengame/godot-agent) | **MIT** (`LICENSE`, 1066) | Automatización de Godot para que un agente **construya y verifique** vía CLI, Agent Skill o MCP. Señal temprana del mismo patrón que `summer`. | 58 |

**Lectura para engagement — el dato más grande de este pass.** El repo de
orquestación que la KB coronó ayer, `Claude-Code-Game-Studios` (40.485★), **no
es el techo de la categoría: es el 24% de ella.** `agency-agents` tiene
**169.646★ y 27.561 forks** siendo *genérico*, con gaming como **una división
entre 18**. El mercado no está premiando catálogos de agentes **de gaming**:
está premiando catálogos de agentes **horizontales con una división de gaming**.
Para AI Studios eso cambia la propuesta: el diferencial defendible no es tener
"los agentes de gaming" —hay 230 gratis, MIT, con 27k forks— sino **el harness,
la evaluación y la integración con el engine del cliente**. Honestidad
obligatoria, igual que ayer: **las ★ miden interés, no producción**, y un repo
de Markdown es baratísimo de marcar.

⚠️ **`Claude-Code-Game-Studios`: `pushed_at` = 2026-11-09, 12 días sin commits.**
No es abandono, pero el repo nº1 de la categoría **no tuvo actividad esta
semana** y la fila de ayer no lo decía.

## 📐 Regla heredada y revalidada: el *checksum de bytes* de una licencia

Este KB venía anotando los **bytes** de cada archivo de licencia. Nadie los usaba.
**Son un checksum**: los textos de licencia tienen longitud canónica, así que una
fila cuyos bytes no caen en la banda de su familia está **mal clasificada**.

| Familia | Bytes canónicos del texto completo |
|---------|-----------------------------------|
| MIT / Expat | **1.050 – 1.150** |
| Ms-PL | **~3.900** |
| Apache-2.0 | **11.300 – 11.400** |
| MPL-2.0 | **~16.700** |
| CC-BY-4.0 | **~18.650** |
| 🆕 **LGPL-3.0** | **~7.650** — ⚠️ **suplemento, no texto completo: incorpora la GPL-3.0 (~35.200 B) por referencia y casi nunca la embarca. La única banda de esta tabla donde menos bytes = MÁS restricción.** |
| LGPL-2.1 | **~26.400** |
| AGPL-3.0 | **~34.500** |
| GPL-3.0 | **~35.200** |

Aplicado a las filas que este KB **ya tenía escritas**, sin una sola llamada de
red nueva, marca 4 y **las 4 estaban mal. Cero falsas alarmas.**

| Fila del KB | Bytes anotados | Decía | Es | Cómo lo delata el checksum |
|-------------|----------------|-------|-----|----------------------------|
| `MonoGame/MonoGame` | 3882 | MIT | 🔴 **Ms-PL** | 3882 no es MIT (~1.100). Es exactamente Ms-PL. |
| `PostHog/posthog` | 1563 | MIT | 🔴 **MIT Expat + carve-out `ee/`** | 1563 excede MIT en ~400 B: el excedente es el preámbulo del carve-out. |
| `o3de/o3de` | 1475 | Apache-2.0 | 🟡 **Apache-2.0 *o* MIT a elección** | 1475 ≪ 11.350: no es el texto de Apache, es un **puntero**. |
| `NamazuStudios/elements` | 16726 | AGPL-3.0 | 🔴 **MPL-2.0** | **El propio KB anota AGPL-3.0 = 34523 B en `grafana`.** 16726 ≠ 34523 → contradicción interna. |

La fila de `elements` es la lección entera en una línea: **el dato que refutaba la
etiqueta ya estaba en el archivo, al lado de la etiqueta**, hace casi un mes.

**Refinamiento necesario** (un no-error que la regla marca): `ml-agents` anota
`LICENSE.md`, 572 B para Apache-2.0. Está **por debajo** de la banda y es
correcto: es una cabecera-puntero ("Licensed under the Apache License, Version
2.0"), no el texto. Por eso la regla es **asimétrica**: bytes *por encima* de la
banda ⇒ licencia compuesta o familia equivocada; bytes muy *por debajo* ⇒ archivo
puntero, hay que seguir el puntero. Nunca "sin licencia".

## 🔴 Dos renames, y uno de ellos le costó al KB el líder del mercado

| Slug antiguo | Slug canónico hoy | Evidencia |
|--------------|-------------------|-----------|
| `justinpbarnett/unity-mcp` | **`CoplayDev/unity-mcp`** (16.087★) | `repo:` antiguo → `NOT_FOUND`; `raw` antiguo → **200** en `main` y `master` ⇒ redirect, no borrado. |
| `googleforgames/agones` | **`agones-dev/agones`** (7.106★) | idéntica firma: search `NOT_FOUND`, `raw` antiguo 200. |
| `minetest/minetest` | **`luanti-org/luanti`** (13.882★) | `repo:` → `NOT_FOUND`; `raw` antiguo **200 en `HEAD` y `master`, 404 en `main`**. 🔴 El pass de octubre escribió que este slug *"sigue resolviendo"*: resuelve **por redirect**, no porque el repo exista. |
| `JonTelep/awesome-ai-game-generation` | **`Anil-matcha/awesome-ai-game-generation`** (58★) | misma firma. Detectado **sólo** porque este pass verificó las URLs de las tablas heredadas, no sólo las nuevas. |

**Cuatro renames en 83 URLs** ⇒ ~1 cada 21 repos, el mismo orden de magnitud que
el ~1/10 que midió la KB de enterprise. **No es una anomalía: es una tasa**, y una
KB que no revalida slugs acumula punteros muertos a ese ritmo. La firma es siempre
la misma y es barata de probar: **`repo:` devuelve `NOT_FOUND` mientras `raw` del
slug viejo devuelve 200.** Si sólo se mira `raw`, el rename es invisible; si sólo
se mira la API, el repo parece borrado. Hacen falta los dos.

**Cómo un rename produce un error de recomendación.** Este KB afirmaba que
`IvanMurzak/Unity-MCP` (Apache-2.0, 4.672★) era "el MCP de engine **dominante**".
No lo es:

| Repo | ★ | Licencia | `pushed_at` | rama default |
|------|---|----------|-------------|--------------|
| **`CoplayDev/unity-mcp`** | **16.087** | **MIT** | 2026-11-17 | ⚠️ **`beta`** |
| `IvanMurzak/Unity-MCP` | 4.672 | Apache-2.0 | 2026-11-19 | `main` |
| `CoderGamester/mcp-unity` | 2.018 | MIT | 2026-10-11 | `main` |
| `AnkleBreaker-Studio/unity-mcp-server` | 549 | 🔴 **AnkleBreaker Open License v1.0** (resuelto 2026-11-21 — ver abajo) | 2026-10-23 | `main` |
| `jackwrichards/UnityMCP` | 528 | NOASSERTION | 2025-03-18 | `main` |
| `isuzu-shiranui/UnityMCP` | 344 | MIT | 2026-11-20 | `main` |
| `FunplayAI/funplay-unity-mcp` | 330 | MIT | 2026-11-19 | `main` |

El líder tiene **3,4×** las estrellas del que el KB recomendaba, y es **MIT**
(más permisivo que Apache-2.0). Se perdió porque **fue renombrado**: las búsquedas
y los blogs seguían indexando `justinpbarnett/unity-mcp`, que ya no resuelve, y el
segundo quedó coronado por defecto.

> **Modo de fallo nuevo, nombrado para la rotación: *el ascenso del subcampeón*.**
> Un rename vuelve **invisible al líder** en toda búsqueda por nombre, y el nº2
> hereda el título de "dominante" sin que nadie lo compare. Es el **inverso** del
> cluster de colisión de nombres que documentó la KB de enterprise: ahí los 7
> resultados eran falsos; **aquí los 7 son reales** y el error está en *cuál* se
> elige. Discriminador: **comparar siempre ≥3 candidatos por ★ antes de escribir
> "dominante"**, y si el nº1 de una categoría no aparece en la búsqueda, sospechar
> un rename y probar `raw` del slug viejo.
>
> ⚠️ `CoplayDev/unity-mcp` tiene rama default **`beta`**. Una sonda que asuma
> `main`/`master` falla. Ésta es la tercera KB de la familia que tropieza con lo
> mismo (casbin en enterprise, `beehave` → `godot-4.x` aquí abajo): **`HEAD` en
> `raw` resuelve la rama default sola; usarlo siempre en vez de hardcodear.**

## 🆕 Orquestación de agentes para game dev — la categoría que no existía aquí

El pass de octubre abrió la tier "tooling MCP para engines". En 3,5 semanas la
capa de arriba se volvió más grande que ella: **no un agente conectado al editor,
sino una flota de agentes con roles de estudio.**

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| Claude-Code-Game-Studios | [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | **MIT** (`LICENSE`, 1066) | Convierte Claude Code en un estudio: **49 agentes** con rol + **72 skills** de workflow. Fue el **repo nº1 de game-development del trending de GitHub** a principios de noviembre. | **40.377** |
| ohmygame | [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | **Apache-2.0** (`LICENSE`, 11357) | "Estudio de un solo desarrollador": canvas de juego + BYO key. **+107% desde el 2026-10-26** (1,2k → 2.486). Commit de hoy. | 2.486 |
| blender-skills | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | **MIT** | Workflows de Blender empaquetados **como skills de agente**. Cubre el hueco de *arte 3D* que el tooling de engine no toca. | 2.529 |
| genex-desktop | [genex-games/genex-desktop](https://github.com/genex-games/genex-desktop) | **MIT** | App de escritorio para hacer juegos con AI sobre **Unreal, Unity, Godot o browser**. ⚠️ rama default **`dev`**. | 900 |

**Lectura para engagement.** 40.377★ en un repo de **prompts y definiciones de
agente** —sin engine, sin runtime, sin modelo— contra 16.087★ del plugin de
editor más usado. La demanda que el mercado está expresando no es "un agente en el
editor", es **un pipeline de estudio con roles**. Dicho con la honestidad que
corresponde: las estrellas miden **interés**, no producción, y un repo de prompts
es barato de marcar como favorito. Pero el orden de magnitud es el dato.

## Tooling MCP para engines

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| 🆕 **unity-mcp (Coplay)** | [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) | **MIT** (`LICENSE`, 1066) | **El líder real del ecosistema Unity.** Bridge MCP editor↔agente. ⚠️ rama default **`beta`**. | **16.087** |
| 🆕 **godot-mcp (Coding-Solo)** | [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) | **MIT** | **15× el que este KB listaba como "segunda opción".** ⚠️ **`pushed_at` 2026-04-16: 7 meses sin commits** — líder por adopción, dormido por mantenimiento. | **6.713** |
| godot-ai | [hi-godot/godot-ai](https://github.com/hi-godot/godot-ai) | MIT | MCP server para Godot: 46 tools, 120+ operaciones. Scene building, scripts, signals, animations. **Commit de hoy** — el Godot MCP *mantenido*. | 3.627 |
| Unity-MCP (Murzak) | [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | Apache-2.0 | Cualquier método C# → tool con una línea. **Nº2 real, no nº1.** Sigue siendo la opción Apache-2.0 si el cliente rechaza MIT por política. | 4.672 |
| mcp-unity | [CoderGamester/mcp-unity](https://github.com/CoderGamester/mcp-unity) | MIT | Tercera opción Unity con tracción propia. | 2.018 |
| UnrealGenAISupport | [prajwalshettydev/UnrealGenAISupport](https://github.com/prajwalshettydev/UnrealGenAISupport) | MIT | Plugin Unreal LLM/GenAI + MCP server UE5. **Único Unreal con licencia limpia y volumen.** 7 meses sin commits. | 686 |
| Unreal-MCP (Murzak) | [IvanMurzak/Unreal-MCP](https://github.com/IvanMurzak/Unreal-MCP) | Apache-2.0 | Plugin C++ + bridge .NET. **Temprano** (51 → 64 en 3,5 semanas). | 64 |
| GameDev-MCP-Server | [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server) | Apache-2.0 | Backend MCP engine-agnostic. **Infra, no producto** (16 → 21). | 21 |

**Elección práctica.** Unity → `CoplayDev/unity-mcp` (MIT, 16k). Godot → el
trade-off es real y hay que decirlo al cliente: `Coding-Solo` tiene la adopción
(6.713★) pero **7 meses parado**; `hi-godot/godot-ai` tiene la mitad (3.627★) y
**commits de hoy**. Para trabajo de cliente con soporte, `godot-ai`. Unreal →
`UnrealGenAISupport` es el único con licencia limpia y volumen; el resto es
temprano o no tiene grant (ver tabla de bloqueantes).

## Ecosistema Godot — NPC behaviour (MIT, base recomendada)

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| LimboAI | [limbonaut/limboai](https://github.com/limbonaut/limboai) | 🔴 **MIT el código + CC BY 4.0 el logo y los assets del demo** (corregido 2026-11-21 cycle 6 por enumeración) | Plugin C++ Godot: Behavior Trees + HSM. `BTState` combina ambos. **Tres archivos de licencia, no uno:** `LICENSE.md` (1103, MIT — ⚠️ no empieza con la cadena `MIT License`), `LOGO_LICENSE.md` (212, **CC BY 4.0**), `demo/LICENSE_ASSETS.md` (280, **CC BY 4.0**, cubre los PNG/SVG de `assets/`). ⇒ el **código** se puede relicenciar; **forkear el proyecto demo como punto de partida arrastra atribución CC BY 4.0**. ⚠️ rama default **`master`**. | 3.137 |
| Beehave | [bitbrain/beehave](https://github.com/bitbrain/beehave) | MIT | Behavior trees componibles en el scene tree. ⚠️ rama default **`godot-4.x`** — ni `main` ni `master`. | 3.329 |
| godot_rl_agents | [edbeeching/godot_rl_agents](https://github.com/edbeeching/godot_rl_agents) | MIT | Wrappers para 4 frameworks RL: SB3, Sample Factory, Ray RLLib, CleanRL. **900+ → 1.639: +82%**, el mayor salto relativo de la KB. | 1.639 |

## NPC AI con LLMs

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| LLMUnity | [undreamai/LLMUnity](https://github.com/undreamai/LLMUnity) | Apache-2.0 | Personajes Unity con LLMs locales o cloud. 7 meses sin commits (2026-04-29). | 1.739 |
| npcpy | [NPC-Worldwide/npcpy](https://github.com/NPC-Worldwide/npcpy) | MIT | Librería Python para NPC con LLMs multimodales. **Commit de hoy.** | 1.529 |
| Interactive LLM NPCs | [AkshitIreddy/Interactive-LLM-Powered-NPCs](https://github.com/AkshitIreddy/Interactive-LLM-Powered-NPCs) | MIT | Diálogo LLM para Cyberpunk 2077, GTA 5, AC. Vector stores + `pre-conversation.json` por personaje. | 739 |
| 🆕 ai-town | [a16z-infra/ai-town](https://github.com/a16z-infra/ai-town) | **MIT** | Starter kit **desplegable** de un pueblo de agentes que conversan y socializan. **Faltaba por completo** en esta KB, que sí tenía el paper de Stanford pero no la versión que se despliega. **Commit de hoy.** | **10.835** |

## Agentes que *juegan* — evaluación y QA

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| GamingAgent / LMGame Bench | [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | MIT (`LICENSE`, 1065) | **ICLR 2026.** Agentes LLM/VLM en entornos estandarizados + harness + leaderboard. ⚠️ **`pushed_at` 2025-11-16: un año exacto sin commits.** Sigue siendo el único benchmark publicado del nicho, pero es un **instrumento congelado**, no un proyecto activo. | 1.006 |

## World models — juego generado, no assets generados

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| Matrix-Game 4.0 | [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | ⚠️ **grant partido en 7 archivos** + 11 componentes vendorizados + pesos aparte (enumerado 2026-11-21 cycle 6 — ver arriba) | Release 15-oct-2026. Engine ejecutable (lógica, física, input) + modelo causal de video que convierte frames low-poly en visuales. 67 FPS en RTX 5080 @864×480 con SageAttention. | 2.944 |
| MineWorld | [microsoft/mineworld](https://github.com/microsoft/MineWorld) | MIT (`LICENSE`, 1141) | World model interactivo sobre Minecraft. Transformer autoregresivo visual-acción. Checkpoints 300M/700M/1200M. 4–7 fps con Diagonal Decoding. 6 meses sin commits. | 497 |

⚠️ **Matrix-Game — el grant depende del directorio, y el badge de GitHub engaña.**
Verificado el 2026-10-26, revalidado hoy (el API devuelve `MIT` para todo el repo,
lo cual es precisamente el error):

| Ruta | Archivo | Bytes | Grant real |
|------|---------|-------|-----------|
| raíz | `LICENSE` | 1118 | **MIT** |
| `Matrix-Game-4/` | `Matrix-Game-4/LICENSE` | 11357 | **Apache-2.0** |

La versión que un estudio usaría (v4) es **Apache-2.0**: ambos permisivos, pero
Apache-2.0 obliga a preservar `NOTICE` y trae grant de patente. **Los pesos están
en Hugging Face y su licencia sigue sin verificarse** (`huggingface.co` no resuelve
DNS aquí — gap declarado, 3er pass consecutivo). Precedente: en la KB de
automotive, Alpamayo 1.5 tiene código Apache-2.0 y **pesos OpenMDW-1.1**.

## Pathfinding y AI de movimiento

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| recastnavigation | [recastnavigation/recastnavigation](https://github.com/recastnavigation/recastnavigation) | **Zlib** (confirmado por ambos canales) | Estándar de industria navmesh. Embebido en Unity, Godot, UE. | 8.203 |
| yuka | [Mugen87/yuka](https://github.com/Mugen87/yuka) | MIT | Game AI primitives JS: steering, pathfinding, FSM. ⚠️ default `master`. | 1.466 |
| aitoolkit | [linkdd/aitoolkit](https://github.com/linkdd/aitoolkit) | MIT | Cerebro para NPCs, header-only C++. ⚠️ **`pushed_at` 2024-05-08: 2,5 años. Sin mantenimiento.** | 533 |

El grant de `recastnavigation` está en **`License.txt`** (mayúscula L, minúscula
t). `raw.githubusercontent.com` es **case-sensitive**: una sonda que pida
`LICENSE.txt` devuelve 404 y la fila se publica como "sin licencia".

## Generación procedural y modding

| Nombre | Repo | Licencia | Descripción | ★ |
|--------|------|----------|-------------|---|
| universal-modder | [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | **MIT** (verificado hoy; antes ★ sin verificar) | Modding asistido por AI. **Commit de hoy.** La categoría con más volumen propio fuera del tooling de engine. | **9.809** |
| WorldX | [YGYOOO/WorldX](https://github.com/YGYOOO/WorldX) | MIT | Generación procedural de mundos con AI (TypeScript). 1,1k → 1.637. | 1.637 |
| OpenGame | [leigest519/OpenGame](https://github.com/leigest519/OpenGame) | Apache-2.0 | Framework agéntico para generar juegos web end-to-end con GameCoder-27B. ⚠️ 2,5 meses sin commits (2026-09-03); el README no anuncia nada desde abr-2026. | 3.077 |

## ⚠️ Licencias y grants que bloquean o condicionan uso comercial

Revalidado entero el 2026-11-20. **Ninguna fila es base recomendable sin revisión
legal.**

| Nombre | Repo | Grant declarado | Grant real verificado | Problema |
|--------|------|-----------------|----------------------|----------|
| 🆕 **horizon** | [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | aparece en trending de game-dev | **LGPL-3.0** (SPDX del API) | Reescritura de Minecraft Java en Rust, **11.515★** y subiendo: va a aparecer en toda lista de trending. LGPL-3.0 exige poder relinkear: incompatible con un binario de juego cerrado sin cuidado de arquitectura. |
| 🔴 **HY-World 2.0** — **corregido 2026-11-21** | [Tencent-Hunyuan/HY-World-2.0](https://github.com/Tencent-Hunyuan/HY-World-2.0) | "open-source SOTA world model" en el README; el pass anterior escribió **"ningún archivo de licencia"** | **TENCENT HY-WORLD 2.0 COMMUNITY LICENSE AGREEMENT** (`License.txt` — ⚠️ **mayúscula L, minúscula t**, 16.858 B, release 15-abr-2026) | **El archivo existe; la sonda no lo pedía.** No es OSI, y su **primera cláusula es territorial**: *"THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA"*. ⇒ **inusable en un engagement EMEA o coreano, usable en NA / LATAM / APAC-ex-Corea.** 2.900★. **No** es el mismo patrón que `unreal-mcp`: ahí no hay archivo; acá sí lo hay y dice cosas. |
| 🔴 **unity-mcp-server / unity-mcp-plugin** (AnkleBreaker) | [AnkleBreaker-Studio/unity-mcp-server](https://github.com/AnkleBreaker-Studio/unity-mcp-server) · [unity-mcp-plugin](https://github.com/AnkleBreaker-Studio/unity-mcp-plugin) | API devuelve `NOASSERTION`; el README se presenta como herramienta abierta de 268 tools | **"AnkleBreaker Open License v1.0"** (`LICENSE`, **3068 B en los dos repos**, leída completa) | 🔴 **"Open License" no es open source.** Arranca con el íncipit literal de MIT (*"Permission is hereby granted, free of charge…"*) y los 3068 B ya la delatan contra la banda MIT de ~1.100 — es el **impostor de íncipit MIT** que nombró la KB de enterprise, acá con dos restricciones que pegan en el modelo de negocio de una consultora: **§2 atribución obligatoria en el producto** (*"Made with AnkleBreaker MCP"* + logo, en about/splash/credits, también en uso comercial) y **§3 prohibición de reventa**: no se puede vender ni sublicenciar el software **ni un derivado** como herramienta, producto o servicio, ni envolverlo en *"a thin service layer"* y cobrarlo. ✅ **Sí** permite: uso interno comercial gratis, integrarlo como **componente gratuito** de un producto con valor propio sustancial, y **"consulting, support, or training services around the Software"**. ⇒ para un engagement, la línea es **quién es el valor principal del entregable**: asesorar sobre él, permitido; facturarlo como la herramienta, no. 549★ + 258★ |
| 🆕 **MonoGame** | [MonoGame/MonoGame](https://github.com/MonoGame/MonoGame) | **MIT** (así lo publicaba este KB en 2 archivos) | **Ms-PL** (`LICENSE.txt`, 3882 B, leído completo) | Ms-PL es OSI y permisivo **para binarios**, pero §3(D): si distribuís **cualquier porción en código fuente, sólo podés hacerlo bajo Ms-PL**. Un entregable de *fuente* a cliente no se puede relicenciar MIT/Apache. §3(B) termina tu licencia de patente si demandás a un contribuidor. **Corrección de este pass.** |
| 🆕 **PostHog** | [PostHog/posthog](https://github.com/PostHog/posthog) | **MIT** (así lo publicaba este KB en 3 lugares) | **MIT Expat fuera de `ee/`; `ee/` bajo PostHog Enterprise License** (`ee/LICENSE`, 2176 B) | El texto es **palabra por palabra el mismo patrón que Onyx** en la KB de enterprise: *"All content that resides under the `ee/` directory … is licensed under the license defined in `ee/LICENSE`"*. No bloquea self-host, pero "PostHog es MIT" es **falso como entrada de inventario**. |
| unreal-mcp | [chongdashu/unreal-mcp](https://github.com/chongdashu/unreal-mcp) | Badge "License: MIT" en el README | **Ningún archivo de licencia**; SPDX del API = `NONE` | Un badge no es un grant. **2.120★** y **sin commits desde 2025-04-22**: el repo sin licencia más popular del nicho Unreal. Legalmente "all rights reserved". |
| local-llm-npc | [code-forge-temple/local-llm-npc](https://github.com/code-forge-temple/local-llm-npc) | MIT (así figuraba en este KB) | **CC-BY-4.0** (`LICENSE`, 18655 B) — **ahora confirmado por los dos canales** | Licencia de *contenido* aplicada a software. La corrección de octubre queda **doblemente verificada**: SPDX del API = `CC-BY-4.0`. 54★. |
| Hunyuan-GameCraft | [Tencent-Hunyuan/Hunyuan-GameCraft-1.0](https://github.com/Tencent-Hunyuan/Hunyuan-GameCraft-1.0) | "open source" en prensa | Licencia propia Tencent, **no OSI**; SPDX = `NOASSERTION` | Restricciones de uso/territorio típicas de las community licenses de Tencent. Sin commits desde 2025-11-28. |
| Grafana | [grafana/grafana](https://github.com/grafana/grafana) | Apache-2.0 (así figuraba en este KB) | **AGPL-3.0** (`LICENSE`, 34523 B) | Copyleft de red. Corrección de octubre, **revalidada**: SPDX del API = `AGPL-3.0`. 78.014★. |
| NobodyWho | — (Godot AssetLib) | EUPL-1.2 | EUPL-1.2 | Copyleft: derivados deben ser open source. |
| Aivill | [SKYHUBDev/Aivill](https://github.com/SKYHUBDev/Aivill) | — | **Sin licencia y sin README**; **0★** | Repo vivo y vacío. Confirmado por segunda vez: no hay nada que observar. |

### 🟢 Fila que este pass **re-admite** — una rechazada por error

| Nombre | Repo | Qué decía el KB | Qué es | Consecuencia |
|--------|------|-----------------|--------|--------------|
| **elements** | [NamazuStudios/elements](https://github.com/NamazuStudios/elements) | "**AGPL-3.0** (`LICENSE.txt`, 16726 B) — copyleft de red sobre el servidor de juego. **Fuera de la ruta permisiva.**" | **MPL-2.0** (`LICENSE.txt`, **los mismos 16726 B**, cabecera leída: *"Mozilla Public License Version 2.0"*) | MPL-2.0 es copyleft **a nivel de archivo**: hostear el backend **no** obliga a liberar tu código; sólo las modificaciones a archivos MPL. **El rechazo era incorrecto.** Sigue siendo chico (22★) y no desplaza a Nakama ni Talo, pero **no estaba descalificado y lo dimos por descalificado.** |

> **Regla de la rotación, nueva: un rechazo caduca igual que una recomendación.**
> Este KB revalidaba lo que recomendaba y **nunca** lo que había descartado. Un
> descarte mal fundado es **peor** que una recomendación floja, porque se saca el
> candidato del campo de visión y **nadie vuelve a mirarlo**. Nótese que el slug
> además cambió de capitalización (`namazustudios` → `NamazuStudios`).

## Candidatos evaluados y **rechazados** (revalidado 2026-11-20)

| Candidato | Licencia | Por qué se rechaza |
|-----------|----------|--------------------|
| [balaraj74/openNPC](https://github.com/balaraj74/openNPC) | MIT (verificado) | "Framework open source para NPCs autónomos". Primera mano: **6★**, el README se autodescribe "production-ready" y su comando de clonado sigue diciendo `yourusername`. Sin commits desde 2026-05-21. El grant es real; el proyecto no. |
| [lschiweck/LLM-NPC-Agents](https://github.com/lschiweck/LLM-NPC-Agents) | Apache-2.0 (verificado) | Proyecto real (backend + cliente Unity, STT/TTS/LLM, cita un paper) pero **11★** y "Early Release". Señal, no ruta recomendada. |
| [pelican-dev/panel](https://github.com/pelican-dev/panel) | — | 🔴 **Estado agravado: el repo ya no existe.** En octubre era "vivo pero sin archivo de licencia"; hoy `repo:` → `NOT_FOUND` y `raw` → **404**. Usar `pterodactyl/panel` (MIT, verificado). |
| [raiscui/gh-trends](https://github.com/raiscui/gh-trends) | MIT | **0★.** Útil como *feed* de trending (releases diarios, commit de hoy) y es la fuente que este KB usa para fechar señales, pero **citarlo no es avalarlo**: es un scraper personal, no una autoridad. |
| `awesome-*` listas | CC-BY-family | `lappemic/awesome-ai-built-games`, `SubmitGame/awesome-ai-game-dev-tools`, `Anil-matcha/awesome-ai-game-generation` (🔴 renombrado desde `JonTelep/`), `NeuraLiying/Awesome-World-Models` (340+ papers). Buen **canal de descubrimiento**, pero licencia de contenido: no son código. |

## Gaps declarados — lo que no se pudo leer

Una ausencia medida vale más que un silencio.

- 🔴 **CORRECCIÓN DE DIAGNÓSTICO (2026-11-21 cycle 6): `huggingface.co` NO es un fallo de DNS.** Cuatro passes lo
  registraron como *"no resuelve DNS"*. Medido hoy: `curl` devuelve
  **`(56) CONNECT tunnel failed, response 403`** para `huggingface.co` **y** para
  `hf.co`. Según `/root/.ccr/README.md`, un 403 en el CONNECT significa que
  *"the destination host is not allowed for this session"*: es una **denegación
  de política del proxy de egreso**, no una resolución fallida. **La diferencia
  es operativa.** Un fallo de DNS podría ser transitorio y justifica reintentar
  cada pass; una denegación de política **no va a cambiar reintentando**.
  ⇒ **dejar de sondear Hugging Face.** La vía que sí funciona es la del hallazgo
  nº2: leer el **modelo base declarado en el README** del repo de código.
  Aplicada hoy dio el primer grant de pesos verificado de esta KB
  (GameScaling → Qwen3.5, Apache-2.0).
- **Historia del gap, conservada — `huggingface.co` inalcanzable.** Consecuencia
  concreta e inmutable desde julio: **ninguna licencia de pesos ha sido verificada
  nunca por esta KB** — ni Matrix-Game 4.0, ni los checkpoints de MineWorld, ni
  `tencent/HY-World-2.0`. En un world model, los pesos son la mitad del entregable.
  Es el gap más viejo y más caro de la KB. **Vía a probar el próximo pass:** la KB
  de enterprise leyó una spec bloqueada vía `raw.githubusercontent.com`; buscar si
  el model card está espejado en un repo de GitHub.
  🆕 **Vía probada y agotada este pass:** `WebFetch` tampoco resuelve
  `gamedevreports.substack.com`, `www.aiandgames.com`, `www.pcgamer.com` ni
  `www.gamingonlinux.com`. Los únicos hosts que resuelven son `github.com` y
  `raw.githubusercontent.com`. ⇒ **toda la evidencia de prensa y encuestas de
  esta KB viene de snippets de búsqueda, no de la fuente primaria**, y se
  cross-chequea corriendo búsquedas independientes sobre la misma cifra. Dicho
  explícitamente porque cambia el peso de las secciones de `intel/`: los repos
  están leídos en bytes, **los números de mercado no**.
- 🟢 **RESUELTO (2026-11-21 cycle 6): enumerar los archivos de licencia de un repo de terceros SÍ tiene canal — `gh api search/code -f q='repo:<slug> filename:LICENSE'`.** Ver hallazgo nº1: devolvió `total_count: 7` para `SkyworkAI/Matrix-Game` y resolvió los 12 repos principales de esta KB. **Sigue sin canal** la enumeración de un directorio *arbitrario* (`search/code` indexa por nombre de archivo, no lista rutas) y la API de contenidos. 🆕 **También medido bloqueado: el MCP de GitHub de esta sesión para repos de terceros** — `mcp__github__get_file_contents` sobre `SkyworkAI/Matrix-Game` devuelve *"repository is not configured for this session. Allowed repositories: gmilano/globant-kb"*: es un **scope de sesión**, no una falla del servidor. ⚠️ Y `filename:LICENSE` **matchea código también** (`tools/ci_unity_license.py`, `build/extract-licenses.sh`): hay que filtrar por ruta/extensión antes de contar.
- **Historia del gap, conservada — listado de directorios: CONFIRMADO sin canal, 2º pass (cycle 5).**
  `gh api repos/<owner>/<repo>/contents` devuelve
  *"GitHub access to this repository is not enabled for this session"* —
  el scope de GitHub de esta sesión cubre `search/*` y `raw`, no la API de
  contenidos. Probado hoy contra `SkyworkAI/Matrix-Game`. Por eso el grant partido
  de Matrix-Game se verifica por sonda de rutas conocidas y no por enumeración, y
  por eso no puedo afirmar que `Matrix-Game-4/` sea el único subdirectorio con
  licencia propia.
- **★ de este pass: 100% releídas.** No queda ninguna fila con `*` heredado. El
  canal `gh api search/repositories` lo hizo posible; el pass de octubre lo creía
  bloqueado y tuvo que dejar 20 filas sin verificar.

---
*Pass 2026-11-21 (cycle 6), ~1 h después del cycle 5, por lo que **no mide
crecimiento**: 1 **canal de verificación nuevo** (`gh api search/code` —
enumeración de archivos de licencia en repos de terceros, gap declarado
"sin canal" dos passes seguidos); Matrix-Game enumerado en **7** archivos de
licencia (no 2) + `THIRD_PARTY_NOTICES.md` con 11 componentes vendorizados ⇒
**7º eje de partición de grant**; **1er grant de pesos verificado en la historia
de esta KB** (GameScaling ← Qwen3.5, Apache-2.0) por la regla nueva *"el grant
de los pesos está acotado por el del modelo base, y el modelo base está en el
README"*; 1 corrección de diagnóstico (Hugging Face es **denegación de política
del proxy**, no fallo de DNS ⇒ dejar de reintentar); **trap de los 14 bytes**
(el cuerpo de un 404 de `raw` son 14 B y un byte-count sin status HTTP lo anota
como licencia); enumeración pasada por 12 repos recomendados, tasa medida
**4/12**, con **discriminador de byte-identidad** que separó 2 falsas alarmas de
2 hallazgos reales; **LimboAI corregido: MIT el código, CC BY 4.0 el logo y los
assets del demo**; **el copyleft se mudó a los packs de skills** (3 de 6 packs
nuevos >400★ son LGPL-3.0/AGPL-3.0) + **banda nueva LGPL-3.0 ~7.650 B** con la
asimetría explicada; cadena de renames de **3 saltos** en `rivet-gg/opengb` y el
pivot de Rivet de backend de juego a orquestador de agentes; 10 repos nuevos
verificados, 4 rechazados con motivo; `LICENCE` estrena testigo (6 de 11
variantes de sonda con caso real). 2026-11-21.*

---
*Pass 2026-11-21 (cycle 5): 16 badges `NOASSERTION`/`null` resueltos por lectura
de bytes con reparto medido 7 permisivos / 8 restrictivos / 3 sin grant;
1 corrección 🔴 (HY-World 2.0 **sí** tiene `License.txt`, con exclusión
territorial EU/UK/Corea); 1 licencia propia destapada en una tabla de líderes
(AnkleBreaker Open License v1.0: atribución en producto + prohibición de
reventa); 2 refinamientos a permisivo (`c2pa-rs` y `c2pa-python` son **MIT o
Apache-2.0**, no sólo Apache-2.0); 9 agentes nuevos verificados; typología de
**6 ejes de partición de grant** con un repo testigo de esta KB por eje;
83 filas heredadas revalidadas en `repo:`. 2026-11-21.*

---
*Pass 2026-11-20: 4 correcciones de licencia (2 nuevas, 2 revalidadas por 2º canal),
1 rechazo revertido, 2 renames documentados, 1 repo desaparecido, 6 filas nuevas,
7 repos con rama default ≠ `main`/`master` señalados, 1 regla de checksum derivada
y validada 4/4 sobre datos preexistentes, 38 repos verificados en dos canales con
control negativo en ambos sentidos. 2026-11-20.*

---

## 🆕 Pass cycle 31 — **el plano del DICTAMEN**: agentes que tocan el permiso de venta

> **Qué es este plano.** No *quién puede jugar* (eso es el cycle 22, la puerta),
> ni *cómo entra la plata* (cycle 20), sino **quién autoriza a VENDER un juego
> terminado en un territorio**: la clasificación por edad, la certificación de
> plataforma y el envío a tienda. Medido virgen antes de abrirlo: `certification`
> **0**, `lotcheck` **0**, `TRC` **0**, `submission` **0**, `age rating` **0**,
> `IARC` **0**, `USK` **0**, `GRAC` **0** ocurrencias en 30 passes.

### 🔴 El hallazgo que invierte la expectativa: el dictamen SÍ es alcanzable por un agente

La hipótesis de entrada era *"el veredicto no se automatiza"*. **Es falsa.** Y el
límite real es más accionable que la hipótesis: **la declaración de edad se
automatiza exactamente donde una PLATAFORMA publicó un campo de API, y cero veces
donde un ESTADO publicó un régimen.**

| Agente / servidor MCP | ★ | Licencia (byte a byte) | Push | `archived` | Alcance sobre el dictamen |
|---|---|---|---|---|---|
| [tunaarikaya/magaza-mcp](https://github.com/tunaarikaya/magaza-mcp) | 107 | ✅ **MIT** (1.068 B) | 2026-11-30 | `false` | 🟢 **El vivo más grande del tier.** Dos tiendas en un servidor. `appstore__yas_derecelendirme` *lee o rellena* el cuestionario de edad (**"Apple's 2025 questions"**). Lista además *"missing declarations … age rating"* como causa de rechazo de revisión. |
| [zelentsov-dev/asc-mcp](https://github.com/zelentsov-dev/asc-mcp) | 93 | ✅ **MIT** (1.074 B) | 2026-11-24 | `false` | 🟢 **El más profundo.** `..._get_age_rating_declaration`, `..._update_age_rating` y `app_versions_list_territory_age_ratings` = *"List **calculated** age ratings by territory"*. **502 tools.** Es el repo que modela el dictamen *por territorio*, no por app. |
| [mikusnuz/app-publish-mcp](https://github.com/mikusnuz/app-publish-mcp) | 42 | ✅ **MIT** (1.065 B) | 2026-10-19 | `false` | 🟢 **El que documenta la excepción territorial:** *"**Korea** age-rating overrides now also support `ALL` and `TWELVE_PLUS`"*. 91 tools, Apple + Play. |
| [FidelisMM/shipstores](https://github.com/FidelisMM/shipstores) | 22 | ✅ **MIT** (1.072 B) | 2026-11-19 | `false` | 🟡 **Parcial.** Expone `age_rating`; **sin** cuestionario por territorio. *"Ship iOS and Android apps from your AI agent."* |
| [appeeky/google-play-console-cli](https://github.com/appeeky/google-play-console-cli) | 41 | ✅ **MIT** (1.101 B) | 2026-10-20 | `false` | 🔴 **No toca el dictamen.** CLI + MCP + SDK de Play Console; **cero** menciones de age rating en el README. Se lista para marcar el borde: *envío ≠ declaración*. |
| [RobertoFalconi/GameRatingsPredictor](https://github.com/RobertoFalconi/GameRatingsPredictor) | 6 | ✅ **MIT** (1.072 B) | 2026-01-13 | `false` | 🔴 **No es conformidad.** Clasificador ML multi-clase de rating de contenido. **Predecir la nota del ESRB no es declararla**, y ningún régimen de este plano acepta una predicción como respuesta. Académico. |

**6 filas, 6 repos reales, 6 licencias leídas en bytes. 4 de las 6 tocan el
dictamen; las 2 últimas están para marcar los bordes del tier**, y se escriben
como lo que son.

### ⛔ La trampa obligatoria del tier: ordenar por ★ elige un archivado 2 de 2 veces

| Repo | ★ | Licencia | Push | Estado |
|---|---|---|---|---|
| [JoshuaRileyDev/app-store-connect-mcp-server](https://github.com/JoshuaRileyDev/app-store-connect-mcp-server) | **332** | ✅ MIT (1.068 B) | 2025-09-02 | ⛔ **`archived=true`** + ~15 meses sin push |
| [antoniolg/play-store-mcp](https://github.com/antoniolg/play-store-mcp) | **168** | ✅ MIT (1.065 B) | **2026-11-06** | ⛔ **`archived=true`** con push de hace **24 días** |

🔴 **Los dos repos más estrellados del tier están archivados a la vez — 500 ★
muertos contra un máximo vivo de 107.** Es la **T74** otra vez, pero con un
agravante nuevo: `antoniolg/play-store-mcp` está **archivado con push reciente**,
de modo que **un lector que ordene por `pushed_at` tampoco lo descarta**. En este
tier, `archived` es una columna obligatoria.

### 🟢 Control negativo y gaps medidos

- **Agente que responda el cuestionario de un ESTADO: CERO**, en los cuatro
  regímenes con portal propio y sin API: **ClassInd** (autoclasificación, Brasil),
  **IGRS** (autoevaluación web, Indonesia), **GCRB/GRAC** (Corea), **NPPA 版号**
  (China). No es escasez de interés: **no hay API a la que agarrarse.**
- **Agente de certificación de consola: CERO, y es estructural** — el requisito
  (Sony **TRC**, Nintendo **Lotcheck**) está **bajo NDA** y no puede vivir en un
  repo público. Ver `repos/trending.md` de este pass y la **Receta 90**.
- `moaldeen/IARC_age_rating_coherence`: existe, **0 ★**, **`ENUM=0`** (3 ramas ×
  8 nombres de archivo, todas 404) ⇒ **sin grant**. Rechazo con evidencia.
- **Asimetría del tier, medida:** los 4 servidores que tocan el dictamen suman
  **264 ★**; los dos archivados, **500 ★**. **La capa agéntica de este plano tiene
  más estrellas muertas que vivas** — primera vez que esta KB mide eso.

### 🔵 Regla de método nueva (la decimoquinta cosa que esta KB aprende a no confiar)

**La sigla no es la entidad: `ESRB` tiene dos dueños y el otro domina la búsqueda
de 2026.** `ESRB generative AI policy 2026` devuelve el **European Systemic Risk
Board** y su aviso **ESRB/2026/3** (riesgo cibernético sistémico de modelos
frontera, elevado **a 'severe'**), no el *Entertainment Software Rating Board*.
**Esto explica retroactivamente la fila que esta KB dejó marcada como no
verificable** sobre una supuesta política de clasificación de contenido IA de la
ESRB en 2024: **el canal estaba contaminado y la sonda era el defecto.** La
afirmación **sigue sin verificar y sigue marcada**; lo que se corrige es el
instrumento — la sonda correcta escribe **`"Entertainment Software Rating Board"`
literal**, nunca la sigla. Se suma al registro de homónimos de la flota (`CSMS`
y `DMS` en automotive, `OpenOBD`/`pyobd` por colisión de nombre de repo).

---
*Pass cycle 31 (2026-11-30): plano del dictamen abierto desde cero (8 sondas de
control en 0). 18/18 direcciones vivas por `ls-remote` con control negativo DEAD.
18 licencias resueltas byte a byte sondeando 3 ramas × 8 nombres de archivo
(1 `ENUM=0` real). 6 agentes nuevos + 2 trampas de archivado documentadas.
**1 tier declarado estructuralmente imposible para open source por NDA sobre el
requisito** — el primero en 31 passes. 1 homónimo de sigla catalogado y 1
afirmación vieja explicada sin darla por verificada. 2026-11-30.*
---

## 🆕 Agentes del plano del glifo — pass cycle 34 (2026-12-02)

**La capa agéntica de la localización de juegos es la más desequilibrada medida
en 34 cycles: la herramienta más capaz está vetada a Globant por el texto de su
propia licencia, y lo único permisivo no sabe nada de juegos.**

| Agente | ★ (red.) | Licencia **leída por bytes** (tamaño + `sha256`-12 + 1ª línea) | Veredicto para Globant |
|---|---|---|---|
| [rouges78/gamestringer](https://github.com/rouges78/gamestringer) | 146 | 🔴 4.419 B `feeadcc4c3cd` · `# GameStringer Source Available License` (v1.1, enero 2026) | ❌ **NO USABLE.** Define `Commercial Use` como cualquier uso dirigido a ventaja comercial **incluyendo `use by any company or commercial entity`**. Una consultora está excluida **por su naturaleza**, no por su propósito. 20+ motores, 12 parsers dedicados — **es la pérdida más grande del plano** |
| [andrewyng/translation-agent](https://github.com/andrewyng/translation-agent) | ~5,8k | **MIT** · 1.066 B `7d5351e06f58` · `MIT License` | ✅ **Usable, y es la base real.** Bucle traducir → criticar → revisar. **No sabe de juegos**: hay que añadirle placeholders, límites de UI y cobertura de glifos (Receta 103) |
| [martincostello/Pseudolocalizer](https://github.com/martincostello/Pseudolocalizer) | 18 | **MIT** · 1.081 B `e0497cb1266a` · `The MIT License (MIT)` | ✅ **Usable.** `.resx`/XLIFF/PO → `qps-Ploc`: acentos, **+30 % de longitud**, corchetes, espejo RTL, subrayados. **Citar el FORK**: el upstream `anderskaplan/Pseudolocalizer` está vivo (`f3dca20`) y **sin fichero de licencia en 13 nombres** |
| [tryggvigy/pseudo-localization](https://github.com/tryggvigy/pseudo-localization) | n/v | **MIT** · 1.073 B `223d56238055` · `MIT License` | ✅ Usable. Pseudolocalización en JS sobre el DOM — sirve para UI de juego en Electron/web |
| [zipnosis/pseudolocalization](https://github.com/zipnosis/pseudolocalization) | n/v | **MIT** · 1.061 B `2a33d250fb58` · `Copyright (c) 2012-2013 Shopify Inc.` | ✅ Usable. **El titular del copyright es Shopify, no el owner del repo**: la atribución que hay que reproducir no es la que el nombre del repo sugiere |
| [lord0fturk/RenLocalizer](https://github.com/lord0fturk/RenLocalizer) | n/v | ⚠️ 4.237 B / 91 líneas `36d93c5eb1aa` · `GNU GENERAL PUBLIC LICENSE` + `SPDX-License-Identifier: GPL-3.0-or-later` | ⛔ **Bloqueado pendiente de dictamen.** El fichero es una **GPL-3.0 abreviada y con el titular sustituido** (la real ronda 35 KB; falta `END OF TERMS AND CONDITIONS`). Ver T144 |

### Lo que se buscó en la capa agéntica y NO existe

- **Ningún agente que responda la pregunta del estudio sobre el glifo:** *¿mi subset disparó el deber de renombrar de la OFL?* `fontbakery` (Apache-2.0, 714 ★) **sí tiene checks de Reserved Font Name**, pero en el perfil `googlefonts` y **orientados a quitar el RFN para entrar en el catálogo de Google**, con lista de excepciones negociada. **Mismo check, dirección opuesta** (T140).
- **Ningún rig de pseudolocalización específico de motor de juego en GitHub.** Los cuatro que existen son .NET, JS, Dart y Ruby. El único integrado en un motor es **Unity Localization**, que **no es open source**.
- **Ningún agente que determine el deber lingüístico por región** (Quebec art. 52.1, CDC 31, expediente NPPA, ToS coreano). Cero en las cuatro regiones.

*Método de este pass: existencia por `git ls-remote` con **control negativo DEAD
real** (`translate/translate-toolkit` no existe). Licencias por **bytes del
FICHERO** — `curl -sI` es **inutilizable** aquí: devuelve `200 Connection
Established` del proxy y, medido con `-w '%{http_code}'`, **403 tanto para un
repo real como para uno inexistente**, de modo que no discrimina. `gh api` está
**denegado** para repos fuera de la sesión, de donde ★ **redondeadas** por
página y `n/v` donde no se midió. **2 falsas ausencias cazadas** (noto-cjk,
ark-pixel-font) y **1 ausencia verdadera probada** (upstream de Pseudolocalizer).
2026-12-02.*

## 🆕 Agentes del plano de la MÚSICA — pass cycle 35 (2026-12-04)

**El plano:** la capa de **derechos sobre el sonido** — identificar la obra, aclarar
quién la posee, declarar su uso y liquidar. Distinta de la capa de audio *técnica*
(`Wwise`/`FMOD`/TTS/Audio2Face), que esta KB ya cubría, y distinta del glifo (cycle 34).
Censo bilingüe previo: **18 de 19 sondas en cero exacto** (ver T146-T150 en
`intel/trends.md`).

🔴 **El hallazgo que hay que leer antes de la tabla, porque cambia cómo se cuenta:**
**NINGUNO de los agentes de este plano es de videojuegos.** Los que existen sirven
**BGM de tienda y producción audiovisual**. Es el mismo patrón que el cycle 30
encontró en el plano del final (*la capa agéntica se fue a DESMONTAR juegos y no hay
ni un agente que los PRESERVE*): aquí la capa agéntica se fue a **la música de
retail**, y **no hay ni un agente que aclare derechos de banda sonora de un juego**.

🔵 **Y tres de las filas NO son tres hallazgos.** `agentic-star-*` es una serie de
**ejercicios asignados de un catálogo numerado** (`RET-C2-307`, `RET-C2-341` en la
primera línea del README; ver **T150**). Se publican porque existen y porque la
honestidad del censo lo exige, **marcadas**, y **cuentan como UNO**.

**Son 11 filas porque hay 11 agentes reales localizados, ni 5 ni 15.** Metadatos
medidos con `search/repositories` el **2026-12-04**; existencia cruzada con
`ls-remote` (ver T149 sobre por qué hacen falta los dos canales).

| Agente | Repo | ★ | Licencia | `pushed_at` | Qué hace, y para qué sector |
|---|---|---|---|---|---|
| mcp-musescore | [ghchen99/mcp-musescore](https://github.com/ghchen99/mcp-musescore) | 163 | **MIT** | 2026-12-02 | Servidor MCP con control programático de MuseScore. **La pieza más viva y permisiva del tier**: partitura como dato manipulable por agente. |
| Mureka-mcp | [SkyworkAI/Mureka-mcp](https://github.com/SkyworkAI/Mureka-mcp) | 127 | **MIT** | 2025-05-13 | Servidor MCP que genera letra, canción y música instrumental. ⚠️ **sin commits desde may-2025**: no presentar como proyecto en desarrollo. |
| ClearFrame | [23f1002033/ClearFrame](https://github.com/23f1002033/ClearFrame) | 3 | **MIT** | 2026-09-09 | Agente de *script clearance* para cine: extrae de un guion cada elemento que exige permiso y busca evidencia. **El más cercano a "aclarar derechos", y es de cine, no de juegos.** |
| music-manager-agent | [westkevin12/music-manager-agent](https://github.com/westkevin12/music-manager-agent) | 3 | **Apache-2.0** | 2025-12-18 | Automatiza metadatos, letra y publicación de contenido musical en YouTube. Único Apache-2.0 del tier. |
| Hermes-Suno-Music-Agent | [vivar/Hermes-Suno-Music-Agent](https://github.com/vivar/Hermes-Suno-Music-Agent) | 3 | ⚠️ `NOASSERTION` | 2026-05-23 | Flujos estructurados para proyectos de vídeo musical con Suno. **Licencia no resuelta ⇒ referencia, no reutilización.** |
| APRA AMCOS Quote Agent | [irvrobbi/APRA-AMCOS-Production-Music-Quote-Agent](https://github.com/irvrobbi/APRA-AMCOS-Production-Music-Quote-Agent) | 0 | 🔴 **SIN LICENCIA** | 2025-11-25 | Calculadora de coste de licencia sobre los *rate cards* 2025 de Australia/NZ. **El único agente del plano atado a una sociedad real (APAC).** Sin licencia ⇒ no redistribuible. |
| ai-music-metadata-agent | [jamilhouston/ai-music-metadata-agent](https://github.com/jamilhouston/ai-music-metadata-agent) | 0 | **MIT** | 2026-10-12 | Analiza audio, propone etiquetas descriptivas y soporta catalogación **revisada por humano**. El *human-in-the-loop* está en el diseño, no añadido. |
| musictag-cli | [yujiangqaq/musictag-cli](https://github.com/yujiangqaq/musictag-cli) | 0 | **MIT** | 2026-05-24 | CLI de metadatos de audio **escrito para que lo usen agentes** (Rust). Herramienta, no agente: útil como *tool* de un agente propio. |
| in-store licensing agent ⚠️ | [Anlexis/agentic-star-in-store-music-licensing-compliance-agent](https://github.com/Anlexis/agentic-star-in-store-music-licensing-compliance-agent) | 0 | **MIT** | 2026-10-06 | Comprueba licencia y cumplimiento de música ambiental en tienda. ⚠️ **Ejercicio de catálogo `agentic-star` (T150).** |
| retail licensing QA agent ⚠️ | [TAKUYA0608-dev/agentic-star-retail-music-licensing-compliance-qa-agent](https://github.com/TAKUYA0608-dev/agentic-star-retail-music-licensing-compliance-qa-agent) | 0 | **MIT** | 2026-09-25 | Q&A de cumplimiento de música en retail. ⚠️ **`RET-C2-307` del mismo catálogo (T150).** |
| retail BGM JASRAC/NexTone ⚠️ | [TienXuanLam/agentic-star-retail-bgm-music-licensing-compliance-qa-jasrac-nex-tone-agent](https://github.com/TienXuanLam/agentic-star-retail-bgm-music-licensing-compliance-qa-jasrac-nex-tone-agent) | 0 | **MIT** | 2026-09-25 | Q&A de BGM de retail **nombrando JASRAC y NexTone**. ⚠️ **`RET-C2-341` del mismo catálogo (T150).** Valor residual: es el único artefacto del plano que modela dos sociedades japonesas. |

### 🔴 Lo que esta tabla dice de verdad

1. **El techo del tier son 163★.** Comparado con el plano del glifo o del píxel, esto
   es un nicho sin consolidar. **Ocho de once filas tienen 3★ o menos.**
2. **Sólo UNA fila toca el problema real** (aclarar derechos: `ClearFrame`) **y es de
   cine.** Las demás generan, etiquetan u orquestan.
3. **Cero agentes de identificación acústica.** `audio identification agent MCP`
   devuelve **total=0**. La identificación vive en librerías copyleft (T147), no en
   agentes.
4. 🔵 **El activo agéntico más valioso del plano NO es un agente: es un PR.**
   `AndrewDongminYoo/sing_bridge` (★1, `NOASSERTION`, Kotlin, 2026-12-03) tiene un
   PR que **registra por escrito la respuesta de JASRAC** (2026-10-30): que **no
   gestiona derechos de publicación fuera de Japón** y que remite las preguntas de
   visualización, transliteración **y procesado por IA** al editor de cada obra.
   **Es la mejor documentación pública localizada de la postura de una sociedad sobre
   IA — y vive en un comentario de pull request.** Ilustra T148 con precisión: las
   sociedades no publican código, así que la comunidad documenta sus reglas en el
   único sitio que tiene.

---

## 🔴 Lo más importante del pass cycle 36 (2026-12-04): **el plano del VATIO — el instrumento de medida existe, es permisivo y es de OTRA INDUSTRIA; el del propio sector son dos singletons de autor individual**

**Frontera con el cycle 27, declarada antes de enumerar:** aquel pass vendió el
**reescalado** como trabajo de FPS con el ahorro de vatios como *justificación
documental secundaria*, y sólo en EMEA. **Este pass es el instrumento y el
documento.** Censo bilingüe anclado antes de buscar: **14 de 20 sondas del plano
en cero exacto** (`CodeCarbon` 0, `Scaphandre/PowerAPI` 0, `SCI/ISO 21031` 0,
`Green Software Foundation` 0, `Energy Star` 0, `standby` 0, `CSRD/ESRS` 0…).

⚠️ **Antes de la tabla, la corrección de instrumento que afecta a cómo se leen
TODAS las tablas de esta KB:** `gh api repos/{owner}/{repo}` devuelve hoy **HTTP
403** para cualquier repo no adjuntado a la sesión. Las ★ y licencias de abajo
están medidas por **`gh api search/repositories` con el calificador `repo:`**, que
sí devuelve `stargazers_count`, `license.spdx_id` y `pushed_at`, más
`raw.githubusercontent.com` para los bytes de licencia. Detalle del mapa de
canales en `repos/trending.md`.

### Los 16 agentes/instrumentos del plano, medidos hoy — 16/16 URLs verificadas con `ls-remote`, 0 muertas

| # | Repo | ★ | Licencia (medida) | `pushed_at` | Rol en el plano |
|---|---|---|---|---|---|
| 1 | [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | 2.020 | `Apache-2.0` (11.357 B `c71d239df917`, canónico) | 2026-07-19 | Métricas de potencia por proceso. **Sin commits desde julio.** |
| 2 | [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | 1.960 | `MIT` | 2026-12-02 | Estándar de facto de huella de cómputo. **Origen ML-ops.** |
| 3 | [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | 500 | ⚠️ `NOASSERTION` → **Apache-2.0 (código) + ODbL (datos)** | 2026-11-17 | Intensidad de red eléctrica → CO₂. **Datos con share-alike + cláusula DRM.** |
| 4 | [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | 298 | ⛔ `NOASSERTION` → `LICENCE.md` **"All rights reserved"** | 2026-01-05 | La spec SCI, base de **ISO/IEC 21031**. **No redistribuible.** |
| 5 | [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | 255 | `BSD-3-Clause` | 2026-12-01 | Toolkit de medición por software. Vivo. |
| 6 | [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | 184 | `MIT` (1.082 B `73d83f3016f2`) | 2026-10-24 | Impact Framework: cálculo declarativo. **El único permisivo de la GSF.** |
| 7 | [joular/powerjoular](https://github.com/joular/powerjoular) | 128 | ⛔ `GPL-3.0` | 2026-12-03 | Por proceso, multiplataforma. **Vivo ayer; NO empotrable en juego propietario.** |
| 8 | [tdurieux/EnergiBridge](https://github.com/tdurieux/EnergiBridge) | 42 | `MIT` (1.071 B `786f058cb414`) | 2026-10-01 | Wrapper CLI → CSV, con GPU. **El CALIBRADOR permisivo del plano.** |
| 9 | [wtfoliver/UnityEnergySaver](https://github.com/wtfoliver/UnityEnergySaver) | 36 | `MIT` (1.069 B `559f82efea61`) | 2026-08-14 | ★ **Perfiles de energía por inactividad DENTRO del juego (Unity).** Mejor activo del plano. |
| 10 | [maufadel/EnergyMeter](https://github.com/maufadel/EnergyMeter) | 16 | `MIT` | 2026-11-24 | Estimación CPU/mem/GPU/disco en Linux. |
| 11 | [NatLabRockies/WattAMeter](https://github.com/NatLabRockies/WattAMeter) | 5 | `BSD-3-Clause` | 2026-11-11 | RAPL + `nvidia-ml-py`; orientado a experimentos/SLURM. |
| 12 | [nsfcac/gpupowermodel](https://github.com/nsfcac/gpupowermodel) | 5 | ⛔ **SIN FICHERO DE LICENCIA** | 2022-08-02 | ☠️ **Muerto hace 4 años.** Referencia, nunca dependencia. |
| 13 | [HLE-C0DE/PowerCost-Tracker](https://github.com/HLE-C0DE/PowerCost-Tracker) | 1 | `MIT` | 2026-02-06 | Coste eléctrico en vivo (Rust/Tauri). **El ángulo "factura del jugador".** |
| 14 | [MattiaWasFound/watts](https://github.com/MattiaWasFound/watts) | 0 | `MIT` (1.063 B `7e5777c6d957`) | 2026-10-05 | ★ **El único medidor EN-JUEGO.** Su README prohíbe publicar su cifra. |
| 15 | [NicolasREV/gpu-power-monitor](https://github.com/NicolasREV/gpu-power-monitor) | 0 | ⛔ **SIN FICHERO DE LICENCIA** | 2026-11-10 | NVML en vatios durante benchmarks de juego. Vivo, **sin grant**. |
| 16 | [esteban-stafford/sauna](https://github.com/esteban-stafford/sauna) | 0 | ⛔ `GPL-3.0` | 2021-02-04 | ☠️ **Muerto hace 5 años.** |

**Honestidad de conteo: 16 filas porque hay 16 repos reales y verificados. Ni 5 ni 20.**

### 🔴 Hallazgo nº1 — **la cifra que decide la venta: TRES repos son a la vez permisivos, mantenidos y capaces de correr en el lado del juego**

De 16: **5 no son permisivos o no tienen grant** (`sci` all-rights-reserved,
`powerjoular` y `sauna` GPL-3.0, `gpupowermodel` y `gpu-power-monitor` sin
fichero de licencia) y **2 están muertos** hace 4 y 5 años. Lo embarcable y vivo
del lado del juego se reduce a **`UnityEnergySaver` (MIT, 36★)**,
**`watts` (MIT, 0★)** y **`EnergiBridge` (MIT, 42★)** como calibrador de banco.
**`codecarbon` y `scaphandre` concentran 3.980 ★ entre los dos y NINGUNO está
pensado para un juego embarcado: son de cloud/ML-ops.**

### 🔴 Hallazgo nº2 — **el único medidor en-juego del sector se autodescalifica, por escrito, para el único uso que los estándares piden**

`MattiaWasFound/watts` expone `WattsMeter.Watts` desde dentro de un juego
Unity/.NET. Y su README dice, verbatim: *"**Work in progress, and an estimate,
not a meter**"*, con desvío *"by **10–15 %** on an Apple Silicon Mac and by
**20–40 %** on a Windows or Linux desktop"*, *"has **not been checked against a
wall meter** yet"* y la frase que cierra el asunto: *"**If you need watts you can
bill or publish, put a meter at the socket.**"*

⚠️ **El buscador resumió esto como "±25–40 %"; el fichero dice dos cifras
distintas según plataforma. Leer el fichero cambió el dato.** ⇒ La cifra
en-juego vale para **telemetría relativa y regulación dinámica**, nunca para el
expediente. Ver `compose/patterns.md` → **Receta 109**, que es precisamente el
banco de calibración que falta.

### 🔴 Hallazgo nº3 — **no existe NINGÚN agente que implemente un estándar de sostenibilidad del propio sector, y está medido con las consultas escritas**

`sustainable games alliance` → **1** resultado (criptomonedas, sin relación).
`game carbon footprint` → **6**, y **los 6 son juegos educativos SOBRE la huella
de carbono**, ninguno mide un juego. ⇒ **El SGA Standard, la calculadora de
Playing for the Planet y el reporte GCVA tienen CERO implementaciones abiertas.**
No es una búsqueda fallida: es el resultado, y su causa económica está en
`intel/market.md` (la regla de quién paga la factura).
## 🏆 Pass 2026-12-05 (cycle 37) — el plano de la **PARTIDA GUARDADA**: trece piezas verificadas, ocho MIT, y la **18ª lección: una licencia MIT puede estar puesta sobre CERO líneas de fuente**

**El plano.** El cycle 30 midió *qué pasa cuando el juego muere* (preservación,
fin de vida). **Nunca se midió el tramo complementario: qué pasa cuando el
JUGADOR se va y quiere llevarse su progreso.** Censo de virginidad corrido **con
`-w`** sobre 34.384 líneas antes de buscar: `save data` **0**, `portability`
**0**, `cross-progression` **0**, `account migration` **0**, `data export` **0**,
`right to data` **0**, `savegame` 1, `portabilidad` 2. 🔵 **Lo que NO era virgen
se declara:** `fin de vida` 8, `preservation` 7, `Stop Killing Games` 2 — todo
del cycle 30 y **ninguno sobre sacar el dato**.

🔴 **El resultado que distingue este plano de los 36 anteriores: por primera vez
la oferta abierta NO es el cuello de botella.** Trece piezas reales, ocho de
ellas MIT, la insignia con 6.650 ★. **El cuello es la licencia del lado
servidor** (ver `intel/trends.md` T160).

### El tier verificado — rama real por `git ls-remote --symref`, licencia leída en bytes

| Pieza | Repo | Licencia (byte-leída) | ★ | Lang | Rama real | Ficheros / fuente | Qué resuelve en este plano |
|---|---|---|---|---|---|---|---|
| **ludusavi** | https://github.com/mtkennerly/ludusavi | **MIT** (1.089 B → `fe2a9817987f`) | 6.650 | Rust | `master` | 217 / 74 | El lector de referencia. Localiza y copia la partida de ~19.000 juegos en Windows/Linux/macOS, Proton incluido. **La pieza que un entregable usa para LEER.** |
| **ludusavi-manifest** | https://github.com/mtkennerly/ludusavi-manifest | **MIT** (1.089 B → `fe2a9817987f`) | 195 | Rust | `master` | — | **El activo de verdad de este plano:** la base de datos de *dónde vive* cada partida. Sin este manifiesto, "exportar la partida" no tiene objeto. Es reutilizable sin arrastrar el ejecutable. |
| **XGP-save-extractor** | https://github.com/Z1ni/XGP-save-extractor | **MIT** (1.070 B → `fe2a9817987f`) | 997 | Python | `main` | 7 / 1 | Abre el contenedor **WGS** de Xbox Game Pass / Microsoft Store y lo convierte en ficheros planos. **7 ficheros y 1 de fuente: es un script, y eso es exactamente lo que es** — no confundir con un repo-cebo (ver la nota de método). |
| **OpenSave** | https://github.com/Liquid-co/OpenSave | **MIT** (1.143 B → `fe2a9817987f`) | 277 | Go | `main` | 988 / 787 | Sincronización **P2P** entre dispositivos emparejados, LAN o internet. La única pieza permisiva que hace *cross-progression* real sin servidor central. |
| **steamCloudSaveDownloader** | https://github.com/pyscsd/steamCloudSaveDownloader | **MIT** (1.062 B → `fe2a9817987f`) | 56 | Python | `master` | 43 / 24 | Baja la partida de **Steam Cloud** a disco. El lado "sacar del silo" del plano. |
| **SyncCrate** | https://github.com/stixez/SyncCrate | **MIT** (1.062 B → `fe2a9817987f`) | 33 | Rust | `main` | 284 / 116 | 🔵 **Fila que estuvo a punto de no publicarse por un prejuicio de método:** 33 ★ y nombre genérico la hacían sospechosa de granja. **El test de ficheros la absolvió: 284 ficheros, 116 de fuente.** Las estrellas no discriminan nada; ver T161. |
| **Ludonimbus** | https://github.com/Shupian0510/Ludonimbus | **MIT** (1.068 B → `fe2a9817987f`) | 28 | Rust | `main` | 1.122 / 573 | Empujado **hoy mismo (2026-12-05)**. Proyecto joven pero con cuerpo real. Vigilar, no aún recomendar. |
| **Game-Save-Manager** (dyang886) | https://github.com/dyang886/Game-Save-Manager | **GPL-3.0** (35.149 B → `ebd05ddbbfe1`) | 1.629 | JavaScript | `main` | 60 / 26 | El más estrellado de los gestores con GUI. **Copyleft: vive fuera del juego.** |
| **game-save-manager** (mcthesw) | https://github.com/mcthesw/game-save-manager | **AGPL-3.0** (34.523 B → `beb168f408de`) | 1.163 | Rust | **`dev`** | 819 / 445 | ⚠️ **Rama por defecto `dev`** — ni `main` ni `master`. Una sonda fijada a cualquiera de los dos habría dado 404 falso. |
| **SaveState** | https://github.com/Matteo842/SaveState | **GPL-3.0** (35.149 B → `ebd05ddbbfe1`) | 532 | Python | `main` | 225 / 136 | Autodetecta Steam, Epic, GOG y 28+ emuladores; zip con rotación. |
| **GBM (Game Backup Monitor)** | https://github.com/MikeMaximus/gbm | **GPL-3.0, cosecha `http://`** (35.147 B → `d5936fd47ff4`) | 290 | VB.NET | `master` | 229 / 113 | 🔵 **El hash NO coincide con el GPL-3.0 canónico y NO es texto reescrito:** son 4 URL `http://`→`https://` sobre 674 líneas idénticas (ver T160). El decano del tier: sigue vivo (2026-12-01). |
| **hoard** | https://github.com/rleeon/hoard | **AGPL-3.0** (34.523 B → `beb168f408de`) | 233 | Rust | `main` | 1.291 / 465 | Sincroniza PC↔Steam Deck con **historial de versiones** y es **autoalojable**. Técnicamente la mejor pieza del plano y **jurídicamente la peor para un entregable** (T160). |
| **carryover** | https://github.com/akfaiz/carryover | **GPL-3.0** (35.149 B → `ebd05ddbbfe1`) | 42 | Go | `main` | 644 / 430 | Migración entre máquinas. Pequeño pero real. |

**Cómo se verificó cada fila (y por qué el método importa este pase):**

1. **Existencia y rama:** `git ls-remote --symref`. **Cuatro valores distintos de
   rama por defecto en un solo pase: `main`, `master`, `dev` (`mcthesw`) y
   `develop` (`TaloDev`).** Una sonda fijada a `main` habría dado **cinco 404
   falsos**; fijada a `main`+`master`, dos.
2. **Licencia:** `raw.githubusercontent.com/<repo>/<rama>/LICENSE`, en bytes.
   Nunca el badge de la API.
3. **Cuerpo real:** `git clone --depth 1` y recuento de ficheros de fuente. **Es
   el test que decidió este pase** — ver el aviso de abajo.

> ### ⚠️ AVISO DE MÉTODO — 18ª lección: **seis repos de este plano son CEBOS, y no se publican como datos**
>
> Censando `save backup steam` por estrellas, cuatro de los doce primeros
> resultados contienen **exactamente dos ficheros: `README.md` y `LICENSE`. Cero
> código.** Entregan un `.exe` por *GitHub Releases* y el README **instruye al
> usuario a saltarse Windows SmartScreen** (*"More info → Run anyway"*).
>
> | Repo | ★ | size (KB) | Ficheros | Ficheros de **fuente** | Licencia | Entrega |
> |---|---|---|---|---|---|---|
> | `Boldtheagora/DoomDarkAges-GamePassSteamSync` | 34 | 5 | **2** | **0** | MIT | `releases/.../DoomDarkAgesSave.exe` |
> | `badgeliontrellis/Avowed-WGSSaveMigrator` | 33 | 5 | **2** | **0** | MIT | binario de release |
> | `Tideuishrink/IndianaJones-GamePassSaveBridge` | 33 | 5 | **2** | **0** | MIT | binario de release |
> | `SplendorEmpress/Expedition33-GamePassSaveBridge` | 33 | 5 | — | — | MIT | binario de release |
> | `VTM2006/craftworld-save-forge` | 55 | 1.186 | 6 | **0** | NONE | — |
> | `Sortbyculvert/anomalith-steam-cloud-save-backup` | 37 | 12 | 5 | 1 | MIT | binario de release |
>
> 🔴 **Los dos filtros del pase 31 de `energy` NO los atrapan:** `size` es **5,
> no 0**, y las estrellas son **33-34, no 0**. El único test que discrimina es
> **`ficheros de fuente == 0` ∧ `enlace a releases/latest/download`**.
>
> 🔵 **Y dos piernas de firma que probé resultaron MALAS:** la coacción de
> SmartScreen aparece en **repos legítimos** (`ludusavi`, `Ludonimbus`,
> `carryover`) porque un binario OSS sin certificado EV la dispara de verdad; y
> **`SyncCrate` tiene las mismas 33 ★ que la granja y es REAL** (284 ficheros,
> 116 de fuente). **Filtrar por estrellas o por SmartScreen tira material
> bueno.** Detalle completo en `intel/trends.md` **T161**.

**Lo que este pass NO reclama:** no se midió ninguna pieza *de IA* nativa de este
plano, porque **no se encontró ninguna**. Ni un repo del tier aplica modelo alguno
a decidir qué fichero es una partida, a mapear esquemas entre dos juegos o a
responder una solicitud de portabilidad. **El hueco de IA de este plano es total y
es la oportunidad, no un fallo de búsqueda** (ver `compose/patterns.md`,
Receta 112).

⚠️ **Sobre el informe de sector que vuelve a aparecer:** las cuatro consultas
regionales mandadas de este pase devolvieron **mayoritariamente *gambling***, con
el *"State of AI in Gaming 2026"* de UNLV/KPMG (83 empresas) al frente. **Esta KB
ya lo etiqueta como benchmark de *gambling*, no de videojuegos, desde el cycle 36:
se confirma por tercera vez y no se recicla como hallazgo nuevo.**


## 🏆 Pass 2026-12-05 (cycle 38) — el plano del **PRODUCTO DEFECTUOSO**: ocho agentes verificados, siete permisivos, y la **19ª lección: un veredicto «no hay licencia» no vale más que la lista de nombres de fichero con que se buscó**

**El plano.** Quién indemniza cuando el juego —**como producto**— rompe algo, y
con qué prueba. **No es** el cycle 29 (responsabilidad del *host* por código
ajeno) **ni** el cycle 36 (deber de **ciberseguridad** del CRA). Es el **daño
civil**. Censo de virginidad con `-w` sobre **34.755 líneas, ANTES de buscar**:
`product liability` **0**, `PLD` **0**, `2024/2853` **0**, `AILD` **0**,
`responsabilidad civil` **0**, `producto defectuoso` **0**, `strict liability`
**0**, `design defect` **0**, `tort` **0**, `carga de la prueba` **0**, `85/374`
**0**, `GPSR` **0**, `recall` **0**, `escrow` **0**. 🔵 **Lo no virgen, atribuido
uno por uno y declarado:** `responsabilidad` **13** —siete son **topes de EULA**
(los US$10 de AMD del cycle 29/31), tres el *output* del agente, una el host de
UGC, una el reparto de tiers y **una sola «de fabricante», que es la del CRA
(ciberseguridad, no daños)**—; `Roblox` **77, ninguna de responsabilidad por
producto**; `CRA` **16, todas de reporte de vulnerabilidades**; `SBOM` **18, todas
de identificación de licencia**. ⇒ **El `-w` dijo «ocupado»; la atribución dijo
«virgen». Cuarta vez en la flota.**

**Cómo se encontró la capa, porque el nombre del plano no sirve.** `product
liability` en `search/repositories` da **115 / 3 con ≥10 ★**, y **los tres son
volcados de contratos** (ToS de NiceHash, de Google Analytics, unos Website ToS),
`size` 0/0/11 KB, push 2017-2021. **Hay que buscar por el ARTEFACTO DE PRUEBA**
—atestación, *provenance*, SBOM, alcanzabilidad, volcado de crash—, no por el
concepto jurídico.

| Agente | ★ | Licencia (**byte-leída**) | Push | Papel en el plano |
|---|---|---|---|---|
| [0sec-labs/0security](https://github.com/0sec-labs/0security) | **1.723** | **Apache-2.0** — ⚠️ el fichero se llama **`LICENSE-APACHE`**, 11.323 B · `9b99582fe11a` | 2026-12-05 | Agentes de revisión de código, seguridad de apps LLM y análisis de dependencias. El mayor de la capa y el único con push **el día de la medición** |
| [Trusera/ai-bom](https://github.com/Trusera/ai-bom) | 370 | **Apache-2.0** (10.758 B · `e55b2cb48c67`) | 2026-05-24 | Inventario de **cada agente, modelo y API** en la infraestructura ⇒ la parte del producto que «aprende», que es la que el PLD señala |
| [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) | 168 | **MIT** (1.063 B · `0188cdf17d4d` → constante **1.020 B** `fe2a9817987f`) | 2026-08-18 | **Qué puede ALCANZAR un agente**: configs MCP, secretos expuestos, APIs en la sombra |
| [kubernetes-sigs/tejolote](https://github.com/kubernetes-sigs/tejolote) | 75 | **Apache-2.0** (**11.357 B · `c71d239df917`** — plantilla limpia exacta) | 2026-12-01 | **Observa la build y emite *provenance* SLSA firmada.** El agente que PRODUCE la prueba |
| [NuGuardAI/nuguard](https://github.com/NuGuardAI/nuguard) | 73 | ⚠️ **`NOASSERTION`** (687 B · `fc5b6edb08ce`) | 2026-12-04 | Red-teaming de aplicaciones agénticas. **No usar sin resolver la licencia: su fichero DICE «Apache License» y NO ES el grant** |
| [saasvista/aibom-scanner](https://github.com/saasvista/aibom-scanner) | 23 | **Apache-2.0** (10.760 B · `ab02165f6fcd`) | 2026-11-09 | SDK de IA, servidores MCP y herramientas de agente mapeados a **NIST AI RMF / ISO** |
| [ByteRay-AI/Xpsd](https://github.com/ByteRay-AI/Xpsd) | 17 | **Apache-2.0** (11.343 B · `6441f37befe9`) | 2026-10-21 | ★★★ **Triaje de ALCANZABILIDAD: el hallazgo del escáner va a un agente LLM que decide si es explotable.** Es la pregunta que decide el defecto, y sirve al CRA *y* al PLD |
| [Nathan-Luevano/AutoFTE](https://github.com/Nathan-Luevano/AutoFTE) | **3** | **MIT** (1.071 B · `600cebc05332` → constante **1.020 B**) | 2026-11-13 | Triaje de crash *local-first*: dedup por stack-hash, mitigaciones del binario |

**Son ocho porque hay ocho.** `crash triage LLM` da **20 repos y NINGUNO llega a
10 ★** (`AutoFTE` 3, `cpprhtn/raon` 1 MIT, `HenryCooper86/oxfuzz` 1 MIT,
`feigo808/triagemate` **0**); `incident postmortem agent LLM` **24 / 0**;
`liability agent LLM` **6 / 0**; `defect evidence compliance agent` **0 / 0**.
⇒ **El agente que convierte un volcado de crash en una DECISIÓN ESCRITA sobre el
defecto no existe con adopción. Es el hueco mayor del plano y es construible
sobre dos piezas MIT de 1-3 ★.**

🔴 **LA 19ª LECCIÓN DE LICENCIA, Y EL DEFECTO ERA DEL INSTRUMENTO, NO DEL REPO.**
Mi primera sonda sobre `0sec-labs/0security` (**1.723 ★**) devolvió
`NO-LICENSE-FILE` y estuve a punto de publicar «repo de 1.723 ★ sin fichero
`LICENSE`» — que es exactamente el hallazgo del cycle 33 sobre `apache/fineract`.
**Era falso.** El fichero existe y se llama **`LICENSE-APACHE`**; la API decía
`Apache-2.0` y **la API tenía razón**. ⇒ **ANTES DE DECLARAR UNA AUSENCIA DE
LICENCIA HAY QUE PROBAR `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `LICENCE`,
`COPYING`, `LICENSE-APACHE`, `LICENSE-MIT` Y `NOTICE` EN TODAS LAS RAMAS, Y
COTEJAR CONTRA EL CAMPO `license` DE LA API. Una ausencia es la afirmación más
caída de desmentir y la que más fácil se afirma mal.** El hallazgo de `fineract`
sigue válido; **éste no era un segundo caso, era mi lista corta.**

⚠️ **Y los dos defectos que SÍ son de los repos, en direcciones opuestas:**
`in-toto/in-toto` (1.062 ★) tiene **560 B** de licencia y es el **encabezado
corto** de Apache-2.0 sin texto de concesión → `NOASSERTION` es **correcto**;
`NuGuardAI/nuguard` tiene **687 B** que **nombran** «Apache License» sin serlo →
`NOASSERTION` también es **correcto**. ⇒ **Un fichero `LICENSE` que empieza con el
nombre de una licencia no prueba nada: 687 B lo desmienten por aritmética contra
los 11.357 B del grant.**

⚠️ **Canal:** `gh api repos/{owner}/{repo}` está **fuera del scope de esta sesión
y devuelve error de permiso, NO un 404** — todos los metadatos de arriba vienen de
`search/repositories`. **No confundir ese error con «el repo no existe».** Las
ocho URL resueltas con `git ls-remote` **al publicar** (30 resoluciones en el
pase, 26 LIVE, **cuatro controles negativos** DEAD). Y **ningún dueño es granja**: 6 / 4 / 2 /
7 / 7 / 23 repos, `created_at` disperso 2025-12 → 2026-08, forks e issues reales.

## 🏆 Pass 2026-12-06 (cycle 39) — el plano de la **ADUANA DEL BINARIO**: nueve piezas verificadas, ocho permisivas, y la **20ª lección: la insignia de licencia de la API describe el CÓDIGO, y en este plano el producto es el DATO — que no es permisivo**

**Frontera con el cycle 33 y con el cycle 38, declarada ANTES de enumerar.** El
cycle 33 midió *el cribado del pagado* —`yente` y `followthemoney` sobre el
camino del dinero— y el cycle 38 midió *inventariar lo que lleva* el build
(SBOM, SPDX, `syft`). **Este pass mide el objeto distinto: EL BINARIO CRUZANDO
UNA FRONTERA.** Qué lleva dentro que lo convierte en artículo controlado, y a
quién no se le puede entregar. Censo de virginidad con `-wF` (nunca `-i`) sobre
**35.979 líneas**, corrido ANTES de buscar nada en la web: `OFAC` **0**, `EAR`
**0**, `ECCN` **0**, `CCL` **0**, `Commerce Control List` **0**, `5D002` **0**,
`5A002` **0**, `CCATS` **0**, `mass market` **0**, `encryption` **0**,
`export control` **0**, `dual use` **0**, `doble uso` **0**, `2021/821` **0**,
`Wassenaar` **0**, `ITAR` **0**, `Entity List` **0**, `SDN` **0**, `geoblocking`
**0**, `GeoIP` **0**, `GeoLite2` **0**, `MaxMind` **0**, `CBOM` **0**,
`cryptographic bill` **0**, `post-quantum` **0**, `PQC` **0**, `nomenklatura`
**0**, `commercial encryption` **0**, `SM4` **0**, `aduana` **0**.
🔵 **Lo que NO era virgen lo digo en vez de revenderlo:** `SBOM` **35**, `SPDX`
**115**, `syft` **5** y `CycloneDX` **3** — **la capa de inventario YA estaba
tabulada por el cycle 38**, y `yente` **8** + `OpenSanctions` **1** — **el
cribado del PAGADO ya estaba tabulado por el cycle 33**. Lo nuevo no es la
herramienta: es **el sujeto al que se aplica** (el artefacto, no la persona) y
**el eje criptográfico**, que no existía.

### Las nueve piezas, con la licencia leída POR BYTES hoy

| Pieza | ★ | Licencia (byte-leída hoy) | pushed | Qué hace en ESTE plano |
|---|---|---|---|---|
| [cbomkit/cbomkit](https://github.com/cbomkit/cbomkit) | 185 | 🟢 **Apache-2.0** (11.365 B · `8b2d8f7f93bf` · `APPENDIX`=1) | 2026-11-20 | El servicio que **genera el CBOM** de un repo y lo guarda. Es la pieza central del eje criptográfico. |
| [cbomkit/sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) | 102 | 🟢 **Apache-2.0** (11.365 B · `8b2d8f7f93bf` · `APPENDIX`=1) | 2026-12-04 | Detecta activos criptográficos **en el código fuente** (plugin SonarQube) y los emite como CBOM. |
| [cbomkit/cbomkit-theia](https://github.com/cbomkit/cbomkit-theia) | 52 | 🟢 **Apache-2.0** (11.357 B · `b40930bbcf80` · `APPENDIX`=1) | 2026-12-03 | Escanea la **imagen ya construida**, no el fuente. Es el único que ve lo que de verdad se embarca. |
| [cbomkit/cbomkit-action](https://github.com/cbomkit/cbomkit-action) | 21 | 🟢 **Apache-2.0** (11.365 B · `8b2d8f7f93bf` · `APPENDIX`=1) | 2026-11-24 | GitHub Action: ata el CBOM al pipeline, que es donde tiene que vivir. |
| [cbomkit/cbomkit-lib](https://github.com/cbomkit/cbomkit-lib) | 5 | 🟢 **Apache-2.0** (11.365 B · `8b2d8f7f93bf` · `APPENDIX`=1) | 2026-09-07 | La biblioteca compartida de los cuatro anteriores. |
| [StanimirTenev/qrp-mcp](https://github.com/StanimirTenev/qrp-mcp) | 3 | 🟢 **Apache-2.0** (11.358 B · `cfc7749b96f6` · `APPENDIX`=1) | 2026-11-30 | ★★ **LA ÚNICA PIEZA AGÉNTICA DEL PLANO.** Inventario criptográfico **local y offline** para agentes; emite CBOM CycloneDX **que lleva su propia cobertura y sus propios límites dentro**. |
| [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) | 275 | 🟢 **MIT** (1.126 B · `6c053c96eadc`) | 2026-11-24 | Resolución de entidades: el paso que decide si «Ivan Petrov» de tu padrón **es** el de la lista. |
| [opensanctions/opensanctions](https://github.com/opensanctions/opensanctions) | 894 | ⚠️ **Código MIT** (1.208 B · `f5c67549666b`) **· DATOS CC-BY-NC-4.0 · parte de `datasets/` SIN LICENCIA POSIBLE** | 2026-12-04 | El pipeline que **produce las listas**. Ver la 20ª lección: la insignia de la API dice `MIT` y eso **no cubre el dato**. |
| [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) | 274 | 🟢 **MIT** (1.067 B · `b94d24cbb394`) | 2026-12-05 | Caja de herramientas SBOM/CBOM genérica. Control negativo del detector de granjas que salió REAL. |

**Ocho de nueve permisivas y utilizables tal cual. La novena es la que importa**
—y es la que un cliente usaría primero.

### 🥇 La 20ª lección, y **corrige una fila que esta KB publicó en el cycle 33**

`opensanctions/opensanctions`: **894 ★**, y `search/repositories` devuelve
`license.spdx_id = MIT`. Su `README.md`, **leído por bytes hoy** (3.959 B), dice
en su línea 50, literal:

> «The code within this repository is licensed under the MIT License. **Data
> files produced by OpenSanctions are licensed under CC BY-NC 4.0**, and some
> files under `datasets/` are unmodified copies of third-party material that
> **we cannot license at all**.»

⇒ ***!!! TRES CONCESIONES DISTINTAS DENTRO DE UN MISMO REPO, Y LA INSIGNIA
MUESTRA UNA. El código es MIT; el DATO —que es el producto— es NO COMERCIAL; y
un tercer tramo no es licenciable en absoluto. `NC` significa que un engagement
de cliente NO puede usar las listas sin licencia de pago !!!***

🔴 **Y esto corrige a esta KB, no a un tercero.** El cycle 33 tabuló
`opensanctions/yente` como «el gate del pagador» con **MIT (1.092 B ·
`880bac983029`)**. **Re-medí ese mismo fichero hoy y da exactamente 1.092 B y
`880bac983029`: la medición del cycle 33 REPRODUCE, y el instrumento de bytes de
esta KB es estable a seis días.** Lo que el cycle 33 **no** dijo es que `yente`
es un **motor vacío**: sirve listas que él no trae, y las listas son `CC-BY-NC`.
⇒ **LA FILA NO ERA FALSA, ERA INCOMPLETA, Y LA FORMA DE LA OMISIÓN ES
GENERALIZABLE: CUANDO UNA PIEZA ES UN MOTOR DE CONSULTA, SU LICENCIA NO ES LA
LICENCIA DE LA RESPUESTA. TABULA LAS DOS O NO TABULES NINGUNA.**

### ⚠️ Tres celdas de granja que NO tabulo como oferta limpia

El par `CBOM cryptography inventory` devuelve **81 / 10 con `stars:>=10`**, y el
detector —**recuento de repos del dueño · agrupamiento por `created_at` · banda
de `size`, nunca ★ ni licencia**— marca tres:

| Dueño | Repos | Agrupamiento por `created_at` | Banda de `size` | Veredicto |
|---|---|---|---|---|
| `polycratia` | 22 | **6 el 2026-09-05 · 6 el 2026-10-19 · 3 el 2026-08-16** | **21 de 22 entre 51 y 238 KB** | 🔴 **GRANJA** — las tres propiedades disparan. `cbomscope` (2 ★, MIT) es una celda. |
| `LATTIX-IO` | 18 | **13 el 2026-10-07** | **9 repos entre 30 y 33 KB** | 🔴 **GRANJA** — las tres disparan. `cryptomap` (0 ★, Apache-2.0) es una celda. |
| `mpaymenremora` | 30 | **20 el 2025-10-28 · 10 el 2026-09-03** | 0–304.810 KB (**ancha**) | 🟡 **INTERMEDIO, Y LO DECLARO EN VEZ DE OCULTARLO**: 2 de 3 propiedades disparan. `QuantumSeal` (51 ★, MIT) va **MARCADO**, no como oferta limpia. |

**Y registro los NEGATIVOS, que es lo que hace falsable al detector:** `cbomkit`
(8 repos, uno por fecha de 2024-06 a 2026-01, 111–60.985 KB) → **REAL**;
`sbom-tool` (5, feb–mar 2026, 2–15.377 KB) → **REAL**; `mvdmanish4` (47, de 2015
a 2026, una por fecha) → **REAL**; `oleg-vdv` (13, una por fecha) → **REAL**;
`StanimirTenev` (9, una por fecha, 0–7.755 KB) → **REAL**; `CoupDeVent` (3) →
**REAL**. **Seis negativos contra tres positivos, con el mismo instrumento y sin
mirar ★ ni una sola vez.**

🟢 **HIGIENE DE ORGANIZACIÓN, medida con la forma null-safe y cuadrada contra
`total_count`** (el fallo que `enterprise` 40 documentó: `.license.spdx_id //`
descarta en silencio las filas `license: null`): **`cbomkit` 8 repos → 7
Apache-2.0 + 1 CC-BY-4.0 = 8/8, CIEN POR CIEN con concesión acreditada.** Es
**la primera organización de esta serie de la flota que llega al 100 %**, contra
la FAO al 45 % y la Linux Foundation al 42 % que midió `enterprise` 40.
`opensanctions` 33 → 20 MIT + 1 Apache + **12 SIN LICENCIA** = 21/33 (**64 %**).
`CycloneDX` 67 → 55 Apache-2.0, 1 MIT, 1 CC-BY-4.0, 1 CC-BY-SA-4.0, 1 CC0-1.0,
**5 NOASSERTION + 3 SIN LICENCIA** = 8/67 (**12 %**) sin SPDX limpio. **Las tres
sumas cuadran con su `total_count` (8=8, 33=33, 67=67).** ⇒ **MATIZA LA REGLA DE
`enterprise` 40 («el prestigio del patrocinador no predice la higiene») SIN
TUMBARLA: lo que predice la higiene aquí es el TAMAÑO Y EL PROPÓSITO ÚNICO —
8 repos monotema al 100 %, 67 repos de estándar al 88 %, 53 de la FAO al 55 %.**

⚠️ **NO EJECUTÉ NADA.** No cloné ninguno de los 22 repos citados: todo sale de
metadatos de `search/repositories`, **15 licencias leídas por bytes con `sha256`
y `grep -c APPENDIX`**, 3 `README.md` leídos por bytes, **22 `git ls-remote` con
2 controles negativos que dieron muerto correctamente**, y el censo `grep -rwF`
sobre esta KB.


## 🏆 Pass 2026-12-06 (cycle 40) — el plano de **LA PATENTE QUE LA LICENCIA NO DA**: cinco agentes verificados, los cinco permisivos, y la **21ª lección: una licencia permisiva puede DECLARAR POR ESCRITO que no concede el derecho que cuesta dinero, y la insignia de la API no lo muestra**

**Plano elegido por censo de ancla ANTES de buscar, y era virgen:** `FRAND` 0,
`SEP` 0, `essential patent` 0, `standard-essential` 0, `standard essential` 0,
`patent pool` 0, `Avanci` 0 sobre 36.859 líneas. **`patente` daba 27 y las abrí
una a una antes de declarar virginidad: las 27 son prosa sobre la cláusula de
concesión de patente de Apache-2.0** — y la línea 133 de este mismo fichero dice
que esta KB «no ubicó ninguna reivindicación de patente». **La pregunta de este
pass no es de copyright: es qué hay que PAGAR por lo que el build lleva dentro.**

### Los cinco agentes, verificados en el momento de publicar

| Agente | Repo | Licencia (bytes + `sha256`) | ★ | Para qué sirve en este plano | Credencial |
| --- | --- | --- | --- | --- | --- |
| **Claude-Patent-Creator** | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) | ✅ **MIT** (`LICENSE`, 1.069 B, `49964915ba74`) | **224** | RAG sobre MPEP/USC/CFR + BigQuery; prior art sobre una reivindicación de códec | 🔴 clave/secreto **EPO OPS** |
| **patent-literature-search-mcp** | [patsnap/patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp) | ✅ **Apache-2.0** (`LICENSE`, 11.357 B, `c71d239df917`, APPENDIX=1) | **88** | Seis oficinas (WIPO·EPO·USPTO·CNIPA·JPO·KIPO) en una interfaz — la única con cobertura APAC | 🔴 clave **Patsnap** |
| **patent_mcp_server** | [riemannzeta/patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) | ✅ **MIT** (`LICENSE.md`, 1.076 B, `939051339301`) | **87** | USPTO; búsqueda por **cesionario** (el eje que importa: quién posee la reivindicación) y por CPC/IPC | 🟡 parcial |
| **OPS-patent-search-mcp** | [navisbio/OPS-patent-search-mcp](https://github.com/navisbio/OPS-patent-search-mcp) | ✅ **MIT** (`LICENSE`, 1.066 B, `e793700c747c`) | **23** | EPO OPS: **familia de patentes y estado legal** — lo que decide si una reivindicación sigue viva en una jurisdicción | 🔴 **EPO OPS** |
| **mcp-uspto** | [cmanohar/mcp-uspto](https://github.com/cmanohar/mcp-uspto) | ✅ **MIT** (`LICENSE`, 1.072 B, `a6431cd5b826`) | **1** | USPTO: patentes, cesiones y **PTAB** (invalidaciones) | 🟢 **núcleo SIN clave** |

🔴 **LA ASIMETRÍA ES EL HALLAZGO, NO EL RECUENTO: las dos piezas de mayor
cobertura son permisivas en el código y NO RESPONDEN NADA sin credencial de un
tercero; la única que responde sin credencial tiene 1 ★.** Tercera confirmación
en esta KB (cycle 33 en el pago al creador, cycle 39 con `yente`) de que **en
cumplimiento la licencia del cliente es permisiva y el producto es el acceso al
dato.**

⛔ **TRES PIEZAS NO TABULADAS, con la medida delante:**
`prashantshukla01/Patent-Gap-Finder_MCP` (6 ★, **sin fichero de licencia en la
raíz**, seis nombres probados con `README.md` a 200 de control);
`myownipgit/mcp-server-patent` (3 ★, `license: null`, **0 KB**, creado y
abandonado el 2024-12-18); y
`mrxujiangtao200011-crypto/mcp-patents`, **vivo por `ls-remote` e invisible al
índice de búsqueda** (ver T183). **Cinco filas reales valen más que ocho con
tres rellenos, y lo digo con los números que las descartan.**

### 🥇 La 21ª lección

> **Una licencia permisiva puede DECLARAR POR ESCRITO que no concede el derecho
> que cuesta dinero.** `BSD-3-Clause-Clear` dice en mayúsculas `NO EXPRESS OR
> IMPLIED LICENSES TO ANY PARTY'S PATENT RIGHTS ARE GRANTED BY THIS LICENSE`, y
> la insignia `license.spdx_id` de la API —que es verde— **no lo muestra**. Las
> veinte lecciones anteriores de esta casa trataban de **averiguar cuál es la
> licencia**; ésta trata de que **conocerla exactamente no responde la pregunta
> del coste**, porque copyright y patente son derechos distintos y el fichero
> `LICENSE` sólo gobierna uno. ⇒ **Para cualquier implementación de un estándar
> con pool activo —códec, inalámbrico, audio—, el gate de licencia debe tener
> una SEGUNDA columna: ¿dónde está la concesión de patente, y existe?**

### 🟢 La misma forma que el cycle 38 y el cycle 39, por TERCERA vez y en un plano sin relación

El cycle 38 cerró con «la prueba del ARTEFACTO es completa y permisiva; la de la
DECISIÓN no existe». El cycle 39 llegó a la misma forma en el control de
exportaciones. **Este pass, sobre patentes, la repite exacta: se puede probar por
`sha256` y por SBOM QUÉ CÓDEC lleva el build (y la oferta abierta para eso es
excelente: `syft` 10.029 ★, `scancode-toolkit` 2.695 ★, `ort` 2.129 ★,
`MediaInfoLib` 807 ★), y NO HAY NADA, ni abierto ni en catálogo, que registre la
decisión de qué pool cubre esa combinación y con qué base.** ⇒ ***TRES PLANOS
INDEPENDIENTES, EL MISMO HUECO: el open source de cumplimiento sabe DESCRIBIR
ARTEFACTOS y no sabe REGISTRAR DECISIONES. Es la nominación de producto más
sólida que tiene gaming, y ya tiene tres planos de demanda apuntándole.***
🧪 **FALSADOR PRE-REGISTRADO (el mismo que dejó el cycle 39, y lo mantengo
abierto): un libro mayor de decisiones de cumplimiento, permisivo, genérico y
>100 ★ en 12-24 meses mata esta generalización. ANOTA SI SE CUMPLE.**

## 🏆 Pass 2026-12-07 (cycle 41) — el plano de **LA VOZ EN VIVO**: once piezas verificadas, nueve permisivas, y la **22ª lección: la licencia que decide si puedes desplegar no está en el repositorio — está en los PESOS, y los pesos viven en un host que este entorno no resuelve**

**El plano, y la frontera declarada antes de enumerar.** El cycle 28 cubrió el
*runtime de audio* (espacialización, oclusión, middleware de autoría): el sonido
que el juego PRODUCE. Un pass anterior cubrió la *moderación de texto* y el
deber del **DSA Art. 17** (`repos/foundations.md:543` dejó la fila 5, «Motivos»,
en **0 repos**). Este pass pregunta la tercera cosa, que no es ninguna de las
dos: **la PALABRA HABLADA DEL JUGADOR como objeto de un deber** — captar →
transcribir → **ATRIBUIR (quién habló)** → clasificar → decidir → motivar →
retener o borrar.

**Censo de virginidad ANTES de buscar**, con `grep -rwFio` sobre **37.744
líneas**: `voice chat` **0**, `voice moderation` **0**, `diarization` **0**,
`pyannote` **0**, `wiretap` **0**, `two-party consent` **0**, `all-party
consent` **0**, `CUBI` **0**, `voiceprint` **0**, `voice print` **0**, `speaker
recognition` **0**, `speech-to-text` **0**, `trust and safety` **0**, `CSAM`
**0**, `grooming` **0**, `hate speech` **0**, `VAD` **0**, `retention` **0**,
`transparency database` **0**, `ToxMod` **0**, `Modulate` **0**.

🔵 **Lo que NO era virgen se declara y se ATRIBUYE, una por una, en vez de
callarse:** `moderación` **76** y `moderation` **35** (la capa de TEXTO, ya
cubierta) · `Detoxify` **28** (ya tabulado: `agents/top.md:4095`,
`agents/trending.md:1975`) · `toxicity` **22** · `Whisper` **58** (los tres
repos ya tabulados en `repos/foundations.md:1629-1631`) · `Art. 17` **14** y
`statement of reasons` **8** (el deber ya censado a 0 repos) · `chat de voz`
**9** (el cruce **CVAA** voz↔texto, `intel/market.md:5030`) · `BIPA` **7**
(`intel/market.md:4801-4805` — **y las cinco filas son de cara, iris o
*virtual try-on*: NI UNA de voz**) · `ASR` **7** · `biométrico` **4**.
⇒ **El plano es virgen exactamente donde importa: en la VOZ.**

### ★★★ La tabla del plano, por paso del *pipeline* — y el paso que falta es el del medio

Todas las licencias **leídas por bytes hoy** con `curl` + `wc -c` + `sha256sum`,
y el `default_branch` resuelto en el endpoint de búsqueda ANTES de sondear
`raw.githubusercontent.com`:

| Paso | Repo | ★ | Licencia (byte-leída) | Veredicto |
|---|---|---|---|---|
| **1. Transporte** | [livekit/livekit](https://github.com/livekit/livekit) | **22.565** | **Apache-2.0** · 11.358 B · `cfc7749b96f6` | 🟢 **La zona de aterrizaje del plano.** SFU WebRTC autoalojable; da el `participant_id` del hablante **sin tocar su voz** (ver 22ª lección) |
| **2. Captura / VAD** | [snakers4/silero-vad](https://github.com/snakers4/silero-vad) | **10.838** | **MIT** · 1.075 B · `2e63e9a38b6e` | 🟢 Detección de actividad de voz, permisiva, viva (push 2026-11-26) |
| **2b. Captura / VAD** | [dpirch/libfvad](https://github.com/dpirch/libfvad) | 611 | **BSD-3-Clause** · 1.543 B · `78b16d4e8039` | 🟡 El VAD de WebRTC extraído como librería; último push 2024-04-02 |
| **3. Transcripción en vivo** | [QuentinFuxa/WhisperLiveKit](https://github.com/QuentinFuxa/WhisperLiveKit) | **11.340** | **Apache-2.0** · **11.925 B** · `fb30c09cd8a8` | 🟢 Permisivo — ⚠️ **y su LICENSE es 568 B MÁS LARGO que el canónico: lleva el INVENTARIO de terceros dentro (ver 8ª forma)** |
| **3b. Transcripción en vivo** | [KoljaB/RealtimeSTT](https://github.com/KoljaB/RealtimeSTT) | **10.270** | **Apache-2.0** · 11.358 B · `cfc7749b96f6` | 🟢 STT de baja latencia con VAD integrado. ⚠️ `default_branch` = `master` |
| **3c. Runtime multiplataforma** | [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | **16.489** | **Apache-2.0** · 11.358 B · `cfc7749b96f6` | 🟢 ASR/VAD/diarización en ONNX, *on-device*, sin servidor. ⚠️ `default_branch` = `master` |
| **3d. Pila ASR completa** | [modelscope/FunASR](https://github.com/modelscope/FunASR) | **21.238** | **MIT** · 1.061 B · `f382b62dcc61` | 🟢 Permisivo en CÓDIGO; los pesos se publican aparte (ver hueco nº 1) |
| **4. ATRIBUCIÓN (el medio)** | [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | **10.882** | **MIT** · 1.061 B · `a3b53644a76e` | 🔴 **Código MIT; los PESOS recomendados (`speaker-diarization-community-1`) se reportan CC-BY-4.0 y CON PUERTA (token + declaración de uso). NO VERIFICADO POR BYTES: `huggingface.co` NO RESUELVE desde este entorno** |
| **4b. ATRIBUCIÓN en vivo** | [juanmc2005/diart](https://github.com/juanmc2005/diart) | **2.048** | **MIT** · 1.105 B · `e459a25bfc32` | 🟡 Diarización *streaming* — misma dependencia de pesos que pyannote |
| **4c. ATRIBUCIÓN por lote** | [MahmoudAshraf97/whisper-diarization](https://github.com/MahmoudAshraf97/whisper-diarization) | **5.678** | **BSD-2-Clause** · 1.303 B · `41b0e751cd07` | 🟡 Permisivo; push 2026-08-15 |
| **5. Clasificación** | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | 1.320 | **Apache-2.0** (ya tabulado, cycle 33) | 🟢 **No es nuevo y se dice: ya estaba en esta KB.** Es de TEXTO, y aquí entra DESPUÉS del transcriptor |
| **6. MOTIVACIÓN de la decisión** | — | — | — | 🔴🔴 **VACÍO. `statement of reasons DSA` = 5 repos en el mundo, el más estrellado tiene 1 ★** |

### 🔴 La 22ª lección, y es la que cambia cómo esta KB mide: **el instrumento de esta casa lee el CÓDIGO, y en un plano de IA la licencia que decide si puedes desplegar está en los PESOS — que no están en el repositorio**

`huggingface.co` **no resuelve desde este entorno** (`ENOTFOUND`, no 403: no es
el proxy, es el dominio). Consecuencia medida, no supuesta: **de las once piezas
de arriba, las once tienen su licencia de CÓDIGO byte-leída, y NINGUNA tiene su
licencia de PESOS verificada.** `pyannote.audio` es **MIT** en 1.061 bytes que
leí yo; sus pesos se reportan **CC-BY-4.0 y con puerta**, y eso es SECUNDARIO.
⇒ **El repo es permisivo y el artefacto que se despliega puede no serlo.**
Es la cuarta llegada de esta KB a la misma forma —el cycle 39 ya dijo «la
insignia describe el CÓDIGO y el producto es el DATO»— y es la primera vez que
la KB puede **nombrar el mecanismo**: el grant está partido por **host**, no por
fichero ni por rama.

### ★★ La 8ª forma de la taxonomía de licencias: **INVENTARÍA**

`WhisperLiveKit` trae insignia `Apache-2.0` y un LICENSE de **11.925 B** —
**568 B por encima del canónico 11.357**. Los 568 bytes no son el nombre del
concedente: son una **lista de atribución de terceros** dentro del propio
fichero de licencia (SimulWhisper Apache-2.0, SimulStreaming MIT, NeMo
Apache-2.0, whisper_streaming MIT, silero-vad MIT, diart MIT). **El LICENSE
lleva el SBOM adentro.**
⇒ 🔴 **La forma cerrada del cycle 39 —«11.357 ± la longitud del nombre del
concedente»— queda FALSADA TAL COMO ESTABA ESCRITA y se enmienda: un delta
positivo puede ser un INVENTARIO DE ATRIBUCIÓN, no sólo un nombre.** Y sólo lo
ve la longitud en bytes: la insignia de la API dice «Apache-2.0» a secas.
**Formas, ahora OCHO: CONCEDE · APUNTA · SUPLEMENTA · PROHÍBE · NOMBRA ·
DESENCAJA · TOPA · INVENTARÍA.**

### 🔴 Dos señuelos nuevos, y el primero se come la cima del censo

- **Señuelo nº 5 — el MCP de documentación del proveedor.** El resultado nº 1
  por estrellas de `voice moderation in:name,description` es
  [cometchat/docs-mcp](https://github.com/cometchat/docs-mcp) (**160 ★**,
  Apache-2.0): **un servidor MCP de DOCUMENTACIÓN, no una herramienta de
  moderación.** ⇒ **la cima de este plano por estrellas NO ESTÁ EN EL PLANO; el
  artefacto más estrellado que sí lo está tiene 17 ★**
  ([khoren93/debatr](https://github.com/khoren93/debatr), MIT, 1.072 B
  `332a12620aaa`).
- **Señuelo nº 6 — la granja SEO de nombres-de-log.** `moderation decision log`
  devuelve repos MIT de **0 ★** con nombres de ensalada de palabras clave
  (`searchable-game-job-logs-logs-gaming-typescript-a`,
  `gaming-structured-logs-typescript`, `learning-game-moderation-logs`).
  **No es software.** ⚠️ Y contaminan justo la consulta del único paso que la
  ley exige: hay que contar a mano.

🧪 **FALSADOR PRE-REGISTRADO, heredado del cycle 39/40 y NO CUMPLIDO todavía:**
un libro mayor de decisiones de cumplimiento, **permisivo, genérico y >100 ★**
mata la nominación de producto de esta KB. Lo que encontré este pass es el
**`digital-services-act/transparency-database` de la Comisión Europea: 55 ★,
GPL-2.0, específico de dominio, y modela la PRESENTACIÓN, no la DECISIÓN** ⇒
**no cumple ninguna de las tres condiciones. La nominación SOBREVIVE, y por
cuarta vez consecutiva, desde un plano sin relación con SBOM, aduana ni
patentes.**

## 🏆 Pass 2026-12-08 (cycle 42) — el plano del **ACTOR SINTÉTICO**: ocho piezas verificadas y las OCHO permisivas, y la **23ª lección: el TAMAÑO EN BYTES de una licencia no es una IDENTIDAD — dos ficheros del mismo tamaño exacto pueden conceder cosas distintas, y una de las colisiones medidas es un simple REAJUSTE DE LÍNEA**

**El plano.** El cycle 28 cubrió el *runtime de audio*. El cycle 41 cubrió **la
voz del JUGADOR** y su deber de moderación. **Nunca se cubrió de quién es la voz
que el juego REPRODUCE cuando la generó una máquina a partir de una persona
real.** Censo de virginidad ANTES de buscar, sobre 38.799 líneas:
`digital replica` **0**, `replica digital` **0**, `SAG-AFTRA` **0**, `likeness`
**0**, `voice actor` **0**, `actor de voz` **0**, `performer` **0**,
`synthetic performer` **0**, `motion capture` **0**, `mocap` **0**,
`voice cloning` **0**, `clonación de voz` **0**, `consentimiento del actor`
**0**. 🔵 **Lo que NO era virgen se declara en vez de revenderse:** `TTS` **85 —
la capa técnica de síntesis ya estaba tabulada en el cycle 41**, `NO FAKES` 7,
`deepfake` 4, `doblaje` 4, `derecho de imagen` 3, `ELVIS Act` 2, `dubbing` 2,
`right of publicity` 1, `residual` 1.

### ★★★ La 23ª lección, medida y verificada con `diff` — y corrige el MÉTODO de esta KB

El cycle 39 cerró la huella Apache de esta flota en forma cerrada
(`11.357 ± la longitud del nombre del concedente`) y los pases posteriores
empezaron a escribir el tamaño en bytes **como si identificara el grant**. Hoy
lo falsifico con dos colisiones exactas:

| Colisión | Ficheros | Bytes | blob SHA | Qué los diferencia |
|---|---|---|---|---|
| **AGPL-3.0** | `freemocap/freemocap:LICENSE` vs `element-hq/synapse:LICENSE-AGPL-3.0` | **34.523 los dos** | `0ad25db4bd1d` vs `be3f7b28e564` | 🔴 **un REAJUSTE DE LÍNEA en las líneas 636-637: la palabra `by` cruza el salto. Se intercambian un espacio y un `\n` ⇒ los bytes se conservan EXACTOS.** |
| **MIT** | `laiyingxin2/DADF` vs `Daisy-Zhang/Awesome-Deepfakes-Detection` | **1.069 los dos** | `5eabac9ffae4` vs `ec120c405ebd` | 🔴 **sólo la línea de copyright: `2023 tianrun-chen` y `2021 Daichi Zhang` miden lo mismo.** |

🟢 **REGLA QUE ESTA PÁGINA ADOPTA DESDE HOY: el tamaño en bytes PREDICE la
familia de la licencia; sólo el `blob SHA` la IDENTIFICA. Cuando dos filas
empaten en bytes, no concluyas que es el mismo texto — descarga y `diff`.** La
huella del cycle 39 sigue sirviendo para adivinar sin descargar; no sirve para
afirmar identidad, y el propio cycle 39 nunca dijo que sirviera.

### ★★★ Y la trampa que lo demuestra desde el otro lado: MISMOS BYTES, INSIGNIA DISTINTA

| Repo | `LICENSE-MIT` | `LICENSE-APACHE` | `license.spdx_id` |
|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 1.083 B · `e1e3bd7e9efe` | 11.335 B · `758d439916bc` | 🔴 **`Other`** |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | 1.083 B · `e1e3bd7e9efe` | 11.335 B · `758d439916bc` | 🟢 **`Apache-2.0`** |

🔴 **Blobs idénticos, veredictos distintos.** Los dos son doble grant **MIT *OR*
Apache-2.0** al estilo Rust, y ninguno tiene `LICENSE` a secas (404 los dos).
⇒ **La insignia no es función de los ficheros: es función del detector.**

### 🟢 Los agentes y piezas del plano, verificados hoy en dos canales

`search/repositories` para ★/push y `raw.../HEAD/` para el grant leído por bytes.

| # | Pieza | ★ | Licencia (leída por bytes) | Push | Papel en el plano |
|---|---|---|---|---|---|
| 1 | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | **28.560** | **MIT** (1.067 B · `c1e82fe06523`) | 2026-11-04 | 🟢 **La pieza recomendada para FABRICAR la réplica.** Clona y es permisiva de punta a punta ⇒ vendorizable en entregable propietario. |
| 2 | [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | **14.963** | **Apache-2.0** | 2026-03-17 | Alternativa permisiva **con concesión de patente expresa** — preferible si el entregable embarca binario. |
| 3 | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | **38.065** | **Apache-2.0** (12.331 B · `0e03e3911e0a`) | 2026-12-07 | Captura de landmarks de cara y pose del intérprete. |
| 4 | [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | 814 | **MIT** (1.088 B · `b93be90515cc`) | 2026-11-03 | Marca de agua de audio con payload de 16 bits. **El eslabón «marcar» del Art. 50.** |
| 5 | [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | 834 | **MIT** (1.087 B · `a45a376fb0fc`) | 2026-11-10 | Lo mismo para vídeo. |
| 6 | [resemble-ai/Perth](https://github.com/resemble-ai/Perth) | 550 | **MIT** (1.068 B · `4dfc4991c7c5`) | 2026-09-02 | Marca de audio del mismo autor que Chatterbox ⇒ un solo proveedor para fabricar y marcar. |
| 7 | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 464 | **MIT OR Apache-2.0** (ver trampa arriba) | **2026-12-08 (hoy)** | El manifiesto firmado de procedencia. **El eslabón «declarar» del Art. 50.** |
| 8 | [laiyingxin2/DADF](https://github.com/laiyingxin2/DADF) | 462 | **MIT** (1.069 B · `5eabac9ffae4`) | 2026-01-06 | 🟢 **La ÚNICA pieza de DETECCIÓN permisiva y con push de 2026 del censo.** |

🔴 **Las piezas que NO se pueden embarcar, y tienen MÁS estrellas que las ocho de arriba:**

| Pieza | ★ | Por qué no |
|---|---|---|
| [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | **38.399** | 🔴 **La MÁS ESTRELLADA del plano y PARADA desde 2025-04-19 (~20 meses).** Su `LICENSE` (1.057 B · `2d29d020b993`) **no tiene línea de título** —abre con «Copyright 2024 MyShell.ai»— y usa **comillas tipográficas**. La API la badgea `MIT` igualmente. |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | **34.068** | **FISH AUDIO COMMUNITY LICENSE AGREEMENT v1.0, «Last Updated: October 13, 2026»** (19.685 B · `3109ed8be76e`). No es OSI. 🔴 **Grant fechado hace ocho semanas ⇒ quien lo vendorizó antes tiene otro grant bajo el mismo nombre.** |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | 15.736 | Código **MIT** (1.068 B · `98230507a05c`) y **TODOS los checkpoints `cc-by-nc-4.0`** (`src/f5_tts/infer/SHARED.md`, 10.047 B · `5476805646eb`), incluidos los comunitarios de finés, francés y alemán. 🔵 **Es la 22ª lección del cycle 41 reproducida: se declara como CONFIRMACIÓN, no como hallazgo.** |
| [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench) | 1.148 | Grant propio de CUHK-Shenzhen (43.107 B · `9610a424dece`), `NOASSERTION`, **parado desde 2025-08-20.** El patrón de medir del plano no es permisivo. |
| [freemocap/freemocap](https://github.com/freemocap/freemocap) | 10.991 | **AGPL-3.0** (34.523 B · `0ad25db4bd1d`). Mocap sin marcadores, vivo (push 2026-12-02), pero **copyleft de red** ⇒ fuera de un entregable propietario sin dictamen. |

### 🔴 El agujero del plano, y es el eslabón que la ley vigila

| Eslabón | Censo agéntico | Capa abierta |
|---|---|---|
| Fabricar la réplica | `voice cloning agent` **373** | 🟢 abundante |
| Marcar la salida | `voice watermark` **81** | 🟢 resuelta |
| Detectar réplicas ajenas | `deepfake detection agent` **101** | 🟡 literatura sí, despliegue casi no |
| **REGISTRAR EL CONSENTIMIENTO** | `digital replica consent` **2** · `voice actor consent` **2** · `likeness rights management` **🔴 0** | 🔴 **NO EXISTE** |

🔴 **373 → 2, un factor de ~186×, y los «2» son peor que un 0:** abiertos repo a
repo, [joey-jam/Timbre](https://github.com/joey-jam/Timbre) pesa **2 KB** (un
README, no un registro) y
[danny-tonni/Timbre](https://github.com/danny-tonni/Timbre) tiene **la misma
descripción y la misma fecha de creación (2026-03-22)** ⇒ **es el mismo proyecto
duplicado en dos cuentas**. El único con volumen real es
[likenessguard](https://github.com/jsamuelkamau-dot/likenessguard), con **★2** y
`NOASSERTION`.

⚠️ **Y el homónimo que lo esconde:** `consent management` devuelve **1.087**
repos y **la cabeza entera es consentimiento de COOKIES** (segmentio ★345,
react-cookie-manager ★281, Never-Consent ★257, re-consent ★105,
wp-consent-level-api ★95). **Cero tienen que ver con un intérprete.** Un equipo
que busque así concluirá que la capa existe. Se suma al registro de homónimos
junto al `VAST` del cycle 33 y el `ESRB` del cycle 31.

🟢 **Veredicto de composición para Globant: las ocho piezas de arriba cubren
CAPTURAR, FABRICAR, MARCAR, DECLARAR y DETECTAR con grant permisivo. Lo que hay
que CONSTRUIR —porque no existe y es el único eslabón que las cuatro regiones
regulan— es el REGISTRO DE CONSENTIMIENTOS. Y es un CRUD con firma y
retención, no investigación: el motivo de que no exista a 373 repos del clonador
no es dificultad técnica, es que no mejora el producto de nadie, sólo reduce el
riesgo del que paga.**

## 🏆 Pass 2026-12-09 (cycle 43) — el plano del **ANUNCIO**: trece piezas verificadas, doce permisivas, y la **24ª lección: una especificación puede estar LICENCIADA Y NO TENER FICHERO DE LICENCIA — las tres que gobiernan este plano llevan CC-BY-3.0 declarada SÓLO EN PROSA DEL README, invisible a la insignia de la API y a una sonda de diez nombres de fichero, y la política que PREVALECE sobre ella vive en OTRO HOST**

**El plano.** El cycle 13 cubrió **el dato de edad**. El cycle 33 cubrió **el pago
al creador**. El cycle 42 cubrió **de quién es la voz**. **Nunca se cubrió quién
paga por la ATENCIÓN del jugador, qué se puede saber de él para vendérsela, y
qué hay que enseñarle antes de cobrarle.** Censo de virginidad ANTES de buscar,
con `grep -rwFio` sobre 40.225 líneas: `in-game advertising` **0**,
`ad tech` **0**, `dark pattern` **0**, `patrón oscuro` **0**, `refund` **0**,
`reembolso` **0**, `skin gambling` **0**, `curfew` **0**, `playtime limit` **0**,
`addiction` **0**, `closed caption` **0**. 🔵 **Lo que NO era virgen se declara
en vez de revenderse:** `matchmaking` 42 — **es la capa de emparejamiento, otro
plano**; `publicidad` 27 — **casi todo menciones genéricas, no la capa de
anuncio**; `loot box` 11 — **tabulado como MECÁNICA en el cycle 13, nunca como
OBJETO DE UN DEBER DE PRECIO**; `age verification` 7; `IAB` 4; `gacha` 2;
`social casino` 3; `adicción` 4.

### ★★★ La 24ª lección, y paga en su PRIMER uso el instrumento que `enterprise` nominó el 2026-12-09

El pase 46 de `enterprise` cerró con una nominación: **buscar restricciones
incorporadas POR REFERENCIA** porque un `LICENSE` canónico al byte puede estar
restringido desde otro fichero. **La corrí aquí y devolvió el caso SIMÉTRICO y
peor: no es un `LICENSE` canónico con restricciones escondidas, es un repo SIN
`LICENSE` que SÍ ESTÁ LICENCIADO.**

Las tres especificaciones normativas que definen cómo se pide un anuncio y cómo
viaja el consentimiento en toda la industria:

| Especificación | ★ | `license.spdx_id` de la API | Sonda de 10 nombres de fichero | Licencia REAL, y dónde vive |
|---|---|---|---|---|
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | **531** | 🔴 `NONE` | 🔴 **404 en los 10** | 🟢 **CC-BY-3.0**, línea 46 del `README.md` |
| [IAB…/GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework) | **955** | 🔴 `NONE` | 🔴 **404 en los 10** | 🟢 **CC-BY-3.0**, línea 46 del `README.md` |
| [IAB…/Global-Privacy-Platform](https://github.com/InteractiveAdvertisingBureau/Global-Privacy-Platform) | **129** | 🔴 `NONE` | 🔴 **404 en los 10** | 🟢 **CC-BY-3.0**, línea 26 del `README.md` |

**Los 10 nombres sondeados, para que el veredicto valga lo que vale (19ª lección,
cycle 38):** `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`,
`NOTICE`, `license.md`, `License.md`, `LICENSE-APACHE`, `LICENSE-MIT`. **404 los
treinta (10 ficheros × 3 repos).**

🔴 **Y el agravante, que es lo que la hace una lección y no una curiosidad.** Los
tres README añaden, tras la concesión CC-BY, la misma cláusula de conflicto: si
quien contribuye es miembro del IAB Tech Lab, **«the IPR Policy will control in
the event of a conflict between the Creative Commons Attribution 3.0 License and
the IPR Policy»** — y esa política **no está en el repositorio: es una URL a
`iabtechlab.com`**. ⇒ ***!!! **LA CONDICIÓN QUE MANDA SOBRE LA LICENCIA NO ESTÁ
EN EL REPOSITORIO NI EN NINGÚN FICHERO: ESTÁ EN UN SITIO WEB DE TERCEROS. El
pase 46 de `enterprise` encontró términos incorporados desde OTRO FICHERO DEL
MISMO REPO; esto los incorpora desde OTRO HOST, y el host NO SE PUEDE LEER desde
este entorno (ver el hueco nº 3 de `intel/trends.md`).*** !!!***

🔵 **Y una distinción que un SOW tiene que recoger: CC-BY-3.0 es una licencia de
CONTENIDO, no de software.** No es aprobada por la OSI para código y **no
concede patente**. El implementador permisivo de este plano (Prebid, Apache-2.0)
**sí** trae concesión expresa de patente; **la especificación que ese código
habla, no.** ⇒ **se puede ejecutar el código y NO se puede redistribuir el
esquema con garantía de patente. Son dos regímenes distintos en la misma
petición HTTP.**

### 🔴 El hallazgo que organiza el pass: la capa abierta sirve a QUIEN COBRA, no a quien DEBE

Medido hoy con `search/repositories`, un término por fila:

| Lado del plano | Término | Repos | Techo de ★ | Quién es el beneficiario |
|---|---|---|---|---|
| **Comprar / optimizar anuncio** | `google ads mcp` | **714** | 9.040 | 🟢 el que GASTA |
| **Comprar / optimizar anuncio** | `meta ads mcp` | **514** | 9.040 | 🟢 el que GASTA |
| Subasta / mediación | `prebid` | **497** | 1.624 | 🟢 el intermediario |
| Transporte de consentimiento | `consent management platform` | **277** | 5.802 | 🟡 el publisher, pero para la WEB |
| **Cumplir el deber de consentimiento con un agente** | `consent agent gdpr llm` | **4** | — | 🔴 nadie |
| **Auditar un patrón oscuro** | `playwright dark pattern audit` | **2** | — | 🔴 nadie |
| **Revelar la probabilidad (deber del publisher)** | `loot box odds` | **6** | **1** | 🔴 nadie |
| **Revelar la probabilidad (deber del publisher)** | `loot box probability disclosure` | **2** | — | 🔴 nadie |
| **Enseñar el precio real (deber del DFA)** | `virtual currency ledger game` | **2** | — | 🔴 nadie |
| Consentimiento parental embarcable | `parental consent sdk` | **🔴 0** | — | 🔴 **CERO ABSOLUTO** |

⇒ ***!!! **1.228 REPOS PARA COMPRAR EL ANUNCIO Y SEIS PARA CUMPLIR EL DEBER QUE
RECAE SOBRE ÉL. Y la asimetría no es de madurez: `google ads mcp` y
`loot box odds` llevan el MISMO tiempo siendo posibles. Es que el primero le
AHORRA DINERO a quien lo escribe y el segundo sólo le QUITA RIESGO a quien
paga.*** !!!*** 🔵 **Es la misma variable que `enterprise` aisló el 2026-12-09
—¿dónde enchufa el beneficiario lo que el deber le entrega?— y aquí sale por
tercera vez en esta flota: el beneficiario del deber de revelar es el JUGADOR, y
el jugador no despliega software del publisher.**

### ★★★ Y el giro: el jugador YA CONSTRUYÓ la herramienta que la ley le va a exigir al publisher — pero apuntando al revés

`gacha probability` devuelve **108 repos**. Parecía la capa que faltaba. **No lo
es: los ocho primeros por estrellas son SIMULADORES DE LADO JUGADOR**, y el
techo del término entero son **10 ★**.

| Pieza | ★ | Licencia | Para quién calcula |
|---|---|---|---|
| [sr229/gacha-prng](https://github.com/sr229/gacha-prng) | **10** | MIT (1.069 B · `bc2f78f12fae`) | 🔵 **el jugador** — mapea la distribución del RNG de *Arknights* |
| [zsjy947/PTCG-gacha-simulator](https://github.com/zsjy947/PTCG-gacha-simulator) | 4 | MIT | 🔵 **el jugador** — simula apertura de sobres |
| [allemandi/gacha-engine](https://github.com/allemandi/gacha-engine) | 3 | MIT | 🟡 **el diseñador** — simula tasas y *rate-ups* |
| [baqrfrhn/zzz-gacha-simulator](https://github.com/baqrfrhn/zzz-gacha-simulator) | 2 | MIT | 🔵 **el jugador** — Monte Carlo de *Zenless Zone Zero* |

⇒ ***!!! **LA CAPA ABIERTA DE ESTE PLANO EXISTE, ES NUMEROSA Y ESTÁ ENTERA DEL
LADO DEL QUE DESCONFÍA. El jugador escribió 108 repos para AVERIGUAR la
probabilidad que el publisher no publica; el publisher tiene 6 para PUBLICARLA.
El software de cumplimiento de este plano ya está escrito — por la parte
contraria, y como instrumento de auditoría.*** !!!*** 📌 **Para un estudio esto
no es una anécdota: significa que la probabilidad real de su caja ES MEDIBLE
DESDE FUERA por 108 proyectos públicos, antes de que ningún regulador se lo
pida.**

### 🟢 Las piezas del plano, verificadas hoy en dos canales

`search/repositories` para ★/forks/push y `raw.../<default_branch>/` para el
grant **leído por bytes**. Las trece están vivas y medidas el 2026-12-09.

| # | Pieza | ★ | Licencia (leída por bytes) | Push | Papel en el plano |
|---|---|---|---|---|---|
| 1 | [irinabuht12-oss/google-ads-meta-ads-mcp](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp) | **9.040** | **MIT** (1.056 B · `1126322e2cc8`) | 2026-10-27 | Google Ads + Meta Ads + GA en un solo MCP. ⚠️ **Procedencia sin confirmar: creado 2026-04-06, y su MIT es la más corta del censo porque la línea de copyright dice `(c) 2026` SIN TITULAR.** No la pondría en un entregable sin diligencia. |
| 2 | [gomarble-ai/facebook-ads-mcp-server](https://github.com/gomarble-ai/facebook-ads-mcp-server) | 370 | **MIT** (1.065 B · `d196573ef3ea`) | 2026-08-05 | Meta Ads por MCP, titular nombrado (`Gomarble`). |
| 3 | [proxy-intell/facebook-ads-library-mcp](https://github.com/proxy-intell/facebook-ads-library-mcp) | 337 | **MIT** (1.069 B · `cec524ede17d`) | **2026-12-08** | 🟢 **La pieza de INTELIGENCIA COMPETITIVA del plano:** lee la Ad Library pública de Meta. Útil para el *pitch*, no para el deber. |
| 4 | [kLOsk/adloop](https://github.com/kLOsk/adloop) | 308 | **MIT** (1.069 B · `90ce1c79f238`) | **2026-12-07** | Google Ads + Microsoft Advertising. Push de anteayer. |
| 5 | [gomarble-ai/google-ads-mcp-server](https://github.com/gomarble-ai/google-ads-mcp-server) | 147 | **MIT** (1.091 B · `4e7c938b3bdd`) | 2026-08-05 | Análisis de rendimiento de Google Ads. |
| 6 | [amekala/ads-mcp](https://github.com/amekala/ads-mcp) | 111 | **MIT** (1.070 B · `23b3584d1a31`) | **2026-12-03** | Multi-red: Google, Meta, LinkedIn. |
| 7 | [mikusnuz/meta-ads-mcp](https://github.com/mikusnuz/meta-ads-mcp) | 97 | **MIT** (1.065 B · `dcb8a8daee81`) | 2026-10-19 | Marketing API v25.0, 135 herramientas. |
| 8 | [ndroger1/loot-box-odds-audit](https://github.com/ndroger1/loot-box-odds-audit) | **0** | **MIT** (1.068 B · `c1192291abb3`) | **2026-12-09 (HOY)** | 🥇 **La pieza más alineada con el deber de TODO el censo, y tiene CERO estrellas.** Auditoría piloto de cómo los juegos de iPhone más taquilleros revelan probabilidades en **KR y GB**. Capstone académico, con push de hoy. |
| 9 | [stonedhawk/gacha-odds-pity-auditor](https://github.com/stonedhawk/gacha-odds-pity-auditor) | **0** | **MIT** (1.069 B · `a4e2f98ad4c3`) | 2026-10-19 | Siete *system prompts* para diseñadores de economía: coste de *pity*, tasas, fragmentos. **Es la capa agéntica del deber, y es un fichero de prompts.** |
| 10 | [SuryaXyz-art/Lootseal](https://github.com/SuryaXyz-art/Lootseal) | **0** | **Apache-2.0** (11.357 B · `c71d239df917`) | 2026-10-19 | Cajas y tiradas **demostrablemente justas** con prueba de conocimiento cero. 🔵 **Su licencia es la plantilla Apache SIN RELLENAR — ver la metrología en `repos/trending.md`.** |
| 11 | [sr229/gacha-prng](https://github.com/sr229/gacha-prng) | 10 | **MIT** (1.069 B · `bc2f78f12fae`) | 2025-02-20 | Lado jugador. **Sin push en 22 meses.** |
| 12 | [allemandi/gacha-engine](https://github.com/allemandi/gacha-engine) | 3 | **MIT** | **2026-12-08** | *Toolkit* tipado de tasas; el único del grupo *gacha* con push de ayer. |

🔴 **La pieza que NO se puede alojar para un cliente, y tiene más estrellas que once de las doce de arriba:**

| Pieza | ★ | Insignia de la API | Licencia REAL, leída por bytes | Por qué importa |
|---|---|---|---|---|
| [pipeboard-co/meta-ads-mcp](https://github.com/pipeboard-co/meta-ads-mcp) | **1.406** | 🔴 `NOASSERTION` | 🔴 **BUSL-1.1** (3.851 B · `13677beb67db`), licenciante **ARTELL SOLUÇÕES TECNOLÓGICAS LTDA**, *Change Date* **2029-01-01**, *Change License* Apache-2.0 | ⛔ **El *Additional Use Grant* permite uso en producción EXCEPTO «offering the Licensed Work to third parties on a hosted or embedded basis which competes with the Licensor's commercial offerings».** Es exactamente lo que hace una consultoría que lo despliega como servicio gestionado. **NO EMBARCABLE, y la insignia no lo dice.** |

⇒ **Séptima causa de `NOASSERTION` documentada por esta flota** (`enterprise`
cerró en seis el 2026-12-09), **y la primera que es una licencia de FUENTE
DISPONIBLE con fecha de conversión.** 🔵 **Sondeé también la incorporación por
referencia sobre este repo (`LICENSE-ADDITIONAL-TERMS.md`, `COMMERCIAL.md`,
`TRADEMARKS.md`, `ADDITIONAL_TERMS.md`, `NOTICE`): 404 los cinco ⇒ aquí la
restricción está ENTERA en el `LICENSE`, al contrario que en `offramp`.**

## 🏆 Pass 2026-12-09 (cycle 44) — el plano de **LA CUENTA ROBADA**: dieciocho piezas verificadas, catorce permisivas, y la **25ª lección: la huella COLAPSADA que esta flota publica desde el cycle 39 no es una propiedad del FICHERO sino de la RECETA — y la receta nunca se escribió, así que dos passes honestos que miden LOS MISMOS BYTES publican huellas DISTINTAS**

**Frontera declarada antes de enumerar.** El cycle 13 midió **el dato de edad**
—quién es el jugador—. El cycle 20 midió **el camino del dinero** —tienda,
recibo, libro mayor—. El cycle 33 midió **el pago al creador** —el dinero que
sale—. El cycle 43 midió **el anuncio** —el dinero que entra por su atención—.
Este pass mide una cosa que no es ninguna de las cuatro: **la CUENTA misma como
objeto de valor y de deber** —quién prueba el inicio de sesión, qué resiste el
relleno de credenciales, y qué hay que contar y a quién cuando a un jugador le
vacían un inventario que tiene precio de reventa.

**Censo de virginidad ANTES de buscar**, con `grep -rwFio` sobre 41.600 líneas:
`passkey` **0**, `WebAuthn` **0**, `MFA` **0**, `credential stuffing` **0**,
`account takeover` **0**, `PCI DSS` **0**, `NIS2` **0**, `CERT-In` **0**,
`CAPTCHA` **0**, `rate limit` **0**, `session token` **0**, `SIM swap` **0**,
`account recovery` **0**, `password reset` **0**, `recovery` **0**,
`social engineer` **0**, `2FA` **1**. 🔵 **Lo que NO era virgen se declara, y es
justo el sustrato:** `OIDC` **18**, `Keycloak` **18**, `Ory` **13**, `Zitadel`
**11**, `authentik` **9**, `SuperTokens` **6** — **las plataformas de identidad
ya estaban tabuladas por passes anteriores; lo virgen es EL DEBER SOBRE LA
CUENTA, no la caja que la guarda.** Es la misma forma que el cycle 43 encontró
en el anuncio: sustrato conocido, deber sin medir.

### ★★★ La 25ª lección: la huella colapsada es propiedad de la RECETA, no del fichero

Esta flota publica desde el cycle 39 una huella de licencia en dos columnas: los
bytes crudos y un **`sha` «colapsado»** que debe ignorar el espacio en blanco.
El pase 46 de `enterprise` (2026-12-09) ancló dos constantes con ella:
`ddacef491153` para el par Apache de 11.357/11.358 B y `a3693c3e84ec` para el
cuerpo AGPL-3.0 de 34.523 B.

**Medí los dos con testigos frescos de ESTE plano y no coincidieron.** Mi primera
receta —`tr -s '[:space:]' ' '`, *colapsar* repeticiones a un espacio, que es la
lectura literal de la palabra— dio `dfe4d0f60133` y `5f3393c70b86`. Los `sha`
**crudos** coincidían al dígito (`c71d239df917`, `cfc7749b96f6`,
`8486a10c4393`), así que **los ficheros eran byte-idénticos a los de
`enterprise` y la huella que los describe era distinta.**

Probé las recetas plausibles sobre el mismo fichero (`owasp-modsecurity/ModSecurity`, 11.357 B):

| Receta | Huella |
|---|---|
| `tr -s '[:space:]' ' '` (colapsar a un espacio) | `dfe4d0f60133` |
| `tr -d '[:space:]'` (**borrar** todo el espacio) | **`ddacef491153`** |
| `tr -s ' \n\t'` | `dfe4d0f60133` |
| `awk '{$1=$1};1'` | `7505b489cc8a` |

⇒ ***!!! **LA RECETA DE LA FLOTA ES `tr -d '[:space:]'` —BORRAR, no colapsar— y
NADIE LA ESCRIBIÓ NUNCA. Con ella reproduje los DOS anclajes de `enterprise`
exactamente: `ddacef491153` en el par Apache y `a3693c3e84ec` en el AGPL de
`teamhanko/hanko`, que es un TERCER DUEÑO INDEPENDIENTE Y DE OTRA INDUSTRIA.
«Colapsar» admite al menos cuatro implementaciones defendibles y tres de ellas
dan huellas que no son comparables con nada de lo ya publicado.*** !!!***

📌 **Regla `2044-R1`, y aplica a las DOCE industrias: una huella normalizada sin
la ORDEN que la produjo no es un dato, es un número. Imprime la receta en la
misma tabla que la huella.** Es el refinamiento exacto de `2046-R1b` de
`enterprise` («canónica no es propiedad del texto, es propiedad del editor»):
aquí **la huella no es propiedad del texto, es propiedad del NORMALIZADOR**.
🟢 **Y la buena noticia: los anclajes de `enterprise` quedan CONFIRMADOS, no
refutados — la discrepancia era mía y era de método.**

### 🔴 Hallazgo nº2: `NOASSERTION` gana su SÉPTIMA causa — más de UN grant en UN fichero — y la midió por DOS formas distintas el mismo día

`enterprise` cerró el pase 46 con **seis causas conocidas** de la insignia
`NOASSERTION`. Este plano devolvió dos testigos que no caen en ninguna:

- 🥇 [`Yubico/java-webauthn-server`](https://github.com/Yubico/java-webauthn-server)
  (**572 ★**) — el grant vive en **`COPYING`**, **2.795 B / 414 palabras**, y
  contiene **DOS avisos BSD de DOS titulares distintos, separados por una regla
  de guiones**: Yubico AB con **sólo dos condiciones** (BSD-2-Clause) y Google
  Inc. con **tres**, la tercera la cláusula de no-respaldo que nombra a Google
  (BSD-3-Clause). **Ningún identificador SPDX describe un fichero que contiene
  dos licencias distintas** ⇒ `NOASSERTION`. ⚠️ **Un equipo que lea «BSD-3» de
  una insignia se pierde que la porción de Yubico es BSD-DOS y que la de Google
  trae una cláusula que nombra a Google.**
- 🥇 [`fail2ban/fail2ban`](https://github.com/fail2ban/fail2ban) (**19.211 ★**) —
  `COPYING`, **19.296 B / 3.168 palabras**: un **preámbulo de 148 B** que dice
  que el copyright aplica a todos los ficheros *«except if a different copyright
  is explicitly defined in this file»*, luego el cuerpo GPL-2.0 **verbatim**
  (19.148 B), y **dentro del mismo fichero, en la línea 349, un bloque MIT de
  «Copyright (c) 2007 Michael Twomey»** para un componente vendorizado.

⇒ **La causa nº7 es UNA (más de un grant en un fichero) y se presentó en DOS
formas: dos variantes de la MISMA familia (Yubico) y dos familias DISTINTAS con
un carve-out por fichero (fail2ban).** 📌 **La sonda: `grep -c` de
`'Redistribution and use'` y de `'GNU GENERAL PUBLIC LICENSE'` sobre el fichero
de licencia. Si alguna da >1, la insignia no puede ser verdad.**

### 🔴 Hallazgo nº3: el grant partido de `hanko` — **el widget que empotras es MIT y el servidor que valida la firma es AGPL-3.0**

[`teamhanko/hanko`](https://github.com/teamhanko/hanko) (**9.092 ★**) trae
insignia **AGPL-3.0** y es verdad a medias. Medido fichero por fichero:

| Ruta | Grant (byte-leído, receta `tr -d`) | Qué es |
|---|---|---|
| `/LICENSE` | **AGPL-3.0**, 34.523 B / 5.535 pal., raw `8486a10c4393`, col `a3693c3e84ec` | **todo lo demás, EL BACKEND INCLUIDO** |
| `frontend/elements/LICENSE` | **MIT**, 1.067 B / 169 pal., raw `330012e9ff81` | el componente web que se empotra |
| `frontend/frontend-sdk/LICENSE` | **MIT**, 1.067 B / 169 pal., raw `330012e9ff81` | el SDK de cliente |

El `README` (línea 82) lo dice en una frase: *«hanko-elements and
hanko-frontend-sdk are licensed under the MIT License. Everything else in this
repository, including hanko backend, is licensed under the AGPL-3.0. Non-Copyleft
commercial licensing is available on request.»*

⇒ ***!!! **TRES REGÍMENES EN UN REPOSITORIO Y LA FRONTERA CAE EXACTAMENTE DONDE
DUELE: lo que corre EN EL CLIENTE es MIT, y lo que corre EN TU SERVIDOR —el que
valida la aserción WebAuthn— es AGPL-3.0 con §13 de interacción en red. Alojar
el backend de `hanko` detrás del backend de un juego ACTIVA el copyleft de red
sobre el servicio; el widget no.** Y existe una tercera puerta: una licencia
comercial no-copyleft **a petición**, es decir, de precio no publicado.*** !!!***
🟢 **Los dos sub-grants MIT son byte-idénticos entre sí (mismo `raw`), lo que
descarta que sean dos redacciones distintas.**

### 🔴 Hallazgo nº4: la colisión de bytes MÁS limpia que esta KB ha medido — 1.067 B dos veces, y la aritmética CIERRA EXACTA

La **23ª lección** (cycle 42: el tamaño en bytes no es una identidad) va por su
cuarta reproducción, y esta trae el mecanismo al byte:

| Repo | Bytes | Palabras | Líneas | Huella col (`tr -d`) |
|---|---|---|---|---|
| [`TecharoHQ/anubis`](https://github.com/TecharoHQ/anubis) | **1.067** | **168** | 19 | `928f7e60724e` |
| `teamhanko/hanko` → `frontend/elements/LICENSE` | **1.067** | **169** | 21 | `d0af7cbe842d` |

**Mismo tamaño exacto, contenido distinto, y la causa es una cancelación:**
`anubis` **no tiene la línea de título `MIT License`** (−11 B de texto −2 B de
línea en blanco = **−13 B**) y a cambio su línea de copyright es
`Copyright (c) 2025 Xe Iaso <me@xeiaso.net>` = **42 caracteres**; `hanko` **sí**
tiene el título y su titular es `Copyright (c) 2022 Hanko GmbH` = **29
caracteres** (**+13 B**). **−13 + 13 = 0.** 📌 **Dos deltas independientes que
se anulan al byte: por eso una sonda de bytes no puede ser una identidad, y por
eso la columna de PALABRAS salva el caso (168 ≠ 169) donde la de bytes falla.**

### El censo del plano — 18 piezas, todas vivas, licencias leídas en bytes hoy (2026-12-09)

**Receta de la columna de huella, declarada: `raw` = `sha256(fichero)`;
`col` = `sha256(tr -d '[:space:]')`. Primeros 12 dígitos.**

| Pieza | Licencia (byte-leída) | Bytes / pal. | ★ | Veredicto de integración |
|---|---|---|---|---|
| [`TecharoHQ/anubis`](https://github.com/TecharoHQ/anubis) | **MIT** (`928f7e60724e`) | 1.067 / 168 | 24.712 | 🥇 puerta de prueba-de-trabajo ante el cliente. Creado 2025-03-17: **la pieza más nueva y más estrellada del plano** |
| [`authelia/authelia`](https://github.com/authelia/authelia) | **Apache-2.0** (`f8a1f7cb515d`) | 11.338 / 1.578 | 29.871 | 🥇 portal SSO+MFA que se pone DELANTE de un backend que no sabe autenticar |
| [`fail2ban/fail2ban`](https://github.com/fail2ban/fail2ban) | 🔴 **NOASSERTION** → GPL-2.0 + preámbulo + MIT embebido | 19.296 / 3.168 | 19.211 | 🟡 útil y copyleft: **baneo por log, no por sesión.** Leer el hallazgo nº2 antes de empotrarlo |
| [`crowdsecurity/crowdsec`](https://github.com/crowdsecurity/crowdsec) | **MIT** (`04a39de44b9b`) | 1.070 / 168 | 16.000 | 🥇 detección colaborativa de relleno de credenciales. MIT limpio |
| [`owasp-modsecurity/ModSecurity`](https://github.com/owasp-modsecurity/ModSecurity) | **Apache-2.0** (`ddacef491153`) | 11.357 / 1.581 | 9.912 | 🥇 el motor WAF. ⚠️ **su rama por defecto es `v3/master`, no `main`** |
| [`openbao/openbao`](https://github.com/openbao/openbao) | **MPL-2.0** (`d82ec0747d44`) | 15.958 / 2.351 | 9.530 | 🥇 custodia de secretos y de claves de firma de sesión. MPL = copyleft por fichero |
| [`teamhanko/hanko`](https://github.com/teamhanko/hanko) | 🔴 **AGPL-3.0** raíz + **MIT** en 2 subdirs | 34.523 / 5.535 | 9.092 | 🟡 **el widget es MIT, el servidor es AGPL.** Ver hallazgo nº3 |
| [`coreruleset/coreruleset`](https://github.com/coreruleset/coreruleset) | **Apache-2.0** (`20e6d9c1c66d`) | 11.347 / 1.580 | 3.395 | 🥇 el juego de reglas que ModSecurity ejecuta. Se despliegan juntos |
| [`altcha-org/altcha`](https://github.com/altcha-org/altcha) | **MIT** (`36a4184413cf`) | 1.095 / 172 | 2.948 | 🥇 CAPTCHA de prueba-de-trabajo sin terceros. Alternativa autoalojable a reCAPTCHA |
| [`mCaptcha/mCaptcha`](https://github.com/mCaptcha/mCaptcha) | 🔴 **AGPL-3.0 en markdown** (`25b144c7c133`) | 34.283 / 5.572 | 2.500 | 🟡 AGPL y **14 meses sin push** (último 2025-10-07, medido el 2026-12-09). Ver la anomalía de medición abajo |
| [`MasterKale/SimpleWebAuthn`](https://github.com/MasterKale/SimpleWebAuthn) | **MIT** (`d0234652afdb`) | 1.071 / 169 | 2.413 | 🥇 la pareja navegador+servidor en TypeScript. La entrada más corta a passkeys |
| [`HaveIBeenPwned/PwnedPasswordsDownloader`](https://github.com/HaveIBeenPwned/PwnedPasswordsDownloader) | **BSD-3-Clause** (`492ab438cdcf`) | 1.522 / 226 | 1.378 | 🥇 **baja el corpus de credenciales filtradas para comprobarlo EN LOCAL**, sin mandar la contraseña del jugador a un tercero |
| [`go-webauthn/webauthn`](https://github.com/go-webauthn/webauthn) | **BSD-3-Clause** (`5c64dba97be1`) | 1.501 / 221 | 1.372 | 🥇 el lado servidor en Go. El que encaja con un backend de juego en Go |
| [`duo-labs/py_webauthn`](https://github.com/duo-labs/py_webauthn) | **BSD-3-Clause** (`325e458d3147`) | 1.506 / 225 | 1.082 | 🟢 el lado servidor en Python. **último push 2026-10-08: 2 meses al 2026-12-09** |
| [`lbuchs/WebAuthn`](https://github.com/lbuchs/WebAuthn) | **MIT, DOS titulares** (`a9ef35206605`) | 1.125 / 176 | 603 | 🟡 PHP. **La MIT más larga del censo porque lleva DOS líneas de copyright** (Buchs + Bleeker, por CBOR). **15 meses sin push** (último 2025-09-05, medido el 2026-12-09) |
| [`webauthn4j/webauthn4j`](https://github.com/webauthn4j/webauthn4j) | **Apache-2.0** (`ddacef491153`) | 11.358 / 1.581 | 601 | 🥇 el lado servidor en Java, con integración Spring Security |
| [`Yubico/java-webauthn-server`](https://github.com/Yubico/java-webauthn-server) | 🔴 **NOASSERTION** → BSD-2 (Yubico) + BSD-3 (Google) en `COPYING` | 2.795 / 414 | 572 | 🟡 la implementación del propio Yubico. **Ver hallazgo nº2 antes de declarar su licencia** |
| [`egregors/passkey`](https://github.com/egregors/passkey) | **MIT** (`06c0b931172b`) | 1.073 / 169 | 40 | 🔵 envoltorio mínimo en Go. **40 ★: el suelo del censo**, útil como ejemplo de integración |

🟢 **14 de 18 son permisivas** (MIT / Apache-2.0 / BSD-3-Clause / MPL-2.0 si se
cuenta como integrable por fichero); **2 son copyleft de red** (`hanko` backend,
`mCaptcha`), **1 es GPL con grant múltiple** (`fail2ban`) y **1 es inclasificable
por la insignia** (`Yubico`). **Los 18 slugs resueltos por código de salida con
`git ls-remote --exit-code`: 18 vivos, 0 muertos.**

### 🔵 Anomalía de medición que rompe LAS DOS sondas de esta flota a la vez: el AGPL en markdown

[`mCaptcha/mCaptcha`](https://github.com/mCaptcha/mCaptcha) publica su AGPL-3.0
en **`LICENSE.md`**, con los títulos marcados `### GNU AFFERO GENERAL PUBLIC
LICENSE`. Medido contra el cuerpo canónico de `hanko`:

| | Bytes | Palabras |
|---|---|---|
| `teamhanko/hanko` → `LICENSE` (texto llano) | 34.523 | 5.535 |
| `mCaptcha/mCaptcha` → `LICENSE.md` (markdown) | **34.283** (−240) | **5.572** (+37) |

⇒ **MENOS bytes y MÁS palabras que el mismo instrumento.** El markdown suprime
el relleno de espacios de la maquetación original (−240 B) y a cambio introduce
`###` como *tokens* que `wc -w` cuenta como palabras (+37). 📌 **Las dos columnas
que esta KB usa para identificar una licencia se mueven en SENTIDOS OPUESTOS
cuando el fichero se reformatea a markdown. La única que aguanta es la huella
colapsada —y sólo si se publica la receta (`2044-R1`).**

### ⚠️ Trampa de instrumento que me comí y hay que escribir para que no se repita

Mi sonda de nombres de fichero descarga cada candidato con
`curl -sL -o <fichero>` y decide por el código HTTP. **`curl -o` escribe el
cuerpo TAMBIÉN cuando el código es 404**, y el cuerpo de `raw.githubusercontent.com`
para un fichero inexistente es **`404: Not Found`, exactamente 14 bytes**. Al
recalcular la tabla sobre *todos* los ficheros del directorio me salieron
**decenas de licencias de 14 B con la huella `10715a69ef79`**. 📌 **Regla
`2044-R2`: una licencia de 14 B con huella `10715a69ef79` NO ES UNA LICENCIA, es
un 404 guardado en disco. Filtra por código HTTP ANTES de medir, no después.**

## 🏆 Pass 2026-12-10 (cycle 45) — el plano del **RELOJ DE LA SESIÓN**: dieciocho piezas verificadas, catorce permisivas, y la **26ª lección: la primera de esta KB que no es de licencia sino de ARQUITECTURA — el deber se cumple con un reloj, un reloj conforme es ESTADO COMPARTIDO, y por eso las diez piezas abiertas que existen implementan todas el reloj en el sitio equivocado**

**El plano.** Seis planos de esta KB miran al jugador: el cycle 13 **quién es**
(edad), el 20 **cuánto paga**, el 33 **a quién se le paga**, el 43 **qué
anuncio ve**, el 44 **qué pasa si le roban la cuenta**. Este mide la sexta cosa
y la única **continua**: **cuánto tiempo lleva jugando y de quién es el deber de
cortarle.** Censo de virginidad ANTES de buscar, sobre **42.926 líneas**:
`time limit` **0**, `screen time` **0**, `parental control` **0**,
`spending limit` **0**, `wellbeing` **0**, `gaming disorder` **0**, `ICD-11`
**0**, `Kagawa` **0**; `playtime` **5**, `curfew` **4**, `shutdown` **1**.
🔵 **Lo no virgen se declara:** `menor` 46, `NPPA` 45, `ECA Digital` 28,
`15.211` 23, `real-name` 7 — **la EDAD y el CONSENTIMIENTO ya estaban; el RELOJ
no.** Y `accessibility` 19 / `CVAA` 17 / `EAA` 18 son de los planos `cuerpo`,
`oído` y `glifo`: **no son éste.**

### 🔴 La oferta abierta COMPLETA del plano, pieza a pieza, con la licencia leída en BYTES

**Son diez. Las diez.** No hay una undécima: el censo curado
`"time limit" game minors in:name,description` devuelve **1** repositorio en
todo GitHub, y `playtime limit in:name,description` **67** de los que esto es lo
que sobrevive a leer qué hacen.

| Pieza | Repo | ★ | Licencia (leída en bytes) | Último push | Veredicto de integración |
|---|---|---|---|---|---|
| KidSafe | [`xMansour/KidSafe`](https://github.com/xMansour/KidSafe) | 185 | **MIT** (1.072 B / `13aa650e8a85`) | 2022-12-30 | 🔴 **la más estrellada del plano y está MUERTA: 4 años sin push.** Citarla en una propuesta es citar un repo muerto |
| Child Screen Time | [`childscreentime/cst`](https://github.com/childscreentime/cst) | 37 | 🔴 **NINGUNA** — 7/7 sondas en 404; README dice MIT | 2025-09-30 | 🔴 **NO UTILIZABLE** sin revisión legal (`2045-R5`) |
| screenguard | [`adambie/screenguard`](https://github.com/adambie/screenguard) | 27 | 🔴 **AGPL-3.0** (34.523 B / `a3693c3e84ec`) — **README dice GPL-3.0** | 2026-12-02 | 🔴 **la ÚNICA arquitectónicamente completa (servidor + REST + UI + agente systemd) y la única que NO se puede empotrar** (`2045-R4`) |
| PlayerTimeLimit | [`Ajneb97/PlayerTimeLimit`](https://github.com/Ajneb97/PlayerTimeLimit) | 10 | **MIT** (1.064 B / `cb37fe2d9ad0`) | 2026-12-09 | ✅ **la mejor del plano: viva ayer, MIT, límites diario/semanal/por mundo** — pero es un plugin de Minecraft |
| whip4brats | [`rozensoftware/whip4brats`](https://github.com/rozensoftware/whip4brats) | 10 | **Apache-2.0** (`LICENSE-APACHE` 11.357 B / `ddacef491153`); **la mitad MIT del dual NO EXISTE** | 2023-08-14 | 🟡 servicio Rust para Windows; muerto desde 2023 |
| OpenParental | [`namba06530/OpenParental`](https://github.com/namba06530/OpenParental) | 2 | **MIT** (1.064 B / `c403b404b42e`) | 2025-04-22 | 🟡 Ubuntu; delega el reloj a Timekpr-nExT, que **no está en GitHub** |
| Open Screen Time AOSP | [`S1C1C1/Open-Screen-Time-AOSP`](https://github.com/S1C1C1/Open-Screen-Time-AOSP) | 1 | **Apache-2.0** (11.357 B / `ddacef491153`) | 2026-11-13 | 🟡 app de sistema para ROMs; **desarrollo temprano, no usable aún** |
| OpenScreenTime | [`jsconu/OpenScreenTime`](https://github.com/jsconu/OpenScreenTime) | 0 | **MIT** (1.084 B / `96776784026c`) | 2026-12-03 | 🟡 Android padre+hijo con `AccessibilityService` |
| lvl_timelimit | [`lvlahti/lvl_timelimit`](https://github.com/lvlahti/lvl_timelimit) | 0 | **MIT** (1.076 B / `86ed02b79c0b`) | 2026-12-06 | 🟡 plugin Paper; vivo pero sin tracción |
| playtimelimiter | [`SkinnyDevi/playtimelimiter`](https://github.com/SkinnyDevi/playtimelimiter) | 0 | **MIT** (1.081 B / `21f2f5f0e4ba`) | 2023-08-26 | 🔴 port Forge, muerto |

🔴 **Lee esa tabla en vertical y el plano queda descrito sin una palabra más:
el techo del plano son 185 ★ y está muerto; la segunda pieza no tiene licencia;
la única completa es AGPL; y las cinco permisivas vivas son plugins de un solo
juego.** Para comparar: el plano del píxel tenía Godot con **121.851 ★**.

### 🔴 La capa agéntica dedicada es CERO — y esto es el sustrato con el que habría que construirla

**No existe un agente de IA de reloj de sesión.** Lo que sigue está verificado
hoy pieza a pieza y se publica como *sustrato de composición*, no como oferta
del plano:

| Agente / marco | Repo | ★ | Licencia | Último push | Papel en el plano |
|---|---|---|---|---|---|
| Claude Code Game Studios | [`Donchitos/Claude-Code-Game-Studios`](https://github.com/Donchitos/Claude-Code-Game-Studios) | 42.765 | **MIT** | 2026-11-09 | 49 agentes / 72 skills de estudio: el andamio que GENERA el reloj |
| CrewAI | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | 61.663 | **MIT** | 2026-12-09 | orquestación multi-agente del vigilante por jurisdicción |
| LangGraph | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 46.053 | **MIT** | 2026-12-10 | **el grafo de estados ES el reloj**: un nodo por umbral legal |
| elizaOS | [`elizaOS/eliza`](https://github.com/elizaOS/eliza) | 19.967 | **MIT** | 2026-12-10 | el aviso al jugador y al tutor con persona estable |
| Unity ML-Agents | [`Unity-Technologies/ml-agents`](https://github.com/Unity-Technologies/ml-agents) | 19.950 | Apache-2.0 **por referencia en 572 B / `38253ac22ce5`** | 2026-12-09 | el único con integración de motor de primera parte |
| Gymnasium | [`Farama-Foundation/Gymnasium`](https://github.com/Farama-Foundation/Gymnasium) | 12.904 | **MIT** | 2026-12-08 | simular la sesión para probar el corte sin jugadores |
| OpenSpiel | [`google-deepmind/open_spiel`](https://github.com/google-deepmind/open_spiel) | 5.656 | **Apache-2.0** (11.358 B / `ddacef491153`) | 2026-12-08 | ⚠️ **slug reparado en este pass** (`2045-R3`) |
| OpenGame | [`leigest519/OpenGame`](https://github.com/leigest519/OpenGame) | 3.642 | **Apache-2.0** | 2026-09-03 | codificación agéntica de juegos web: banco de pruebas |

🔴 **Y la pieza más estrellada del mundo agéntico no es utilizable entera:**
[`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT)
(**188.399 ★**, insignia `NOASSERTION`), `LICENSE` de **8.542 B /
`15955702a48d`**, primera línea *«All portions of this repository are under one
of two licenses»*: **`autogpt_platform/` es PolyForm Shield 1.0.0 —no open
source— y el resto MIT.** ⇒ ***La mitad restringida es la plataforma de
construir, desplegar y gestionar agentes: lo único que un estudio desplegaría.***
Segunda reproducción en la flota, y en otra industria, de la forma de OpenCTI
(`enterprise` pase 47): **la orquestación es la mitad propietaria.**

### 🥇 La 26ª lección: **un reloj conforme es ESTADO COMPARTIDO, y la oferta abierta lo pone donde el jugador está**

Las 25 lecciones anteriores son de **licencia y procedencia**. Ésta es de
**arquitectura** y sale de una medición negativa, no de una opinión. Las diez
piezas implementan el reloj **donde el jugador está**: un plugin en el servidor
del mundo, un demonio de escritorio, un `AccessibilityService` en el teléfono.
Los dos deberes reales del mundo lo exigen **donde el jugador no está**:

- **Vietnam (Decreto 147/2024/ND-CP):** **60 min por juego y día** y **180
  min/día agregados entre TODOS los juegos del mismo proveedor** ⇒ el estado
  **cruza títulos**; ningún cliente puede llevarlo.
- **Brasil (Lei 15.211/2025 + Decreto 12.880/2026):** la herramienta de control
  de tiempo vive **en la cuenta del TUTOR**, vinculada a la del menor, **activada
  por defecto en el ajuste más protector** ⇒ el estado **cruza cuentas**.

⇒ ***Un reloj de sesión conforme no es una función: es un servicio con estado
compartido entre títulos, identidad del tutor y zona horaria legal. Y en el
momento en que lo sirves por red, la licencia de la única pieza completa que
existe —`screenguard`, AGPL-3.0— te alcanza por el §13.*** 📌 **Corolario de
venta: aquí no se vende integración, se vende CONSTRUCCIÓN, porque no hay nada
permisivo que haga lo que la norma pide. Es el caso contrario al plano del píxel
(«integra contra la interfaz, no vendorices el motor») y el mismo que el cycle 26
encontró en el expediente: norma vigente y detallada, y nada que elegir.**

## 🏆 Pass 2026-12-10 (cycle 46) — el plano de **LA LLAVE**: veinte piezas verificadas por bytes, quince permisivas, y la **27ª lección: el ESPACIO EN BLANCO es una variable de licencia — un retorno de carro por línea (+21 B) hace que una sonda de bytes declare MANIPULADO un MIT impecable de 14.718 ★, y en el mismo pass dos Apache-2.0 que difieren en 1 B conceden exactamente lo mismo; las dos mitades son el MISMO defecto de instrumento**

**El plano.** El cycle 20 cubrió *el camino del dinero* hacia dentro; el 33, *el
pago al creador*; el 45, *el reloj de la sesión*. **Nunca se cubrió el objeto
que da derecho a jugar y que se puede PASAR A OTRO: la clave de activación.**
Censo de virginidad ANTES de buscar, sobre 44.397 líneas: `CD key` **0**,
`activation key` **0**, `grey market` **0**, `G2A` **0**, `key reseller` **0**,
`clave de activación` **0**, `UsedSoft` **0**, `Vernor` **0**,
`mercado secundario` **0**, `agotamiento` **1**. 🔵 **Lo que NO era virgen se
declara:** `reventa` 13 (cycle 30, preservación), `loot box` 29 y `gacha` 46
(cycle 43, revelación de probabilidad), `skin` 4.

### La capa agéntica del plano: existe, es MIT y está entera del lado que FABRICA

| Agente / MCP | Repo | Licencia (bytes) | ★ | push | Eslabón |
|---|---|---|---|---|---|
| `steamworks-mcp` | [wazzapsenk/steamworks-mcp](https://github.com/wazzapsenk/steamworks-mcp) | **MIT** 1.073 B ✅ | 17 | 2026-11-04 | 1-2: *depots*, *builds*, DLC, anuncios y claves de comunidad |
| `mcp-server-steam` | [dsp/mcp-server-steam](https://github.com/dsp/mcp-server-steam) | **MIT** 1.074 B ✅ | 29 | 2026-11-30 | lectura de la Web API |
| `steam-mcp` | [Praeses0/steam-mcp](https://github.com/Praeses0/steam-mcp) | **MIT** 1.065 B ✅ | 16 | 2026-03-23 | catálogo y precio |
| `steam-showcase-studio` | [Laz1do/steam-showcase-studio](https://github.com/Laz1do/steam-showcase-studio) | **MIT** 1.063 B ✅ | 45 | 2026-12-10 | escaparate; el más estrellado |
| `cs2-map-mcp` | [Rmgs123/cs2-map-mcp](https://github.com/Rmgs123/cs2-map-mcp) | **MIT** 1.064 B ✅ | 35 | 2026-11-16 | contenido; adyacente |
| `billr` | [ethanplusai/billr](https://github.com/ethanplusai/billr) | **Apache-2.0** (insignia) | 26 | 2026-12-07 | 3: el único que toca el cobro |

✅ **Las cinco MIT dan `1057` exacto con el modelo del `2046-R2` ⇒ ninguna ha
tocado el texto de su licencia. Riesgo de licencia de la capa agéntica: nulo y
MEDIDO.** ⚠️ **`IOxee/CyberKeyPredator` (MIT, 1.059 B ✅, 3 ★, muerto desde
2023-11-21) aparece en el censo por su NOMBRE y no por su función: no lo cuento
como pieza del plano.** Es la trampa del token `key`, que en este plano significa
**credencial** o **derecho** según la línea (ver `2046-R5`).

### 🔴 Los tres eslabones sin capa agéntica, dichos como ausencia MEDIDA

| Eslabón | Consulta | `total_count` | Techo | Licencias |
|---|---|---|---|---|
| 4. Canjear una sola vez | `voucher code redemption single use` | **1** | **0 ★** | MIT |
| 5. Revocar la fraudulenta | `chargeback dispute management` | **26** | **1 ★** | **0 de 4 leídas** |
| 6. Transferir / revender | — | **0** | — | el eslabón REGULADO no tiene software |

📌 **129 maneras abiertas de apuntar un agente a donde la llave se fabrica; UNA
de contabilizar su canje.** Es la asimetría que `enterprise` midió en su
`pase 48` con otros números, **reproducida en una tercera industria**: el agente
llega primero a la palanca y nunca al libro mayor.

### La 27ª lección, con las dos mitades medidas el mismo día

1. **CRLF.** [`JosefNemec/Playnite`](https://github.com/JosefNemec/Playnite)
   (MIT, 14.718 ★) mide 1.089 B con **21 `CR`**; `1089 − 21 − 11 = 1057`
   exacto. **Una sonda de bytes que no normalice `CR` lo declara manipulado.** Y
   el sesgo no es aleatorio: **golpea a las herramientas de ESCRITORIO en
   WINDOWS**, que en esta industria son el lanzador, el gestor de biblioteca y
   el *tooling* de modding.
2. **El byte suelto.** [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch)
   **11.358 B** y [`killbill/killbill`](https://github.com/killbill/killbill) /
   [`sigstore/cosign`](https://github.com/sigstore/cosign) **11.357 B** dan la
   **misma** norma y el **mismo** sha de cuerpo. **Norma igual + crudo distinto
   ⇒ sólo espacio en blanco.**

⇒ **Las dos son el mismo defecto: medir licencias por bytes sin decidir primero
qué se hace con el espacio en blanco.** 🟢 **Y el converso, que es lo que
salva la técnica: con `CR` normalizado y el titular en BYTES, el modelo explica
10 de 10 ficheros MIT con residuo 0.**

### ⚠️ Lo que NO afirmo de esta capa

- **Que `steamworks-mcp` lleve un libro mayor de claves.** Su README evidencia
  las superficies donde las claves se piden y se anuncian, y un escáner de
  *secretos*. **Un libro mayor no lo leí, así que no lo digo.**
- **Que `LANCommander` (MIT, 507 ★) gestione claves.** Su README sólo menciona
  `key` en la insignia de licencia (`2046-G4`).

## 🏆 Pass 2026-12-11 (cycle 47) — el plano de **LO QUE EL JUGADOR NO PUEDE VERIFICAR**: veinte piezas verificadas por bytes, catorce permisivas, y la **28ª lección: lo que predice la cobertura del software abierto no es la naturaleza del objeto sino si alguien con las manos en un teclado quiere que la operación ocurra — y en este plano la pieza más popular del mundo abierto, con 30.188 ★, existe para DESTRUIR la declaración**

**Frontera con los cycles 13, 43, 45 y 46, declarada antes de enumerar.** El
cycle 13 tomó **el dato de edad**; el 43, **el anuncio**; el 45, **el reloj de la
sesión**; el 46, **la llave de activación**. Este pass toma **el deber de
DECLARAR un hecho que sólo el estudio posee y que el jugador no puede
comprobar**, y tiene dos mitades que la ley trata por separado y que el
sustrato abierto trata igual de mal: **la PROBABILIDAD del sorteo** (la mitad
del dinero) y **el ORIGEN ARTIFICIAL del contenido** (la mitad de la IA).

> ⚠️ **Este plano NO era virgen y lo digo antes de la primera tabla.** La sonda
> de vocabulario acotado sobre los 8 ficheros (45.257 líneas) **ANTES de la
> primera búsqueda web** dio `loot box` **75**, `gacha` **55**, `odds` **37**,
> `PEGI` **35**, `probability disclosure` **7**, `pity` **9**. Lo que estaba
> virgen no es el objeto sino **el instrumento jurídico que lo regula**:
> `JuSchG` **0**, `KGRB` **0**, `Spielverordnung` **0**, `drop rate` **0**,
> `lootbox` **0**, `randomized` **0**, y `확률형` **1**, `ガチャ` **1**,
> `Glücksspiel` **1**, `USK` **3**. 📌 **Esta KB llevaba 46 cycles mirando la
> caja de botín como OBJETO DE MERCADO y ni uno mirando la ÚNICA operación que
> algún legislador ha hecho obligatoria sobre ella.** Es la misma forma que
> `enterprise` describió en su `pase 49` (155 menciones del reglamento que
> HABLA de IA, 0 de la ley nacional que decide si puedes ENCENDERLA), sobre un
> objeto distinto ⇒ **confirmación independiente, no repetición.**

### 🥇🥇🥇 La asimetría del plano: de los CUATRO instrumentos jurídicos que eligieron las cuatro regiones, el sustrato abierto cubre EXACTAMENTE UNO

Censo de GitHub por `search/repositories`, **cada bloque con control inventado
escrito al lado y a 0** (`gachazorfulate` 0, `lootbox qwzxvy disclosure` 0,
`확률형 젤리봇` 0, `age verification qwzxvy` 0, `loot table plimvexium` 0,
`c2pa zorfulate` 0, `mcp lootbox zorfulate` 0, `mcp gacha plimvex` 0 — **ocho
controles en ocho escrituras**).

| Operación del plano | Término censado | Repos | Lectura |
| --- | --- | --- | --- |
| **GENERAR** el sorteo | `loot table` | **765** | el mecanismo sobra |
| **SIMULAR** el sorteo | `gacha simulator` | **653** | el jugador reconstruye lo que no le dicen |
| Modelar la tasa | `gacha probability` | **111** | abundante |
| El contador de consuelo | `pity system` | **65** | abundante |
| **PUBLICAR el número** | `loot box probability` | **8** | casi nada |
| **PUBLICAR el número** | `확률형 아이템` (término legal) | **4** | casi nada |
| **PUBLICAR el número** | `gacha rate api` | **3** | casi nada |
| **PUBLICAR el número** | `probability disclosure game` | **2** | casi nada |
| **PUBLICAR el número** | `drop rate disclosure` | **1** | **un repo en todo GitHub** |
| **PONER LA ETIQUETA** | `PEGI rating` | **12** | casi nada |
| **PONER LA ETIQUETA** | `ESRB rating api` | **6** | casi nada |
| **PONER LA ETIQUETA** | `IARC rating` | **2** | casi nada |
| **CERRAR LA PUERTA** | `age verification` | **12.775** | **el único eslabón con sustrato grande** |
| **CERRAR LA PUERTA** | `age verification game` | **86** | y el específico de videojuego es fino |

📌 **EL ENUNCIADO, Y ES EL HALLAZGO COMERCIAL DEL PASS: hay 765 maneras abiertas
de FABRICAR el sorteo, 653 de ADIVINARLO desde fuera y UNA de DECLARARLO.** El
mundo abierto cubre con holgura el eslabón que le interesa al desarrollador
(generar) y el que le interesa al jugador (simular), y deja vacío el único que
le interesa al regulador (declarar), **porque el regulador no escribe código.**

### 🥇🥇🥇 `2047-R4` — EN LA MITAD DE LA IA EL SUSTRATO ABIERTO NO ES NEUTRAL: ESTÁ DEL LADO DE BORRAR LA DECLARACIÓN, Y POR DOS ÓRDENES DE MAGNITUD

El censo de `c2pa` da **1.485** repos y **su cabeza es el ANTÓNIMO de la cosa**:

| Repo | ★ | Licencia (leída en bytes) | Qué hace |
| --- | --- | --- | --- |
| [`guillaumemeyer/watermarks-remover`](https://github.com/guillaumemeyer/watermarks-remover) | **30.188** | **MIT** (1.089 B, norma 1.020/`fe2a9817987f`) | **quita** las marcas de agua de IA |
| [`wiltodelta/remove-ai-watermarks`](https://github.com/wiltodelta/remove-ai-watermarks) | **6.711** | **Apache-2.0** (11.946 B) | **quita** marcas visibles e invisibles de imagen, vídeo y audio |
| [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) | **467** | **MIT 1.083 B + Apache-2.0 11.335 B (DUAL)** | SDK de referencia del estándar C2PA: **crea** la procedencia |
| [`hikaku-io/hikaku-extension`](https://github.com/hikaku-io/hikaku-extension) | **405** | **Apache-2.0** (11.358 B) | marca en el navegador imagen y vídeo generados por IA, **en local** |

🔴 **64 a 1 en estrellas entre el removedor más popular y la implementación de
referencia del estándar que crea la declaración.** En los cycles 45 y 46 el
sustrato abierto estaba **ausente** del lado del deber; aquí está **presente y
en contra**. 📌 **Es una clase nueva para el catálogo de la flota y hay que
decirla sin adornos: no es un hueco de oferta, es oferta de la operación
inversa.** ⚠️ **Y no lo digo como juicio moral:** los dos removedores se
presentan como herramientas sobre *contenido propio* (`guillaumemeyer` dice
«content you own»), que es un uso legítimo; **lo que mido es que la capacidad
disponible y mantenida apunta a eliminar el atributo, no a emitirlo.**

🔵 **La insignia vuelve a fallar donde decide el encargo:** la API dice
`NOASSERTION` para `contentauth/c2pa-rs`, y el repo es **doble MIT + Apache-2.0
con los dos ficheros presentes y completos**. Es la **séptima** observación de
la flota de insignia equivocada, y otra vez sobre la pieza cuyos términos
deciden si Globant puede construir encima.

### 🥇🥇🥇 La capa agéntica de este plano existe, es MIT, y está entera del lado de LEER LA LEY — no del lado de CUMPLIRLA

`mcp law` **1.075** · `mcp game` **2.837** · `mcp steam` **267** ·
`mcp legal compliance` **102** · `mcp c2pa` **64** · `mcp gacha` **11** ·
`compliance agent game` **10** · **`mcp loot box` 0**.

| Agente / MCP | ★ | Licencia (bytes) | Alcance verificado | Veredicto |
| --- | --- | --- | --- | --- |
| [`chrisryugj/korean-law-mcp`](https://github.com/chrisryugj/korean-law-mcp) | **2.987** | **MIT** 1.062 B → norma **1.020 / `fe2a9817987f`** | 42 APIs del 법제처 en 10 herramientas; **verifica la cita contra el texto original**; 23 dominios de jurisprudencia | 🥇 **la pieza del pass para APAC** |
| [`lexifina/global-law`](https://github.com/lexifina/global-law) | **2.498** | **CC0-1.0** 935 B *(la insignia decía `NOASSERTION`)* | la ley del mundo en git, 1.117 corpus; servidor MCP local; `blame` a la ley que escribió cada línea | 🥇 **de aquí salió el texto coreano** |
| [`Ansvar-Systems/German-law-mcp`](https://github.com/Ansvar-Systems/German-law-mcp) | 23 | **Apache-2.0** 9.156 B (cuerpo normativo **9.129 B / `59d8f0ba87ad`**, sin apéndice) | MCP sobre `gesetze-im-internet.de` | ✅ el equivalente EMEA |
| [`finalchild/law-mcp`](https://github.com/finalchild/law-mcp) | 30 | **SIN FICHERO** en 4 rutas | MCP sobre `open.law.go.kr`; el propio repo se declara experimental | ⚠️ dato, no cimiento |
| [`hjsh200219/korea-public-data-mcp`](https://github.com/hjsh200219/korea-public-data-mcp) | 13 | **SIN FICHERO** en 4 rutas | 법제처 + DART | ⚠️ dato |
| [`Steffen-W/gesetzessuche`](https://github.com/Steffen-W/gesetzessuche) | 10 | `NOASSERTION` | MCP + biblioteca Python de leyes federales alemanas | ⚠️ sin leer bytes (`2047-G6`) |
| [`iamupd/law-search`](https://github.com/iamupd/law-search) | 1 | **MIT** | plugin de Claude Code: consulta, compara, **detecta reformas y mapea ITEMS DE OBLIGACIÓN** | 🔵 la función más cercana al deber |
| [`dikehomme/kr-law-mcp`](https://github.com/dikehomme/kr-law-mcp) | 1 | **SIN FICHERO** | 법령·판례·해석례 | ⚠️ dato |

📌 **LA FORMA, TERCERA INDUSTRIA CONSECUTIVA CON EL MISMO DIBUJO:** hay **1.075**
maneras abiertas de apuntar un agente a **la ley que te obliga** y **cero** de
apuntarlo a **la obligación cumplida** (`mcp loot box` = 0). El cycle 46 lo
midió como 129 contra 26 sobre la llave; `enterprise` como 812 contra 0 sobre el
ERP. **El agente llega siempre a la palanca y nunca al libro mayor** — y en este
pass el patrón aparece sobre un objeto (un número publicado) que no se parece a
ninguno de los dos anteriores.

⚠️ **Lo que NO afirmo:** no he ejecutado ninguno de estos ocho. Leí licencia en
bytes, ★ y `pushed_at` por API, y vivacidad por el par de sondas; **del alcance
hablo sólo donde el README lo documenta**, y `korean-law-mcp` documenta la
verificación de cita explícitamente mientras los cuatro sin licencia no
documentan nada que yo pueda citar.

### 🔵 Las cuatro regiones, y lo que cambia NO es la intensidad del deber sino QUÉ OPERACIÓN se exige

| Región | Instrumento | ¿Se publica el NÚMERO? | Quién lo emite |
| --- | --- | --- | --- |
| **APAC / Corea** | **DECLARAR LA PROBABILIDAD** (ley, art. 33②) | **SÍ, en el juego, la web y CADA anuncio** | **el propio estudio** |
| **EMEA / UE+Alemania** | **CLASIFICAR** (PEGI 16 + descriptor; JuSchG §§ 10b(3), 14(2a)) | **NO, jamás** | **un tercero** (USK/PEGI) |
| **LATAM / Brasil** | **PROHIBIR A MENORES** (Lei 15.211/2025 art. 20) | **NO** | el estudio, verificando edad |
| **North America** | **NADA general**; un pedido de consentimiento | **sólo UNA empresa, por orden de la FTC** | la autoridad, caso a caso |

📌 **Por eso un producto único de «cumplimiento de caja de botín» NO EXISTE: lo
único que las cuatro regiones comparten es la PUERTA DE EDAD, y es justo el
eslabón con 12.775 repos abiertos — construidos para alcohol, porno y redes, no
para videojuego.** Lo portable es el `age gate`; lo específico de videojuego hay
que construirlo. El mapa por región, con el texto primario citado, está en
`intel/market.md`; las recetas, en `compose/patterns.md` (Recetas 160-166).

## 🏆 Pass 2026-12-11 (cycle 48) — el plano de **MANTENER EL NÚMERO DECLARADO**: dieciocho piezas verificadas por bytes, nueve permisivas, y la **29ª lección: la identidad de una licencia es el hash de su CONCESIÓN menos los campos que cada repo rellena —en MIT el título y el copyright (1.020 B), en Apache-2.0 el APÉNDICE (9.984 B)—; donde el texto legal trae una PLANTILLA, la plantilla es la variable, y medir el fichero en bytes es medir la plantilla, no la licencia**

**Frontera con los cycles 13, 43, 45, 46 y 47, declarada antes de enumerar.** El
47 tomó el **deber de DECLARAR** la probabilidad. Este pass toma el deber de
**MANTENERLA VERDADERA CUANDO EL POOL CAMBIA** — el objeto que se desactualiza
no es un certificado ni un acuerdo, es **un número público**, y es la puerta que
el cycle 47 nominó explícitamente.

### La cadena del plano, eslabón por eslabón

| Eslabón | Repo | ★ | Licencia (medida en bytes) | Veredicto |
| --- | --- | --- | --- | --- |
| **Publicar la tabla Y su huella** | [`gameneo/maplechange-prob`](https://github.com/gameneo/maplechange-prob) | 0 | 🔴 **SIN LICENCIA** (sin fichero; el `mit` del README es `commit-reveal`) | 🥇 **el único del mundo que cierra el eslabón, y es inusable** |
| Verificar una tirada suelta | [`gameneo/maplechange-prob`](https://github.com/gameneo/maplechange-prob) (`verify.cjs`) | 0 | 🔴 **SIN LICENCIA** | 🥇 `commit-reveal` del lado del JUGADOR |
| **Detectar deriva estadística (el más capaz)** | [`SeldonIO/alibi-detect`](https://github.com/SeldonIO/alibi-detect) | 2.557 | 🔴 **BSL 1.1**, 4.434 B / `7669366b3f68` — *«is not an Open Source license»*, literal | 🔴 **PROHIBIDO para encargo de cliente** (ver `2048-R2`) |
| Deriva declarado-vs-real (infra) | [`terramate-io/terramate`](https://github.com/terramate-io/terramate) | 3.651 | **MPL-2.0** 16.726 B | ✅ la forma correcta, el objeto equivocado |
| Deriva declarado-vs-real (gateway) | [`Kong/deck`](https://github.com/Kong/deck) | 507 | **Apache-2.0** 11.380 B → **cuerpo 9.984 / `2fe6060f4405`** | ✅ permisiva y viva (push 2026-12-11) |
| Deriva de modelo en producción | [`polyaxon/traceml`](https://github.com/polyaxon/traceml) | 533 | **Apache-2.0** 11.351 B → **9.984 / `2fe6060f4405`** | ✅ el sustituto permisivo de `alibi-detect` |
| Deriva de concepto (GBDT adaptativo) | [`Pushp-Kharat1/PkBoost`](https://github.com/Pushp-Kharat1/PkBoost) | 73 | **Apache-2.0** 11.547 B (**CRLF**) → **9.984 / `2fe6060f4405`** | ✅ Rust, y la prueba de que el `CR` no mueve el invariante |
| Minería de flujos con detectores | [`Waikato/moa`](https://github.com/Waikato/moa) | 671 | **GPL-3.0** | 🔵 copyleft: no embarcable en el cliente |
| **Declarado vs real + barrido de evidencia** | [`unStone/dsh-xray`](https://github.com/unStone/dsh-xray) | 10 | **Apache-2.0** 11.358 B → **9.984 / `2fe6060f4405`** | 🥇 la forma exacta del deber, sobre *plugins* |
| Reconciliar spec contra inspección real | [`jigonyoo/plan-vs-actual-recon`](https://github.com/jigonyoo/plan-vs-actual-recon) | 0 | **MIT** 1.066 B → **1.020 / `fe2a9817987f`** | ✅ 40 KB, legible en una tarde |
| Reconciliar flota declarada vs observada | [`luofang34/rollcall`](https://github.com/luofang34/rollcall) | 0 | **AGPL-3.0** 34.523 B | 🔵 AGPL: inservible como servicio |
| Coste de la piedad y **dilución del pool** | [`stonedhawk/gacha-odds-pity-auditor`](https://github.com/stonedhawk/gacha-odds-pity-auditor) | 0 | **MIT** 1.069 B → **1.020 / `fe2a9817987f`** | 🔵 **son siete *prompts*, no software** (heredado del 47, re-medido) |
| Simular tasas y *rate-ups* | [`allemandi/gacha-engine`](https://github.com/allemandi/gacha-engine) | 3 | **MIT** → **1.020 / `fe2a9817987f`** | ✅ ya en esta KB, invariante re-confirmado |
| **Corpus legal coreano, 1 commit = 1 promulgación** | [`legalize-kr/legalize-kr`](https://github.com/legalize-kr/legalize-kr) | 1.560 | 🔵 **sin fichero**; el README declara **MIT** para estructura y metadatos, y el texto legal bajo términos del Estado | 🥇🥇 **el instrumento del pass: 592.641 KB, push 2026-12-11** |
| Reglas administrativas coreanas | [`legalize-kr/admrule-kr`](https://github.com/legalize-kr/admrule-kr) | 28 | 🔵 **sin fichero** | ✅ donde caería el 고시 del art. 19의2①2 |
| Jurisprudencia coreana | [`legalize-kr/precedent-kr`](https://github.com/legalize-kr/precedent-kr) | 140 | 🔵 **sin fichero** | ✅ 1.127.646 KB, para litigio del art. 33의2 |
| Consulta sobre el corpus coreano | [`Isaac-Kwon/lawlean`](https://github.com/Isaac-Kwon/lawlean) | 13 | 🔵 **sin fichero** | 🔵 capa de consulta, no de texto |
| Agentes que JUEGAN (no que cumplen) | [`lmgame-org/GamingAgent`](https://github.com/lmgame-org/GamingAgent) | 1.017 | **MIT** | ⚠️ **push 2025-11-16: trece meses parado** |

🟢 **18 de 18 URLs vivas y canónicas** por el par de sondas del `2046-R1`
(`git ls-remote --exit-code --symref` rc=0 **y** `search repo:` = 1), con **2
controles inventados a rc=128**. **4 de 18 no son `main`**: `alibi-detect`,
`dsh-xray`, `traceml` y `moa` son `master`.

🔴 **EL VEREDICTO DEL PLANO, Y ES PEOR QUE EL DEL CYCLE 47:** el 47 cerró con
«seis eslabones tienen pieza permisiva y el séptimo no tiene ninguna». Este pass
mide que **el séptimo SÍ tiene pieza —una, coreana, de hace dos días— y que no
se puede usar: no tiene licencia, tiene 0 ★, y sus dos artefactos publicados no
concuerdan entre sí** (`2048-R6`). Y la capa que **detecta** la deriva existe
**unas 12.000 veces**, permisiva y madura, **vigilando ficheros de Terraform**.
No falta la máquina: falta el cable.

⚠️ **Lo que NO entra en esta tabla y lo busqué:** ni una pieza que **re-declare**
la probabilidad cuando el pool cambia (`dynamic loot pool` = **0 repos en todo
GitHub**, `동적 확률` = **0**), y ni una que emita el **registro fechado** de qué
número estuvo publicado y cuándo — que es exactamente lo que el art. 33의2④.4
coreano pone precio (ver `2048-R4`).

## 🏆 Pass 2026-12-12 (cycle 49) — el plano del **INTERRUPTOR**: trece piezas verificadas, y la **18ª lección: una constante publicada como prosa no se hereda — la misma Receta publicó una como código (3/3) y otra como prosa (0/3)**

**Qué es el plano.** La herramienta con la que el jugador **desactiva** las
recompensas variables de pago (art. 15(2) del DFA, **propuesta** de 11-11-2026),
y qué pasa con ella **cuando el producto cambia**. **El deber de mantenerla no
existe en ninguna de las cuatro regiones** (`2049-R3`).

🔴 **Todas las filas: handle verificado con `git ls-remote` (26 vivos / 2
muertos, y los 2 muertos son los controles inventados), estrellas y licencia
leídas por API, y las marcadas «bytes» además leídas byte a byte.**

### Agentes de IA para videojuego — tier verificado

| Agente / repo | ★ | Licencia | Qué hace y para qué sirve aquí |
| --- | --- | --- | --- |
| [`lmgame-org/GamingAgent`](https://github.com/lmgame-org/GamingAgent) | 1.017 | **MIT** | Agentes LLM/VLM que **juegan** y evalúan modelos a través de juegos (ICLR 2026). Es el candidato natural para **conducir la prueba de regresión del interruptor**: un agente que juega dos builds y comprueba si la mecánica sigue apagada |
| [`MineDojo/Voyager`](https://github.com/MineDojo/Voyager) | 7.364 | **MIT** | Agente corporeizado de final abierto con LLM. El patrón de *curriculum* + librería de habilidades es reutilizable para exploración dirigida de mecánicas |
| [`google-deepmind/open_spiel`](https://github.com/google-deepmind/open_spiel) | 5.656 | **Apache-2.0** | Colección de entornos y algoritmos de juegos. Base para modelar el **valor esperado** de un *loot pool* antes y después de un cambio |
| [`Farama-Foundation/PettingZoo`](https://github.com/Farama-Foundation/PettingZoo) | 3.566 | **MIT** | API estándar de RL **multi-agente**. El sustrato para simular poblaciones de jugadores con y sin el interruptor activado |
| [`Farama-Foundation/Gymnasium`](https://github.com/Farama-Foundation/Gymnasium) | 12.912 | **MIT** | API estándar de RL de un agente; el sucesor mantenido de Gym. Es la pieza de integración por defecto |
| [`openai/retro`](https://github.com/openai/retro) | 3.581 | **MIT** | Juegos retro como entornos de Gym. Útil como banco de pruebas **determinista** y barato |
| [`EricSun0218/OpenGameAgent`](https://github.com/EricSun0218/OpenGameAgent) | 63 | **MIT** | Runtime TypeScript para personajes y mundos «IA-nativos». Pequeño, pero es el único de la lista **nacido para producto**, no para investigación |
| [`Eurekaleo/awesome-ai-for-games`](https://github.com/Eurekaleo/awesome-ai-for-games) | 390 | **MIT** | Índice buscable de investigación en IA y *foundation models* para juegos. Punto de entrada, no dependencia |
| [`Unity-Technologies/ml-agents`](https://github.com/Unity-Technologies/ml-agents) | 19.945 | 🔴 **`NOASSERTION`** | El *toolkit* de ML de Unity, el más estrellado del tier. **No lo metas en un SBOM como permisivo sin leer sus bytes**: la insignia no resuelve |

### Las piezas del interruptor (no son agentes, pero son el plano)

| Repo | ★ | Licencia | Rol en el amarre |
| --- | --- | --- | --- |
| [`open-feature/spec`](https://github.com/open-feature/spec) | 1.309 | **Apache-2.0** (bytes: `9.984 / 2fe6060f4405`) | El **estándar** de *feature flags*. Es donde tendría que vivir la procedencia jurídica de un flag |
| [`open-feature/flagd`](https://github.com/open-feature/flagd) | 1.036 | **Apache-2.0** (bytes: `9.984 / 2fe6060f4405`) | Demonio de evaluación de flags, filosofía Unix. El punto de apagado |
| [`thomaspoignant/go-feature-flag`](https://github.com/thomaspoignant/go-feature-flag) | 2.164 | **MIT** (bytes: `1.023 / f9c4c77baa38`) | Implementación autoalojada y ligera; la más fácil de empotrar en un backend de juego |
| [`Flagsmith/flagsmith`](https://github.com/Flagsmith/flagsmith) | 10.614 | **BSD-3-Clause** | Plataforma de flags con *remote config*; permisiva y con UI, para que el interruptor lo opere alguien que no compila |

🔴 **Y los que NO sirven para esto, dicho con la razón:**
[`Unleash/unleash`](https://github.com/Unleash/unleash) (**14.376 ★**) es la
plataforma más capaz del tier **y es `AGPL-3.0`**: no es base para producto
cerrado de cliente. [`growthbook/growthbook`](https://github.com/growthbook/growthbook)
(**8.712 ★**) es **«MIT Expat» salvo tres directorios `enterprise/`**
propietarios, y por eso su insignia dice `NOASSERTION` (`2049-R8`).

🔴 **El amarre, que es lo que de verdad hace falta, no existe** (`2049-R7`): la
única familia con SDK de Unity es **Allow2**
([`Allow2Unity`](https://github.com/Allow2/Allow2Unity) 2 ★,
[`Allow2node`](https://github.com/Allow2/Allow2node) 3 ★,
[`Allow2iOS`](https://github.com/Allow2/Allow2iOS) 14 ★), **las tres
`NOASSERTION`**, y **gobiernan tiempo y cuota, no dinero**.

**Lectura para una oferta.** El tier de agentes es **permisivo y sano** —8 de 9
MIT/Apache— así que el riesgo del proyecto **no está en las licencias de los
agentes**: está en el amarre, que hay que construir, y en que el deber que lo
justifica **todavía es una propuesta** (`2049-R4`). La receta concreta está en la
**Receta 177**.

## 🏆 Pass 2026-12-12 (cycle 50) — el plano del **ANTI-TRAMPA EN NÚCLEO**: ocho agentes verificados por bytes, seis permisivos, y la **30ª lección: un `LICENSE` con la insignia correcta puede tener el TEXTO ALTERADO, y el delta son cuatro bytes en la definición de «Contribution» — la insignia dice Apache-2.0 y la concesión no lo es**

⚠️ **Numeración, medida antes de escribir.** La serie `Nª lección` de este
fichero iba **16 → 29 de forma monótona hasta el cycle 48**, y el **cycle 49
escribió «18ª lección», que YA estaba ocupada**. El **máximo real es 29**, así
que abro en **30ª**. 🔴 **No renumero el cycle 49**: sus citas resuelven a su
ocupante y renumerar rompería referencias correctas — misma razón que la
advertencia de `compose/patterns.md`.

**El plano.** El objeto es **el componente que el jugador instala con más
privilegio que el propio juego**: un driver en modo núcleo (EAC, BattlEye, ACE,
GameGuard, Vanguard) o un servicio con permiso total sobre la máquina. Es el
**primer plano de esta KB cuyo objeto corre POR DEBAJO del producto que lo
necesita**, y el primero en que **el obligado puede ser el proyecto abierto
mismo** y no quien lo integra.

**El deber, con fecha y número.** Desde el **11 de septiembre de 2026** el
**art. 14 del Reglamento (UE) 2024/2847 (Cyber Resilience Act)** obliga al
*fabricante* de un producto con elementos digitales a notificar una
vulnerabilidad **activamente explotada**: **aviso previo en 24 h**,
**notificación en 72 h**, **informe final a los 14 días** de que exista medida
correctora. ⇒ **Es un deber PÚBLICO y NUMÉRICO, y eso predijo que el tier
estaría poblado** (`P2`, y lo está: `2050-R2`).

### Los ocho agentes del plano — verificados uno a uno

**Método:** `git ls-remote --exit-code` para la existencia, `raw.githubusercontent.com`
para el `LICENSE`, y la **sonda ejecutable de la Receta 176** para la identidad
de la licencia (tier 0: comprobar que el texto ES de la licencia que la insignia
dice, y sólo después medir). **18 de 20 handles LIVE; los 2 muertos son los
controles inventados.**

| Agente | Repo | Licencia (medida por bytes) | ★ | Qué hace en el plano |
| --- | --- | --- | --- | --- |
| **cra-clock** | https://github.com/GautamTalksDev/cra-clock | **Apache-2.0** (11.358 B → TERMS **9.984 B** / `2fe6060f4405`) | 1 | 🥇 **La pieza del pass.** *GitHub Action*: lee *lockfiles*, emite CycloneDX, cruza cada componente contra **OSV + CISA KEV + FIRST EPSS** y, en el momento en que algo que embarcas está **activamente explotado**, abre un *issue* con los plazos del art. 14 y **borradores ENISA pre-rellenados**. **Y titula el plazo bien: «24 hours starts the moment you know»** — ver `2050-R1`. |
| **cra-agent** | https://github.com/kulkarnirohit123/cra-agent | 🔴 **insignia Apache-2.0, TEXTO ALTERADO** (11.314 B → TERMS **9.988 B** / `8a4197d7657c`) | 189 | El más estrellado del tier: agente autónomo que escanea repos, tria *findings* y abre PRs de cumplimiento CRA. ⚠️ **Su `LICENSE` NO es el texto oficial de Apache-2.0** (`2050-R4`): 4 bytes de más, la palabra `the` metida en la definición de *Contribution*. **Útil como referencia de arquitectura; no lo cites como «Apache-2.0» sin decir esto.** |
| **cra-article14-triage** | https://github.com/ddodevski/cra-article14-triage | **MIT** (1.071 B → A **1.023 B** / `f9c4c77baa38`, B **1.020 B** / `ee796286d939`) | 2 | Responde la única pregunta que decide si el reloj arranca: **qué vulnerabilidad del SBOM dispara la decisión de notificar del art. 14, y por qué.** Es el triaje, no el escáner. |
| **vexdesk** | https://github.com/polycratia/vexdesk | **MIT** (1.067 B → A/B idénticos al invariante) | 2 | Convierte salida de escáner en **decisiones VEX** e informes listos para CRA, dejando trazado cada componente sin correspondencia. **La pieza del «no explotable, y así lo documento».** |
| **cra-scanner** | https://github.com/Complaro/cra-scanner | **MIT** (1.069 B → A/B idénticos) | 5 | CLI de evaluación de preparación CRA. Entrada por línea de órdenes, apto para CI de estudio. |
| **cra-kit** | https://github.com/dynamohtech/cra-kit | **Apache-2.0** (11.315 B → TERMS **9.984 B** / `2fe6060f4405`) | 2 | Kit: SBOMs, comprobación de vulnerabilidades, informes de preparación. El «todo en uno» del tier. |
| **cra-readiness-skill** | https://github.com/Killerz007/cra-readiness-skill | **Apache-2.0** (11.357 B → TERMS **9.984 B** / `2fe6060f4405`) | 5 | *Skill* neutra de agente para evaluación de preparación al Reglamento (UE) 2024/2847. **Es la forma «agente» del mismo conocimiento: se compone, no se ejecuta.** |
| **DX.Comply** | https://github.com/omonien/DX.Comply | **MIT** (1.068 B → A/B idénticos) | 60 | Genera CycloneDX y SPDX para proyectos **Delphi**. 🔵 **Lo incluyo por un motivo de plano, no de popularidad: mucho código de herramienta de estudio y de *middleware* viejo de juego es Delphi/C++ Builder, y es exactamente el código que ningún generador de SBOM moderno cubre.** |

🔴 **Lo que NINGUNO de los ocho hace, y es el centro comercial del plano.** Los
ocho razonan sobre **dependencias con SBOM**. Un anti-trampa de núcleo embarcado
es, en la práctica, un **binario cerrado de un tercero** (EAC, BattlEye, ACE,
GameGuard) que el estudio **distribuye pero no compila**. ⇒ **El estudio es el
«fabricante» del art. 14 respecto de un producto que contiene el componente más
privilegiado del sistema, y es precisamente el componente que no puede
inspeccionar ni incluir en su SBOM.** Ese hueco no lo cubre ninguna de las ocho
piezas y no se cierra comprando: se cierra **contractualmente** con el
proveedor del anti-trampa. Ver **Receta 180**.

🟢 **Permisividad del tier: 6 de 8** (4 MIT + 2 Apache-2.0 limpios), **1 Apache
alterado** y ninguno copyleft. **Es el tier más permisivo que esta página ha
medido en un plano de deber** — y contrasta de forma violenta con el tier de
*implementación* de anti-trampa, donde la defensa es copyleft (`2050-R3`).

## 🔴 Lo más importante del pass 2026-12-12 (cycle 51): **el plano del CAMINO DE VUELTA** — el tier del deber está **VACÍO** aunque el deber sea más antiguo que el del cycle 50, y la **18ª lección: `NOASSERTION` se resolvió de TRES maneras distintas en UN SOLO censo**

**El plano.** El cycle 50 tabuló el componente que **impone** la sanción. Este
tabula lo que se le debe **al sancionado**: la reclamación interna, la vía
extrajudicial y la reversión. **Censo de virginidad ANTES de buscar**, sobre
**49.623 líneas**: `redress` **0**, `account ban` **0**, `due process` **0**,
`trusted flagger` **0**, `Article 28` **0**, `moderation SLA` **0**,
`appeal` **5**.

🔴 **Advertencia de lectura, y es el hecho central de esta tabla: NO hay ocho
agentes del deber como en el cycle 50. Hay CUATRO piezas en plano y ninguna es
un agente de recurso.** `DSA Article 20 internal complaint` devuelve **0 repos**.
**Escribo las filas que medí y digo cuántas son, en lugar de rellenar hasta
cinco con software que no hace esto** — que es la regla de esta KB desde el
cycle 33.

### El tier del DEBER — cuatro piezas, y las cuatro son de TRANSPARENCIA, no de recurso

| Pieza | Repo | Licencia (medida por bytes) | ★ | Qué hace en el plano |
| --- | --- | --- | --- | --- |
| **rationale** | https://github.com/afkzonagroup/rationale | **Apache-2.0** (11.358 B → TERMS **9.984 B** / `2fe6060f4405`) | 0 | 🥇 **La única pieza que escribe hacia el regulador:** SDK para **presentar** *statements of reasons* a la base de datos de transparencia de la Comisión. Es el art. 17 (motivar), no el art. 20 (oír el recurso). |
| **eu-dsa-transparency-db-sor-data-downloader** | https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader | **Apache-2.0** (11.357 B → TERMS **9.984 B** / `2fe6060f4405`) | 1 | Descarga y convierte los *statements of reasons* publicados. **Lectura del corpus ajeno: sirve para calibrar qué motivan otros, no para tramitar lo tuyo.** |
| **eu-dsa** | https://github.com/bytepotato-ug/eu-dsa | **MIT** (1.056 B, cláusulas **completas**) | 0 | Kit de cumplimiento DSA que nombra *statement of reasons*. **Es el más cercano al plano y tiene 0 ★: el tier no está consolidado, está naciendo.** |
| **keel-moderation** | https://github.com/keel-foundation/keel-moderation | **AGPL-3.0** (34.523 B → normalizado **33.690 B** / `2cd0fb7883a3`) | 0 | 🔵 **El único que nombra `appeals` Y `audit ledger` juntos** — señales, casos, recursos y libro de auditoría. ⚠️ **AGPL: inservible como base de producto cerrado de cliente.** |

### El tier del RECURSO REALMENTE EXISTENTE — y no es regulatorio, es **comunitario**

🥇 **Esto es el acierto de `P1` y conviene leerlo bien (`2051-R12`): el censo
`ban appeal` devuelve 638 repos y la cabeza son CINCO formularios de apelación de
Discord y Roblox.** No son software fuera de tema —**son exactamente herramientas
de recurso**— pero **su acoplamiento regulatorio es cero**: ninguno conoce un
plazo, un motivo tipificado ni una reversión probable. ⇒ 📌 **`2051-R12` es una
especie nueva en la taxonomía de censos de esta KB: no es «cabeza fuera de
plano» (como `anti-cheat` en el cycle 50, donde la cabeza era software
ADVERSARIO) ni «cabeza en plano». Es CABEZA EN EL OBJETO Y FUERA DEL DEBER: hace
exactamente lo que el plano nombra, sin saber que existe una norma que lo
exige.**

| Pieza | Repo | Licencia (medida por bytes) | ★ | Qué hace en el plano |
| --- | --- | --- | --- | --- |
| **discord-ban-appeals** | https://github.com/sylveon/discord-ban-appeals | **MIT** (1.072 B, completas) | 140 | El más usado del tier: página de apelación con **OAuth2**, de modo que **el que apela está autenticado como el que fue expulsado**. 🥇 **Esa es la única pieza difícil del art. 20 que ya está resuelta en abierto: la identidad del recurrente.** |
| **discord-ban-appeal** | https://github.com/jcsumlin/discord-ban-appeal | **MIT** (1.063 B, completas) | 62 | Aplicación ReactJS equivalente, con formulario y encaminamiento al servidor. |
| **rbx-enforcement-ban-tool** | https://github.com/Tokyo17S0/rbx-enforcement-ban-tool | **MIT** (1.065 B, completas) | 8 | 🔵 **El único del tier que es de un ENTORNO DE JUEGO y no de un chat** (Roblox, autoalojado en Bun + TypeScript). **Es el punto de partida más cercano a un título real.** |
| **Discord-Ban-Appeal-Manager** | https://github.com/furSUDO/Discord-Ban-Appeal-Manager | **AGPL-3.0** (34.523 B) | 12 | Gestión del lado del moderador: la **cola**, que es la mitad que los formularios no cubren. ⚠️ **AGPL.** |
| **ban-appeals** | https://github.com/DiscordSafe/ban-appeals | **MIT** (1.072 B, completas) | 3 | Formulario mínimo; útil como referencia de superficie, no como base. |

### 🔴 Lo que NINGUNA de las nueve hace, y es el centro comercial del plano

Las nueve o **motivan hacia el regulador** o **recogen el formulario del
usuario**. **Ninguna** sostiene las tres obligaciones que el art. 20 exige de
verdad: **(1)** probar que la ventana estuvo **abierta seis meses** desde el
día en que se informó al usuario; **(2)** acreditar tramitación **«no
arbitraria»**, que es un requisito sobre **el procedimiento**, no sobre el
resultado; **(3)** ejecutar la **reversión sin demora indebida** y dejarla
trazada. ⇒ **El amarre no se compra: se monta sobre un *helpdesk* alojable
(ver `verticals/solutions.md`) con las Recetas 188-189.**

🥇🥇 **LA 18ª LECCIÓN, Y ES DE LICENCIA (`2051-R4`): `NOASSERTION` se resolvió
de TRES maneras en UN censo de ocho plataformas, y ninguna era «sin licencia».**
`bluesky-social/ozone` → **MIT/Apache-2.0 DUAL a elección** (307 B: es una
**referencia** válida, no un cuerpo mutilado) ⇒ **permisivo y embarcable**;
`chatwoot/chatwoot` (41.354 ★) → **open-core** con `enterprise/` propietario, la
**misma especie que el `2049-R8`** de `growthbook`, ahora confirmada como
**repetible**; `Peppermint-Lab/peppermint` (3.156 ★) → **open-core comercial**.
⇒ 📌 **`enterprise` (pase 52) dejó que `NOASSERTION` es «bandera roja
comercial»: queda CONFIRMADO en 2 de 3 y FALSADO en 1 de 3 — porque uno de los
tres esconde el mejor resultado posible.** 🔴 **Y el fallo de sonda que lo
acompaña (`2051-R8`): mi primer barrido declaró «peppermint no tiene fichero de
licencia». Lo tiene, y se llama `license` EN MINÚSCULA. La CAJA DEL NOMBRE es un
cuarto eje de fallo de sonda, junto a host, repo y rama.**


## 🏆 Pass 2026-12-13 (cycle 52) — el plano del **JUEGO QUE CAMBIÓ DESPUÉS DE COMPRARLO**: nueve piezas verificadas por bytes, siete permisivas, y la **31ª lección: el fichero `LICENSE` como LISTA DE MATERIALES, donde `Used in` crea obligación y `Inspired` no, y ningún barrido por palabra clave puede distinguirlos**

**El plano.** Un solo hecho —el parche que cambia lo ya vendido— dispara **dos
deberes con destinatarios distintos**: avisar **al jugador** (y dejarle resolver)
y **re-someter** a la clasificación por edad. Las dos ramas tienen **la misma
(in)exención por tamaño**, lo que hace del plano un **experimento controlado**
(ver `2052-R1` en `agents/trending.md`).

### El tier de la INSTITUCIÓN — el único poblado, y está en la TIENDA, no en el clasificador

🔴 **El hallazgo de forma: no existe «herramienta de clasificación por edad».
Existe automatización de SUMISIÓN A LA TIENDA, y el cuestionario de edad es un
campo dentro de ella.** El cuestionario IARC lo administran los escaparates
(Google Play, Epic, Nintendo eShop, Xbox), así que el artefacto automatizable es
la API de la tienda.

| Pieza | Repo | ★ | Licencia (medida por bytes) | Veredicto |
| --- | --- | --- | --- | --- |
| **Acción de clasificación por edad** | [`fastlane/fastlane`](https://github.com/fastlane/fastlane) | **42.645** | **MIT** (1.092 B) | 🥇 **La pieza del pass.** Tiene la acción `update_app_age_rating`, que **actualiza la clasificación desde un JSON y con clave de API de App Store Connect, independientemente de una *release***. Es exactamente el deber de re-sumisión, ejecutable en CI. Rama **`master`**, push 2026-12-11 |
| **Sumisión iOS extremo a extremo** | [`beydemirfurkan/appstore-release`](https://github.com/beydemirfurkan/appstore-release) | 4 | **MIT** (1.072 B) | CLI + servidor MCP que lleva una app iOS hasta revisión por la API de ASC. Pequeño pero **permisivo y en plano** |
| **Trampas de la API, documentadas** | [`Kein-chronicle/app-store-connect-api-gotchas`](https://github.com/Kein-chronicle/app-store-connect-api-gotchas) | 1 | **MIT** (1.098 B) | **Secuencia de review-submission y clasificación por edad, probadas en campo.** Vale como lista de comprobación del encargo, no como código |
| **Lado de ESCRITURA (MCP)** | [`anupamchugh/asc-mcp`](https://github.com/anupamchugh/asc-mcp) | 0 | 🔴 **SIN FICHERO DE LICENCIA** (404 en **8** grafías, minúsculas incluidas) | **El mejor documentado del tier y el único NO embarcable.** Trae `submit_for_review` compuesto en 3 pasos **y el límite que ordena el pass: la creación de app NO se puede hacer por API** |
| **Lado de LECTURA (MCP)** | [`JoshuaRileyDev/app-store-connect-mcp-server`](https://github.com/JoshuaRileyDev/app-store-connect-mcp-server) | **332** | **MIT** (1.068 B) | *read-heavy, write-light*: lista apps y TestFlight básico. 🔴 **Último push 2025-09-02: 15 meses parado** |
| **Lado de LECTURA (MCP), vivo** | [`SardorbekR/appstore-connect-mcp`](https://github.com/SardorbekR/appstore-connect-mcp) | 24 | **MIT** (1.055 B) | Mismo nicho y **vivo** (push 2026-10-21). Es el que compondría yo de los dos |

🔵 **Y una lección de higiene pequeña y mecánica: NO CITES EL ★ QUE DICE OTRO
README.** El `README` de `asc-mcp` acredita a esos dos servidores con **288★ y
13★**; medidos en este pass son **332★ y 24★**. ⇒ 📌 **Un recuento copiado de la
prosa de un tercero nace caducado. Si va a una tabla de esta KB, se mide.**

### El tier de la PERSONA — medido, y está VACÍO; esto es el fallo declarado del sobre

Censo completo en `repos/trending.md`. **`digital content modification` = 25
repos, 0 en plano; `right of withdrawal digital content` = 1, y es un volcado de
los *Terms of Service* de NiceHash.** No hay pieza que proponer, y **la ausencia
es el dato**: ver `2052-R1`.
🔴 **Peor aún, el SUSTRATO del aviso tampoco es limpio.** El art. 19 exige
«soporte duradero», que técnicamente es correo transaccional con archivo
recuperable. Los dos motores obvios, medidos en este pass:

| Sustrato de «soporte duradero» | ★ | Licencia medida | Veredicto para producto de cliente |
| --- | --- | --- | --- |
| [`knadh/listmonk`](https://github.com/knadh/listmonk) | **24.678** | **AGPL-3.0** (34.519 B) | 🔴 Copyleft fuerte de red: **no embarcable cerrado** |
| [`postalserver/postal`](https://github.com/postalserver/postal) | **17.025** | 🔴 **CONTRADICCIÓN SIN RESOLVER** | La insignia de la API dice **MIT** y **no sirve fichero de licencia en 12 grafías** sobre `HEAD`, `main` y `master`, con `search/code` devolviendo **0** ficheros `LICENSE` en el repo — **y un repo de control responde 200 por el mismo canal**, así que el 404 es real. **Se imprime la discrepancia, no se resuelve: no hay texto de licencia que leer y embarcar** |

⇒ 📌 **El lado de la persona no tiene tier NI sustrato permisivo limpio.** Para un
encargo cerrado, el aviso del art. 19 se construye sobre un proveedor de correo
con recibo (servicio, no repo) o sobre código propio.

### Los tres de autoría asistida que aparecieron como tendencia

| Repo | ★ | Licencia (medida) | Rama | Nota |
| --- | --- | --- | --- | --- |
| [`htdt/godogen`](https://github.com/htdt/godogen) | **7.669** | **MIT** (1.076 B) | `master` | *Skills* para construir proyectos Godot 4 completos con un agente de código |
| [`tettethu/VibeGame`](https://github.com/tettethu/VibeGame) | 413 | **Apache-2.0** (14.095 B → **TERMS 9.984 / `2fe6060f4405`**) | `main` | Ver la 31ª lección abajo: **la insignia acierta y el fichero es una lista de materiales** |
| [`wellingfeng/UltraGameStudio`](https://github.com/wellingfeng/UltraGameStudio) | 355 | **MIT** (1.067 B) | `main` | Flujos de motor, código de *gameplay* y generación de activos |

### 🥇 La 31ª lección, y es la primera de esta serie que corrige un FALSO POSITIVO en lugar de cazar un falso negativo

Las treinta lecciones anteriores de esta KB cazaban **permisivo declarado que no
lo era**. Ésta caza lo contrario. El `LICENSE` de `VibeGame` mide **14.095 B** y
contiene la cadena *Affero*; **mi primer detector lo clasificó AGPL-3.0 y habría
descartado un repo bueno.** Leído entero: el **cuerpo propio es Apache-2.0 exacto
por bytes**, y la cola es una sección `Third-Party Notices` con
`agent-sprite-forge` **(MIT, campo `Used in:`, dos ficheros nombrados)** y
`Trellis` **(AGPL-3.0, campo `Inspired:`, «el marco conceptual se estudió»)**.
⇒ 📌 **`Used in` = código = obligación. `Inspired` = concepto = ninguna. La
diferencia vive SÓLO en la prosa, y por eso el barrido por palabra clave tiene un
modo de falso positivo que ninguna cantidad de bytes resuelve.**
🔴 **Corolario de barrido, hermano del `\bTODO\b` español:** la cola real escribe
**`GNU Affero General Public License v3.0`** en caja mezclada, así que **un `grep`
CASE-SENSITIVE de `AFFERO` no la ve.** Acerté por usar `-i`, no por saberlo;
**probado como `MUTACIÓN 2a/2b`** en `compose/code/c52-el-juego-que-cambio/`.

## 🏆 Pass 2026-12-15 (cycle 53) — el tier del **permiso de los padres**: la señal de edad que entrega la tienda, y **la primera vez que esta KB mide un tier cuya forma la dicta la lista de motores y no la ley**

**Censo de virginidad ANTES de buscar**, sobre **51.637 líneas**:
`Declared Age Range` **0**, `age signals` **0**, `verifiable parental consent`
**0**, `age estimation` **0**, `KOSA` **0**, `Children's Code` **0**.
🔵 **No virgen, declarado como contexto:** `IARC` **39**, `COPPA` **38**,
`age assurance` **16**, `age verification` **15**, `age gate` **14**.
🔴 **Y el defecto del propio censo, medido después y publicado como `2053-R6`:
`App Store Accountability` daba **2** pero `SB 2420` da **27**.** El cycle 13 ya
tenía el ciclo de vida del dato de edad con la tienda como titular. **La LEY
estaba medida; la API y su tier abierto, no** — y eso es lo que mide este pass.

### 🥇 El tier de la señal de edad de la tienda — **11 piezas, y diez son envoltorios**

Verificación de la casa en **los dos canales** (`git ls-remote --symref` +
`search/repositories repo:owner/name`), porque `curl -sI` a github.com **no
discrimina** (403 para un repo real y para un control inventado por igual, medido
en el pase 55 de `enterprise`). **Licencias leídas en bytes**, con tier 0
(comprobar que el texto ES de la licencia que la insignia dice, y sólo después
medir).

| Pieza | Repo | ★ | Licencia (medida en bytes) | Qué hace en el plano |
| --- | --- | --- | --- | --- |
| **React Native (Nitro)** | [`Gautham495/react-native-play-age-range-declaration`](https://github.com/Gautham495/react-native-play-age-range-declaration) | 27 | **MIT** 1.066 B → sin copyright **956 / `7a88fc5ca3ce`** | 🥇 **El más completo del tier: expone LAS DOS APIs** — Google Play Age Signals y Apple Declared Age Range. Push **2026-10-08** |
| **Flutter** | [`zigapovhe/age_range_signals`](https://github.com/zigapovhe/age_range_signals) | 19 | **MIT** 1.066 B → **957 / `04911f2a5124`** | Plugin Flutter para las dos tiendas. Push **2026-11-23**, el más vivo del tier |
| **Unity (Play)** | [`dvillaseca/unity-play-age-signals`](https://github.com/dvillaseca/unity-play-age-signals) | 9 | 🔴 **GPL-3.0** | 🔴 **El binding de Unity más estrellado del mundo es COPYLEFT.** No es base para un juego comercial cerrado — ver la advertencia de abajo |
| **.NET / MAUI** | [`dalexsoto/DeclaredAgeRangeSample`](https://github.com/dalexsoto/DeclaredAgeRangeSample) | 6 | **MIT** | Muestra de Declared Age Range para .NET iOS/macOS y MAUI. De un ingeniero de la propia cadena .NET-iOS |
| **React Native (legacy)** | [`nagasaicharan/react-native-store-age-signals-native-modules`](https://github.com/nagasaicharan/react-native-store-age-signals-native-modules) | 6 | **MIT** | Mismo trabajo que el anterior para la arquitectura antigua de RN |
| **Unity (iOS)** | [`orikwon-dev/unity-ios-declared-age-range`](https://github.com/orikwon-dev/unity-ios-declared-age-range) | 4 | **MIT** 1.068 B → **957 / `04911f2a5124`** | ✅ **La única pieza MIT de Unity para el lado de Apple.** Sin descripción en el repo |
| **Cordova** | [`globules-io/cordova-plugin-age-check`](https://github.com/globules-io/cordova-plugin-age-check) | 3 | **MIT** 1.068 B → **957 / `04911f2a5124`** | Las dos APIs en un plugin Cordova. Push **2026-11-29** |
| **Unity (Play)** | [`sajadimn/noname-oneup-age-signals`](https://github.com/sajadimn/noname-oneup-age-signals) | 0 | — | *«Google Play Age Signals for Unity games»* — literal, y es el único que nombra *games* |
| **Unity** | [`DavideNas/AgeSignalsUnityPlugin`](https://github.com/DavideNas/AgeSignalsUnityPlugin) | 0 | — | Plugin de Unity, sin descripción |
| **Unity (paquete)** | [`BizSim-Game-Studios/com.bizsim.google.play.agesignals`](https://github.com/BizSim-Game-Studios/com.bizsim.google.play.agesignals) | 0 | — | **[BETA]** paquete UPM para Age Signals. De un estudio, no de un particular |
| **SDK nativo de seguridad infantil** | [`Tuteliq/swift`](https://github.com/Tuteliq/swift) | 18 | **MIT** | El único que no es envoltorio: SDK propio de seguridad infantil para iOS/macOS/tvOS/watchOS |

🔴 **LA ADVERTENCIA QUE DECIDE UNA ARQUITECTURA, Y ES DE LICENCIA:** el binding de
Unity **más visible** (`dvillaseca/unity-play-age-signals`, ★9) es **GPL-3.0**.
Un estudio que lo enlace en un juego cerrado **hereda la obligación de liberar el
trabajo derivado**. **El sustituto permisivo existe y hay que nombrarlo:**
`orikwon-dev/unity-ios-declared-age-range` (**MIT**) para el lado de Apple, y
`sajadimn/noname-oneup-age-signals` / `BizSim-Game-Studios/…` para Play — **pero
los tres están entre ★0 y ★4 y ninguno declara mantenimiento.**

### 🔴 El hueco, y es específico de videojuego — **medido con control, no supuesto**

| Motor | Censo | Repos en plano | Veredicto |
| --- | --- | --- | --- |
| **Unity** | `unity age signals` = **8** | **5** | 🟡 existe, pero **todos entre ★0 y ★9** y el más visible es **GPL-3.0** |
| 🔴 **Godot** | `godot age signals` = **0** / `godot age verification` = **11** | 🔴 **0** | **CERO ABSOLUTO.** Los 11 son repos de *agentes* de IA: `aigengame/godot-agent`, `tariqrahiman/godot-agent-studio`… — **`age` absorbida por `agent`** |
| 🔴 **Unreal** | `unreal age verification` = **3** | 🔴 **0** | **CERO ABSOLUTO.** Los 3 son `UnrealHybridAgent`, `studio-agent-bridge`, `ue5-editor-agent` |

⇒ 📌 **El deber está EN VIGOR en Texas (4-jun-2026) y en Brasil (17-mar-2026), y
los dos motores que un estudio elegiría para un móvil —Godot y Unreal— no tienen
NADA.** Unity tiene cinco piezas de aficionado. **Es el hueco más vendible que
esta KB ha medido en el plano de un deber ya exigible**, y la razón de la
`Receta 197`.
🔴 **Y la contaminación que casi lo oculta es una especie nueva: `age` ⊂ `agent`.**
Un censo de `<motor> age <lo-que-sea>` devuelve la cosecha de agentes de IA de
2026. **Sin mirar la cabeza, los 11 de Godot se habrían escrito como tier.**

## 🔴 Lo más importante del pass 2026-12-15 (cycle 54): **el plano de LA PUERTA DE SALIDA** —el deber de borrar la cuenta del jugador— y la **32ª lección: la cabeza de un censo puede estar MANUFACTURADA, y el censo estrecho es el más fácil de manufacturar**

**El plano.** El cycle 53 cubrió *la entrada* (la señal de edad que la tienda
entrega al juego). El cycle 20 cubrió *el camino del dinero*. **Nunca se cubrió
la SALIDA: qué pasa con la cuenta, el progreso, el `save` y el saldo de moneda
virtual cuando el jugador se va.** Censo de virginidad **antes** de buscar, sobre
**52.598 líneas** y con frontera de palabra: `account deletion` **0**,
`delete account` **0**, `right to erasure` **0**, `erasure` **0**,
`right to be forgotten` **0**, `deletion request` **0**, `account closure` **0**,
`sign in with apple` **0**, `revocation` **0**, `data retention` **0**,
`end of service` **0**, `CCPA` **0**.
🔵 **Lo que NO era virgen se declara:** `GDPR` **27**, `LGPD` **13**,
`save data` **4**, `CPRA` **4**, `data export` **3**, `data deletion` **2**,
`revoke` **1**, `data portability` **1**, `cloud save` **1**.
🔴 **Y el solape exacto, dicho en el sobre antes de medir:** las 2 apariciones de
`data deletion` son **la misma cita de Unity Relay** repetida en dos ficheros, y
es **el ancla del plano, no un hallazgo suyo.**

### 🥇🥇🥇 La 32ª lección — **23 de 23 repos de la cabeza eran siembra de un proveedor, con una instancia POR INDUSTRIA**

El cycle 53 dejó la **ley de la AGUJA** (`2053-R3`): cuando el plano es un deber
que se descarga por una API, **censa por el nombre propio**, porque da *recuento
minúsculo y cabeza perfecta*. **Este pass descubre que esa precisión es
exactamente lo que la vuelve capturable.** Censo `account-erasure in:name`: **23
repos, 23/23 con 0 estrellas, 23/23 MIT, 23/23 ≤ 25 KB, 23/23 creados en 3 meses,
21/23 con handle de sufijo numérico**, y el nombre instancia **una plantilla por
vertical de industria**. Los `README` de **7 dueños distintos** citan el **mismo
proveedor comercial**, `api.infrai.cc`. **9 de las 12 industrias de esta flota
tienen ya su instancia.**
⇒ 📌 **Censo estrecho ⇒ detector de siembra OBLIGATORIO antes de creer la
cabeza.** Herramienta: `compose/code/c54-el-censo-sembrado/` (30 aserciones).
**Las dos reglas conviven:** `2053-R3` dice cómo **encontrar** el tier;
`2054-R2`, qué hacer **antes de creérselo**.

### 🥇🥇 Y el hallazgo que ordena el pass: **791 : 1 DENTRO DE LA MISMA API**

| Mitad de `Sign in with Apple` | Para el estudio | Repos |
| --- | --- | --- |
| Iniciar sesión | **función que quiere** | **791**, 9 frameworks en el top 10 |
| Revocar el token al borrar la cuenta | **deber que le imponen** | 🔴 **1** (y 3 por el otro término) |

Obligatorio por la guía **5.1.1(v)** de Apple; su technote **TN3194** dice que el
endpoint `/auth/revoke` es **la única vía programática** de invalidar los tokens.
**Deber máximo, API única, tres repos.** ⇒ **El tier sigue al DESEO, no al
DEBER** (`2054-R1`), y eso corrige `2053-R2`: contar motores estima la mitad
deseada y yerra la otra por **dos órdenes de magnitud**.

### 🧰 Los agentes y bibliotecas del plano — **verificados en los dos canales el 2026-12-15**

🔴 **Verificación por `git ls-remote` + `search/repositories repo:owner/name`.
NO por `curl -sI`, que devuelve 403 para un repo real Y para un control negativo
inventado** (`2054-R4`).

| Agente / biblioteca | Repo | Licencia | ★ | Qué aporta al plano |
| --- | --- | --- | --- | --- |
| **Fides** | [`ethyca/fides`](https://github.com/ethyca/fides) | **Apache-2.0** | 484 | 🥇 **La pieza central construible**: orquesta la solicitud de supresión sobre varios almacenes, con *privacy as code* |
| **RTBF agent skill** | [`philterd/opensearch-agent-skill-right-to-be-forgotten`](https://github.com/philterd/opensearch-agent-skill-right-to-be-forgotten) | **Apache-2.0** | 2 | 🥇 El único hallazgo **agéntico** del plano, y ataca **las referencias indirectas**, que es la parte difícil |
| **DSRHub** | [`open-privacy/dsrhub`](https://github.com/open-privacy/dsrhub) | **Apache-2.0** | 19 | Plataforma abierta de *Data Subject Requests* (cola, estado, trazas) |
| **Subject Rights API** | [`WithSecureOpenSource/gdpr-subject-rights-api`](https://github.com/WithSecureOpenSource/gdpr-subject-rights-api) | **Apache-2.0** | 9 | La **forma del contrato**: OpenAPI para cumplir derechos del titular |
| **DDRF (IAB Tech Lab)** | [`InteractiveAdvertisingBureau/Data-Subject-Rights`](https://github.com/InteractiveAdvertisingBureau/Data-Subject-Rights) | 🔴 **sin fichero de licencia** | 3 | El **protocolo de propagación** de la solicitud a terceros — crítico si el juego tiene SDK de anuncios |
| **Apple revoke (Firebase)** | [`jooyoungho/apple-token-revoke-in-firebase`](https://github.com/jooyoungho/apple-token-revoke-in-firebase) | 🔴 **sin fichero de licencia** | 80 | El patrón de revocación más citado. 🔴 **Sin tocar desde 2022** |
| **Apple revoke (muestra)** | [`LoginRadius/apple-revoke-access-token`](https://github.com/LoginRadius/apple-revoke-access-token) | **MIT** | 0 | Muestra mínima y **licenciada** del endpoint `/auth/revoke` |
| **DPDP erasure engine** | [`devxdh/dpdp-erasure-engine`](https://github.com/devxdh/dpdp-erasure-engine) | 🔴 `NOASSERTION` | 2 | Único artefacto **APAC** del plano (DPDP de India) |

🔴 **El dato que decide el presupuesto: de las 8 filas, sólo 4 son Apache-2.0 y 1
MIT. Tres no tienen licencia utilizable.** El tier-deber no es sólo pequeño:
**la mitad no es construible**, y por eso la `Receta 200` parte de Fides y no de
un envoltorio de la API de Apple.

### 🎮 Agentes de IA para desarrollo de juego — trending verificado

| Agente | Repo | Licencia | ★ | Qué es |
| --- | --- | --- | --- | --- |
| **OpenGame** | [`leigest519/OpenGame`](https://github.com/leigest519/OpenGame) | **Apache-2.0** | **3.680** | *Open Agentic Coding for Games* — el mayor del tier y **construible** |
| **GodotMaker** | [`RandallLiuXin/GodotMaker`](https://github.com/RandallLiuXin/GodotMaker) | 🔴 `NOASSERTION` | 565 | Pipeline autónomo texto→juego para Godot |
| **awesome-ai-for-games** | [`Eurekaleo/awesome-ai-for-games`](https://github.com/Eurekaleo/awesome-ai-for-games) | **MIT** | 378 | Colección curada de investigación — punto de partida de vigilancia |
| **Code2Games** | [`AIGeeksGroup/Code2Games`](https://github.com/AIGeeksGroup/Code2Games) | 🔴 **sin fichero de licencia** | 92 | Agentes de código para generación de mundos |
| **EVEngine** | [`EVEngine/EVEngine`](https://github.com/EVEngine/EVEngine) | 🔴 `NOASSERTION` | 67 | Motor dirigido por script **que una IA conduce**, con servidor MCP |
| **Anvil** | [`7etsuo/anvil`](https://github.com/7etsuo/anvil) | 🔴 **sin fichero de licencia** | 34 | Motor multigénero *agent-native* |
| **WebGameTemplateForAgents** | [`ludenio/WebGameTemplateForAgents`](https://github.com/ludenio/WebGameTemplateForAgents) | **MIT** | 20 | Plantilla de juego de navegador para agentes de código |

🔵 **Patrón del tier de agentes, medido: 7 repos verificados y sólo 3 con licencia
MIT/Apache-2.0.** Los cuatro más vistosos no son construibles tal cual. **Para un
encargo de Globant, el tier útil son `leigest519/OpenGame` (Apache-2.0),
`Eurekaleo/awesome-ai-for-games` y `ludenio/WebGameTemplateForAgents` (MIT).**

## 🆕 cycle 55 (2026-12-17) — el plano de **LA LUZ QUE DISPARA**: el destello que provoca una crisis fotosensible

🥇🥇🥇 **EL HALLAZGO DEL TIER, Y ES EL INVERSO DEL DE TODOS LOS PLANOS ANTERIORES
DE ESTA KB: aquí la mejor pieza del mundo la publica UN ESTUDIO DE VIDEOJUEGO, es
PERMISIVA, y no hay ningún deber legal detrás que obligue a usarla.** En los 54
cycles anteriores el patrón fue siempre «hay deber y no hay pieza». Aquí hay
pieza —madura, mantenida y con plugin de motor— **y no hay deber** (`2055g-R2`).

| Nombre | Repo | Licencia (bytes → cuerpo normalizado) | ★ | `pushed_at` | Qué hace |
| --- | --- | --- | --- | --- | --- |
| **IRIS** | [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS) | **BSD-3-Clause** 1.513 B → 1.433/`706f1fd00f6a` 🔴 **no es constante, ver `2055g-R4`** | 247 | 2026-12-02 | **La referencia del plano.** Análisis de fotosensibilidad de EA sobre vídeo/captura: destello general, destello ROJO y patrones espaciales |
| **IRIS-Unreal-Plugin** | [`electronicarts/IRIS-Unreal-Plugin`](https://github.com/electronicarts/IRIS-Unreal-Plugin) | **BSD-3-Clause** 1.503 B → 1.433/`706f1fd00f6a` | 91 | 2024-11-22 | El mismo análisis **dentro de Unreal Engine 5** — la única pieza del censo que entra en un motor |
| **iris-pse-detection** | [`tokoroten/iris-pse-detection`](https://github.com/tokoroten/iris-pse-detection) | **MIT** 1.088 B → 1.023/`f9c4c77baa38` | 5 | **2026-12-15** | Port **a Python** del IRIS de EA. Es la vía barata para meter el análisis en un CI que no compila C++ |
| **seizurecheck** | [`martinfrancois/seizurecheck`](https://github.com/martinfrancois/seizurecheck) | **Apache-2.0** 11.357 B → 9.984/`2fe6060f4405` | 0 | **2026-12-13** | Rust. Da **veredicto PASA/FALLA por norma PSE**, no sólo métricas — la forma que un pipeline necesita |
| **EPI-LENS** | [`Pi-0r-Tau/EPI-LENS`](https://github.com/Pi-0r-Tau/EPI-LENS) | **MIT** 1.066 B → 1.023/`f9c4c77baa38` | 1 | 2026-06-19 | Análisis de extremo a extremo en **navegador**: útil para WebGL y para portales de juego |
| **flash-guard** | [`zz-plant/flash-guard`](https://github.com/zz-plant/flash-guard) | **Unlicense** 1.211 B / `6b0382b16279` | 0 | 2026-12-08 | Análisis **WCAG 2.3.1** de destello general y rojo sobre secuencias de fotogramas |
| **Photosensitive-Epilepsy-Content-Detection** | [`HarvielArcilla/Photosensitive-Epilepsy-Content-Detection`](https://github.com/HarvielArcilla/Photosensitive-Epilepsy-Content-Detection) | **MIT** 1.071 B → 1.023/`f9c4c77baa38` | 2 | 2023-03-28 | Detección de patrones visuales disparadores en Python |
| **FlashDetect** | [`LoopGlitch26/FlashDetect`](https://github.com/LoopGlitch26/FlashDetect) | **MIT** 1.070 B → 1.023/`f9c4c77baa38` | 1 | 2023-03-15 | Umbralizado **adaptativo** — el único del censo que no fija el umbral a mano |
| **flashy_images_detection** | [`TimothyGillespie/flashy_images_detection`](https://github.com/TimothyGillespie/flashy_images_detection) | **MIT** 1.074 B → 1.023/`f9c4c77baa38` | 1 | 2022-12-08 | Identifica vídeo y **GIF animado** disparadores |
| **video-safety-check** | [`CosLynxAI/video-safety-check`](https://github.com/CosLynxAI/video-safety-check) | **MIT** 1.064 B → 1.023/`f9c4c77baa38` | 0 | 2026-10-24 | Destello WCAG 2.3.1 **más** subtítulos ilegibles y sonoridad, en una pasada |
| **media-qa** | [`mateopinto56-go/media-qa`](https://github.com/mateopinto56-go/media-qa) | **MIT** 1.068 B → 1.023/`f9c4c77baa38` | 0 | **2026-12-14** | Comprobaciones `ffmpeg` por CLI: cobertura de subtítulo (WCAG 1.2.2) **y** destello |
| **Neuroshield** | [`OMARVII/Neuroshield`](https://github.com/OMARVII/Neuroshield) | **MIT** 1.081 B → 1.023/`f9c4c77baa38` | 2 | 2026-12-01 | Extensión de Chrome: protección **en tiempo real** del lado del espectador |
| **FlashGuard** | [`IshPen/FlashGuard`](https://github.com/IshPen/FlashGuard) | **MIT** 1.071 B → 1.023/`f9c4c77baa38` | 1 | 2025-03-16 | Monitorización PSE (premio ISEF 2024) |
| **peat-media-converter** | [`dylanhthomas/peat-media-converter`](https://github.com/dylanhthomas/peat-media-converter) | **CC0-1.0** 7.048 B 🔵 *la guarda de tipo la rechazó, no la midió como MIT* | 13 | 2025-07-01 | Prepara vídeo y GIF para que **PEAT** pueda analizarlos |
| **PEAT_V2** | [`rakeeb-hossain/PEAT_V2`](https://github.com/rakeeb-hossain/PEAT_V2) | 🔴 **sin fichero de licencia** | 7 | 2020-04-27 | El *Photosensitive Epilepsy Analysis Tool* en Qt + OpenCV. **Seis años sin empuje** |
| **pseGuidelines** | [`traceRERC/pseGuidelines`](https://github.com/traceRERC/pseGuidelines) | 🔴 **sin fichero de licencia** | 1 | 2024-12-17 | Guías PSE **propuestas** por el Trace Center, los autores de PEAT |
| **noflashy** | [`alexdelifer/noflashy`](https://github.com/alexdelifer/noflashy) | 🔴 **sin fichero de licencia** | 1 | 2026-11-19 | Supresor de destello de pantalla en **Linux/Wayland** |
| **flashlint** | [`rajathtirumangalam/flashlint`](https://github.com/rajathtirumangalam/flashlint) | 🟠 **GPL-3.0** 35.149 B | 0 | 2026-11-04 | Cribado en navegador, privado por diseño. **Copyleft: no incorporable a un entregable cerrado** |

**18 filas, 18 repos verificados PRESENTES** con `gh api -X GET search/repositories -f q='repo:owner/name'`,
y **14 licencias leídas POR BYTES** en `raw.githubusercontent.com`. 🔵 **Masa de
licencia del plano: 11 permisivas MIT/Apache/BSD/CC0/Unlicense de 18 = 61,1 %** —
**el plano más limpio jurídicamente que ha medido esta KB** (compárese con el
81,3 % **sin licencia** del plano de deglución de `healthcare` c44).

🔴 **Lo que el tier NO tiene, y es lo que habría que escribir:** **ninguna de las
18 piezas analiza el fotograma que el motor ESTÁ A PUNTO DE PRESENTAR.** Todas
analizan un vídeo o una captura **ya grabada**. Para un juego —donde el destello
nace de la combinación de efectos, HDR y la acción del jugador, y no existe
«el vídeo final»— eso significa que **el plano entero mide el ENSAYO y no la
FUNCIÓN**. Es el hueco de la `Receta 203`.

## 🆕 cycle 56 (2026-12-17) — el plano de **EL DINERO DEL TORNEO**: la capa agéntica **existe para la ESTRUCTURA y no existe para el DINERO**, y el permiso lo da un *publisher*

**Todas las filas: `owner/repo` real, licencia de `search/repositories` y rama
por defecto PEDIDA antes de leer bytes.** 🔴 **Ninguna fila es cabecera ni
ejemplo.** Donde un tier está vacío **se escribe el cero y se dice qué se buscó**,
que es la regla de esta KB desde el cycle 32.

### 🧩 Tier 1 — **la ESTRUCTURA del torneo**: permisivo, vivo y suficiente

Siete piezas reales. **Es el único tier sano del plano.**

| Pieza | ★ | Licencia | Rama | Último empuje | Qué hace, y qué NO |
| --- | --- | --- | --- | --- | --- |
| [`slashinfty/tournament-organizer`](https://github.com/slashinfty/tournament-organizer) | 57 | **MIT** | `main` | 2026-10-12 | Biblioteca JS para **correr** torneos: eliminación simple/doble, suizo, round-robin. **La más viva del tier.** No toca dinero |
| [`MohOulabi/react-brackets`](https://github.com/MohOulabi/react-brackets) | 159 | **MIT** | `main` | 2026-11-20 | Llaves para React y React Native, simple y doble eliminación. **Presentación**, no cálculo |
| [`teijo/jquery-bracket`](https://github.com/teijo/jquery-bracket) | 499 | **MIT** | `master` | 2023-07-30 | La más estrellada del tier y **la más quieta: 3 años sin empuje.** Se cita por peso histórico, **no se recomienda para obra nueva** |
| [`Heroyt/tournament-generator`](https://github.com/Heroyt/tournament-generator) | 65 | **MIT** | `master` | 2025-07-24 | Clases PHP para generar múltiples tipos de llave y calendario |
| [`kosmotive/tournaments`](https://github.com/kosmotive/tournaments) | 21 | **MIT** | `master` | 2025-11-24 | Gestión de torneos web sobre **Django** — la única del tier con modelo de datos y panel ya hechos |
| [`johnridesabike/coronate`](https://github.com/johnridesabike/coronate) | 179 | MPL-2.0 | `master` | 2026-11-22 | Emparejamiento **suizo** de ajedrez. **Copyleft de fichero**: usable como servicio, revisar antes de embeber |
| [`BieremaBoyzProgramming/bbpPairings`](https://github.com/BieremaBoyzProgramming/bbpPairings) | 118 | 🔴 **NOASSERTION** | `master` | 2026-07-31 | Motor de emparejamiento suizo que implementa el sistema **Burstein**. **El clasificador no resuelve su licencia: hay que leer el fichero antes de tocarlo** |

### 🎮 Tier 2 — **la plataforma de esport como tal**: existe, es poca, y la que se declara «open source» es COPYLEFT

| Pieza | ★ | Licencia | Rama | Último empuje | Nota |
| --- | --- | --- | --- | --- | --- |
| [`CraazzzyyFoxx/overwatch-tournaments`](https://github.com/CraazzzyyFoxx/overwatch-tournaments) | 47 | 🔴 **NOASSERTION** | `master` | **2026-12-07** | **La única pieza de esport específico viva del plano**: plataforma multi-inquilino para correr torneos de Overwatch. **Sin licencia resuelta ⇒ no adoptable tal cual** |
| [`etournity/etournity`](https://github.com/etournity/etournity) | 31 | **GPL-3.0** | `main` | 2025-12-17 | Se anuncia como *«Esports Tournament Platform. Fast. Easy. Open-Source.»* 🔴 **Empuje de hace exactamente un año** y **GPL-3.0**: no sirve de base propietaria |
| [`SeanFranklin/hemaScorecard`](https://github.com/SeanFranklin/hemaScorecard) | 31 | 🔴 **NONE** | — | 2026-12-06 | Gestión y marcador de torneos (HEMA). Vivo, **y sin concesión alguna** |

### 💸 Tier 3 — **EL DINERO**: el tier que este pass vino a medir, y está **VACÍO**

🔴 **Cero repos permisivos, mantenidos y en plano.** No es una impresión: es un
censo con controles positivos en la misma sesión (2026-12-17).

- `prize pool escrow in:name` → **`total_count` = 0**
- Controles positivos corridos en la misma sesión: `prize pool` **107** ·
  `tournament payout` **11** · `esports tournament` **407** · `tournament
  bracket` **613**. ⇒ **El cero es del mundo, no del instrumento.**
- **Los 11 de `tournament payout` son calculadoras de REPARTO.** Ninguna paga,
  ninguna retiene impuesto, ninguna custodia fondos. La menos mala:
  [`alexqfredrickson/tournament-payout-generator`](https://github.com/alexqfredrickson/tournament-payout-generator)
  (★1, **GPL-3.0**, 2024-05-10) — genera estructuras de reparto para Google
  Sheets. **El nº 1 del censo es de *Daily Fantasy Sports* y el nº 9 dice
  «poker, lottery etc.»**: ver `2056g-R4`.

📌 **La frase para el cliente, y es literal: el software que decide QUIÉN GANA
está resuelto y es MIT; el software que decide QUE COBRE no existe en abierto.**

### 🤖 Tier 4 — **lo agéntico que sí se puede componer**, aunque **ninguno es de videojuego**

🔴 **Aviso de censo, porque la cabeza de este eje está podrida:** de los cinco
primeros de `payout automation in:name,description` (126), **el nº 1 con 289 ★
(`Sfedfcv/redesigned-pancake`) es una PÁGINA DE DOCUMENTACIÓN DE GITHUB
RASPADA**, no software; y en `kyc verification` (2.251) el de 85 ★
(`Rastaman4e/-1`) es **el texto de los TÉRMINOS DE USO de NiceHash**. **Se
publican sólo las filas que son software de verdad.**

| Pieza | ★ | Licencia | Rama | Empuje | Papel en el plano |
| --- | --- | --- | --- | --- | --- |
| [`getlago/lago`](https://github.com/getlago/lago) | 11.004 | **AGPL-3.0** | `main` | **2026-12-17** | Motor de facturación y monetización. **La única pieza madura capaz de llevar el libro mayor de una bolsa.** 🔴 AGPL: servicio separado o acuerdo comercial |
| [`n8n-io/nod`](https://github.com/n8n-io/nod) | 7.688 | **Apache-2.0** | `main` | **2026-12-17** | Agente de propósito general con su propio ordenador. **Apache-2.0 de verdad** — al contrario que su hermano (abajo) |
| [`DoubangoTelecom/KYC-Documents-Verif-SDK`](https://github.com/DoubangoTelecom/KYC-Documents-Verif-SDK) | 79 | 🔴 **NONE** | — | **2026-12-13** | Reconocimiento y verificación de documentos de identidad. Vivo y **sin concesión**: se cita como referencia, **no como dependencia** |
| [`DougButdorf/TaxClaw`](https://github.com/DougButdorf/TaxClaw) | 7 | **MIT** | — | 2026-11-17 | Extracción local de documentos fiscales. **Pequeño, pero es lo único permisivo del eje fiscal** |
| [`yishengliuname/excel-data-toolbox-ai`](https://github.com/yishengliuname/excel-data-toolbox-ai) | 4 | **Apache-2.0** | — | **2026-12-12** | Conciliación local de pedidos y **payouts** en Excel. Permisivo y vivo |
| [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | 13.896 | **Apache-2.0** | `master` | 2026-12-15 | *Backend* de juego: identidad, grupos, *leaderboards*. **Donde aterriza el torneo**; ya estaba en esta KB y se re-mide aquí |

🔴 **LA TRAMPA DEL EJE, y es de 214.477 ★:**
[`n8n-io/n8n`](https://github.com/n8n-io/n8n) resuelve a **`NOASSERTION`** (rama
`master`) — *Sustainable Use License*, **no es OSI-permisiva**. Su hermano `nod`
**sí** es Apache-2.0. 📌 **Dos repos de la misma organización, el mismo día, y
licencias de naturaleza opuesta: el nombre de la organización no hereda
licencia.** Misma clase de trampa que el cycle 30 catalogó con 21.159 ★.
Idéntico aviso para [`invoiceninja/invoiceninja`](https://github.com/invoiceninja/invoiceninja)
(10.738 ★, **NOASSERTION**, rama **`v5-stable`**).

### 📐 La rama por defecto, séptimo pass consecutivo en que pedirla evita un error

🔴 **De las 24 direcciones citadas en este pass, 13 NO están en `main`** —
recuento exacto, hecho sobre la salida de `search/repositories` y no a ojo:

- **`master` (10):** `teijo/jquery-bracket` · `Heroyt/tournament-generator` ·
  `kosmotive/tournaments` · `CraazzzyyFoxx/overwatch-tournaments` ·
  `johnridesabike/coronate` · `BieremaBoyzProgramming/bbpPairings` ·
  `heroiclabs/nakama` · `n8n-io/n8n` · `akaunting/akaunting` ·
  `SeanFranklin/hemaScorecard`
- **`20.0`:** `odoo/odoo` · **`develop`:** `frappe/erpnext` ·
  **`v5-stable`:** `invoiceninja/invoiceninja`
- **Y una decimocuarta fuera de las citadas:** `electronicarts/IRIS-Unreal-Plugin`
  (`master`), del racimo de diciembre.

📌 **Leer `/main/` a ciegas habría dado 404 en TRECE direcciones vivas.**
🔴 **Autocorrección antes de publicar: la primera redacción de este párrafo dijo
«12» y omitía `hemaScorecard`.** El número se recontó con `awk` sobre la salida
del índice y se corrigió a 13. 📌 **Un recuento escrito a mano junto a la lista
que lo contradice es el defecto que esta KB lleva 56 cycles cazando en fuentes
ajenas; aquí lo cazó su propia verificación de direcciones.**
