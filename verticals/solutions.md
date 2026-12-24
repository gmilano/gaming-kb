---
industry: gaming
region: Global
updated: 2026-12-24
---

## 🏆 Pass 2026-12-24 (cycle 63) — el tier de **plataforma que puede DECLARAR que una entrada es asistiva**: seis zonas de aterrizaje alojables, **y ninguna de las seis tiene el estado**

| Plataforma | Licencia (crudo → `rstrip`) | ★ | ¿Tiene estado de entrada asistiva? | Zona de aterrizaje |
| --- | --- | --- | --- | --- |
| [libsdl-org/SDL](https://github.com/libsdl-org/SDL) | ✅ **Zlib** (884 B `1c040b8271b3` → 882) | **17.281** | 🔴 **NO** — pero **sí las primitivas**: enumeración HID y `SDL_GameController` con VID/PID | **Sustrato de entrada. AQUÍ SE CONSTRUYE** — es el único punto por el que pasa todo mando |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | ✅ **Apache-2.0** (11.358 B `cfc7749b96f6` → 11.357) | 38.597 | 🔴 **NO** | Identidad de empresa. **Aquí se firma la atestación del perfil** |
| [googleforgames/open-match](https://github.com/googleforgames/open-match) | ✅ **Apache-2.0** (11.345 B `ae990e18adda`) | 3.428 | 🔴 **NO** | Emparejamiento. **Aquí importa: separar cola asistida de competitiva** |
| [OpenStickCommunity/GP2040-CE](https://github.com/OpenStickCommunity/GP2040-CE) | ✅ **MIT** (1.142 B `c88392477680` → 1.141) | 2.642 | 🔴 **NO** | Firmware de mando. **Aquí nace la firma del dispositivo** |
| [GrimAnticheat/Grim](https://github.com/GrimAnticheat/Grim) | 🔴 **GPL-3.0** (35.149 B `3972dc9744f6` → 35.148) | 1.844 | 🔴 **NO** (`"accessibility"`, `"assistive technology"`, `"adaptive controller"` = **0**, controles verdes) | Anti-trampa. **Se lee como especificación, NO se enlaza** |
| [AreWeAntiCheatYet/AreWeAntiCheatYet](https://github.com/AreWeAntiCheatYet/AreWeAntiCheatYet) | ✅ **MIT** (1.069 B `35bff7fe0777`, **Δ0**) | 520 | 🔴 No aplica — **es un registro, no un motor** | 🥇 **La única pieza abierta que ya clasifica anti-trampas por compatibilidad.** Modelo de datos reutilizable para un registro de **firmas de TA** |

### 🔴 Y el lado propietario, que aquí es TODO el lado que decide

**RICOCHET** (Activision), **AnyBrain** (ARC Raiders), **Denuvo Anti-Cheat**
(Irdeto), **BattlEye**, **Easy Anti-Cheat** y **Vanguard** (Riot) son **todos
cerrados**, y son **los que emiten el veredicto** sobre una pulsación. Del lado
del dispositivo, **QuadStick**, el **Xbox Adaptive Controller** y el **Access
Controller** de PS5 son **hardware propietario** (aunque el XAC tiene interfaz
abierta y MIT: `gdsports/xac_joystick_pipico`).

📌 **La frontera comercial de este plano NO coincide con la del `cycle 62`, y la
diferencia es el hallazgo:** allí los propietarios ocupaban la estructura y el
pago. **Aquí los propietarios ocupan EL JUICIO.** El tier abierto produce la
entrada (15 repos) y castiga la entrada (9 repos), pero **quien decide si una
pulsación es trampa es, en los seis casos comerciales medidos, software cerrado
que no publica sus umbrales.** ⇒ **No se puede auditar la decisión que daña; sólo
se puede documentar la entrada antes de que la decisión ocurra** (Receta 229).

### ⚠️ Advertencia de suplantación, nueva en este tier

🔴 **`RiotVanguard/Vanguard` (607 ★) NO es de Riot.** Se describe como *«Official
Vanguard Anti-Cheat source code»* y sirve **GPL-2.0** (18.092 B `8177f9751321`),
mientras el Vanguard real es propietario de modo núcleo. La cuenta es de tipo
**User** (la de Riot es la organización `RiotGames`) y fue **creada el 1 de abril
de 2021**. **Ninguna solución de este tier debe citarlo como producto de Riot.**


## 🏆 Pass 2026-12-24 (cycle 62) — el tier de **plataforma que puede DECLARAR que una máquina conduce la cuenta con permiso del titular**: seis zonas de aterrizaje alojables, **y ninguna de las seis tiene el estado**

| Plataforma | Licencia (bytes) | ★ | ¿Tiene estado de delegación autorizada? | Zona de aterrizaje |
| --- | --- | --- | --- | --- |
| [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 13.934 | 🔴 **NO** (`on_behalf`, `delegat`, `automation`, `is_bot`, `agent_play` = **0**), pero **sí las primitivas**: `disable_time`×4, `ExportAccount`, `DeleteAccount` | Backend de juego. **Aquí se construye** |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **38.597** | 🔴 **NO** en `UserRepresentation.java` (8.286 B, `a6beccbca2d7`) | Identidad de empresa. **Aquí se firma la atestación** |
| [googleforgames/open-match](https://github.com/googleforgames/open-match) | ✅ **Apache-2.0** (11.345 B, `ae990e18adda`) | 3.428 | 🔴 **NO** | Emparejamiento. **Aquí importa: separar colas asistidas de competitivas** |
| [GrimAnticheat/Grim](https://github.com/GrimAnticheat/Grim) | 🔴 **GPL-3.0** (35.149 B, `3972dc9744f6`) | 1.844 | 🔴 **NO** — y es **el que castiga** | Anti-trampa. **Se lee como especificación, NO se enlaza** |
| [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | **6.777** | 🔴 **NO** (no es su problema) | Estudio de un desarrollador con IA. **Aquí se prototipa** |
| [godotengine/godot](https://github.com/godotengine/godot) | ✅ **MIT** (1.149 B, `b0435e3b3e4e`) | **122.656** | 🔴 **NO** | Motor. **Aquí vive el remapeo de entrada** |

**Seis filas, seis plataformas reales, seis direcciones verificadas el 2026-12-24.**

### 🥇🥇 La frontera de licencia del tier, y cae justo donde duele

**Cinco de las seis son permisivas (MIT/Apache-2.0) y se pueden alojar,
modificar y cerrar. La sexta —el DETECTOR— es GPL-3.0.**

🔑 **Es el mismo patrón que el `cycle 61` midió en el pago del torneo, con otro
objeto: lo que el estudio puede ADOPTAR es permisivo, y lo que el estudio
necesitaría MODIFICAR para resolver el plano es copyleft.** Un anti-trampa que
reconozca entrada asistiva hay que **construirlo**, no derivarlo de `Grim`: su
GPL-3.0 obliga a liberar el derivado, y un anti-trampa cuyo código es público es
un anti-trampa resuelto para el tramposo. 🥇 **Esa contradicción —el detector debe
ser secreto y el único detector abierto es copyleft— explica por qué el tier
comercial de anti-trampa no tiene competencia abierta.**

### 🔵 Lo que un estudio puede alojar hoy, por capa

- **Entrada y remapeo** → **Godot** (MIT). La capa donde el jugador declara su
  dispositivo. **Es también la capa que NINGUNA norma de accesibilidad alcanza.**
- **Estado de cuenta y sesión** → **Nakama** (Apache-2.0). Donde falta el
  `delegation_state`; las primitivas ya están.
- **Atestación firmada** → **Keycloak** (Apache-2.0). Donde se emite *«esta sesión
  está declarada asistiva por el titular, con alcance y caducidad»*.
- **Colas** → **Open Match** (Apache-2.0). Donde se separa lo asistido de lo
  competitivo **sin expulsar a nadie** — que es la salida que los dos baneos
  documentados no tuvieron.
- **Detección** → **Grim** (GPL-3.0), **sólo como especificación legible**.

⚠️ **Y lo que NO se puede alojar:** la herramienta más citada del dominio
(**Cephable**) es **propietaria**. Su afirmación de que habla directamente con el
juego en vez de emular un mando —y que por eso no cae en la ruta de detección— es
**afirmación de proveedor, no evidencia independiente**, y se publica como tal.

## 🏆 Pass 2026-12-24 (cycle 61) — el tier de **plataforma que decide qué pasa con la cuenta cuando el titular muere**: cinco zonas de aterrizaje alojables, **y la única que resuelve el problema no es de videojuego**

| Plataforma | Licencia (bytes) | ★ | ¿Tiene estado de fallecimiento? | Zona de aterrizaje |
| --- | --- | --- | --- | --- |
| [ente/ente](https://github.com/ente/ente) | 🔴 **AGPL-3.0** (34.523 B, `0d96a4ff68ad`) | **31.302** | 🥇 **SÍ, COMPLETO**: contacto de confianza + reloj 7/14/30 d + veto + umbral 2-de-3 + sesión acotada | Almacenamiento cifrado. **Se lee como especificación, no se enlaza** |
| [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 13.934 | 🔴 **NO** (`deceased` = 0), pero **sí las primitivas**: `disable_time`, `ExportAccount`, `DeleteAccount` | Backend de juego. **Aquí se construye** |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 38.576 | 🔴 **NO** (`deceased` = 0, `memorialized` = 0) | Identidad de empresa |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | 🔴 **AGPL-3.0** (34.522 B, `4df3c306ddda`) | 15.905 | 🔴 **NO** (`deceased` = 0) | Identidad todo-en-uno |
| [ory/kratos](https://github.com/ory/kratos) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | 14.061 | 🔴 **NO** (`deceased` = 0) | Identidad API-first |

### 🔴 Lo que NINGUNA plataforma del tier cubre, y es la mitad facturable

Ninguna de las cinco —ni siquiera `ente`— trae:

1. **El hecho desencadenante verificado.** Nadie valida un certificado de defunción.
   `ente` lo resuelve **esquivándolo**: su reloj no arranca con la muerte, arranca
   con una **solicitud** que el titular puede bloquear. 🔑 **Es la decisión de diseño
   más inteligente del tier: evita verificar un hecho que el software no puede
   verificar.** Un estudio puede copiarla tal cual.
2. **La prelación por jurisdicción.** Ninguna sabe que en NA su propia herramienta
   **gana al testamento** y en EMEA **pierde ante el caudal relicto**. Esa tabla hay
   que escribirla, y es el entregable.
3. **La cola de revisión humana.** Ninguna tiene expediente ni trazabilidad de quién
   aprobó una entrega *mortis causa*.
4. **El borrado «sin dilación»** que el art. 96.2 español obliga al responsable del
   servicio cuando se le pide eliminar el perfil.

### 🟡 La corrección de instrumento que este pase arrastra sobre ESTE fichero

La línea 25 de este mismo fichero cita textualmente que `SpacetimeDB` es
**«AGPL-3.0 (42.561 B) y contamina el servicio»**. **Medido hoy por bytes: 42.562 B,
`sha256₁₂ 4ec3c7712cc6`, y es BSL 1.1 con *Change Date* 2031-12-17 — ni siquiera es
open source.** El cycle 60 ya lo corrigió; el dato viejo seguía aquí. **Queda dicho
en la cabecera del fichero, no borrado del histórico**, porque el histórico de esta
KB es *prepend-only* y reescribirlo destruiría la traza del error.

## 🏆 Pass 2026-12-23 (cycle 60) — el tier de **plataforma donde VIVE la cuenta**: cinco zonas de aterrizaje alojables, y **la corrección de una que esta KB clasificó mal durante un cycle**

**Novena vez que esta página mira «plataforma que se aloja y se personaliza».** El
criterio de este pase es distinto: no «¿dónde corre el juego?» sino **«¿dónde está
la identidad del jugador, que es lo que el plano pone en duda?»**. Una plataforma
sin modelo de cuenta no sirve aquí por muy buena que sea.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
| --- | --- | --- | --- | --- |
| [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | ✅ | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **13.931** | 🥇🥇🥇 **La zona de aterrizaje del plano.** Cuentas, sesiones, dispositivos, amistades, *leaderboards* y **lógica de servidor en Lua/Go/TS** ⇒ el detector se escribe **dentro** de la plataforma, no al lado. **Vendorizable** |
| [googleforgames/open-match](https://github.com/googleforgames/open-match) | ✅ | ✅ **Apache-2.0** | **3.428** | 🥇 **Donde se nota el daño**: el *boosting* existe para mover el MMR, y el MMR se calcula aquí. Extensible por diseño (*Match Functions*) |
| [googleforgames/agones](https://github.com/googleforgames/agones) | ✅ | Apache-2.0 *(declarada)* | — | ✅ Servidores dedicados sobre Kubernetes. ⚠️ **Existencia verificada por `ls-remote` (3.718 refs, rama `main`); la API de búsqueda devolvió `422`** |
| [colyseus/colyseus](https://github.com/colyseus/colyseus) | ✅ | ✅ **MIT** | **7.704** | ✅ Framework de sala/estado en Node.js. Más ligero que Nakama; **trae menos modelo de identidad**, que es justo lo que aquí hace falta |
| [0xZyyz/ctfd-warden](https://github.com/0xZyyz/ctfd-warden) + **CTFd** | ✅ | ✅ **Apache-2.0** (11.343 B) | 32 | 🥇 **La plataforma vecina que YA resolvió el problema.** No es un juego, pero su modelo —jugadores, equipos, retos, envíos— **es isomorfo al de un torneo**, y es donde copiar las primitivas |
| [o3de/o3de](https://github.com/o3de/o3de) | ✅ | ✅ **Apache-2.0 O MIT** (1.475 B) | **10.032** | ✅ Motor completo bajo Linux Foundation. **Doble permisiva a elección** ⚠️ con Qt LGPLv3 en el árbol |

🔴🔴 **CORRECCIÓN DE CATÁLOGO — `SpacetimeDB` sale del tier permisivo, y esta KB lo
clasificó mal en el cycle 59 (hace UN pase).** La `Receta 216` publicada ayer dice
textualmente que es **«AGPL-3.0 (42.561 B) y contamina el servicio»**. Medido hoy:
[clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB)
(★**25.622**, rama `master`) sirve un `LICENSE.txt` de **42.562 B**
(`sha256₁₂ 4ec3c7712cc6`) que es **BUSINESS SOURCE LICENSE 1.1**:

- **Licensor:** Clockwork Laboratories, Inc. — **Licensed Work:** SpacetimeDB **2.19.1**
- **Additional Use Grant:** uso permitido **con NO MÁS DE UNA instancia en
  producción**, y **prohibido** ofrecerlo como *Database Service* (que terceros
  creen tablas con esquema propio)
- **Change Date: 2031-12-17** → **Change License: AGPL-3.0 con excepción de enlazado**

📌 **Las dos consecuencias, y ninguna es la que publicamos:** (1) **hoy NO es open
source**, es *source-available*, así que no entra en un tier «permisivo» ni con
matices; (2) **el riesgo real no es el contagio copyleft sino un TECHO DE ESCALA
de una instancia** — un estudio puede prototipar y **no puede desplegar por
*shards*** sin licencia comercial. ⚠️ **Y el AGPL que anunciamos llega en 2031, no
ahora.** 🔑 **`60-L4`: el cycle 59 leyó el fichero correcto (42.561 vs 42.562 B,
un byte de diferencia) y le puso el nombre de la licencia equivocada. Acertar el
TAMAÑO no es acertar la LICENCIA: el byte-count demuestra que se abrió el fichero,
no que se leyera la primera línea.**

🔵 **Nota de alcance, honesta: ninguna de estas plataformas trae detección de
cuenta compartida de fábrica.** Lo que traen es **el lugar donde esa detección
tiene sentido** (la sesión y el dispositivo). La detección se compone —ver
`compose/patterns.md`, Recetas 220-222.

## 🏆 Pass 2026-12-22 (cycle 59) — el tier de **plataforma que decide qué puede decir un personaje**: cinco zonas de aterrizaje alojables, **y por primera vez la permisiva la liberó un operador de plataforma grande**

**Octava vez que esta página mira «plataforma que se aloja y se personaliza».** Los
cycles 55-57 cerraron con «lo permisivo es juguete o lo maduro es copyleft»; el
c58 encontró por fin permisivo maduro. **Aquí pasa algo distinto y mejor: la pieza
permisiva viene de DENTRO de un operador que resolvió el problema a escala real
—Discord— y la liberó.**

| Plataforma | Alojable | Licencia (byte-leída) | ★ / refs | Veredicto de integración |
| --- | --- | --- | --- | --- |
| [roostorg/osprey](https://github.com/roostorg/osprey) | ✅ | ✅ **Apache-2.0** (11.357 B) | **★523** | 🥇 **Motor de reglas + consola de investigación, nacido dentro de Discord** contra spam/abuso/botting. Evalúa eventos en tiempo real ⇒ **es donde se evalúa el enunciado del NPC**. **Vendorizable** |
| [roostorg/coop](https://github.com/roostorg/coop) | ✅ | ✅ **Apache-2.0** (11.357 B) | 1.471 refs | 🥇 **Cola de revisión humana** configurable y autoalojable, con imágenes Docker. **Es el «analista mira el caso» que la norma presupone** |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | ✅ | ✅ **Apache-2.0** (653 B, vía SPDX) | **★7.753** | 🥇 **La barrera EN EL DIÁLOGO**, no sobre el texto ya emitido. Flujos Colang = política de conversación versionable |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | ✅ | ✅ **Apache-2.0** (11.357 B) | **★7.707** | ✅ Validadores de salida. 🔴 **Pero su `guardrails-api` es ELASTIC: alojar el core sí, el servidor NO** |
| [KOKOSde/localmod](https://github.com/KOKOSde/localmod) | ✅ | ✅ **MIT** (1.080 B) | 50 refs | ✅ API de moderación de texto/imagen **offline**, para estudio que no puede sacar el transcript de su red |

🔴 **Y el tier que NO es utilizable, medido en el mismo movimiento:**
**`guardrails-ai/guardrails-api` (Elastic, 3.784 B)**, **`meta-llama/PurpleLlama`
(Llama 3.2 Community, 7.668 B)** y **`protectai/llm-guard` (MIT pero ARCHIVADO
2026-07-09)**. ⇒ **De OCHO piezas de la capa de seguridad, tres no se pueden
empaquetar y las tres son precisamente clasificadores de salida dañina** — la
función que SB 243 y la norma china exigen por su nombre.

### 🥇🥇 La frontera comercial de este plano, y coincide con la frontera abierta

**Quién ocupa qué**, medido contra lo que la norma obliga:

| Función que la norma obliga | ¿Tier abierto permisivo? | Quién cobra por ella |
| --- | --- | --- |
| Reglas sobre el evento / enunciado | 🥇 **SÍ** (`osprey`, Apache) | Hive, ActiveFence, Sift |
| Revisión humana del caso | 🥇 **SÍ** (`coop`, Apache) | Checkstep, Cinder |
| Política de diálogo del NPC | 🥇 **SÍ** (`NeMo Guardrails`, Apache) | Inworld, Convai, NVIDIA ACE |
| Clasificación de salida dañina | 🔴 **NO** (Elastic / bespoke / archivado) | OpenAI mod API, Google Model Armor, AWS Bedrock Guardrails, Azure Content Safety |
| **Garantía de edad** | 🔴 **NO** (dos repos, uno con 3 refs) | **Yoti, Incode, Privately, k-ID** |

📌 **La frontera es nítida y es la misma que en el c58 con otro objeto: lo que se
puede ESTRUCTURAR tiene competencia abierta y permisiva; lo que exige un MODELO
ENTRENADO o una PRUEBA SOBRE UNA PERSONA no tiene ninguna.** Por eso el estudio
puede prometer sustitución en las tres primeras filas y **no puede prometerla en
las dos últimas sin comprar o entrenar**. 🥇 **Y la línea cae exactamente donde
cae el riesgo regulatorio**: las dos filas sin tier abierto son las dos que
disparan responsabilidad por menor de edad.

🔵 **Nota sobre `mashbean/coop`** (Apache-2.0, 11.357 B, 52 refs): es un
**espejo/fork** de `roostorg/coop`, no el canónico. Se consigna para que una
próxima lista semanal no lo imprima como proyecto independiente — **es el mismo
modo de fallo que `2059g-R3` pero por duplicación en vez de por renombrado**.

## 🏆 Pass 2026-12-22 (cycle 58) — el tier de **plataforma que sabe cuánto debe el estudio**: cinco zonas de aterrizaje alojables, **y por primera vez en tres cycles la permisiva es la utilizable**

**Séptima vez que esta página mira «plataforma que se aloja y se personaliza», y
la PRIMERA en que el tier abierto NO obliga a construir desde cero.** Los cycles
55, 56 y 57 cerraron con «el permisivo existe pero es juguete» o «lo maduro es
copyleft». Aquí lo permisivo tiene **★1.526 y ★17.653**.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
| --- | --- | --- | --- | --- |
| [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle) | ✅ | ✅ **Apache-2.0** (10.174 B) | **17.653** | 🥇 **Motor contable de doble entrada.** Es la capa donde el saldo VIVE y donde se mide a fecha base. **Vendorizable** |
| [formancehq/ledger](https://github.com/formancehq/ledger) | ✅ | ✅ **MIT** (1.083 B · norm. 1.022 B) | **1.526** | 🥇 **Libro mayor programable de dinero de plataforma.** La pieza que produce el número del art. 14 japonés. **Vendorizable** |
| [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) | ✅ | 🔴 **AGPL-3.0** | **25.550** | ⚠️ **El más maduro y el NO embarcable.** AGPL alcanza el uso en red: se estudia el modelo de datos, no se vendoriza |
| [beancount/beancount](https://github.com/beancount/beancount) | ✅ | 🔴 **GPL-2.0** | **6.329** | ⚠️ Partida doble en texto plano. Útil como **oráculo de reconciliación fuera del binario del juego**. Rama `master` |
| [ledger/ledger](https://github.com/ledger/ledger) | ✅ | ⚠️ **NOASSERTION** (sin verificar en bytes) | **6.092** | 🔵 El original de CLI. **Licencia no leída este pass: hueco declarado, no inferido** |

### 🔴 Lo que NO existe en este tier, dicho como hueco y no como silencio

**Cero plataformas de videojuego.** No hay un «Odoo del saldo de jugador»: ni
backend de juego abierto que exponga el saldo no gastado como objeto contable
auditable, ni implementación abierta del depósito de garantía japonés, ni
herramienta abierta que decida si un instrumento cae dentro de la exclusión de
red limitada del art. 3(k). **Las ocho sondas del censo `#433`-`#440` no
devolvieron un solo proyecto del dominio.**

⇒ 📌 **La frontera es exacta y es vendible: el MOTOR del saldo es abierto,
permisivo y maduro; la SEMÁNTICA REGULATORIA del saldo no existe en ningún
sitio.** `tigerbeetle` sabe mover un asiento y no sabe qué es una fecha base;
`formancehq/ledger` sabe representar dinero de plataforma y no sabe qué es un
instrumento de red limitada. **Ahí es donde el estudio no puede comprar y por
eso es donde Globant construye** — y lo que construye es **configuración y
dictamen sobre motor abierto**, no un motor nuevo.

## 🏆 Pass 2026-12-19 (cycle 57) — el tier de **plataforma que sabe qué aparato tienes**: seis zonas de aterrizaje alojables, **cinco copyleft y ninguna de videojuego**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
PRIMERA en que el tier abierto es utilizable y aun así NO SE PUEDE VENDORIZAR** —
porque lo que existe no es un hueco de madurez, es un **sesgo de licencia**: el
registro de activos abierto lo escribieron proyectos copyleft.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) + [OCA/maintenance](https://github.com/OCA/maintenance) | ✅ | ⚠️ **LGPL-3** (`LICENSE` 43.529 B · `abc09dad5f84`) / ⚠️ **AGPL-3.0** | 56.568 / 119 | **La zona de aterrizaje más completa.** Odoo da producto, inventario y partner; `OCA/maintenance` añade **órdenes de reparación y equipos**, que es literalmente el objeto del plano. 🔴 **El módulo OCA es AGPL: el límite HTTP/RPC de Odoo NO salva a un módulo AGPL que corre DENTRO del mismo proceso.** Precedente de esta flota (`getlago/lago`, c33) ⇒ **si se personaliza, se publica.** |
| [grokability/snipe-it](https://github.com/grokability/snipe-it) | ✅ | ⚠️ **AGPL-3.0** | 15.407 | **El registro de activos más usado del mundo.** Alta por número de serie, custodio, fecha de compra, baja. **Es el censo que un expediente WEEE necesita antes que nada.** 🔴 **AGPL ⇒ servicio separado por API, nunca fuente en un entregable propietario.** 🔴 **Y el nombre mudó de `snipe/` a `grokability/`: toda referencia vieja redirige y NO da 404.** |
| [frappe/erpnext](https://github.com/frappe/erpnext) | ✅ | ⚠️ **GPL-3.0** | 42.265 | ERP completo con activos y amortización. Más integrado que Odoo en contabilidad de activo fijo, con menos ecosistema de módulos. GPL-3 ⇒ mismo límite. |
| [glpi-project/glpi](https://github.com/glpi-project/glpi) | ✅ | ⚠️ **GPL-3.0** | 6.764 | Parque + ITIL + ciclo de vida del aparato, con **inventario automático de agente**. **La más cercana a «fin de vida» de las generalistas**, y europea. |
| [cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | ✅ | ✅ **Apache-2.0** | 1.058 | 🥇 **La ÚNICA permisiva del tier** ⇒ la única vendorizable. 🔴 **Y mide la huella de la NUBE, no del aparato físico.** Se tabula para marcar exactamente dónde el único permiso útil apunta al objeto equivocado. ⚠️ Sin empujes desde abr-2026. |
| [WEEE-Open/tarallo](https://github.com/WEEE-Open/tarallo) | ✅ | ⚠️ **AGPL-3.0** | 20 | 🥇 **La única del mundo medida que gestiona residuo electrónico REAL** — inventario de una asociación que recupera y reacondiciona aparatos. **20 estrellas.** Se tabula porque el tamaño del único proyecto en plano **es el dato**. |
| **Sphera · Assent · los 27 portales WEEE nacionales** | ⛔ **No** | Propietario / administrativo | — | **Los incumbentes del plano.** El cumplimiento de materiales y la declaración de residuo son **producto cerrado o trámite estatal**; no hay contraparte abierta que desplazar. |

### 🔴 Lo que NINGUNA vertical cubre, y es lo que decide la conformidad

Las seis alojables **saben qué aparato existe y qué le pasó**. Ninguna responde:

1. **¿La batería sale con herramientas comunes?** — el art. 11 es un requisito de
   **DISEÑO**, y no hay software que lo compruebe: se comprueba con un
   destornillador.
2. **¿Qué SKU va a qué región?** — la respuesta real del mercado es
   **un modelo distinto para la UE** (Pro Controller `BEE-008(-01)`, 897 mAh).
3. **¿A qué registro nacional se declara?** — WEEE está transpuesta 27 veces.
4. **¿Y el dato que queda dentro del aparato?** — único texto medido que lo
   obliga: **Brasil, Decreto 10.240/2020, art. 31**.

📌 **Para una propuesta de estudio, la frase honesta es ésta: el tier abierto
resuelve el INVENTARIO y no toca la CONFORMIDAD, y además está licenciado de
forma que obliga a entregarlo como servicio y no como código.** La oportunidad de
Globant no es construir el registro —ya existe cinco veces— sino **la capa de
dictamen por encima**, que es donde no hay nada y donde la licencia no estorba.

---

## 🏆 Pass 2026-12-01 (cycle 33) — el tier de **plataforma que paga al creador**: cinco zonas de aterrizaje alojables, y **ninguna es de videojuegos**

**Quinta vez que esta página mira "plataforma que se aloja y se personaliza", y
la primera donde el tier abierto es ABUNDANTE y aun así NO RESUELVE EL PROBLEMA**
— porque lo que falta no es dónde asentar el dinero, es **quién decide el deber
fiscal del pago**.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [medusajs/medusa](https://github.com/medusajs/medusa) + [mercurjs/mercur](https://github.com/mercurjs/mercur) | ✅ | **MIT** (1.075 B · `f792b19e548b`) / **MIT** (1.062 B · `28e6cee89a90`) | 37.552 / 1.921 | **La zona de aterrizaje recomendada.** Mercur añade a Medusa el **módulo de payout al vendedor** de fábrica. Permisivo de punta a punta ⇒ **se puede vendorizar en un entregable propietario**. |
| [apache/fineract](https://github.com/apache/fineract) | ✅ | **Apache-2.0 sin fichero `LICENSE`** (`LICENSE_SOURCE` 12.315 B · `LICENSE_RELEASE` 12.387 B) | 2.689 | Core bancario real (cuentas, asientos, clientes) para el caso de **monedero del creador**. 🔴 **Auditar `LICENSE_RELEASE` si el entregable embarca binario** — los dos grants traen listas de excepciones distintas. |
| [killbill/killbill](https://github.com/killbill/killbill) | ✅ | **Apache-2.0** (11.357 B · `58d1e17ffe51`) | 5.880 | Facturación/suscripción madura, con plugins. Permisivo. Pesado para un payout simple; justificado si hay **reparto recurrente**. |
| [polarsource/polar](https://github.com/polarsource/polar) | ✅ | **Apache-2.0** (10.764 B · `b7520dbb665d`) | 10.526 | Monetización de creadores con *merchant of record*. **Lo más cercano al problema** en producto, pero **MoR es un rol fiscal, no una librería**: alojarlo no transfiere el rol. |
| [getlago/lago](https://github.com/getlago/lago) | ✅ | ⚠️ **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | 10.948 | Medición y facturación. 🔴 **AGPL es MÁS FUERTE que el límite LGPL-3 que esta flota aceptó para `openeducat`**: el límite HTTP/RPC de Odoo **no salva aquí** ⇒ **integrar POR RPC desde un servicio separado, nunca vendorizar fuente**. |
| [heroiclabs/nakama](https://github.com/heroiclabs/nakama) + [hiro](https://github.com/heroiclabs/hiro) | ✅ | **Apache-2.0** (11.358 B · `cfc7749b96f6`, ambos) | 13.799 / 61 | **El único alojable NATIVO de videojuegos** — y 🔴 **resuelve la economía VIRTUAL, no el pago al creador**: no criba al pagado, no retiene, no reporta. Se tabula para marcar exactamente **dónde deja de servir**. |
| **mod.io** | ⛔ **No** | Servicio **propietario** (su SDK cliente es **MIT**, 2.848 B · `9c5cb97fc177`) | — | **El incumbente del plano y no se aloja.** Es el marketplace de UGC con monetización que los estudios compran. Lo abierto es el SDK; **el reparto de ingresos y el payout viven en su SaaS.** |

### 🔴 Lo que NINGUNA vertical cubre, y es la mitad facturable

Las seis alojables **mueven dinero y lo asientan**. Ninguna responde las cuatro
preguntas que deciden si el payout es legal:

1. **¿Hay que retener?** (EEUU: ¿falta el W-9 ⇒ 24 % de retención de respaldo?
   México: ¿sin RFC ⇒ 20 % de ISR?)
2. **¿Cuánto?** (India 0,1 % vs 5 % vs 20 % según PAN; México 2,5 % **disputado**)
3. **¿Qué se reporta y a quién?** (DAC7 al Estado miembro; 1099-K/1099-NEC al IRS)
4. **¿Y cuándo caduca la evidencia?** (DAC7: **retención 10 años**)

**Mercado propietario a desplazar, nombrado:** mod.io (UGC), Tipalti y Trolley
(payouts masivos a creadores), **Avalara *Agentic Tax and Compliance*** y **SAP
Joule** (el deber fiscal, agéntico y cerrado). **No se tabuló** ningún producto
sin dirección git verificable ni módulos de hackathon con 0 ★.

---
## 🏆 Pass 2026-12-01 (cycle 32) — el tier de **plataforma de competencia**: una sola zona de aterrizaje creíble, y es AGPL

**Cuarta vez que esta página mira "plataforma que se aloja y se personaliza", y
la primera donde el líder abierto le gana en estrellas a casi todo el mercado
propietario alojable** — porque el mercado propietario de este plano **no se
aloja**: es SaaS puro.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [evroon/bracket](https://github.com/evroon/bracket) | ✅ Docker | ⚠️ **AGPL-3.0** (34.523 B · `8486a10c4393`) | **1.763** | 🟢 **La zona de aterrizaje.** Pusheado **2026-12-01**. FastAPI + Next.js, suizo/simple/round-robin. 🔴 **AGPL es más fuerte que el límite LGPL-3 que esta flota aceptó para `openeducat`, y el corte HTTP/RPC de Odoo NO salva acá: integrar POR RPC DESDE UN SERVICIO SEPARADO, nunca vendorizar fuente en un entregable propietario.** ⚠️ Le faltan **OAuth/SSO** y **stream**, que es justo lo que un torneo real pide |
| [kilobyteno/LANMS](https://github.com/kilobyteno/LANMS) | ✅ | ✅ **Apache-2.0** (**11.357 B** · `c71d239df917`) | 9 | 🟡 **El único permisivo del tier**, y por eso el candidato cuando el entregable debe ser propietario. **Pero es gestión de LAN party**: inscripción, asientos, pagos del evento — **no la competencia**. Rama default **`develop`** |
| [etournity/etournity](https://github.com/etournity/etournity) | ✅ | ⚠️ **GPL-3.0** (34.888 B · `f817886ee6bb`) | 31 | Plataforma de torneos online. **Sin push desde 2025-12-17** (~12 meses) |
| [Bug38/oozturn](https://github.com/Bug38/oozturn) | ✅ | ⚠️ **AGPL-3.0** (34.523 B · byte-idéntico a `evroon/bracket`) | n/d | LAN multi-torneo. **Invisible al search API**; el homónimo `Oozturn/oozturn` es **otro repo** y **sin grant localizado** |

### El mercado propietario a desplazar — y por qué este plano es distinto de los anteriores

**start.gg**, **Challonge**, **Toornament**, **FACEIT**, **Battlefy**,
**ESL/DreamHack** y **GRID** son **SaaS, no software**: no hay edición
on-premise que un estudio pueda alojar, y la integración es **por API con
token**. Eso cambia el argumento comercial respecto de los cycles 22-31: acá
Globant **no compite contra un instalable**, compite contra **el lugar donde ya
están las inscripciones**. 🔴 **Consecuencia práctica:** el valor no está en
reimplementar el bracket (eso es MIT y está resuelto, Receta 91), está en
**lo que esos SaaS no hacen por región** — y no lo hacen porque es jurisdiccional.

### Lo que NINGUNA plataforma del tier cubre, y es la mitad facturable

Las cuatro gestionan **la competencia** (entrants, llaves, reporte, standings) y
**ninguna determina el DEBER**:

1. **Si el participante puede competir** — menor de edad con autorización
   parental válida **en su región** (Francia: prohibido premio en efectivo
   <12 años, 12-16 con autorización del representante legal **conservada 1
   año**; India: controles parentales exigidos por las PROG Rules).
2. **Si el premio se puede pagar como premio** — Japón lo trata como **prima
   promocional** salvo que se caracterice como contraprestación profesional; NA
   retiene **30%** a extranjeros salvo tratado; y el trío premio+azar+
   consideración convierte el torneo en **lotería ilegal**.
3. **Si el evento se puede celebrar** — Francia exige **declaración previa al
   Ministerio del Interior**; Shanghái aprueba el evento **como evento
   deportivo**; India exige **doble registro** (NSGA 2025 → OGAI).
4. **Si el resultado es defendible** — el expediente de integridad: cola,
   revisor, motivos, apelación y rastro. **Cero oferta open source medida.**

Es **la misma división que el cycle 26 encontró en soporte y el cycle 31 en el
dictamen**: el software del sector administra **la operación** y deja sin tocar
**la obligación**. Y acá la obligación es **cuatro obligaciones distintas**,
porque las cuatro regiones no regulan el mismo objeto.

## 🧾 Pass 2026-11-30 (cycle 31) — el tier de **plataforma de dictamen**: seis sistemas reales que hay que ATRAVESAR y ninguno que se pueda ALOJAR

> Primera vez en esta página que el tier vertical **no ofrece nada desplegable**.
> En los 30 passes anteriores la pregunta era *"¿cuál de estas plataformas
> alojamos y personalizamos?"*. Acá las plataformas son **regímenes**: se
> atraviesan, no se instalan — y el entregable del estudio es el **adaptador**,
> nunca el sistema.

| Plataforma / régimen | Quién la opera | Modo de operación | ¿Alojable? | ¿API para el estudio? |
|---|---|---|---|---|
| **IARC** (International Age Rating Coalition) | consorcio de autoridades (ESRB, PEGI, USK, ClassInd, ACB, GRAC) | **un cuestionario → N ratings nacionales** | 🔴 No | 🔴 No pública. Se accede **a través de la tienda**, no en directo |
| **App Store Connect** (Apple) | Apple | cuestionario → rating **calculado por país**, 5 niveles (**4+ / 9+ / 13+ / 16+ / 18+**) | 🔴 No | 🟢 **Sí — y es la única con tier agéntico real** (`ageRatingDeclaration`; 4 repos MIT) |
| **Google Play Console** | Google | cuestionario IARC + declaraciones | 🔴 No | 🟢 Sí (`gradle-play-publisher` 4.322 ★ MIT, *"unofficial"*) |
| **ClassInd / MJSP** (Brasil) | Ministério da Justiça | **autoclassificação** del proveedor + classificação oficial del MJSP | 🔴 No | 🔴 **Portal web, sin API** |
| **IGRS** (Indonesia) | MOCD | **autoevaluación web**, verificable a posteriori; 3+/7+/13+/15+/18+/RC | 🔴 No | 🔴 **Portal web, sin API** |
| **GCRB / GRAC** (Corea) | privado (GCRB) + comité público (GRAC) | **autoclasificación** del operador, GRAC audita después | 🔴 No | 🔴 **Portal, sin API** |

### 🔴 El patrón que define el tier: la frontera de automatización es *API de plataforma* contra *portal de Estado*

No es una frontera de licencia ni de precio: **es de quién publicó la interfaz.**
Donde la interfaz la publicó **una plataforma privada** (Apple, Google), hay
**cuatro servidores MCP MIT** que leen y rellenan el cuestionario de edad. Donde
la publicó **un Estado** (Brasil, Indonesia, Corea, China), hay **cero
repositorios** — y no por falta de demanda, sino porque **no hay nada a lo que
conectarse**. El entregable correcto para esos cuatro es **la Receta 89**: un
paquete de declaración generado una vez y **renderizado por portal**, con el
humano como transporte.

### 🧱 El tier que no se puede atravesar con open source: la certificación de consola

**Sony TRC** (PlayStation DevNet) y **Nintendo Lotcheck** (Nintendo Developer
Portal) están **bajo NDA**: el requisito **no puede publicarse**. No hay
plataforma que alojar ni repo que adoptar, y **la causa no caduca**. Lo que
existe es **comercial** —**CertGate MCP**, que evalúa *19 gates* de PS5 TRC /
Xbox XR / Lotcheck / App Store / Steam Deck Verified **contra evidencia en Jira y
firmas en Confluence**— y audita **el expediente, no el build**. Ver **Receta 90**.

### 🟡 La plataforma que sí publica su cuestionario: Steam, y es de IA, no de edad

Steam **no opera un régimen de edad propio**, pero sí una **encuesta de contenido
de IA** que es el único cuestionario de este plano cuyo contenido es público y
cuyo resultado es **visible en la página de tienda**. 🔵 **El 17-ene-2026 Valve
reescribió la política** para separar **IA usada en desarrollo** (no se declara)
de **contenido de IA que llega al jugador** (se declara). Fuentes secundarias
reportan **>7.300 juegos** con declaración a marzo-2026, y que **algunas
respuestas no se pueden editar después del lanzamiento sin contactar a Soporte**
— es decir: **la respuesta es casi inmutable y hay que acertarla a la primera.**
🔴 **No se pudo leer la documentación primaria de Steamworks en este pass**: las
cifras y la fecha quedan como **fuente secundaria**.

---
*Pass cycle 31 (2026-11-30): **primer tier vertical de esta página sin nada
desplegable** — 6 regímenes que se atraviesan, 0 alojables. La frontera medida es
**API de plataforma vs portal de Estado** (4 repos MIT de un lado, 0 del otro), no
licencia ni precio. 1 tier **imposible por NDA sobre el requisito**. Apple pasó a
**5 niveles** de rating y el cuestionario **bloquea actualizaciones** si está
incompleto. Steam separó IA-de-desarrollo de IA-embarcada el 17-ene-2026. Ver
`agents/top.md` para el tier agéntico y `compose/patterns.md` Recetas 87-90.*

## 🧫 Pass 2026-11-30 (cycle 30) — el tier de **plataforma de acervo**: siete sistemas reales que se alojan y se personalizan, y la licencia decide cuál llega a producción

Son el equivalente de Odoo en este plano: sistemas completos, instalables, con
interfaz y modelo de datos propios, sobre los que se construye encima. **Ninguno
es permisivo, y eso define el contrato con el cliente antes de escribir código.**

| Plataforma | Repo | ★ | Licencia | Push | Qué es y qué se puede montar encima |
|---|---|---|---|---|---|
| **RomM** | [rommapp/romm](https://github.com/rommapp/romm) | 14.536 | **AGPL-3.0** | 2026-11-30 | Gestor de acervo autoalojado con reproductor web, scraping de metadatos y biblioteca multiusuario. **El candidato más completo del plano — y AGPL, que en servicio web obliga a publicar** |
| **RetroPie** | [RetroPie/RetroPie-Setup](https://github.com/RetroPie/RetroPie-Setup) | 10.464 | GPL-3.0 | 2026-11-08 | Distribución de emulación sobre Raspberry Pi/PC. Base para un puesto de consulta físico en sala |
| **EmulatorJS** | [EmulatorJS/EmulatorJS](https://github.com/EmulatorJS/EmulatorJS) | 4.376 | GPL-3.0 | 2026-10-21 | Frontend de emulación **en navegador**: el único camino a acceso sin instalación, clave para el perímetro *on-premises* de una institución |
| **EmuDeck** | [dragoonDorise/EmuDeck](https://github.com/dragoonDorise/EmuDeck) | 3.551 | GPL-3.0 | 2026-11-27 | Aprovisionamiento automatizado de emuladores sobre hardware tipo Steam Deck |
| **batocera.linux** | [batocera-linux/batocera.linux](https://github.com/batocera-linux/batocera.linux) | 3.330 | **LGPL con excepciones** | 2026-11-30 | Distribución completa de arcade/consola lista para kiosco. 🔴 Ver el defecto de concesión de 90 B más abajo |
| **Lakka** | [libretro/Lakka-LibreELEC](https://github.com/libretro/Lakka-LibreELEC) | 2.073 | 🔴 **SIN concesión declarada** | 2026-11-21 | Distribución ligera que convierte un equipo pequeño en consola. **Sin licencia en la API: no apto para producción sin resolver el grant** |
| **Gaseous** | [gaseous-project/gaseous-server](https://github.com/gaseous-project/gaseous-server) | 962 | **AGPL-3.0** | 2026-11-28 | Gestor de ROMs con emulador web integrado; alternativa menor a RomM con el mismo problema de AGPL |

**Fuera de GitHub — canal 12 (la API del propio host), reutilizado del cycle 25:**
**ES-DE** (*EmulationStation Desktop Edition*) **no está en GitHub**: los cuatro
slugs conjeturados fallan en `ls-remote` sin redirección. Vive en GitLab como
[es-de/emulationstation-de](https://gitlab.com/es-de/emulationstation-de) —
**255 ★, 191 forks** (ratio 1,34: pieza que se COPIA más que se adopta),
`last_activity` 2026-11-28, rama `master`, y la API de GitLab informa
**`license: None`**. Su propia descripción dice que es un **espejo de sólo
lectura**, así que el desarrollo real está en otro sitio. **Un frontend muy
usado, vivo, y sin concesión legible por API en el único host donde está.**

### 🔴 Defecto de concesión NUEVO para la flota: **el permiso a medida de 90 BYTES, nominativo y NO transferible**

Dentro de `batocera.linux`, el fichero
`package/batocera/controllers/guns/sinden-guns-libs/licence.txt` pesa **90 B** y
dice, completo y literal:

> `permission given by Andy (contact@sindenlightgun.com) to copy this program into batocera.`

**Es un permiso personal, nominativo y limitado A UNA distribución.** No es
MIT, no es propietario estándar, no es una excepción de GPL: es un correo
convertido en licencia. **Consecuencia: ese componente NO viaja.** Un derivado
de batocera que no sea batocera no está cubierto por esa frase, y ninguna
herramienta de SBOM lo va a marcar porque no hay identificador SPDX que
asignarle.

**Regla de la flota que se deriva, y es nueva:** en una **distribución**
—a diferencia de una librería— hay que auditar los grants de los PAQUETES, no
el `COPYING` de la raíz, porque una distro agrega cientos de concesiones
heterogéneas y **basta una frase de 90 B para que una pieza no sea
redistribuible**. Es el mismo principio que el pass de retail estableció para
monorepos (*resolver la licencia en el paquete que se va a consumir*), **pero
con un agravante: aquí el paquete ni siquiera declara un SPDX que se pueda
filtrar.**

## 🧫 Pass 2026-11-30 (cycle 29) — el tier de **plataforma de mods**: tres sistemas reales que se pueden alojar y personalizar, y la licencia decide cuál

Esta página tenía tres caminos a producción: engine propio (Godot), juego open
source para forkear, y **el mod de un juego comercial** (cycle 9). Falta el
cuarto, que es el que convierte una comunidad en producto: **alojar la
plataforma de mods uno mismo**. Es el equivalente de Odoo en ERP u OpenMRS en
salud — un sistema completo, en producción, que se personaliza y al que se le
pone IA encima.

| Plataforma | Licencia (leída en bytes 2026-11-30) | Repo | Qué habilita | Límite duro |
|---|---|---|---|---|
| **Thunderstore** — el registro | 🔴 **AGPL-3.0** (`LICENSE`, 34.520, `76a97c878c9c`) | [thunderstore-io/Thunderstore](https://github.com/thunderstore-io/Thunderstore) (201 ★, push 2026-11-27) | **La base de datos y la API de mods completa**: comunidades por juego, paquetes, versiones, dependencias, moderación. Es el registro que usan Lethal Company, Risk of Rain 2, Valheim, Deep Rock Galactic. | 🔴 **Copyleft de RED.** Alojarlo como servicio obliga a ofrecer el fuente de **todo el servicio derivado** a sus usuarios. Es la licencia más dura de las diez capas que esta KB ha inventariado. Personalizarlo para un cliente y no publicar el resultado **no es una opción**. |
| **r2modman** — el cliente | 🟢 **MIT** (`LICENSE`, 1.067, `ab4643c18a58`) | [ebkr/r2modmanPlus](https://github.com/ebkr/r2modmanPlus) (2.411 ★, push **2026-11-30**, rama `develop`) | Manager de escritorio multi-juego sobre el catálogo de Thunderstore: perfiles, instalación, resolución de dependencias, Windows/macOS/Linux. | **Único manager permisivo vivo del tier.** El límite no es legal: es que habla el catálogo de Thunderstore, así que adoptarlo sin alojar el registro deja la distribución en manos de un tercero. |
| **mod.io** — el servicio gestionado | 🟡 servicio **cerrado**, clientes permisivos: SDK C++ `LICENSE` 2.848 = **MIT (1.070 B) + atribuciones BSL-1.0**, API dice `NOASSERTION`; plugin Unreal **MIT** 1.062 | [modio/modio-sdk](https://github.com/modio/modio-sdk) (58 ★), [modio/modio-ue](https://github.com/modio/modio-ue) (145 ★) | Cross-platform incluida **consola** —el único del tier que resuelve certificación de plataforma— con moderación y reporte ya montados. | **No se aloja.** Se integra y se depende del operador: su expediente DSA es el que el estudio hereda. Cuatro repos legacy (Unity, UE4, SDK, Construct2) están **archivados**. |

### 🔴 Por qué la elección es de licencia y no de features, y cómo se parte

El tier tiene **tres grados de control y ninguno es gratis**:

1. **Alojar Thunderstore** → control total del catálogo y del expediente de moderación, **y AGPL-3.0 sobre el servicio**. Viable si el entregable al cliente es *operar* la plataforma (el fuente se publica y el valor está en la operación y en el dictamen), inviable si el cliente quiere un portal propietario.
2. **Adoptar `r2modmanPlus` (MIT) y no alojar nada** → cero carga de licencia, **y la distribución queda en Thunderstore**: el estudio no controla qué se publica ni responde por ello, pero tampoco puede exigir nada.
3. **Integrar mod.io** → consola resuelta y moderación incluida, **y dependencia de un operador cerrado** cuyo cumplimiento regulatorio el estudio no audita.

**La cuarta opción —portal propio permisivo— no existe en open source.** Se
buscó; el tier es copyleft en 6 de 7 direcciones.

### ⛔ Lo que este tier NO tiene, medido

- **No hay registro de mods permisivo.** `Thunderstore` AGPL-3.0, `gale` GPL-3.0, `modorganizer` GPL-3.0, `RimSort` GPL-3.0, `NexusMods.App` GPL-3.0 **y archivado**. Un solo MIT en todo el tier y es un cliente, no un servidor.
- **No hay host de mods del lado Unity vivo.** `Placeholder-Software/wasmbox`: push 2023-07-31, licencia `None`. **Muerto y sin grant**, y el nombre lo comparten 5 repos no relacionados.
- **No hay capa de dictamen.** Ningún manager, registro o loader del tier revisa lo que distribuye más allá de dependencias y firmas. El `.wasm` o el `.dll` llega al jugador sin que nada haya mirado qué hace.
- 🔴 **`Facepunch/garrysmod`** (1.331 ★) — el sandbox UGC canónico — **no publica licencia**, verificado por listado del árbol raíz.
## 🎛️ Pass 2026-11-29 (cycle 28) — el tier de **autoría de audio**: tres fabricantes, y el tercero es invisible en inglés

La herramienta donde un diseñador de sonido **construye** la mezcla —banks,
buses, RTPCs, estados, side-chaining— **no existe en open source**, ni genérica ni
de juegos. Este pass lo midió y lo escribe así en lugar de rellenar la tabla.

### Los tres incumbentes, y el reparto regional que ninguna búsqueda en inglés muestra

| Producto | Fabricante | Sede | Modelo de licencia medido | Qué lo hace el default |
|---|---|---|---|---|
| **Wwise** | Audiokinetic | Montreal (**NA**) | Tier **Indie gratis** con techo de presupuesto de producción de **US$250.000**; opción **por regalía del 1% sobre ventas brutas** post-lanzamiento, sin cargo inicial; licencia *Games-as-a-Service* gratis hasta el lanzamiento y después cuota **mensual según ingresos totales** | El estándar de facto en AAA occidental. Es también la herramienta que piden los avisos de empleo de audio en LATAM |
| **FMOD** | Firelight Technologies | Melbourne (**APAC**) | Cuotas **por juego**: gratis / **US$2.000** / **US$6.000** / **US$18.000** según tier; criterios de elegibilidad del tier gratuito históricamente presupuesto < US$500k e ingresos < US$200k/año | El default de indie y mobile, y el que `steam-audio` soporta desde la versión 2.0 |
| **CRIWARE / ADX** | CRI Middleware | Tokio (**APAC**) | `ADX2 LE` **gratuito** para indie y *doujin*; el resto, comercial sin tarifa pública | 🔴 **El incumbente de Japón, y no aparece en ninguna búsqueda en inglés.** ADX2 salió el **2010-07-01**, sucediendo a ADX, que el fabricante dice haber provisto a **más de 2.000 títulos en 15 años** |

⚠️ **Las cifras de precio y de adopción son de páginas del propio fabricante y de
listados de terceros, y no están verificadas a nivel de documento**: `fmod.com` y
`audiokinetic.com` **no resuelven en esta sesión** (fuera de los dominios
permitidos; se probó una vez y se dejó de probar). Las cuentas de adopción de
CRIWARE son **declaraciones de marketing** y se contradicen entre sí según la
fecha: **3.200 juegos** (blog CRIWARE, 2016) → **3.500** (entrevista, 2017) →
**más de 5.000** (página CRIWARE, sin fecha), y además cubren **CRIWARE entera**,
no ADX2 sola. Un comunicado nombra a **Bandai Namco, Sega y Square Enix** como
usuarios, **sin verificación independiente**. No hay investigación de market
share auditada en lo que esta sesión pudo leer.

### 🔴 El patrón que importa para cotizar: **los tres cobran según el tamaño del comprador**

Wwise pone un **techo de presupuesto** (US$250k) y una **regalía sobre ventas
brutas** (1%); FMOD escalona **por juego** según presupuesto e ingresos; la GaaS
de Wwise cobra **mensual según ingresos totales**. Es la misma forma que el pase
de automotive midió en cuatro consorcios de datos de referencia no relacionados
(precio escalado al tamaño del comprador) — **y es la primera vez que esta flota
la mide sobre un RUNTIME y no sobre un dato**. Consecuencia operativa: **el coste
del middleware no se puede estimar sin el P&L del cliente**, y en un engagement de
*co-desarrollo* hay que preguntar **de quién es el juego** antes de elegir la
herramienta, porque el tier depende de los ingresos de quien publica.

### Lo que sí se puede adoptar, y dónde encaja

| Tier | ¿Hay open source adoptable? | Qué se adopta | Qué se construye |
|---|---|---|---|
| **Autoría / mezcla** (banks, buses, RTPC) | 🔴 **No.** Ni genérico ni de juegos | Wwise, FMOD o CRIWARE según región y P&L | El **adaptador MCP** para que un agente maneje la herramienta (`fmod-studio-mcp`, `wwise-mcp`) |
| **Espacialización / HRTF / oclusión** | ✅ **Sí, y es Apache-2.0** | `steam-audio` 4.8.1 — **se enchufa dentro de Wwise 2023.1+ y FMOD 2.0+** | El perfilado por plataforma y las reglas de oclusión de cada juego |
| **Motor y mezclador de bajo nivel** | ✅ **Sí, abundante** | `openal-soft`, `soloud`, `FAudio`, `LabSound`, `miniaudio`, `AmplitudeAudio/sdk` | — |
| **Propagación acústica** | 🔴 **No usable** | nada embarcable: no comercial (`pygsound`) o GPL-3.0 (`I-Simpa`, `openPSTD`) | Si el cliente lo necesita, es **licenciamiento con UNC** o aproximación propia |
| **Dato HRTF** | 🟡 **Lector sí, dato según set** | `libmysofa` (BSD-3) para leer AES69/SOFA | La **auditoría de procedencia de cada set HRTF**, que es donde está el riesgo real |

### 🟡 El ecosistema open source alrededor de Wwise es de *extracción*, no de extensión — y casi todo sin licencia

Medido en la consulta `wwise` ordenada por estrellas: los artefactos más
estrellados que rodean al middleware dominante **desempacan sus banks**, no lo
extienden, y **no se pueden usar**: `Vextil/Wwise-Unpacker` (816 ★, **sin archivo
de licencia**), `bnnm/wwiser` (387 ★, **sin licencia**), `hcs64/ww2ogg` (404 ★,
BSD-3). El único puente de integración real es
[alessandrofama/wwise-godot-integration](https://github.com/alessandrofama/wwise-godot-integration)
(455 ★, push 2026-11-28) — y su licencia lleva adentro **una ventana de copyright
de Audiokinetic** (**T108**). El lado FMOD tiene
[heraldofgargos/godot-fmod-integration](https://github.com/heraldofgargos/godot-fmod-integration)
(MIT, 177 ★) **sin push desde 2021-10-28**. 🔴 **O sea: la integración del
middleware con el motor open source del sector está, o vendor-licenciada, o
abandonada.** Eso es un hueco de producto, y es chico y concreto.



## 🆕 Pass 2026-11-29 (cycle 27) — plataformas reales del **plano del píxel**, y la primera capa de esta página donde el líder absoluto NO tiene brazo comercial y lo dice por escrito

El patrón de las ocho capas anteriores era: una plataforma permisiva grande,
customizable, y un mapa propietario al lado. **Acá el reparto es otro.** Las
plataformas que producen y consumen el píxel son **enormes y copyleft**, las
permisivas grandes son **motores** (no herramientas de arte), y la pieza
propietaria no es una plataforma sino **el reescalador de cada fabricante de
silicio**.

### Plataformas customizables con IA encima (verificadas en bytes)

| Plataforma | ★ | Licencia (bytes, sha256₁₂) | Rama | Qué se puede construir encima |
|---|---|---|---|---|
| [godotengine/godot](https://github.com/godotengine/godot) | 121.047 | ✅ **MIT** | `master` | el único motor completo **permisivo** del mapa: pipeline de render customizable (Forward+/Mobile/Compatibility) y shaders propios. Base natural de un entregable de cliente |
| [blender/blender](https://github.com/blender/blender) | 22.690 | 🔴 **GPL-2.0-or-later**, y el archivo es un **puntero de 302 B** (`COPYING`, `19e6f4b54177`) | `main` | la herramienta de arte del plano. Add-ons en Python, *render pipeline* por nodos, *geometry nodes* como objetivo de generación por agente |
| [google/filament](https://github.com/google/filament) | 20.812 | ✅ Apache-2.0 (11.362 B) | `main` | motor PBR embebible en app propia (Android/iOS/web/desktop): el camino cuando el cliente **no** quiere un motor de juego |
| [o3de/o3de](https://github.com/o3de/o3de) | 9.948 | ✅ **dual Apache-2.0 / MIT, a elección** (`LICENSE.txt` 1.475 B, `fff4ba4b7995`) | ⚠️ `development` | motor de la Linux Foundation, modular por *gems*; el carril AAA permisivo |
| [DiligentGraphics/DiligentEngine](https://github.com/DiligentGraphics/DiligentEngine) | 4.530 | ✅ Apache-2.0 (`License.txt`) | `master` | abstracción sobre D3D11/12, Vulkan, Metal y WebGPU: el *render backend* de un producto propio |
| [cgwire/zou](https://github.com/cgwire/zou) | 203 | 🟡 **AGPL-3.0** (34.520 B, `76a97c878c9c`) | `main` | API de **Kitsu**: seguimiento de producción de arte/VFX. El *Shotgun* open source. ⚠️ AGPL: si se expone como servicio, el copyleft alcanza la red |
| [ynput/ayon-docker](https://github.com/ynput/ayon-docker) | 60 | ✅ Apache-2.0 (11.357 B, `c71d239df917`) | `main` | **AYON** (el sucesor de OpenPype): servidor de pipeline de assets con *addons*. El "Odoo" de esta capa: permisivo, extensible, y con el punto de inserción de IA en el *addon* |

🔴 **El dato de Blender que decide un presupuesto, y está en 302 bytes.** Su
`COPYING` no es un grant: es un puntero a `doc/license/GPL-license.txt` **más una
frase que es una declaración negativa de disponibilidad** —
*"**Apart from the GNU GPL, Blender is not available under other licenses.**"*,
firmada *"2010, Blender Foundation"*. Es decir: **no hay brazo comercial que
negociar**, y eso está dicho por escrito desde 2010. Práctico:

- **el ARTE que sale de Blender no es un derivado** → el asset del cliente es del cliente, sin contaminación;
- **un add-on en Python** que se distribuya es GPL;
- **embeber código de Blender** en un producto cerrado **no tiene ruta legal**, y no existe la licencia comercial a la que recurrir.

Es la contracara exacta de `FSL-1.1-Apache-2.0` (cycle 26) y de `FCL-1.0-MIT`
(cycle 19): esas licencias **codifican** un modelo de negocio del licenciante;
Blender **declara que no hay ninguno**. **Las tres son decisiones comerciales
escritas en el archivo de licencia.**

🔵 **El par AYON / Kitsu es la oportunidad limpia de esta página.** Es el único
lugar del plano donde hay una **plataforma de pipeline** permisiva (AYON,
Apache-2.0) con arquitectura de *addons*, y donde el agente tiene trabajo obvio
y medible: el acondicionamiento del asset (`meshoptimizer`, `draco`,
`basis_universal`, `KTX-Software`) es **determinista, verificable y aburrido** —
exactamente el perfil que un agente hace bien y que un artista no debería hacer.
**60 ★.** La alternativa de seguimiento (Kitsu/zou, 203 ★) es **AGPL**, así que
la topología importa: AYON como servidor propio del cliente, Kitsu **sólo** si el
cliente acepta AGPL o lo mantiene interno.

### El mapa propietario contra el que compite esta capa — y la asimetría que lo define

| Pieza propietaria | Dueño | Lo que el open source **sí** tiene | Lo que **no** tiene |
|---|---|---|---|
| **Unreal Engine** (render, Nanite, Lumen) | Epic (US) | Godot (MIT), O3DE (dual) | paridad de *virtualized geometry* y GI en tiempo real |
| **Unity** (SRP, URP/HDRP) | Unity (US) | Godot, Filament | 🔴 y el cycle 24 ya midió que **Unity es MIT en el cable v1 y Unity Companion License en v2/v3 y en la entrada** |
| **FidelityFX / XeSS / DLSS** | AMD · Intel · NVIDIA (US) | `NVIDIA-RTX/Streamline` (**MIT**) como interfaz | ⛔ **ningún reescalador de calidad permisivo**: los tres motores son binario-solamente o EULA |
| **Omniverse / Kit** | NVIDIA (US) | **OpenUSD** (TOST) + MaterialX + OpenPBR (Apache) | el runtime y las extensiones; el formato **sí** es abierto |
| **Houdini / Maya / Substance** | SideFX · Autodesk · Adobe | Blender (GPL) | *interop* sin fricción y el *tooling* de estudio AAA |
| **Simplygon / InstaLOD** | Microsoft · InstaLOD (US/DE) | `meshoptimizer` (MIT), `meshify` (MIT) | el LOD automático de calidad de producción |

🔴 **La asimetría de este plano, en una línea:** el **formato** convergió abierto
(OpenUSD, glTF, MaterialX, OpenPBR, KTX2, SPIR-V), el **motor de render**
convergió permisivo (Godot, Filament, O3DE, bgfx, wgpu), y **el reescalado —la
única pieza que decide si el juego corre— quedó íntegramente en manos de tres
fabricantes de silicio estadounidenses, con grants binario-solamente.** El
cycle 23 midió un estándar que convergió solo (OpenXR); éste mide **lo contrario
en la misma capa**: estándares abiertos arriba y abajo, con un **cuello cerrado
en el medio**.

## 🆕 Pass 2026-11-28 (cycle 26) — plataformas reales del **plano del expediente**, y la primera capa de esta página donde el líder es adoptable pero el procedimiento no se compra

### Plataformas open source customizables (el equivalente a Odoo en esta capa)

El "Odoo" de esta capa **es la mesa de soporte**: es lo que se despliega
completo, se customiza con campos y colas propias, y se integra con el juego por
API. Medido en bytes, el ranking de **adoptabilidad** no coincide con el de ★.

| Plataforma | Dirección | Licencia (archivo, bytes, sha256₁₂) | ★ | ¿Base para un entregable de Globant? |
|---|---|---|---|---|
| **Chatwoot** | https://github.com/chatwoot/chatwoot | 🟡 **MIT Expat + carve-out `enterprise/`** (1.580 B, `76cc36e3670b`), rama **`develop`** | 40.725 | ✅ **Sí, con disciplina.** Todo fuera de `enterprise/` es MIT Expat. El carve-out es **condicional**: *"if that directory exists"*. ⇒ no vendorizar ese directorio |
| **Trudesk** | https://github.com/polonel/trudesk | ✅ **Apache-2.0** por **apéndice prescrito** (555 B, `60eb4da01bb2`), rama `master` | 1.495 | ✅ **Sí.** `NOASSERTION` era **falso negativo**: 555 B son el apéndice oficial de Apache, no un puntero roto |
| **Django-CRM** | https://github.com/Django-CRM/Django-CRM | ✅ **MIT** (1.100 B, `56d61fe622b9`), rama `master` | 2.476 | ✅ Sí. CRM + tickets + facturación en una app |
| **agent-desk** | https://github.com/huabeitech/agent-desk | ✅ **Apache-2.0** (11.356 B, `43070e2d4e53`) | 314 | 🟡 Licencia limpia y 91 forks (razón 3,4:1), pero **creado 2026-03-25**: joven para una base de producción |
| **feedlog** | https://github.com/linkcraftstudio/feedlog | ✅ **MIT** (1.072 B, `d03485f9d970`) | 213 | 🟡 Igual: grant limpio, 49 forks, **creado 2026-04-27** |
| **nexusdesk** | https://github.com/GroundedCoreAI/nexusdesk | ✅ **Apache-2.0** (11.341 B, `f5309d0f5334`), rama **`integration`** | 199 | 🔴 **No como base.** 199 ★ con **3 forks** a dos meses de creado (razón **66:1**): ★ sin adopción que las respalde |
| **Typebot** | https://github.com/baptisteArno/typebot.io | 🟡 **FSL-1.1-Apache-2.0** (3.755 B, `d5e235239f98`) | 10.655 | 🟡 **Sólo como servicio profesional.** Prohíbe el *Competing Use*; **permite** el uso *"in connection with professional services that you provide to a licensee"*; **convierte a Apache-2.0 al 2º aniversario** de cada versión |
| **Zammad** | https://github.com/zammad/zammad | 🔴 **AGPL-3.0** (34.522 B, `20b067f86de3`), rama `develop` | 6.157 | ⛔ No para un entregable hospedado sin liberar: copyleft de red |
| **frappe/helpdesk** | https://github.com/frappe/helpdesk | 🔴 **AGPL-3.0** (34.522 B, **mismo hash**), rama `develop` | 3.523 | ⛔ Igual que Zammad |
| **UVdesk** | https://github.com/uvdesk/community-skeleton | 🔴 **OSL-3.0** (`LICENSE.txt`, 10.360 B) | 19.661 | ⛔ Recíproca con cláusula de uso externo: el 2º repo más estrellado de la capa **no es adoptable** |

> 🔴 **El dato de posicionamiento de esta tabla:** los **dos** repos más
> estrellados de la capa van por regímenes opuestos — **Chatwoot 40.725 ★ es
> adoptable** (MIT con carve-out acotado) y **UVdesk 19.661 ★ no lo es**
> (OSL-3.0). **Ordenar por ★ elige mal en esta capa.** Y Zammad + frappe sirven
> **el mismo archivo AGPL byte a byte** (`20b067f86de3`), lo que confirma el peso
> canónico AGPL-3.0 = 34.522 B que midió el pass automotriz.

### 🔴 La familia de licencia nueva de esta página: la permisiva DIFERIDA

`FSL-1.1-Apache-2.0` entra al catálogo de esta KB y **no se parece a ninguno de
los regímenes restrictivos que esta página ya tenía**:

| Régimen | Entrega hospedada a terceros | Servicios profesionales a un cliente | ¿Vence? |
|---|---|---|---|
| **Elastic License 2.0** (`sovity/edc-ce`, pass automotriz) | ⛔ prohibida explícitamente | 🟡 no exceptuada | **nunca** |
| **FSL-1.1-Apache-2.0** (`typebot.io`, este pass) | ⛔ prohibida como *Competing Use* | ✅ **exceptuada por escrito** | ✅ **a los 2 años, a Apache-2.0** |
| **AGPL-3.0** (`zammad`, `frappe/helpdesk`) | 🟡 permitida **si se libera** el servicio | ✅ permitida | n/a |
| **OSL-3.0** (`uvdesk`) | 🟡 recíproca, el uso externo dispara la obligación | ✅ permitida | n/a |

> **La pregunta correcta ante un *source-available* deja de ser "¿es OSI?" y pasa
> a ser dos:** *¿hay carve-out de servicios profesionales?* y *¿convierte, y
> cuándo?* Con esas dos, Typebot pasa de "descartado" a **"usable en modo
> consultoría, y Apache completo en 2027 para las versiones de 2025"**.

### El mapa propietario contra el que compiten

| Vendor | Qué cubre del expediente | Por qué aparece aquí |
|---|---|---|
| **GGWP** | clasificación + cola + acción, **nativo de juegos** | Es el vendor que ocupa exactamente el hueco de los eslabones 2-4. Su propia documentación de COPPA para estudios es material de referencia público |
| **Helpshift** | mesa de soporte **nativa de juegos** | Reporta *"94 % de los estudios usan IA de alguna forma"* sobre **>50 líderes senior** — cifra **de vendor**, se cita como tal |
| **Stream** (`GetStream/stream-chat-unity`, NOASSERTION, 96 ★) | chat in-game como servicio | El SDK es público pero el servicio es pago: **no es una base open source**, es un cliente de API |
| **Zendesk / Intercom** | mesa genérica SaaS | Son el *benchmark* explícito de Chatwoot (*"An alternative to Intercom, Zendesk"*) |

> 🔴 **Lo que esta capa NO tiene, y es lo que se vende:** ninguno de los cuatro
> publica un **expediente auditable conforme al DSA Art. 17** como artefacto
> exportable. La cola y la acción se compran; **la trazabilidad de la decisión
> —qué política, qué evidencia, qué span de texto, qué revisor, qué apelación—
> se construye**, y es el entregable.

## 🆕 Pass 2026-11-25 (cycle 25) — plataformas reales del **plano del cuerpo**, y el mapa propietario contra el que compiten

### Plataformas open source customizables (el equivalente a Odoo en esta capa)

El "Odoo" de esta capa **no es un motor de física**: es el **framework de
simulación**, porque es lo que se despliega completo y se customiza con reglas
de juego en vez de reescribirse.

| Plataforma | Licencia **medida** | Qué se despliega tal cual | Qué customiza el estudio | ★ |
|---|---|---|---|---|
| [xpTURN/Klotho](https://github.com/xpTURN/Klotho) | **Apache-2.0** (11.336 B) | Simulación determinista completa: ECS + punto fijo `FP64` 32.32 + física (`FPPhysicsWorld`) + navegación (`FPNavMesh`, A\*, ORCA) + HFSM de IA + replay + los **tres** modelos de red (lockstep P2P, rollback con predicción, server-driven) + servidor dedicado multi-sala | Los componentes de juego, las acciones del HFSM, los *data assets* (JSON) y la capa de vista en Unity o Godot | **88** |
| [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | **BSD-3** (1.690 B) + Apache (10.142 B) ⚠️ **+ EULA NVIDIA** (17.482 B) | Un entorno de entrenamiento RL/IL completo: tareas, *wrappers* de librerías de RL y sensores | Las tareas, las recompensas y los *assets* | **8.720** |
| [mujocolab/mjlab](https://github.com/mujocolab/mjlab) | **Apache-2.0** (11.352 B) | El mismo patrón de entorno, **sobre MuJoCo Warp y sin la cadena de Isaac Sim** | Idem, sin dependencia propietaria | **3.461** |
| [Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world) | **Apache-2.0** (11.356 B) | Plataforma de simulación unificada (rígidos, blandos, fluidos) con generación de escenas | Escenas, materiales y políticas | **30.310** |
| [gitlab.com/snopek-games/sg-physics-2d](https://gitlab.com/snopek-games/sg-physics-2d) | **MIT** (1.062 B) | Un módulo de física 2D de punto fijo para Godot, desplegable como GDExtension | Toda la lógica de juego (la propia doc. de la capa avisa de que hay que escribir mucho código encima) | **53** (159 forks) |

🔵 **Diferencia con los passes 19–24:** aquí **no hay un líder gestionado que
haya vaciado la capa open source** (como pasó en analítica en el cycle 16 o en
flags en el 19). La capa está **completa y permisiva**; lo que escasea es
**tamaño de comunidad en el eslabón determinista**.

### El mapa propietario contra el que compite

| Producto | Modelo | Por qué se elige igual | Qué lo sustituye en open source |
|---|---|---|---|
| **Photon Quantum** (Exit Games) | Licencia comercial (no OSI) | Es **el** producto de simulación determinista para Unity: punto fijo, rollback y predicción listos, con soporte | **Klotho** cubre el mismo contrato técnico en Apache-2.0 — con 88 ★ y un mantenedor |
| **Unity DOTS Physics / Unity Physics** | **Unity Companion License** (no OSI, atada a Unity) — así lo declara el README del fork de 557 ★; el texto de la licencia **no se pudo leer desde esta sesión** (`unity.com` 000) | Viene con el engine y está integrada | No hay equivalente: el fork más estrellado (`Kimbatt`, 557 ★) **hereda la misma licencia y no añade grant propio** |
| **Unreal Chaos Physics** | Unreal EULA | Integrada, AAA, con soporte | ⛔ **Nada permisivo y determinista para el carril C++/Unreal**: el gap del pass |
| **Havok Physics** | Licencia comercial | Décadas de madurez | Jolt (MIT) y PhysX (BSD-3) son la vía permisiva; ninguno garantiza determinismo cross-platform |
| **NVIDIA Isaac Sim + cuRobo** | Apache **+ EULA no OSI**, sólo con GPUs NVIDIA | Es el camino más corto a entrenamiento a escala | **Newton** (Apache-2.0, Linux Foundation) + **mjlab** (Apache-2.0) — el propio README de Isaac Lab reconoce la ruta "kit-less" |

### 🔴 La decisión que esta capa le plantea a un estudio, en una línea

**Si el juego necesita rollback, la elección de física deja de ser técnica y pasa
a ser de licencia:** los motores maduros (Jolt MIT, Bullet zlib con carve-out,
PhysX BSD-3, Chaos EULA) son **coma flotante** y por tanto **no deterministas
entre plataformas**; los deterministas son **pequeños** (Klotho 88 ★, Gravitas
4 ★, SG Physics 53 ★) o **no permisivos** (Photon Quantum, Unity Physics). No hay
una tercera opción madura, y conviene decirlo antes de prometer cross-play.

## 🆕 Pass 2026-11-25 (cycle 24) — plataformas reales del **plano del cable**, y la capa gestionada que se vació en 2026

### Plataformas open source customizables (el equivalente a Odoo en esta capa)

El "Odoo" de esta capa es **el servidor de sesión**: un sistema completo,
desplegable, que el estudio customiza con lógica de juego en vez de reescribir el
backend. Licencia leída en **bytes del archivo del repo**.

| Plataforma | Repo | Licencia **medida** | ★ | Qué se customiza encima |
|---|---|---|---|---|
| **Nakama** | https://github.com/heroiclabs/nakama | 🟢 **Apache-2.0** (`LICENSE`, **11.358 B**) | — | **La recomendación de esta KB.** Backend completo: realtime, matchmaking, leaderboards, chat, storage. Se extiende con módulos en Go/Lua/TS |
| **Colyseus** | https://github.com/colyseus/colyseus | 🟢 **MIT** (`LICENSE`, 1.075 B) | **7.6k** | **Servidor autoritativo de rooms.** Sincronización de estado por delta y matchmaking propio. La vía corta para navegador y móvil. 2.318 commits |
| **Open Match** | https://github.com/googleforgames/open-match | 🟢 **Apache-2.0** (`LICENSE`, **11.345 B**) | **3.4k** | **Sólo matchmaking**, con *match functions* enchufables: entra un modelo propio. Se usa **junto a** Agones. Su README sigue declarando *"in active development"* |
| **Mirror** | https://github.com/MirrorNetworking/Mirror | 🟢 **MIT** (`LICENSE`, 1.149 B) | **6.4k** | **La capa alta de Unity con grant permisivo.** Replicación servidor-autoritativa, `[Command]`/`[ClientRpc]`, transporte sustituible. 9.192 commits |
| **lightyear** | https://github.com/cBournhonesque/lightyear | 🟢 **dual MIT / Apache-2.0** | **1.2k** | La plataforma completa para **Bevy/Rust**: predicción, interpolación, **WebTransport y WASM** de fábrica |
| **coturn** | https://github.com/coturn/coturn | 🟢 **BSD-3** (`LICENSE`, 1.621 B) | — | **El relay propio.** TURN/STUN de referencia. Es la pieza que convierte una decisión de latencia en una decisión de protección de datos (ver `intel/market.md` §3) |
| **rivet** | https://github.com/rivet-gg/rivet | 🟢 **Apache-2.0** (`LICENSE`, **11.349 B**) | — | Orquestación de *game rooms* autoalojable. ⚠️ **El proyecto repivotó en 2026 a infraestructura de agentes**; sigue corriendo rooms, pero la dirección del producto ya no es juegos |

### 🔴 El mapa propietario contra el que compiten — y las dos bajas de 2026

Esta es la primera capa de esta KB donde **la oferta gestionada se contrajo
mientras la open source se mantuvo entera**:

| Plataforma gestionada | Estado medido | Consecuencia para una propuesta |
|---|---|---|
| **Hathora** | 🔴 **CERRADA el 2026-05-05**, tras adquisición por Fireworks AI | Un cliente que la eligió en 2025 **tuvo que migrar en 2026** |
| **Rivet** (gestionado) | 🟠 **Repivotó a infraestructura de agentes** en 2026 | El open source sigue, la hoja de ruta de juegos no es prioridad |
| **Unity Gaming Services** (Relay / Lobby / Matchmaker) | 🟢 Vivo, propietario | Recoge **IP + Player ID** por defecto, retención 30 días, y 🔴 **sin funcionalidad nativa para ejecutar borrados**: el *controller* es el estudio |
| **Photon / PlayFab / Epic Online Services** | 🟢 Vivos, propietarios | Siguen siendo el default de mercado. El argumento de reemplazo es **soberanía del dato**, no precio |

🔵 **La lección de esta capa, que no aplicaba a ninguna anterior:** en el plano del
dispositivo (cycle 23) el riesgo era *homologación*; en el de la puerta (cycle 22),
*conformidad*. Aquí el riesgo medido es **supervivencia del proveedor**: dos de las
plataformas gestionadas que un estudio habría puesto en una comparativa de 2025
**cambiaron o desaparecieron en los 12 meses siguientes**. Las siete plataformas
open source de la tabla de arriba **siguen todas en pie**. Es un argumento de
autoalojado basado en evidencia, no en preferencia.

### ⛔ Lo que NO entra a esta tabla, con el motivo medido

| Plataforma | Motivo |
|---|---|
| **FishNet** (https://github.com/FirstGearGames/FishNet) | Licencia propia, **3.640 B**, §2.b **prohíbe implementarla en otra solución de red**. Un entregable de red para un cliente queda fuera del grant. 2.1k ★, viva |
| **Netcode for GameObjects v2/v3** (https://github.com/Unity-Technologies/com.unity.netcode.gameobjects) | **Unity Companion License** (501 B) en la rama default, condicionada a *"Unity-dependent projects"*. **MIT sólo en v1** (`develop`, `release/1.0.0`) |
| **SpacetimeDB** (https://github.com/clockworklabs/SpacetimeDB) | **BUSL-1.1**: grant limitado a **una instancia en producción**. Change Date re-fechada a **2031-11-22**; Change License **AGPL-3.0 + linking exception** |
| **libdatachannel / libjuice** | 🟠 **MPL-2.0** (16.726 B cada uno). No es rechazo: es **copyleft débil por archivo**, usable en binario cerrado si no se modifica la librería. Alternativa permisiva equivalente: **pion/webrtc** y **pion/turn**, MIT |

---
## 🆕 Pass 2026-11-25 (cycle 23) — plataformas reales del **plano del dispositivo**, y el mapa propietario contra el que compiten

### Plataformas open source customizables (el equivalente a Odoo en esta capa)

El "Odoo" de esta capa es **el runtime**: un sistema completo, desplegable, que el
estudio customiza con drivers y capas de API en vez de reescribir.

| Plataforma | Repo | Licencia **medida** | Qué se customiza encima |
|---|---|---|---|
| **Monado** (runtime OpenXR de referencia) | https://github.com/mateosss/monado · https://github.com/alvr-org/Monado-ALVR | 🔵 **BSL-1.0** (1.280 B, convergente en 5 forks) | **Drivers de dispositivo** (`xrt_device`) y capas de API. Es el punto donde se enchufa un headset o un tracker que ningún runtime comercial soporta. ⚠️ Upstream en `gitlab.freedesktop.org`, **inalcanzable en este entorno** |
| **ALVR** | https://github.com/alvr-org/ALVR | **MIT** (1.093 B) | El transporte PC→headset: códec, latencia, descubrimiento. 8.129 ★. **La opción cuando el entregable es binario cerrado** |
| **WiVRn** | https://github.com/WiVRn/WiVRn | 🟠 **GPL-3.0** (35.149 B) | Mismo trabajo que ALVR. **Sólo si liberar el derivado es aceptable** |
| **SDL** | https://github.com/libsdl-org/SDL | 🔵 **Zlib** (884 B) | La capa de entrada y ventana: mando, háptica, teclado, ratón. **17.063 ★.** Zlib no exige aviso en binario |
| **OpenHMD** | https://github.com/OpenHMD/OpenHMD | 🔵 **BSL-1.0** (1.338 B) | Drivers de HMD sin pasar por OpenXR: la vía para hardware viejo o propio |
| **StereoKit** | https://github.com/StereoKit/StereoKit | **MIT** (1.074 B) | Engine XR en C#: la app entera, no sólo el runtime. OpenXR nativo |
| **LÖVR** | https://github.com/bjornbytes/lovr | **MIT** (1.086 B) | Engine XR en Lua. Prototipado rápido con OpenXR nativo |
| **Open Brush** | https://github.com/icosa-foundation/open-brush | **Apache-2.0** (11.357 B) | **Aplicación XR completa y viva** (push 2026-11-25), fork de Tilt Brush. Se customiza como producto, no como biblioteca |

### 🔵 Lo que esta capa tiene y las 22 anteriores no: **la plataforma de pruebas también es open source**

| Pieza | Licencia **medida** | Por qué es inusual |
|---|---|---|
| https://github.com/KhronosGroup/OpenXR-CTS | **Apache-2.0** (11.358 B) | **El organismo de estándar publica la suite que decide la conformidad.** El estudio puede correrla sobre su propio runtime o driver sin pedir permiso ni pagar |

⚠️ **Pero marca y conformidad no son lo mismo:** las fuentes indican que **usar la
marca OpenXR requiere ser Adopter de Khronos y pagar cuota**, mientras la suite es
abierta. No confirmado en páginas de Khronos ⇒ dato marcado como no verificado.
**Operativamente: "pasa el CTS" es demostrable por cualquiera; "OpenXR™
conformante" es una afirmación de marca.**

### 🔴 Las dos plataformas de esta capa que **NO** se pueden usar en trabajo de cliente

Se catalogan precisamente para que nadie las proponga:

| Pieza | ★ | Licencia **medida** | Por qué está vetada |
|---|---|---|---|
| https://github.com/Unity-Technologies/InputSystem | 1.527 | 🔴 **Unity Companion License** (**491 B**) | No es open source. El grant está **condicionado a proyectos dependientes de Unity** ⇒ la pieza no se puede llevar a otro engine. **Es el archivo de licencia más corto de todo el catálogo de esta KB y el más restrictivo** |
| https://github.com/hifihedgehog/PadForge | 367 | 🔴 **CC-BY-NC-SA-4.0** (**251.044 B**) | **NonCommercial.** Vivo (push 2026-11-24) y perfectamente inusable para un engagement. Su `LICENSE` de 4.731 líneas es licencia + epígrafe + el manifiesto completo de atribución de terceros |

> ⚠️ **InputSystem es un veto cualificado, no absoluto.** No hay sustituto
> permisivo con paridad de funciones. La recomendación real: **si el proyecto ya
> es Unity, se usa y se documenta el lock-in como decisión tomada**; si el engine
> está por elegir, **esto es un argumento medible a favor de Godot** (donde
> `godot_openxr_vendors` es MIT, 1.108 B).

### El mapa propietario contra el que compite

| Capa | Propietario | Alternativa abierta medida | Veredicto |
|---|---|---|---|
| Runtime XR | SteamVR, Oculus/Meta runtime, Android XR, visionOS | **Monado** (BSL-1.0) | 🟢 **Sustituible.** Es la pieza donde el open source está más maduro |
| Estándar de API | — (no hay propietario: OpenXR ganó) | **OpenXR-SDK** (Apache-2.0) | 🟢 **Ya es el estándar.** Android XR figura como conformante |
| Transporte a standalone | Air Link (Meta), Steam Link | **ALVR** (MIT, 8.129 ★) / **WiVRn** (GPL-3.0) | 🟢 Sustituible, con la licencia como criterio de elección |
| Entrada / mando | Steam Input, Unity InputSystem | **SDL** (Zlib) a bajo nivel | 🟡 **Parcial.** Falta el modelo de acciones/bindings |
| Háptica de engine | Interhaptics y similares | **cero** | 🔴 **Gap.** `lucidgloves` (MIT) es DIY y lleva 13 meses dormido |
| Tracking inside-out (SLAM) | Propietario en todos los headsets | **no encontrado** | 🔴 **Gap declarado.** La consulta `basalt slam tracking vr` devolvió **0 resultados** |
| Suite de conformance | — | **OpenXR-CTS** (Apache-2.0) | 🟢 Abierta, y es lo más atípico de la capa |

### Dónde pisar, según lo que el cliente pide

| Pedido del cliente | Plataforma base | Nota de licencia |
|---|---|---|
| App XR que corra en varios headsets | **OpenXR-SDK** + engine (Godot/Unity/StereoKit) | Apache-2.0: sin fricción |
| Soportar un headset o tracker que nadie soporta | **Monado** (fork) + **OpenXR-CTS** para probarlo | BSL-1.0 **exime al código objeto del aviso** ⇒ menos cumplimiento que MIT en binario |
| Streaming propio a headset standalone, producto cerrado | **ALVR** | MIT. 🔴 **No WiVRn** |
| Entrada portable multiplataforma fuera de Unity | **SDL** | Zlib, 884 B |
| Experiencia XR dentro de Unity, ya decidido | Unity + **InputSystem** | ⚠️ Lock-in documentado por escrito |
| Experiencia XR con engine por decidir | **Godot** + `godot_openxr_vendors` | MIT en toda la cadena |

---

## 🆕 Pass 2026-11-25 (cycle 22) — plataformas reales del **plano de la puerta**, y el mapa propietario contra el que compiten

### Plataformas open source customizables (el equivalente a Odoo en esta capa)

| Plataforma | Repo | Licencia **medida** | Qué se customiza encima |
|---|---|---|---|
| **Keycloak** | https://github.com/keycloak/keycloak | **Apache-2.0** (11.358 B) | SPI en Java: *authenticators* propios. Es donde se **inserta el paso de edad** como un nodo más del flujo de login, sin tocar el juego |
| **Ory** (Kratos/Hydra/Oathkeeper) | https://github.com/ory/kratos | **Apache-2.0** (11.357 B) | Flujos por configuración + UI propia. La opción cuando la pantalla de login es parte de la marca del juego |
| **Casdoor** | https://github.com/casdoor/casdoor | **Apache-2.0** (11.357 B) | IdP con UI y multi-tenancy ya hechos: varios títulos de un publisher como tenants separados |
| **authentik** | https://github.com/goauthentik/authentik | 🟡 **MIT + 3 carve-outs** (1.870 B) | *Flows* declarativos. Permisivo **si se excluye `authentik/enterprise/`** |
| **Logto** | https://github.com/logto-io/logto | **MPL-2.0** (16.725 B) | CIAM de consumo; copyleft **por archivo**, tolerable en servidor |
| **Zitadel** | https://github.com/zitadel/zitadel | 🔴 **AGPL-3.0** (34.522 B) | Potente y API-first, pero **AGPL en un servicio de cara al jugador obliga a liberar**. Se nombra para descartarlo con fundamento |
| **Yivi** (irmago) | https://github.com/privacybydesign/irmago | **Apache-2.0** (10.773 B) | Wallet + stack de credenciales desplegable por el propio estudio o por un consorcio regional |
| **walt.id** | https://github.com/walt-id/waltid-identity | **Apache-2.0** (11.357 B) | Emisor y verificador propios: útil cuando el cliente **quiere ser** el emisor de la credencial |

### El mapa propietario contra el que compite esta capa

Esta capa tiene, a diferencia de otras de esta KB, **un vendor nativo de
videojuegos** — y conviene saber su nombre antes de una conversación con cliente:

| Proveedor | Posición medida | Nota |
|---|---|---|
| **k-ID** | El vendor **nacido en gaming**. Más de **US$ 50 M** levantados (PitchBook reporta US$ 55,3 M; Tracxn US$ 51 M; CB Insights todavía muestra sólo la Serie A de US$ 45 M de 2024, liderada por Lightspeed y a16z) ⇒ **las fuentes no coinciden y se publican las tres** | Vende SDK + "Compliance Developer Kit": age assurance, consentimiento parental y **reglas por jurisdicción** en un solo lugar. Impulsa la iniciativa **OpenAge** con Persona, Incode y Veratad |
| **Yoti** | El que ganó las cuentas de plataforma | **PlayStation** (UK/IE) y **Minecraft** (ene-2026) enrutan sus chequeos por Yoti. Certificado en el registro ACCS contra **ACCS 1:2025** e **ISO/IEC 27566-1:2025** |
| **VerifyMy** | Segundo proveedor de Microsoft | Certificación ACCS emitida **21-may-2026**, válida a **20-may-2029**. Su inferencia de edad por email se distribuye **a través del kit de k-ID** |
| **Privately, Incode, Persona, Veratad, SuperAwesome (Epic)** | Campo de especialistas | Privately figura certificado; **k-ID no figura en ese mismo registro** |

> 🔴 **El dato que vale para una propuesta:** las tres consolas ya eligieron
> proveedor y **ninguna construyó**. Microsoft, Sony y Minecraft **compraron**
> age assurance a terceros certificados. ⇒ Proponerle a un cliente "te
> construimos la verificación" compite contra una decisión que el mercado ya
> tomó en contra. Lo que **sí** está sin resolver es la **integración**: el
> último metro dentro del engine, la política por jurisdicción y la que ninguno
> de estos vendors entrega — la **sesión** (qué pasa cuando la edad cambia el
> comportamiento del juego, no sólo el acceso).

### 🟡 Un precedente de producto que conviene tener a mano: el *bypass* por antigüedad

Microsoft dejó de exigir verificación completa para acceso ininterrumpido a
funciones sociales en Xbox **cuando la cuenta tiene actividad de larga data**.
Técnicamente es **usar el historial de la cuenta como señal de edad**. Es la
única señal de las medidas que **no le cuesta nada al jugador**, y la única que un
estudio ya tiene en su propia base de datos. Para un título con años de
operación, es la primera que conviene evaluar.

## 🆕 Pass 2026-11-25 (cycle 21) — plataformas reales del **plano del espectador**, y el mapa propietario contra el que compiten

La asimetría de esta capa es distinta a la del cycle 20, y conviene decirla antes
de la tabla: **acá sí existen plataformas open source completas y maduras**
(Owncast es literalmente un Twitch self-hosted; Wolf es cloud gaming
self-hosted). Lo que **no** existe es la capa AI encima: **ningún** clipper,
caster o detector de highlights adoptable (ver `agents/top.md`, hallazgo nº4).
Las recetas de este pass viven exactamente en esa costura: **plataforma madura
permisiva + capa AI construida a medida**.

### Plataformas open source customizables con AI encima (verificadas este pass)

| Plataforma | Repo | Licencia (bytes) | ★ | Último push | Qué es, en el plano del espectador | Dónde entra AI/Globant |
|---|---|---|---|---|---|---|
| **Owncast** | [`owncast/owncast`](https://github.com/owncast/owncast) | 🟢 **MIT** (1.073 B) | **11.697** | 2026-11-25 | 🥇 **Twitch self-hosted**: ingest RTMP, transcode, HLS, chat, web player, federación ActivityPub. La única plataforma de transmisión *completa* y permisiva. Rama default `develop` | Clipping automático sobre el VOD propio; moderación de chat (cycle 15); highlights sin pedirle permiso a ninguna plataforma |
| **SRS** | [`ossrs/srs`](https://github.com/ossrs/srs) | 🟢 **MIT** (1.086 B) | **29.454** | 2026-11-23 | Servidor de medios multiprotocolo (RTMP/SRT/WebRTC/HLS/DASH) de grado operador. Rama default `develop` | El punto donde se bifurca el stream hacia un pipeline de inferencia sin tocar el del espectador |
| **LiveKit** | [`livekit/livekit`](https://github.com/livekit/livekit) | 🟢 **Apache-2.0** (11.358 B) | **22.381** | 2026-11-25 | SFU WebRTC con **egress, grabación y framework de agentes propio** | 🥇 La plataforma donde el agente AI es **participante de la sala**, no un post-proceso: co-caster en vivo |
| **MediaMTX** | [`bluenviron/mediamtx`](https://github.com/bluenviron/mediamtx) | 🟢 **MIT** (1.062 B) | **20.766** | 2026-11-24 | Servidor/proxy de un solo binario, cero dependencias | El "ingest y reparte" de un PoC de esports en una tarde |
| **neko** | [`m1k1o/neko`](https://github.com/m1k1o/neko) | 🟢 **Apache-2.0** (11.466 B) | **22.714** | 2026-11-18 | Escritorio/navegador en contenedor por WebRTC, **multi-espectador con control compartido** | Co-watching, demos comerciales jugables y QA remoto con agente y humano **en la misma sesión** |
| **Wolf** | [`games-on-whales/wolf`](https://github.com/games-on-whales/wolf) | 🟢 **MIT** (1.113 B) | **2.322** | 2026-11-19 | 🥇 **Cloud gaming self-hosted**: multi-sesión con GPU en contenedor, protocolo Moonlight. Rama default **`beta`** | La única base permisiva para "jugá la demo en el browser" sin GeForce NOW. Las imágenes van en [`games-on-whales/gow`](https://github.com/games-on-whales/gow) (MIT, 746 ★) |
| **Pixel Streaming Infrastructure** | [`EpicGamesExt/PixelStreamingInfrastructure`](https://github.com/EpicGamesExt/PixelStreamingInfrastructure) | 🟢 **MIT** (1.051 B, texto verbatim de Epic Games) | *no medible* ⚠️ | *no medible* ⚠️ | Señalización + matchmaker + frontend de Pixel Streaming de Unreal | 🥇 Para un cliente con título en Unreal: **la pieza que Globant modifica es la MIT**, mientras el engine queda bajo EULA |
| **Restreamer** | [`datarhei/restreamer`](https://github.com/datarhei/restreamer) | 🟢 **Apache-2.0** | 5.250 | ⚠️ **2026-05-22** (6 meses) | UI completa de restreaming multi-destino | ⚠️ Semiparado. El núcleo [`datarhei/core`](https://github.com/datarhei/core) (Apache-2.0, 283 ★) **sí** vive (2026-11-24): construir sobre el núcleo, no sobre la UI |
| **OpenDota** | [`odota/core`](https://github.com/odota/core) | 🟢 **MIT** | 1.640 | 2026-11-24 | 🥇 **La plataforma de dato de esports open source**: ingesta de replays, API pública, web. El equivalente a "Odoo" de esta capa | Modelos de predicción, resumen automático de partida, detección de momentos — **con el evento estructurado, no con píxeles** |
| **OBS Studio** | [`obsproject/obs-studio`](https://github.com/obsproject/obs-studio) | ⚠️ **GPL-2.0** (18.092 B) | **80.061** | 2026-11-23 | El estándar de facto de captura y composición; ecosistema de plugins enorme | ⚠️ **Se integra por proceso, nunca por enlace** (Receta 56): se maneja desde afuera con [`obs-websocket`](https://github.com/obsproject/obs-websocket) (GPL-2.0, 4.400 ★) y el código del cliente queda del otro lado del socket |
| **Sunshine + Moonlight** | [`LizardByte/Sunshine`](https://github.com/LizardByte/Sunshine) · [`moonlight-stream/moonlight-qt`](https://github.com/moonlight-stream/moonlight-qt) | ⚠️ **GPL-3.0** (35.149 / 35.141 B) | *n/m* ⚠️ / **19.758** | *n/m* ⚠️ / 2026-11-24 | El par host+cliente de streaming de juego self-hosted más usado | ⚠️ GPL-3: sirve como **producto desplegado tal cual** para el cliente; **no** como base de un producto cerrado. Si hay que modificar, **Wolf (MIT) es la base correcta** |
| **selkies** | [`selkies-project/selkies`](https://github.com/selkies-project/selkies) | 🟡 **MPL-2.0** (16.725 B) | 2.637 | 2026-11-24 | Escritorio/app remota WebRTC para Linux, con GPU | 🥇 **La única pieza del lado píxel integrable sin abrir el producto**: el MPL es copyleft **por archivo** ⇒ se agregan archivos nuevos propietarios |

### 🟥 El mapa propietario — lo que el cliente ya tiene o ya evalúa

Ninguno de éstos es open source, y es contra ellos que compite la tabla de arriba.
Se listan porque **la conversación del cliente empieza nombrándolos**:

| Categoría | Jugadores propietarios | Qué les falta (la cuña de Globant) |
|---|---|---|
| Plataforma de transmisión | Twitch · YouTube Gaming · Kick · Trovo | El estudio **no es dueño del VOD ni del dato**; el clip vive en la plataforma y la monetización la fija ella |
| Producción / overlay | Streamlabs · StreamElements · Melon | SaaS; el overlay no se puede cerrar con el pipeline del estudio |
| Clipping y highlights | Medal.tv · Allstar · Overwolf · Opus Clip | 🔴 **La tier donde no hay open source adoptable** ⇒ es la que se construye (Receta 59) |
| Cloud gaming | GeForce NOW · Xbox Cloud · Amazon Luna · Boosteroid · Parsec | Nada self-hosted ni on-prem; **Wolf (MIT) es la respuesta cuando el cliente necesita su propio datacenter o su propia demo** |
| Transporte en vivo | Agora · Dolby.io · Millicast · Daily | Por minuto y por participante; `pion`/`LiveKit` quitan el piso de costo variable |
| Dato de esports | Bayes Esports · GRID · Sportradar | Licencia de dato cerrada; `odota/core` + parsers MIT dan la ruta propia donde el juego lo permite |

### 🔴 La frontera de licencia de esta capa, en una frase operativa

**No se puede armar esta capa sólo con MIT/Apache**, y este pass no finge lo
contrario: **el lado píxel es copyleft sin excepción permisiva** (12 repos
medidos, 0 permisivos). Lo que sí se puede es **elegir cómo se toca**:

1. **Separación por proceso** (Receta 56) — OBS/FFmpeg/Sunshine como **ejecutable
   invocado**, no biblioteca enlazada. El copyleft viaja con un binario que ya es
   copyleft.
2. **MPL en vez de GPL** cuando hay que tocar píxeles desde el propio código:
   `selkies` (MPL-2.0) es copyleft **por archivo**.
3. **Nunca el AGPL**: `OvenMediaEngine` (AGPL-3.0, 34.453 B) dispara la obligación
   **por uso en red** y tiene tres sustitutos permisivos con más ★.
4. **Nunca `--enable-nonfree`** al compilar FFmpeg: el binario resultante **no se
   puede redistribuir** (texto literal del `LICENSE.md`).


## 🆕 Pass 2026-11-25 (cycle 20) — plataformas reales del **camino del dinero**, y el mapa propietario contra el que compiten

Esta capa tiene una asimetría que conviene decir antes de la tabla: **las
plataformas open source de cobro existen y son maduras, pero ninguna es de
juegos**; y **las plataformas de juegos con catálogo y entitlement existen y son
maduras, pero ninguna es open source**. Las recetas de este pass viven
exactamente en esa costura.

### Plataformas open source customizables con AI encima (verificadas este pass)

| Plataforma | Repo | Licencia (bytes) | Qué es, en el camino del dinero | Dónde entra AI/Globant |
|---|---|---|---|---|
| **Nakama** | [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | **Apache-2.0** (11.358 B) | 🥇 El **único** backend de juegos open source con compra y suscripción nativas (Apple JWS + legacy, Google compra y suscripción, Huawei, Facebook Instant, Samsung) **y registro de proveedores enchufables** | Escribir el validador de la tienda nueva como proveedor registrado; el catálogo encima |
| **Kill Bill** | [`killbill/killbill`](https://github.com/killbill/killbill) | **Apache-2.0** (11.357 B) | Facturación y suscripciones, **689 tags** de madurez | Dunning y previsión de churn de suscripción |
| **Hyperswitch** | [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch) | **Apache-2.0** (11.358 B) | **Orquestador de pagos** (Rust): enruta entre PSPs, reintenta, hace fallback | Enrutamiento por tasa de aprobación aprendida por región/BIN |
| **OpenMeter** | [`openmeterio/openmeter`](https://github.com/openmeterio/openmeter) | **Apache-2.0** (11.358 B) | Medición de uso → facturación | Monetizar consumo (créditos de AI generativa in-game) |
| **Medusa** | [`medusajs/medusa`](https://github.com/medusajs/medusa) | **MIT** (1.402 B) | Backend de comercio headless: catálogo, carrito, promociones | **El escaparate que a Nakama le falta** |
| **Saleor** | [`saleor/saleor`](https://github.com/saleor/saleor) | **BSD-3-Clause** (1.562 B) | Comercio GraphQL, multi-moneda, multi-canal | Idem, con GraphQL y multi-moneda de fábrica |
| **TigerBeetle** | [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) | **Apache-2.0** (10.174 B) | Base de datos contable de doble entrada de muy alto volumen | El libro mayor de la moneda virtual |
| **F-Droid server** | [`f-droid/fdroidserver`](https://github.com/f-droid/fdroidserver) | 🔴 **AGPL-3.0** (34.520 B) | 🥇 **Tienda de apps en una caja** para Android (construir, firmar, publicar repo propio) | La pieza que vuelve operable el marketplace propio que DMA/MSCA/CADE legalizaron |
| **butler + wharf** | [`itchio/butler`](https://github.com/itchio/butler) · [`itchio/wharf`](https://github.com/itchio/wharf) | **MIT** (1.104 B ambos) | Publicación y **parcheo diferencial** probados en producción por itch.io | Entregar lo comprado sin re-bajar el build entero |
| **Velopack** | [`velopack/velopack`](https://github.com/velopack/velopack) | **MIT** (1.091 B) | Instalador y auto-updater de escritorio | Actualizar el cliente de PC fuera de tienda |
| **Lago** | [`getlago/lago`](https://github.com/getlago/lago) | 🔴 **AGPL-3.0** (34.523 B) | Facturación y medición | ⚠️ Útil, pero **sólo como servicio separado por red** (ver frontera abajo) |

### 🟥 El mapa propietario — lo que el cliente ya tiene o ya evalúa

Ninguno de estos es open source, y conviene nombrarlos porque son el *status quo*
contra el que se propone:

| Categoría | Players propietarios medidos en la búsqueda |
|---|---|
| **Webshop / D2C para juegos** | Appcharge, Aghanim, Tebex, Xsolla, Coda Payments, Fungies, Neonpay |
| **Backend de juego con catálogo + entitlement** | AccelByte, PlayFab, Metaplay, Pragma |
| **Tienda de plataforma** | Epic *Ecom* (atado a una sola tienda) |

🔴 **El gap, dicho con precisión para que no se exagere:** no es que "no hay open
source de cobro" —hay 11 plataformas verificadas arriba—. Es que **no hay ninguna
pieza open source que sea a la vez de juegos y de escaparate**: catálogo de
ofertas, bundles, precios por región, A/B de oferta. Nakama trae la **compra**; no
trae la **vidriera**. Medusa y Saleor traen la vidriera; no saben nada de un
jugador. **El entregable de Globant en esta capa es el puente entre esas dos, y es
chico** — mucho más chico que lo que el gap parecía antes de medirlo.

### 🔴 La frontera de licencia que hay que respetar en esta capa (y es la primera vez que esta KB la enfrenta en el camino del dinero)

Dos de las piezas más útiles son **copyleft de red**:

- **`getlago/lago` — AGPL-3.0 (34.523 B):** mismo byte-count exacto que Unleash
  después de su relicencia del cycle 19. Se consume **como servicio separado,
  hablado por HTTP**, nunca linkeado en el proceso del backend del juego.
- **`f-droid/fdroidserver` — AGPL-3.0 (34.520 B):** es **infraestructura de
  publicación**, corre del lado del estudio y **no se distribuye a los jugadores
  ni se linkea en el juego**. El juego publicado por un repo F-Droid **no se
  vuelve AGPL**; lo que queda bajo AGPL es el **servidor de repositorio** y
  cualquier modificación que se le haga. Esa distinción es la que decide si la
  Receta 54 es viable para un cliente, y es la razón por la que se escribe acá y
  no en una nota al pie.
- **`Heroic-Games-Launcher` (GPL-3.0) y `ImranR98/Obtainium` (GPL-3.0, 35.149 B
  ambos), `SideStore/SideStore` (AGPL-3.0):** son **clientes de usuario final**.
  Sirven como referencia de implementación y como herramienta, **no como base de
  un entregable cerrado**.

🟢 **Y el dato accionable del canal 8 sobre esta frontera:**
`Heroic-Games-Launcher` es **el único de los 20 repos auditados que exige CLA**
(tiene `CONTRIBUTING.md` con lenguaje de CLA **y**
`.github/workflows/cla.yml`). Contribuir ahí significa firmar una cesión; y un
proyecto con CLA es, por el canal 8, **un proyecto que puede relicenciar mañana**.
`devaccuracy/ledgerforge` es el único con **DCO** (cada contribuyente retiene su
copyright ⇒ no hay relicencia unilateral posible). Los **18 restantes no declaran
régimen alguno** — ni CLA ni DCO — lo que no es neutral: significa que **no hay
rastro de firma** de las contribuciones que ya entraron.

# Verticales de partida — Gaming AI

> Plataformas open source reales, customizables con una capa AI encima.
> Modelo: partir de algo funcional y robusto, añadir agentes encima.
> Última actualización: **2026-11-22 (cycle 19)** (passes previos: 2026-11-22 cycles 18/17/16/15/14/13/12/11/10, 2026-11-21 cycle 9, 2026-11-20, 2026-10-26, 2026-07-02).
>
> **Todas las licencias de esta página se releyeron el 2026-11-20 en dos canales**
> (`gh api search/repositories` para SPDX + `raw.../HEAD/` para el texto). El pass
> de octubre corrigió dos filas y **publicó mal otras cuatro**; esas cuatro se
> corrigen ahora y están marcadas 🔴. El detector que las encontró es el **checksum
> de bytes** del archivo de licencia, documentado en `agents/top.md`.

## 🆕 Capa vertical nueva (2026-11-22, cycle 19): **la consola de live-ops** — y el gap que el cycle 16 declaró queda *reencuadrado*, no cerrado

El cycle 16 escribió en esta página: *"no existe una plataforma de live-ops open
source y permisiva para juegos"*, y dejó anotado que Heroic Labs posiciona
**Satori** (eventos, audiencias, feature flags, experimentos) encima de Nakama sin
que ninguna fuente afirme que sea open source. Ese gap se midió otra vez hoy, con
el vocabulario correcto —*feature flags*, *remote config*, *experiment assignment*,
*recommender*— y el resultado es más útil que un cero:

> **Hay ocho plataformas permisivas, auto-hospedables y vivas para esta capa. Lo
> que no existe es el SDK de engine.** El gap no era la plataforma: era el último
> metro entre el servidor de decisión y el cliente de juego. Eso cambia la
> conversación con el cliente de *"hay que construir la plataforma"* a *"hay que
> escribir dos SDKs delgados sobre un protocolo abierto (OpenFeature)"*.

### La tabla de plataformas de esta vertical

| Plataforma | Licencia (verificada 2026-11-22) | Se despliega | Qué cubre | Veredicto para un estudio |
|---|---|---|---|---|
| [Flagsmith](https://github.com/Flagsmith/flagsmith) (8.533 ★) | **BSD-3-Clause** (1.556 B, sin carve-out) | self-host (Docker/K8s) | flags, *remote config*, segmentos, multi-entorno | ✅ **La recomendación por defecto si lo que se necesita es la consola.** La licencia más limpia de la capa. |
| [GrowthBook](https://github.com/growthbook/growthbook) (8.645 ★) | 🟡 **MIT Expat** + 3 directorios `enterprise/` (317 archivos, **4,55 %** del árbol) | self-host | flags **+ motor de estadística** de experimentos | ✅ Si hace falta decidir con estadística y no sólo encender features. **Excluir los 3 directorios del entregable** y fijarlo por escrito. |
| [flagd](https://github.com/open-feature/flagd) + [OpenFeature](https://github.com/open-feature/spec) (1.029 + 1.299 ★) | **Apache-2.0** | un demonio + un archivo | evaluación de flags, estándar CNCF | ✅ **La opción sin consola y sin vendor.** Lo que se le entrega al cliente es un contrato de API, no un producto. |
| [go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) (2.145 ★) | **MIT** (1.072 B) | binario; estado en S3/Git/HTTP | flags, reglas, *rollout* progresivo | ✅ Para estudios sin equipo de plataforma: no hay base de datos que operar. |
| [Featurevisor](https://github.com/featurevisor/featurevisor) (816 ★) | **MIT** (1.102 B) | artefactos de build (CDN) | flags, experimentos, *remote config* en Git | ✅ Cuando el flag tiene que entrar por PR y quedar en el historial del repo. |
| [Flipt](https://github.com/flipt-io/flipt) (4.953 ★) | ⚠️ **FCL-1.0-MIT** (v2) · **GPL-3.0** (v1) · **MIT** (`sdk/go`) | self-host | flags declarativos, *GitOps* | 🟡 **Usable en servicios profesionales por cláusula expresa**; no empaquetable como producto de Globant. Ver Receta 45. |
| [Unleash](https://github.com/Unleash/unleash) (14.337 ★) | ⛔ **AGPL-3.0** desde v8 (2026-05-26) | self-host | flags, estrategias, *edge* | ⛔ **No recomendable como base de entregable** desde v8. Si ya está instalado en el cliente: v7.6.4 es el último Apache-2.0 y los SDKs siguen permisivos. |
| [gorse](https://github.com/gorse-io/gorse) (9.927 ★) | **Apache-2.0** (11.356 B) | servicio al lado del backend | recomendación (clásica + rankers LLM) | ✅ La pieza de personalización desplegable de la vertical. |

### ⛔ Lo propietario, nombrado a propósito

Para que la comparación sea honesta en una propuesta: **las tres plataformas que
sí traen SDK de engine no son open source.** *Unity Remote Config* con *Game
Overrides* (experimentos por segmento de jugador, con API de runtime para otros
engines), *GameAnalytics* (SDK C++ abierto, plataforma de live-ops cerrada) y
*Joystick* (SDKs Unity y Unreal, licencia no verificada en esta sesión). El
argumento de venta del camino permisivo **no** es que sea más barato: es que el
*dato de decisión* —qué oferta vio cada jugador y a qué precio— se queda en la
infraestructura del cliente, que es exactamente lo que la regulación de 2026 le va
a pedir auditar (ver `intel/market.md`, las cuatro regiones).

### 🟢 Lo que esto le agrega al stack recomendado de esta página

El stack de esta KB era **Godot + Nakama + MCP**. La capa de decisión se enchufa
sin tocar ninguna de las tres:

```
Godot/Unity (cliente)
   │  flag/config por jugador  ← SDK OpenFeature (hay que escribirlo: ver gap)
   ▼
flagd (Apache-2.0)  ──lee──>  archivo de flags en Git  (revisión por PR)
   │
   ├── GrowthBook (MIT core) ─ asignación + estadística del experimento
   └── gorse (Apache-2.0)  ─ recomendación, alimentado por los eventos de Nakama
                                │
Nakama (Apache-2.0) ───────────┘   (el plano de datos del cycle 16 sigue siendo el que vende primero)
```

🔴 **El interruptor que esta vertical hace posible y que ninguna otra capa de esta
KB podía ofrecer:** un flag `offer_personalization_enabled`, derivado de banda
etaria y jurisdicción, que **apaga por defecto** la personalización de ofertas y
precios. Sin esta capa, cumplir el Decreto 12.880/2026 brasileño o las reglas
chinas de precios requiere un parche de cliente y una release; con esta capa es un
cambio de configuración con registro de quién lo cambió y cuándo. Ver **Receta 50**.

### 📉 Gaps de esta vertical, medidos y declarados

- **SDK Unity/Unreal en plataforma permisiva: cero.** (Detallado en
  `repos/foundations.md`.)
- **Mediación de publicidad open source: cero.** La subasta sí
  ([prebid-server](https://github.com/prebid/prebid-server), Apache-2.0); la
  mediación entre redes, no.
- **MMP/atribución open source: uno y dormido** —
  [OpenAttribution](https://github.com/OpenAttribution/open-attribution)
  (Apache-2.0, 86 ★, sin push desde 2025-09-28).
- **Modelo de churn/LTV de juego listo para producción: sigue en cero**, pero la
  base permisiva para construirlo ya está identificada
  ([pymc-marketing](https://github.com/pymc-labs/pymc-marketing), Apache-2.0,
  CLV bayesiano). El cycle 16 decía *"hay que entrenarlo sobre el plano de datos
  del cliente"*; hoy se puede decir **con qué**.

## 🔴 Corrección del cycle 18 (2026-11-22): **"GDevelop es MIT en todo el código" es falso** — embarca un runtime que exige una licencia **paga por usuario**

El cycle 11 agregó GDevelop a esta página (29.166 ★) y publicó, tras resolver el
badge `NOASSERTION` por sonda de cuatro carpetas:

> *"🟢 **MIT en todo el código** — `Core`, `GDJS`, `Extensions`, `newIDE`."*

El **canal 6** (árbol completo, `git ls-tree -r HEAD`) enumera **11 archivos de
licencia**, no 4. La sonda acertó en las cuatro que probó. El problema son las otras
siete.

### Lo que la sonda no podía ver

| Ruta | Bytes | Grant | Consecuencia |
|---|---|---|---|
| `LICENSE.md` (raíz) | **305** | ⚠️ **No es un grant: es un puntero.** *"See the license.md in each folders for the full licenses"* | El archivo que todo el mundo abre primero **no licencia nada** |
| `Core/LICENSE.md` | 1.274 | 🟢 MIT | ✅ |
| `GDJS/LICENSE.md` | 1.296 | 🟢 MIT | ✅ |
| `Extensions/LICENSE.md` | 1.295 | 🟢 MIT | ✅ |
| `newIDE/LICENSE.md` | 1.107 | 🟢 MIT | ✅ |
| 🆕 `GDevelop.js/LICENSE.md` | 1.088 | 🟢 MIT | **5ª carpeta**, no 4 |
| 🆕 `Extensions/DialogueTree/bondage.js/LICENSE.md` | 1.075 | 🟢 MIT | vendorizado, benigno |
| 🆕 `Extensions/Firebase/A_firebasejs/LICENSE.md` | 11.358 | 🟢 Apache-2.0 | vendorizado, benigno |
| 🔴 🆕 `Extensions/Spine/spine-pixi-v7/Spine-Runtimes-License-Agreement.txt` | **1.472** | ⛔ **Spine Runtimes License Agreement** (Esoteric Software LLC, 2024-02-20) | **No es open source** |
| 🆕 `GDJS/Runtime/{Cordova,Electron}/LICENSE.GDevelop.txt` | 139 ×2 | aviso de atribución | hay que embarcarlo |

### La cláusula que cambia el presupuesto, literal

> *"it is permitted to integrate the Spine Runtimes into software or otherwise
> create derivative works of the Spine Runtimes (collectively, "Products"),
> **provided that each user of the Products must obtain their own Spine Editor
> license** and redistribution of the Products in any form must include this license
> and copyright notice."*

⇒ **No es copyleft ni es no comercial: es una licencia que traslada un costo
por-usuario a un tercero.** Un juego hecho con GDevelop que use la extensión Spine
obliga a **cada usuario del producto** a tener su propia licencia de **Spine Editor**
(producto pago de Esoteric Software). Para un juego vendido a jugadores finales eso
es, en la práctica, **inviable**.

### Lo que esto **no** significa

**GDevelop sigue siendo recomendable y sigue siendo MIT.** El riesgo está
**confinado a una extensión** y sólo se materializa si el proyecto **usa animación
Spine**. La fila se mantiene, con la condición explícita.

| Plataforma | ★ | Grant | Condición nueva |
|---|---|---|---|
| [4ian/GDevelop](https://github.com/4ian/GDevelop) | **29.166** | 🟢 **MIT** en `Core`, `GDJS`, `Extensions`, `newIDE`, `GDevelop.js` (**5** carpetas) + Apache-2.0 y MIT vendorizados | 🔴 **Excluir `Extensions/Spine/` del build.** Si el cliente pide animación esqueletal, la alternativa permisiva es [DragonBones](https://github.com/DragonBones/DragonBonesJS) (MIT) o animación por sprite |

### 🆕 El eje de licencia nº 9 de esta KB: **por *feature* activada, no por carpeta ni por rama**

Las Recetas 14 y 20 enumeran **ocho** ejes de partición de un grant (por carpeta,
por rama, por tipo de medio, por versión, por entregable…). GDevelop agrega el
noveno, y es el más difícil de auditar porque **no se ve en el repo, se ve en el
proyecto del cliente**: la licencia efectiva de un engine *no-code* depende de **qué
extensiones activó el diseñador**, y eso ocurre después de que el equipo legal
revisó el repo.

**Gate operativo:** en cualquier engine con sistema de extensiones (GDevelop, Godot
con addons, Unity con packages), la auditoría de licencias se corre **sobre el
manifiesto del proyecto**, no sobre el repo del engine. Es un paso nuevo para las
Recetas 15 y 46.

### 🟢 Reconfirmado por canal 6: `TaloDev/hosting` sigue **sin grant**, ahora con denominador

Esta página y `agents/top.md` publican desde el cycle 8 que
[TaloDev/hosting](https://github.com/TaloDev/hosting) (36 ★) **no tiene licencia**.
El canal 6 lo confirma de la forma más fuerte posible: **el árbol completo son 11
archivos y ninguno es un grant**. Antes era *"la sonda no encontró"*; ahora es
**"no existe"**. El resto del stack de Talo (`backend`, `frontend`, `unity`,
`godot`) es **MIT** verificado en bytes (1.074 B cada uno) ⇒ la Receta 31 se
mantiene **sin** `hosting`, que son ejemplos de despliegue y se reescriben.

### 🟢 Control negativo de esta página

Canal 6 sobre 8 plataformas de esta página: **cero** grants no comerciales, **cero**
copyleft fuerte. [MonoGame](https://github.com/MonoGame/MonoGame) confirma
**Ms-PL** (3.882 B, el valor del checksum del cycle 4);
[ynput/ayon-core](https://github.com/ynput/ayon-core) confirma **Apache-2.0**
(11.357) y el corte cliente/servidor del cycle 17;
[GameTuner/collector](https://github.com/GameTuner/collector) **Apache-2.0**
(⚠️ 0 ★, último push 2024-02-06 — referencia de esquema, no dependencia viva);
[NetEase/pomelo](https://github.com/NetEase/pomelo) **MIT** (1.111) — ⚠️
**archivado** (push 2023-08-10), la cadena viva es *pomelo → nano → pitaya*.

⇒ **Y eso es el límite del canal 6, dicho explícitamente:** el árbol dice qué
licencia tiene un repo, **no si el repo está vivo**. `pomelo` tiene un MIT
impecable y lleva 3 años archivado. La licencia y la vigencia son dos canales
distintos y hay que correr los dos (canal 1 da `archived` y `pushed_at`).


## 🆕 Capa vertical nueva (2026-11-22, cycle 17): **la plataforma de producción del estudio** — y la corrección a un gap que esta página declaró **estructural** tres passes seguidos

### 🔧 Primero la corrección, porque invalida una conclusión publicada

El cycle 14 cerró así, y los cycles 15 y 16 lo dejaron en pie:

> *"📉 Gap declarado: no existe un ERP/CRM vertical para estudios de juego. … el
> equivalente de Odoo en gaming no existe, y el motivo es que el engine ya ocupa ese
> lugar."*

**La búsqueda que produjo ese gap era la del runbook —`open source platform gaming
ERP CRM MIT Apache`— y devolvió Odoo, Dolibarr, EspoCRM y Operately.** Correcta como
ejecución, **inválida como medición**: la categoría existe, no se llama ERP y por eso
ninguna consulta con forma de ERP la podía encontrar. Se llama **production tracking
/ pipeline** y tiene dos plataformas vivas con commits de esta semana:

| Plataforma | Repos | ★ | Licencia **medida** | Último push |
|---|---|---|---|---|
| **AYON** (Ynput, Chequia) | `ayon-backend`, `ayon-frontend` | 40 + 31 | 🔴 **FSL-1.1-ALv2** (3.744 B) | 2026-11-20 / 21 |
| | `ayon-core`, `ayon-launcher`, `ayon-docker`, `ayon-python-api` | 79/55/60/17 | 🟢 **Apache-2.0** (11.357 B) | 2026-11-07 → 21 |
| **Kitsu** (CGWire, Francia) | `cgwire/kitsu` + `cgwire/zou` | 774 + 202 | ⛔ **AGPL-3.0** (34.520 B) | 2026-11-20 |
| *(predecesor)* | `ynput/OpenPype` | 301 | MIT pero **ARCHIVADO** 2024-09-18 | — |

> **Regla T67 — una consulta con forma de categoría no encuentra un objeto con
> nombre de oficio.** Es la simétrica de la T64 de la familia (*"un instrumento con
> forma de problema no encuentra un objeto con forma de categoría"*). El runbook pide
> buscar "ERP/CRM"; una industria que llama a su ERP *"pipeline"* queda invisible a
> esa consulta **para siempre, por más passes que se corran**. Antes de declarar un
> gap estructural: **preguntar cómo lo llama la industria, no cómo lo llama el
> runbook.**

Lo que **sí sobrevive** de la conclusión vieja: no hay un Odoo de gaming —una
plataforma única que abarque finanzas, RRHH y producción—. Lo que **cae**: que no
hubiera nada vertical que adoptar.

### El stack, con la licencia como criterio de selección

```
tracking de producción (tareas, versiones, estados, aprobaciones)
   ├── Kitsu (AGPL-3.0)  → adoptable TAL CUAL, no derivable, no integrable en un producto cerrado
   └── AYON  (grant PARTIDO)
        ├── servidor  ayon-backend + ayon-frontend   → FSL-1.1-ALv2  (uso interno y servicios: SÍ; producto: NO)
        └── cliente   ayon-core / launcher / python-api → Apache-2.0  (acá se escriben los addons)
                ↓ addons propios
        pipeline de assets del cycle 14 (Blender + generadores permisivos)
                ↓ publish
        versionado binario: git-lfs (MIT) o DVC (Apache-2.0)
                ↓
        CI: game-ci (MIT, Unity) · TeamCity+plugin Apache (Unreal) · sccache (Apache)
                ↓
        QA: ramenvr/autopilot (Apache-2.0, Receta 19) · Airtest (Apache-2.0, móvil)
```

### 🔴 La regla que esta vertical impone y las anteriores no: **el grant se parte entre lo que se despliega y lo que se escribe**

En las verticales anteriores de esta página la pregunta era *"¿qué licencia tiene la
plataforma?"*. Acá la plataforma **tiene dos**, y el corte cae exactamente donde
importa:

- **Lo que se despliega** (servidor AYON) es **FSL**: uso interno ✅, servicios
  profesionales a un licenciatario ✅ *(está escrito en el Permitted Purpose nº4)*,
  ofrecerlo como producto gestionado ⛔.
- **Lo que Globant escribe** (addons sobre `ayon-core` / `ayon-python-api`) es
  **Apache-2.0**: el entregable del proyecto queda limpio y es del cliente.

⇒ **En una propuesta esto se dice en una línea:** *"el servidor se despliega bajo su
licencia de origen en la infraestructura del cliente; todo lo que construimos vive
en la capa Apache-2.0 y se entrega sin restricción."* Es defendible ante el área
legal del cliente y es verdad.

⚠️ **Y la fecha que hay que poner en la propuesta:** si el cliente exige grant
permisivo también sobre el servidor, las únicas dos salidas medidas son **congelar
en AYON 1.6.1 (2025-01-09, la última Apache-2.0)** o **esperar al 2027-01-30**, día
en que la 1.7.0 convierte a Apache-2.0 por la cláusula de *Future License*. Ver el
hallazgo nº1 del cycle 17 en `agents/top.md`.

### 📉 Gap declarado (éste sí, medido en su propio vocabulario)

Buscado en el vocabulario de la industria —*production tracking*, *pipeline*,
*asset management*, *build automation*— y **no encontrado**:

- **Ninguna plataforma de producción con grant permisivo completo**: AYON parte el
  grant, Kitsu es AGPL, OpenPype está archivado. *La vertical existe; la vertical
  100% permisiva no.*
- **Ninguna plataforma de producción que entienda un engine**: AYON integra DCCs
  (Blender, Maya, Houdini) y Unreal como DCC; **ninguna de las dos modela builds,
  plataformas de destino, certificación de consola ni tiendas.** Ese pedazo del
  estudio sigue siendo hoja de cálculo.
- **Ninguna alternativa a Perforce** con tracción medible en estudios: `git-lfs`
  (MIT) y `DVC` (Apache-2.0) resuelven el versionado de binarios, no el *file
  locking* sobre assets no fusionables que es el motivo real por el que los estudios
  usan Perforce.

---

## 🆕 Capa vertical nueva (2026-11-22, cycle 16): **el plano de datos del jugador** — la primera vertical de esta página donde la plataforma líder **no se puede desplegar**, y la alternativa viable es un fork

Las verticales anteriores de esta página se eligen: Godot o GDevelop, Nakama o
Colyseus. Ésta se parece más a la de accesibilidad del cycle 15 —se hereda— pero
por un motivo distinto: **cualquier juego con live-ops ya tiene un plano de datos**.
La pregunta nunca es si lo vas a construir; es si el que ya tiene el cliente se
puede sostener, y bajo qué licencia.

### El stack, con la licencia como criterio de selección

| Función | ✅ Elegir | ⛔ No elegir — y por qué |
|---|---|---|
| Ingesta de eventos | [opensnowcat-collector](https://github.com/opensnowcat/opensnowcat-collector) **Apache-2.0**, 81 ★ | `snowplow/stream-collector` — **SLULA: producción prohibida** |
| Enriquecido | [opensnowcat-enrich](https://github.com/opensnowcat/opensnowcat-enrich) **Apache-2.0**, 40 ★ | `snowplow/enrich` — mismo motivo |
| Registro de esquemas | [opensnowcat-iglu-server](https://github.com/opensnowcat/opensnowcat-iglu-server) **Apache-2.0** ⚠️ dormido desde 2024-08 | — |
| Almacén | [ClickHouse](https://github.com/ClickHouse/ClickHouse) **Apache-2.0**, 51.060 ★ | — |
| BI | [Apache Superset](https://github.com/apache/superset) **Apache-2.0**, 75.615 ★ | `metabase` (AGPL + comercial en `enterprise/`), `grafana` (**AGPL-3.0**) |
| Crash / errores | **GlitchTip** (GitLab) **MIT**, protocolo Sentry | `getsentry/sentry` — **FSL-1.1**, Apache-2.0 recién a los 2 años de cada versión |
| Trazas y métricas | [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) **Apache-2.0** | — |
| Observabilidad unificada | [ClickStack](https://github.com/ClickHouse/ClickStack) **MIT** | `openreplay` — carve-out `ee/` propietario |
| Analítica de producto ligera | [go-wind-uba](https://github.com/tx7do/go-wind-uba) **MIT** · [rawbbit](https://github.com/mirlan-irokez/rawbbit) **Apache-2.0** | `countly-server` (**AGPL §7 modificada**), `rybbit` (AGPL-3.0), `posthog` (carve-out `ee/`) |
| Modelo de eventos de juego | [GameTuner](https://github.com/GameTuner/collector) **Apache-2.0** — como **referencia**, no dependencia | — |

### 🔴 La regla que esta vertical impone y las anteriores no: **el carve-out por directorio es la plantilla de la categoría**

Tres vendors distintos, tres directorios con el mismo papel: PostHog `ee/`,
Metabase `enterprise/`, OpenReplay `ee/`. Con tres instancias deja de ser anécdota.

> **Reflejo correcto al evaluar cualquier analítica que se anuncie "open source":**
> listar el árbol buscando `ee/` o `enterprise/` **antes** de leer el `LICENSE`
> raíz. El `LICENSE` raíz de OpenReplay, de hecho, **apunta a `ee/LICENSE`, que da
> 404 en `main` y en `dev`** — el archivo real es `ee/LICENSE.md`. El puntero y el
> destino se verifican por separado.

### 📉 Gap declarado: **no existe una plataforma de live-ops open source y permisiva para juegos**

Buscado y medido en este pass, para que el silencio no se lea como cobertura:

- **Backend de live-ops con economía y eventos**: lo que devuelve la enumeración es
  `CrateBytes` —**archivado desde 2025-01-22** y AGPL-3.0— y una awesome-list de
  terceros que lo sigue recomendando. Nakama sigue siendo la pieza viva, y ya está
  en esta página.
- **Predicción de churn / LTV lista para producción**: **cero**. Los repos que
  devuelve la búsqueda son portfolios y notebooks; el más cercano
  (`ADM1SH/churn-prediction-scaling`) declara en su propio README telemetría
  **sintética** y webhook **mock**, y no tiene archivo de licencia. **No hay un
  modelo de churn de juego open source adoptable: hay que entrenarlo sobre el plano
  de datos del cliente**, que es precisamente por qué el plano de datos se vende
  primero.
- **ERP/CRM vertical de estudios**: sigue sin existir (confirmado otra vez este
  pass; coincide con el gap que el cycle 14 ya declaró).

### 🟢 Por qué esta vertical se vende antes que las otras

Las capas que esta KB fue añadiendo —NPC, assets, voz, accesibilidad— **producen
eventos o consumen datos del jugador**. Ninguna se puede medir, facturar ni
defender ante un regulador sin el plano de datos debajo. Y es la única capa donde
el argumento no es de oportunidad sino de **riesgo ya contraído**: si el cliente
está corriendo `stream-collector` o `enrich` en producción hoy, está fuera de los
términos de su licencia hoy, y la migración a OpenSnowcat es un reemplazo
componente a componente, no una reescritura.

---

## 🆕 Capa vertical nueva (2026-11-22, cycle 15): **el ENGINE como plataforma de accesibilidad** — la primera vertical de esta página que no se elige, se hereda

Todas las verticales anteriores de esta página son plataformas que el cliente
**adopta**: Nakama, Agones, Talo, Odoo-equivalentes del sector. Ésta funciona al
revés: **la plataforma de accesibilidad es el motor que el cliente ya tiene**, y
lo que cambia entre clientes no es el producto elegido sino **la versión instalada**.

| Plataforma | Qué trae de accesibilidad | Licencia del mecanismo | Estado medido | Qué hay que construir encima |
|---|---|---|---|---|
| **Godot ≥ 4.5** | Soporte de **lector de pantalla en nodos `Control`** + *bindings* para exponer cualquier `Node`, vía **AccessKit** | Engine **MIT**; AccessKit **Apache-2.0 OR MIT**, con porciones Chromium **BSD-3-Clause** | 🟡 **Parcial.** En el editor sólo cubre Project Manager, nodos UI estándar e inspector. Verificado funcionando con **Orca** (Linux) y **Narrador de Windows 11** | Etiquetado semántico de la UI del juego; **supresión explícita** de nodos decorativos (hay un caso reportado de un `TextureRect` usado como cursor que el narrador leía en voz alta); captions; equivalencia voz↔texto |
| **Unity** | *Accessibility APIs* propias, con samples oficiales | Engine propietario; samples bajo **Unity Companion License** (⛔ no open source) | 🟡 API oficial disponible; el único plugin **permisivo** de la comunidad ([UAP](https://github.com/mikrima/UnityAccessibilityPlugin), **Apache-2.0**) lleva **3,5 años sin push** | Lo mismo que en Godot, **más** la decisión de si se adopta UAP sabiendo que está estancado o se construye sobre la API oficial sin poder reutilizar el sample |
| **Cualquier engine / nativo** | Nada | — | — | [ethindp/prism](https://github.com/ethindp/prism) (**MPL-2.0**, vivo) como capa de abstracción de TTS y lectores. **No usar** [m1maker/SRAL](https://github.com/m1maker/SRAL) (MIT): **archivado**, y su propio README remite a prism |

### 🔴 Las tres consecuencias que cambian una propuesta

1. **La primera pregunta de descubrimiento es la versión del engine.** Un cliente
   en Godot 4.4 y uno en 4.5 tienen alcances distintos para el mismo entregable.
   Preguntarlo **antes** de estimar, igual que la KB de *enterprise* concluyó que
   hay que preguntar la versión de Camel.
2. **Heredar AccessKit implica una obligación de atribución**, no de copyleft:
   las porciones derivadas de Chromium son **BSD-3-Clause** y su cláusula 2 exige
   reproducir aviso y disclaimer **en la distribución binaria**. Barato de
   cumplir, caro de descubrir en certificación.
3. **La accesibilidad del engine no es un interruptor.** Es una primitiva que
   lee lo que encuentra: sin etiquetado semántico y sin exclusiones explícitas,
   **lee de más** y el resultado es peor que no tener nada.

> 🔴 **GAP de plataforma declarado:** no se pudo medir el comportamiento de la
> accesibilidad de Godot en **exportación web**. Hay una pregunta abierta en el
> foro oficial y **ninguna respuesta**. Si el entregable es WebGL, esto es un
> **riesgo abierto**, no una función asumida.

### ⛔ Las tres sub-verticales de esta capa que **no tienen plataforma que adoptar**

| Sub-vertical | Qué se enumeró | Resultado | Qué se vende en su lugar |
|---|---|---|---|
| **Anti-cheat con ML** | 8 repos | **0 vivos y permisivos**; el mayor archivado en 2021 | Detección conductual de anomalías sobre la telemetría del backend (**Nakama**, Apache-2.0), presentada como **detector estadístico**, no como anti-cheat |
| **Soporte al jugador con LLM** | 5 repos | **0**; todos de 0–1 ★ y ninguno es un agente de soporte | Construcción desde frameworks genéricos (Receta 5), dicho como construcción |
| **Moderación de VOZ** | 1 repo ([vinifborgess/azure-guardian](https://github.com/vinifborgess/azure-guardian), MIT, **0 ★**, envoltorio de un servicio Azure) | **0** | **Transcribir** y reusar la moderación de **texto**, que sí tiene oferta permisiva real (`unitaryai/detoxify`, `guardrails-ai`) ⇒ **el mismo componente que exige el CVAA** |

## 🆕 Capa vertical nueva (2026-11-22, cycle 14): **la fábrica de assets** — la plataforma donde la licencia deja de ser metadato del repo y pasa a ser metadato del **artefacto**

Las capas que esta página ya cubría (engine, backend, orquestación de
servidores, diálogo/voz/moderación) comparten una propiedad: **lo que se entrega
es código**. La fábrica de assets rompe eso — lo que se entrega es **una malla,
una textura, un rig, una pista de audio** que el cliente mete en su juego y
vende. La pregunta deja de ser *"¿puedo usar este repo?"* y pasa a ser
**"¿puedo vender lo que este repo produjo?"**, y la respuesta no está en el
mismo archivo.

### El stack, con las **dos** licencias de cada fila explícitas

| Subsistema | Elección recomendada | Licencia del **código** | Licencia de los **pesos / la salida** | La alternativa grande que se descarta, y por qué |
|---|---|---|---|---|
| **Pipeline completo, local** | [Bingeljell/image-to-3dlab](https://github.com/Bingeljell/image-to-3dlab) *(AssetFurnace, 1.244 ★)* | **Apache-2.0** (11.358 B + `NOTICE`) | el propio proyecto **escribe la licencia de cada asset que genera** | nada equivalente con grant permisivo de punta a punta |
| **Imagen → malla + PBR** | [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) *(13.144 ★)* | **MIT** | **MIT** (el README extiende el grant a los *models*); HDRIs de ejemplo **CC0** | ⛔ [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) (4.519 ★): **sin grant en EU / UK / Corea del Sur**. ⛔ [Stability-AI/stable-fast-3d](https://github.com/Stability-AI/stable-fast-3d): licencia Stability con umbral + **22 meses dormido** |
| ⚠️ **Render / preview del asset** | **hay que escribirlo** | — | — | 🔴 **los tres renderers que trae TRELLIS importan paquetes no comerciales** (`nvdiffrast`, `nvdiffrec`, `diffoctreerast`). Sustituto de extracción de malla: [nv-tlabs/FlexiCubes](https://github.com/nv-tlabs/FlexiCubes), **Apache-2.0** |
| **Orquestación → engine** | [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) *(1.344 ★)* | **Apache-2.0** (11.338 B) | depende del modelo que se enchufe | exporta a **UE5, Unity, Godot 4, Blender y three.js**: es la única fila con salida a engine ya resuelta |
| ⚠️ **Auto-rigging** | **ninguna limpia hoy** | — | — | 🔴 [UniRig](https://github.com/VAST-AI-Research/UniRig): MIT en la raíz, **GPL-3.0** en `src/model/michelangelo/` importado sin condición. ⚠️ [MDM](https://github.com/GuyTevet/motion-diffusion-model): MIT, pero **requiere SMPL** bajado de un Drive sin autenticación |
| **Música y SFX** | [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) *(4.358 ★)* para SFX + [ace-step/ACE-Step](https://github.com/ace-step/ACE-Step) *(5.095 ★)* para música | **Apache-2.0** ambas | 🟢 **MOSS es la única que extiende Apache-2.0 a los pesos por escrito** | ⛔ [audiocraft](https://github.com/facebookresearch/audiocraft) (23.943 ★) y ⛔ [YuE](https://github.com/multimodal-art-projection/YuE) (13.656 ★): código permisivo, **pesos CC BY-NC 4.0** ⇒ el audio generado no se puede vender |
| **App local + MCP** | [HamSanders/soundbox](https://github.com/HamSanders/soundbox) *(239 ★)* | **MIT + addendum** (1.713 B) | **no redistribuye pesos**: los baja con la cuenta de Hugging Face del operador | se lista pese a sus 239 ★ por el **patrón de diseño**, no por tracción: traslada la obligación de licencia al operador, por escrito. 21 herramientas MCP para Claude Code y Cursor |

### 🔴 La regla que esta capa impone y las anteriores no

> **El gate de licencia de un pipeline de assets se corre dos veces: una sobre
> el código y otra sobre el peso.** Están en archivos distintos, con nombres
> distintos (`LICENSE` vs `LICENSE_weights` vs `MODEL_LICENSE`), y **el canal
> que los encuentra es la enumeración**, no la sonda — porque el segundo archivo
> casi nunca se llama `LICENSE`.
>
> Medición de este pass: **3 de 3** proyectos de audio con pesos licenciados
> aparte los tienen en **modo no comercial**. Ninguno lo dice en el badge.

### 📉 Gap declarado: **no existe un ERP/CRM vertical para estudios de juego** — 🔧 **CORREGIDO EN EL CYCLE 17: la categoría existe y se llama *production tracking*; ver la sección del cycle 17 al principio de esta página**

La búsqueda del runbook (`open source platform gaming ERP CRM MIT Apache`,
corrida este pass) devuelve **sólo plataformas horizontales**: Odoo, Dolibarr,
EspoCRM, Operately (Apache-2.0). **Ninguna específica de producción de juegos.**
El antecedente más cercano que devolvió es de cine (TACTIC, usado en el proyecto
Gooseberry de la Blender Foundation), no de juegos.

⇒ Esto **no se arregla inventando una fila.** Lo que esta página sostiene desde
el cycle 9 sigue siendo la lectura correcta: en gaming la "vertical" no es un
ERP, es el **engine + backend + pipeline**, y es ahí donde hay que buscar. El
hallazgo sigue siendo el mismo tres passes después y ya se puede llamar
estructural: **el equivalente de Odoo en gaming no existe, y el motivo es que
el engine ya ocupa ese lugar.**


## 🆕 Capa vertical nueva (2026-11-22, cycle 13): **la plataforma de diálogo, voz y moderación** — la que convierte un LLM en algo que se puede enviar a certificación

Las capas que esta página ya cubría (engine, backend, orquestación de servidores,
pipeline de assets) terminan donde empieza el jugador. **Falta la plataforma de
lo que el jugador lee, escucha, escribe y entiende en su idioma.** No es un
repo: son cuatro subsistemas con una restricción de licencia distinta cada uno.

### El stack, con la licencia como criterio de selección (no como nota al pie)

| Subsistema | Elección recomendada | Licencia (byte-read) | La alternativa grande que se descarta, y por qué |
|------------|----------------------|----------------------|--------------------------------------------------|
| **Autoría de diálogo** | [inkle/ink](https://github.com/inkle/ink) (5.029 ★) o [YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) (2.876 ★) | **MIT** (1.067 / 1.138 B) | ninguna: las dos son MIT en el núcleo. ⚠️ pero **los ports de Yarn Spinner para Godot-GDScript y Unreal son YSPL 1.0**, no MIT. |
| **STT (voz del jugador)** | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) (55.409 ★) en cliente; [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (26.929 ★) en servidor | **MIT** | — |
| **TTS (voz del NPC)** | [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) (15.633 ★) | **MIT** (1.068 B) | `fish-speech` (33.825 ★) por umbral de facturación **del cliente**; `piper` MIT por **archivado**; `piper1-gpl` por **GPL-3.0**; `coqui-ai/TTS` por **27 meses sin commits**. |
| **Moderación** | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) + [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) + `PurpleLlama/LlamaFirewall/` | **Apache-2.0 / MIT** | los **pesos** `Llama-Guard*` (Llama 2/3.2/4 Community): no open source. Se usa el framework, no el modelo de Meta. |
| **Localización** | [i18next](https://github.com/i18next/i18next) (runtime, **MIT**) + [Weblate](https://github.com/WeblateOrg/weblate) (plataforma, **GPL-3.0 desplegada aparte**) | mixta, con el límite del binario como criterio | `LunaTranslator` (14.258 ★, GPL-3.0): ✅ como tool del equipo, ⛔ embebido. |

### 🔴 Por qué esta capa es *vertical* y no *horizontal*: la regulación la toca directo

Las otras capas de esta página (engine, servidores, assets) son indiferentes a la
jurisdicción. **Ésta no.** Lo que el jugador lee, dice y escucha es exactamente
el objeto de los tres instrumentos que vencen o rigen ahora mismo:

- **EU AI Act Art. 50** — transparencia sobre contenido generado por AI, con
  **2-dic-2026** para sistemas ya en mercado: **faltan 10 días**. Afecta al
  diálogo generado y a la voz sintética, no al navmesh.
- **Texas SB 2420 (App Store Accountability Act)** — vigente desde el 1-ene-2026
  y **exigible desde el 4-jun-2026**: la tienda le pasa al desarrollador la
  **categoría de edad del usuario**, y el desarrollador debe **borrarla** después
  de verificar. Afecta a qué chat y qué NPC se le habilita a quién.
- **Roblox** exige desde ene-2026 **verificación de edad para acceder al chat, a
  escala global**. Es el precedente de producto, no sólo el legal.

⇒ **Una plataforma de diálogo/voz/moderación sin un parámetro de edad en runtime
no es incompleta: es no-entregable** en NA y, a partir del 2-dic, en EMEA. Ver
`compose/patterns.md`, Receta 21.

### 🟢 La pieza de plataforma que NO existe, medida

No hay ninguna plataforma vertical open source de **moderación de chat de juego**
—el equivalente a lo que Nakama es para backend o Agones para servidores—.
Búsquedas por `toxicity detection chat moderation` y `content moderation LLM
guardrails`, ordenadas por ★: el máximo es **8 ★**. Lo que hay son **componentes
genéricos de LLM** (detoxify, Guardrails, NeMo, LlamaFirewall) que hay que
ensamblar y a los que hay que agregarles lo específico de juego: jerga,
ofuscación (`l33t`), contexto de partida, voz además de texto, y multi-idioma con
el perfil de LATAM y APAC.

> **Para posicionamiento:** es la única capa de este KB donde el entregable de
> Globant **no compite con un producto open source consolidado**, porque no
> existe. Las otras capas son integración; ésta es construcción sobre primitivas.

---

## 🆕 Movimiento de plataforma (2026-11-22, cycle 12): **Talo no era un repo, era una organización de cinco — y el que faltaba es el que no tiene licencia**

Esta página recomienda Talo desde varios passes con la frase *"MIT completo, sin
tier cerrado"*, listando **un** repo. Enumerada la organización:

| Repo | ★ | Licencia (bytes) | Archivos de licencia (enumerados) | Push | Rol |
|---|---|---|---|---|---|
| [TaloDev/godot](https://github.com/TaloDev/godot) | **251** | 🟢 **MIT** (1.074) | **4** (todos MIT) | 2026-11-16 | 🆕 **Cliente Godot. 2,4× las ★ del backend: es la puerta de entrada real del producto** |
| [TaloDev/backend](https://github.com/TaloDev/backend) | 105 | 🟢 **MIT** (1.074) | 1 | 2026-11-21 | Servidor self-hosteable (el único que esta página listaba) |
| [TaloDev/unity](https://github.com/TaloDev/unity) | 43 | 🟢 **MIT** (1.074) | 2 | 2026-11-16 | 🆕 Cliente Unity |
| [TaloDev/frontend](https://github.com/TaloDev/frontend) | 21 | 🟢 **MIT** (1.074) | 1 | 2026-11-17 | 🆕 Consola de gestión |
| ⛔ [TaloDev/hosting](https://github.com/TaloDev/hosting) | 36 | 🔴 **SIN GRANT** | **0** | 2026-10-14 | 🆕 *"Self-hosting starter pack"* — **el camino de despliegue no está otorgado** |

> 🔴 **La corrección, dicha sin rodeos:** *"MIT completo, sin tier cerrado"* es
> cierto **del producto** y **falso de la organización**. El repo sin licencia
> es precisamente el *starter pack de self-hosting* — es decir, **la razón por
> la que un cliente elige Talo en lugar de un backend gestionado**, y lo primero
> que un equipo clonaría.
>
> ✅ **Mitigación, y es simple:** desplegar `TaloDev/backend` (MIT, cubre el
> servidor) con IaC propia. **No copiar `hosting/`** al repo del cliente.
> Ver `compose/patterns.md`, Receta 31.

**Comparación de la capa, re-medida este pass:**

| Plataforma | Repo | Licencia | ★ | Push | Cuándo elegirla |
|---|---|---|---|---|---|
| **Nakama** | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | 🟢 **Apache-2.0** | **13.763** | 2026-11-18 | Matchmaking, realtime authoritative, chat social a escala. 1.541 forks |
| **Talo** | [TaloDev/backend](https://github.com/TaloDev/backend) + clientes | 🟢 **MIT** | 105 (+251 cliente Godot) | 2026-11-21 | Metadata del jugador: auth, saves, leaderboards, stats, analytics. **Licencia más permisiva, superficie menor** |
| ⛔ **Anthill** | [anthill-platform/anthill](https://github.com/anthill-platform/anthill) | MIT | **4** | **2018-10-05** | 🔴 **Descartada.** Ver abajo |

---

### ⛔ Plataforma evaluada y **descartada** este pass: Anthill — *"actively maintained"* según un blog, **8 años sin un commit** según la medición

Una guía de backends de juego de 2026 presenta `anthill-platform/anthill` como
una alternativa MIT *"actively maintained"* a Nakama. Medido:

| Señal | Valor |
|---|---|
| Licencia | 🟢 MIT (real, 1 archivo enumerado) |
| ★ | **4** |
| Forks | 2 |
| Issues abiertos | 0 |
| `created_at` | 2016-08-12 |
| **`pushed_at`** | 🔴 **2018-10-05** |

> 🔴 **Octavo caso de *recomendación-por-blog vs medición* en esta KB, y el
> patrón vuelve a ser el mismo: la licencia estaba bien y la VITALIDAD era
> falsa.** Un texto que dice *"actively maintained"* es una afirmación sobre el
> presente escrita en un pasado indeterminado. `pushed_at` no es una opinión.
>
> **La sonda que lo caza cuesta una llamada:**
> `gh api -X GET search/repositories -f q='repo:<slug>' --jq '.items[].pushed_at'`

---

### 🆕 Framework de UI de juego: la plataforma cuya licencia depende de **qué estás construyendo**

Capa que esta página no tenía: **UI de juego manejable por agentes**.

| Plataforma | Repo | Licencia | ★ | Veredicto |
|---|---|---|---|---|
| **LGUI** | [LumioGames/LGUI](https://github.com/LumioGames/LGUI) | 🟡 **PolyForm Shield 1.0.0 + Additional Permission** (8.363 B; **8 archivos de licencia**) | 148 | 🟡 **Condicional: verde en un juego de cliente, ROJO dentro de un acelerador reutilizable de Globant** |
| **FairyGUI (el padre, vendorizado adentro)** | [fairygui/FairyGUI-unity](https://github.com/fairygui/FairyGUI-unity) | 🟢 **MIT** | **2.978** | 🟢 **Sin condiciones.** ⚠️ push 2026-02-03 (~9 meses) |
| — su editor | [fairygui/FairyGUI-Editor](https://github.com/fairygui/FairyGUI-Editor) | 🔴 **`NONE`** | 802 | 🔴 **La herramienta que hace usable al framework no tiene grant.** Push 2024-03-11 |

**La cláusula, citada:** *"…as long as the product itself is not a UI framework,
UI toolkit, UI editor **or game development tool**."*

> 🔴 **Eje nuevo para esta página: la licencia segmenta por TIPO DE ENTREGABLE.**
> Esta KB ya tenía licencias que segmentan por uso, por región, por rama, por
> subdirectorio y por variante de modelo. Ésta segmenta por **qué tipo de cosa
> construís** — y es el eje que peor le sienta a una consultora, porque el
> entregable de cuenta (permitido) y el acelerador reutilizable (prohibido) son
> **el mismo código en dos momentos del ciclo de vida**. Ver `compose/patterns.md`,
> Receta 32.

---

### 🆕 La capa de modelo: lo que corre **dentro** del juego, no detrás

| Pieza | Repo / producto | Licencia | Nota |
|---|---|---|---|
| **Qwen3** (SLM on-device) | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | 🟡 badge `NONE`, **enumeración = 0** → 🟢 Apache-2.0 **declarado en el README**, archivos en Hugging Face | **27.758 ★.** NVIDIA publicó soporte de **Qwen3-8B en ACE** para despliegue on-device. ⛔ `huggingface.co` **no resuelve en esta sesión**: el texto de los pesos **no fue verificado** |
| **NVIDIA ACE** | SDK propietario + componentes abiertos | mixta — grants partidos por componente | 🟡 **Títulos embarcados: sólo *Mecha BREAK* corroborado** este pass (Nemotron-4 4B on-device). PUBG e inZOI se degradan a *"Krafton usa AI"*; NARAKA y MIR5 **sin corroborar** |

> 🟢 **Por qué entra en una página de *verticales*:** un SLM on-device no es una
> optimización de costo. Es la **única configuración** del catálogo en la que la
> conversación del jugador **no sale de su equipo** — y por lo tanto la
> obligación estadounidense de topología de datos que esta KB documenta **no
> tiene hecho que regular**. ⚠️ El Art. 50(2) europeo **sí sigue aplicando**: es
> transparencia, no datos.

---

## 🆕 Plataforma vertical nueva (2026-11-22, cycle 11): **GDevelop** — 29.166 ★, badge opaco, grant MIT en las cuatro carpetas

Esta página existe para listar *sistemas reales y funcionales sobre los que se
pone una capa AI encima* — el papel que Odoo juega en ERP o Moodle en educación.
En gaming, el equivalente más cercano que faltaba es el **engine no-code**:
la plataforma donde el cliente ya tiene contenido hecho por gente que no programa.

| Plataforma | Licencia **verificada** | ★ | Push | Por qué entra |
|---|---|---|---|---|
| 🆕 [4ian/GDevelop](https://github.com/4ian/GDevelop) | ⚠️ **CORREGIDO EN EL CYCLE 18 — ver arriba: MIT en 5 carpetas, pero `Extensions/Spine/` NO es open source.** Lo que el cycle 11 publicó: 🟢 *MIT en todo el código* — ver desglose abajo | **29.166** | 2026-11-21 | Engine open source **2D / 3D / multijugador**, *no-code*, multiplataforma. Es la plataforma de esta página con la base de usuarios **menos técnica**, y por eso la de mayor apalancamiento para una capa de agentes: el usuario ya describe lógica en lenguaje casi natural (eventos), que es exactamente la superficie donde un agente aporta |

### 🔴 El badge decía `NOASSERTION`. La lectura byte a byte dice MIT cuatro veces.

El API de GitHub devuelve `license.spdx_id = NOASSERTION` para GDevelop, que en
la regla del cycle 7 es **la ausencia de un veredicto, no un veredicto negativo**,
y obliga a resolver por lectura directa. La resolución:

| Archivo leído | Bytes | Contenido |
|---|---|---|
| `LICENSE.md` (raíz) | **305** | 🔵 **Es un PUNTERO, no un grant.** Dice: *"The Core library, the game engine, the new IDE, and all extensions (respectively Core, GDJS, new IDE and Extensions folders) are under the **MIT license**"* + *"The name, GDevelop, and its logo are the exclusive property of Florian Rival"* |
| `Core/LICENSE.md` | 1.274 | **The MIT License (MIT)** — GDevelop Core (GDCore) |
| `GDJS/LICENSE.md` | 1.296 | **The MIT License (MIT)** — GDevelop JS Platform |
| `newIDE/LICENSE.md` | 1.107 | **The MIT License (MIT)** — GDevelop IDE |
| `Extensions/LICENSE.md` | 1.295 | **The MIT License (MIT)** — GDevelop extensions |

⇒ **Tercer caso medido de `NOASSERTION` que resuelve a PERMISIVO** (tras los 4 del
cycle 7 y los de o3de/love). La causa no es ambigüedad legal: es que el detector
automático de GitHub **no sabe leer un archivo raíz de 305 bytes que delega en
cuatro subcarpetas**.

⚠️ **El límite real, y no es la licencia del código:** *"The name, GDevelop, and
its logo are the exclusive property of Florian Rival"*. El MIT cubre **el código**;
**la marca no**. Un entregable que forkee GDevelop para un cliente **puede
redistribuir el software y no puede llamarlo GDevelop** ni usar su logo. Es el
mismo patrón de reserva de marca que la mayoría de los proyectos grandes, y es la
única cláusula de esta ficha que hay que poner por escrito en una propuesta.

### 🆕 La capa de servidor de juego que esta página tampoco tenía

`repos/foundations.md` (cycle 11) incorpora **cinco frameworks de game server**
permisivos que la KB no listaba —
[skynet](https://github.com/cloudwu/skynet) (MIT, 14.199 ★),
[pitaya](https://github.com/topfreegames/pitaya) (MIT, 2.847 ★, SDKs Unity/iOS/Android),
[nano](https://github.com/lonng/nano) (MIT, 3.228 ★),
[zfoo](https://github.com/zfoo-project/zfoo) (Apache-2.0, 2.005 ★, JVM) y
[pinus](https://github.com/node-pinus/pinus) (MIT, 1.933 ★, Node/TS).

**Dónde encajan en esta página, que es lo que decide si sirven:** no compiten con
Nakama ni con Talo. Nakama es un **backend terminado** (auth, leaderboards, chat,
storage) que se extiende; estos cinco son **frameworks**, es decir, el cliente
**escribe la lógica** y gana control del protocolo y del sharding a cambio de
trabajo. Regla práctica para elegir en una propuesta:

| Si el cliente... | Va a | Por qué |
|---|---|---|
| Quiere features de backend ya hechas y una capa AI encima | **Nakama** / **Talo** | Lo que se customiza es la extensión (Lua/TS/Go), no el servidor |
| Ya tiene un protocolo propio y un servidor que no escala | **skynet** / **pitaya** / **zfoo** | Framework, no producto: se adapta al protocolo existente |
| Necesita escalar *instancias de partida* en Kubernetes | **Agones** | Es ortogonal a los cinco: orquesta procesos, no define lógica |
| Es un juego web / asíncrono | **Colyseus** / **pinus** / **Supabase** | Node/TS de punta a punta |

⛔ **Y el descarte explícito:** [NetEase/pomelo](https://github.com/NetEase/pomelo),
**11.855 ★, MIT, ARCHIVADO desde 2023-08-10**. Es el primer resultado por
estrellas de toda la categoría. **No se propone.** Su continuación viva es
`node-pinus/pinus`.

---

## 🆕 Movimientos de plataforma (2026-11-22, cycle 10): **Agones pasó a gobernanza CNCF, y el clúster de herramientas de Godot se fragmentó en siete**

### 🟢 `agones-dev/agones` → **gobernanza CNCF desde marzo de 2026**

| Campo | Valor (medido este pass) |
|---|---|
| Repo | [agones-dev/agones](https://github.com/agones-dev/agones) |
| Licencia | **Apache-2.0** |
| ★ / último push | **7.107** / 2026-11-20 |
| Gobernanza | 🆕 **CNCF, desde marzo de 2026** (creado por Google y Ubisoft) |
| Qué es | Orquestación de **servidores de juego dedicados sobre Kubernetes**. Infraestructura, **no** un backend: matchmaking, identidad, economía y datos van por fuera |

**Por qué el cambio de gobernanza importa comercialmente y no es trivia.** En
una conversación de arquitectura con un cliente grande, *"proyecto de una
empresa"* y *"proyecto de la CNCF"* se evalúan con criterios distintos: el
segundo trae un modelo de gobernanza público, política de releases y una
expectativa de continuidad que no depende de la hoja de ruta de un proveedor.
**Es el mismo argumento que sostiene a Kubernetes en esa sala**, y ahora aplica
a la capa de servidores de juego.

### 🟢 Backends open source — estado re-verificado este pass

| Plataforma | Repo | Licencia | ★ | Último push | Capa |
|---|---|---|---|---|---|
| **Nakama** | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | **Apache-2.0** | **13.763** | 2026-11-18 | Backend completo: multiplayer, matchmaking, leaderboards, chat, social |
| **Agones** | [agones-dev/agones](https://github.com/agones-dev/agones) | **Apache-2.0** | 7.107 | 2026-11-20 | Orquestación de servidores sobre K8s |
| **Open Match** | [googleforgames/open-match](https://github.com/googleforgames/open-match) | **Apache-2.0** | 3.427 | ⚠️ 2026-07-12 | Matchmaking; se usa **junto con** Agones. **4 meses sin push** — el único de los cuatro que no está activo |
| **Talo** | [TaloDev/backend](https://github.com/TaloDev/backend) | **MIT** | 105 | 2026-11-21 | Backend indie: players, cloud saves, analytics, leaderboards |

⚠️ **Dato con fuentes en conflicto, se declara sin resolver:** las releases de
Nakama. Una comparativa fecha **v3.41.0 el 18-sep-2026**; la página de
desarrollador de Nakama lista **v3.41.0 el 5-oct-2026** y **v3.42.0 el
3-nov-2026**. **Ninguna pudo verificarse contra el repo en esta sesión** (el
canal `releases` de la API de GitHub no está habilitado acá). Si la versión
importa para un diseño, hay que mirarla en el repo, no en esta tabla.

⚠️ **Y lo que las páginas de vendor no dicen:** Heroic Labs posiciona **Hiro**
(metagame) y **Satori** (LiveOps: eventos, audiencias, feature flags,
experimentos) encima de Nakama. **Ninguna de las fuentes consultadas afirma que
Hiro o Satori sean open source.** El Apache-2.0 verificado cubre el **servidor
Nakama y sus librerías cliente**. Para un cliente que compra "LiveOps open
source", la frontera cae exactamente ahí, y conviene decirlo antes de la firma.

### 🟡 Herramientas de engine como vertical: **el clúster de Godot se fragmentó en siete, y el líder lleva 7 meses sin un commit**

Para una práctica que elige stack, esto es una decisión de plataforma, no de
librería:

| Repo | ★ | Licencia (byte-read) | Último push | Veredicto |
|---|---|---|---|---|
| [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) | **6.732** | MIT | 2026-04-16 | ⛔ **muerto** (7 meses) |
| [youichi-uda/godot-mcp-pro](https://github.com/youichi-uda/godot-mcp-pro) | 649 | ⛔ MIT **sólo del plugin**; servidor **de pago** | 2026-09-24 | ⛔ open-core |
| [tugcantopaloglu/godot-mcp](https://github.com/tugcantopaloglu/godot-mcp) | 521 | ✅ MIT | 2026-10-09 | 🟢 viable (157 tools) |
| [tomyud1/godot-mcp](https://github.com/tomyud1/godot-mcp) | 454 | ✅ MIT | 2026-10-17 | 🟢 viable |
| [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP) | 376 | ✅ **Apache-2.0** | **2026-11-21** | 🟢 **el más activo** + grant de patentes |
| [HaD0Yun/Doyunha-Gopeak](https://github.com/HaD0Yun/Doyunha-Gopeak) | 274 | ✅ MIT | 2026-11-13 | 🟢 viable (95+ tools) |
| [satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) | 188 | ✅ MIT | 2026-11-16 | 🟢 **playtesting determinista** (Receta 24) |

**Seis de los siete nacieron entre dic-2025 y jun-2026.** Es un mercado abierto
hace once meses, sin consolidar, donde **el único que superó las 700 ★ es el que
dejó de publicar**. Para una práctica eso significa: **no casarse todavía**, y
elegir por `pushed_at` + licencia, no por estrellas.

> Contraste útil: en **Unity** el clúster sí consolidó —
> [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) (**MIT, 16.104 ★,
> push 2026-11-17**) está un orden de magnitud por encima del segundo. **Mismo
> problema, dos engines, dos estructuras de mercado opuestas**, y eso cambia qué
> se le recomienda a un cliente según con qué engine llegue.

---
## 🆕 Plataforma vertical nueva (2026-11-21, cycle 9): **Roblox** — la plataforma de desarrollo que esta página no tenía

Esta KB mencionaba Roblox de pasada (seguridad infantil, coalición con la Attorney
General Alliance en NA) pero **nunca como plataforma sobre la cual construir**. Es una
omisión grande: Roblox es, por volumen de creadores, la plataforma de desarrollo de
juegos más usada del mundo, y su lenguaje (Luau) y su editor (Roblox Studio) son un
vertical en sí mismos.

| Pieza | Licencia (byte-read) | Repo | Qué aporta |
|---|---|---|---|
| **roblox-brain** | **MIT** (`LICENSE`, 1.069 B) | [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) | Librería de skills con el conocimiento de **Roblox Studio** que a un agente de código le falta: APIs, convenciones y patrones del editor. 199 ★, 20 forks, push 2026-10-15. |

**Cómo encaja en un engagement:** Roblox **no** es open source y su plataforma no se
self-hostea — es el caso opuesto a Godot. Lo que es open source y permisivo es **la
capa de conocimiento que vuelve productivo a un agente adentro de Roblox Studio**. El
patrón de entrega cambia en consecuencia:

- ✅ **Sirve para:** estudios que ya publican en Roblox y quieren acelerar con agentes;
  marcas que buscan presencia en la plataforma; prototipado social rápido.
- ⛔ **No sirve para:** cualquier cliente que necesite portabilidad del runtime, control
  del backend o publicar fuera de Roblox. Ahí la respuesta sigue siendo **Godot + Nakama**.
- ⚠️ **Dependencia de plataforma:** todo lo construido vive bajo los términos de Roblox,
  no bajo MIT. **Lo MIT es el pack de skills, no el juego.** Es exactamente la ruta de
  contaminación inversa a la del cycle 6 (donde el copyleft entraba por el pack de
  skills): acá el pack es permisivo y **la plataforma es la que impone condiciones**.

---

## ⛔ Plataforma evaluada y **descartada** este pass: SpacetimeDB

| Plataforma | Licencia real | Repo | Por qué se descarta |
|---|---|---|---|
| **SpacetimeDB** (Clockwork Labs) | **BSL 1.1** (`LICENSE.txt`, 42.562 B) — **no open source**; Change Date **2031-11-20** → AGPL-3.0 c/ excepción de linking | [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) | 25.570 ★ y push de hoy, así que está **vivo y es serio**: base relacional con la lógica del servidor adentro (módulos Rust/C# a WASM), el modelo de BitCraft. Pero el Additional Use Grant permite **una sola instancia en producción** y prohíbe ofrecer un *Database Service*. Un multijugador comercial sale del grant **al escalar**, es decir, cuando el proyecto va bien. |

⚠️ **Advertencia de venta:** si el cliente llega con un comparativo de blog tipo
*"SpacetimeDB vs PlayFab vs Nakama 2026"*, llega con una tabla que **no tiene columna
de licencia**. Mostrarle el `Additional Use Grant` leído —no la insignia de GitHub,
que dice `NOASSERTION`— es la forma más rápida de reencuadrar la conversación hacia
Nakama (Apache-2.0) o Talo (MIT).

---

## 🆕 Pipeline de assets con control de gasto — la capa que faltaba en el stack recomendado

El stack de esta página (Godot + Nakama + MCP) cubre engine, backend y tooling, pero
**no decía nada sobre cuánto cuesta generar los assets**, que en un proyecto con IA
generativa es una línea de costo real y variable.

| Pieza | Licencia (byte-read) | Repo | Qué aporta |
|---|---|---|---|
| **Scenario Skills** | **MIT** (`LICENSE`, 1.070 B) | [scenario-labs/skills](https://github.com/scenario-labs/skills) | Skills que generan imagen, video, audio y **3D** desde cualquier agente, **eligen el modelo adecuado por tarea**, **cotizan el costo antes de gastar** y mantienen consistencia de personaje entre generaciones. 3.961 ★, 350 forks, push 2026-11-21. |

Las dos propiedades que lo hacen entregable a un cliente: **cotizar antes de ejecutar**
(convierte un costo variable opaco en una estimación previa) y **consistencia de
personaje** (el defecto que más retrabajo genera en arte generado). Se enchufa encima
del stack existente sin reemplazar nada.

## 🆕 🔴 Frontera declarada (2026-11-21, cycle 8): esta página es de **VIDEOJUEGOS**; *"gaming"* en inglés también significa **casino**

**Hallazgo de ingesta que afecta a esta página más que a ninguna otra**, porque
es la que lista plataformas por vertical. Las búsquedas de adopción y regulación
de este pass devolvieron, **primero y en las cuatro regiones**, el informe
**"The State of AI in Gaming 2026"** (UNLV International Gaming Institute +
KPMG): *AI Maturity Index* **≤ 45/100**, gobernanza rezagada, y **divergencia
medida regulador-industria** sobre la gravedad del daño al jugador.

🔴 **Es del rubro apuestas/casino.** En inglés regulatorio y de mercado,
*"gaming"* = **juego de azar**. Las plataformas de este archivo —Luanti, Godot,
Nakama, Colyseus, Agones, los paneles de game server— son de **videojuegos**, y
**ninguna cifra de iGaming se mezcla con ellas**.

**Por qué se escribe como frontera y no se borra el hallazgo:** iGaming es un
vertical **real, grande y adyacente**, con fuerza en **NA** (UNLV, reguladores
estatales) y en **LATAM** (Brasil abrió mercado licenciado el **1-ene-2025**; la
**SPA** consultó por su agenda regulatoria **2026-2027**; México con reforma
federal pendiente). Globant puede atenderlo — **pero con otros compradores, otro
marco regulatorio y otra lista de plataformas que esta página no releva.**

⇒ **Regla de uso de este archivo:** si el cliente es de **azar/apuestas**,
**ninguna fila de abajo aplica tal cual** y hace falta un relevamiento propio del
vertical. Si es de **videojuegos**, **ninguna cifra del informe UNLV/KPMG
aplica**. **La confusión es cara en las dos direcciones**, y es fácil porque el
informe del vertical ajeno es bueno: cuantitativo, reciente e institucional.

🔵 **Nota de método para la flota:** clasificar la fuente en `videojuegos` o
`azar/iGaming` **antes** de citar la cifra, y declararlo en la misma línea. Es la
Receta 14 (ejes de alcance de un grant) aplicada al **alcance de un número**.

## Stack recomendado: Godot + Nakama + MCP

La combinación más potente disponible en open source hoy para juegos online, con
la capa MCP que no existía en el pass anterior:

```
Godot (MIT) — motor del juego
    + LimboAI (MIT) / Beehave (MIT)      — behavior trees de NPC
    + godot_rl_agents (MIT)              — entrenamiento RL / QA bots
    + godot-ai (MIT, 3.627★)             — MCP server: 46 tools, 120+ ops
    ↕ nakama-godot SDK (Apache-2.0)
Nakama (Apache-2.0, 13.757★) — backend multiplayer
    + hooks Go/TypeScript/Lua            — lógica server-side con AI
    + Open Match (Apache-2.0)            — matchmaking enchufable
    + PostHog (MIT Expat + carve-out ee/) — analytics de jugador  🔴 ver nota
    + Pterodactyl (MIT)                  — panel de ops (bare-metal/Docker)
    + Agones (Apache-2.0, 7.106★)        — 🆕 ops sobre Kubernetes
```

🔴 **Corrección sobre el diagrama: PostHog no es "MIT" a secas.** Su `LICENSE`
(1563 B) dice *"All content that resides under the `ee/` directory … is licensed
under the license defined in `ee/LICENSE`"* (PostHog Enterprise License, 2176 B);
el resto es MIT Expat. El self-host del core sigue siendo viable y la receta no
cambia, pero **la entrada de inventario sí**, y es el mismo patrón literal que
Onyx en la KB de enterprise. Si el cliente exige "todo MIT" por política, hay que
decir que PostHog es *mixto, ver archivo*, no MIT.

🆕 **La capa de ops estaba incompleta.** `Pterodactyl` es un panel para servidores
en bare-metal/Docker. Para capacidad elástica, lo que el mercado usa es
**[agones-dev/agones](https://github.com/agones-dev/agones)** (Apache-2.0,
7.106★): `Fleet`, `GameServer` y `FleetAutoscaler` como CRDs de Kubernetes.
**Faltaba desde el primer pass de esta KB.** ⚠️ Y su slug cambió: el
`googleforgames/agones` de toda la documentación **ya no es el canónico**.

**Alternativa más permisiva y más chica:** reemplazar Nakama por **Talo**
(`TaloDev/backend`, MIT). Trae auth, stats, leaderboards, saves, event tracking,
exports CSV, canales realtime, live config, presencia y relaciones de jugador, con
integraciones a Steamworks / Google Play Games / Apple Game Center y paquetes
cliente de Godot y Unity. MIT completo, sin tier cerrado.

---

## Plataformas base completas

| Plataforma | Licencia (verificada 2026-10-26) | URL | Stack | Caso de uso |
|------------|----------------------------------|-----|-------|-------------|
| **Godot Engine** | MIT (`LICENSE.txt`, 1149 B) | [godotengine/godot](https://github.com/godotengine/godot) | C++/GDScript/C# | Engine 2D/3D completo. El ecosistema AI open source más rico: LimboAI, Beehave, godot_rl_agents, godot-ai, godot-mcp. |
| **Open 3D Engine** | 🔴 **Apache-2.0 *o* MIT a elección** (`LICENSE.txt`, 1475 B — es un **puntero**, no el texto de Apache) | [o3de/o3de](https://github.com/o3de/o3de) | C++ | Engine AAA, sponsors AWS/Intel. **Más permisivo de lo que decíamos** (el cliente puede elegir MIT), **pero el propio `LICENSE.txt` advierte componentes copyleft, incluido Qt bajo LGPL-3.0**: "sin royalties" ≠ "sin obligaciones". Distribuir el **editor** modificado exige resolver Qt; distribuir sólo el **runtime**, normalmente no. ⚠️ rama default `development`. 9.894★ |
| **Nakama** | Apache-2.0 (`LICENSE`, 11358 B) | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | Go + SDKs | Backend de juego completo: matchmaking, leaderboards, chat, social. 13.763★. Heroic Cloud managed desde ~$600/mes. 🆕 **Límite del open core, verificado 2026-11-21:** el **servidor** es Apache-2.0, pero **Satori (live-ops) y el clustering enterprise son productos cerrados**. ⇒ un stack de live-ops **completamente abierto no existe en gaming**: hay que construir la capa de experimentación/segmentación o aceptar un componente propietario. Decirlo en la propuesta, no al descubrirlo en la integración. |
| 🆕 **Talo** | MIT (`LICENSE`, 1074 B) | [TaloDev/backend](https://github.com/TaloDev/backend) | Node/TS + Docker | Backend self-hostable MIT con imágenes Docker públicas de front y back. La opción cuando el cliente no acepta Apache-2.0 ni un tier managed. |
| **Colyseus** | MIT (`LICENSE`, 1075 B) | [colyseus/colyseus](https://github.com/colyseus/colyseus) | Node.js/TypeScript | Servidor multiplayer web. Browser games y webapps. |
| **MonoGame** | 🔴 **Ms-PL** (`LICENSE.txt`, 3882 B) — **no MIT** | [MonoGame/MonoGame](https://github.com/MonoGame/MonoGame) | C# | Framework C# cross-platform para equipos .NET. **Corrección de este pass.** Ms-PL §3(D): cualquier porción distribuida **en código fuente sólo puede ir bajo Ms-PL** — un entregable de fuente a cliente **no se puede relicenciar** a MIT/Apache. Para un juego compilado es indistinto. ⚠️ rama default `develop`. 14.663★ |
| **Stride** | MIT (`LICENSE.md`, 1304 B) | [stride3d/stride](https://github.com/stride3d/stride) | C# | Engine .NET maduro, alternativa a Unity. |
| **Supabase** | Apache-2.0 (`LICENSE`, 11338 B) | [supabase/supabase](https://github.com/supabase/supabase) | PostgreSQL + APIs | BaaS para juegos asíncronos: profiles, inventarios, leaderboards, UGC. `pgvector` para RAG sin servicio externo. 115.201★ |
| 🟢 **Elements** (Namazu) | **MPL-2.0** (`LICENSE.txt`, 16726 B) — **no AGPL-3.0** | [NamazuStudios/elements](https://github.com/NamazuStudios/elements) | Java + REST/WebSockets | **Re-admitido este pass: estaba descartado por error.** Backend self-hosted con OAuth2/OIDC y Custom Elements. MPL-2.0 es copyleft **por archivo**: hostearlo **no** obliga a liberar tu código, sólo las modificaciones a archivos MPL. **Muy chico (22★)**: opción a considerar si el cliente rechaza Apache-2.0 y Talo le queda corto, nunca default frente a Nakama. |
| **Pterodactyl** | MIT (`LICENSE.md`, 1137 B — verificado leyendo; el API dice `NOASSERTION` porque el texto va dentro de un *code fence* de Markdown) | [pterodactyl/panel](https://github.com/pterodactyl/panel) | PHP/Laravel + Docker | Panel de game servers más usado. Deploy, consola, recursos, usuarios por servidor. Bare-metal/Docker. ⚠️ rama default `1.0-develop`. 9.533★ |
| 🆕 **Agones** | **Apache-2.0** — 🆕 **+ grpc-gateway vendorizado** (`proto/grpc-gateway/LICENSE.txt` y `sdks/rust/proto/grpc-gateway/LICENSE.txt`, enumerados 2026-11-21 cycle 6: hay que propagar el aviso) | [agones-dev/agones](https://github.com/agones-dev/agones) | Go + Kubernetes CRDs | **La pieza que faltaba.** Orquestación y autoescalado de game servers dedicados sobre K8s (`Fleet`/`GameServer`/`FleetAutoscaler`). Complementa a Pterodactyl, no lo reemplaza: panel para operar hosts, Agones para capacidad elástica. 🔴 renombrado desde `googleforgames/agones`. 7.106★ |
| 🆕 🟢 **Bevy** | 🟢 **MIT *o* Apache-2.0 a elección** (`LICENSE-MIT` 1036 B / `LICENSE-APACHE` 10173 B; el doble grant está replicado en **cada crate** — 164 archivos de licencia enumerados) | [bevyengine/bevy](https://github.com/bevyengine/bevy) | Rust (ECS) | 🔴 **Faltaba desde el pass 1 y es 49.914★.** Engine 2D/3D data-driven. **La respuesta a "¿qué uso si el cliente exige MIT y el Qt/LGPL del editor de O3DE lo bloquea?"** — pregunta que esta KB no podía contestar hasta hoy. Releases 0.19 (19-jun-2026) y 0.20 (8-oct-2026: rendering Solari, escenas BSN). ⚠️ **Rust**: la restricción real es el equipo del cliente, no la licencia. |
| 🆕 **Phaser** | MIT (`LICENSE.md`, 1100 B) | [phaserjs/phaser](https://github.com/phaserjs/phaser) | TypeScript/JS (WebGL) | 40.756★. Engine 2D web: **el camino más corto a un jugable sin instalación**, ideal para pilotos y demos de cliente. Es además el target que usa `OpenGame` para generar juegos. |
| 🆕 **libGDX** | Apache-2.0 (`LICENSE`, 10174 B — sin apéndice) | [libgdx/libgdx](https://github.com/libgdx/libgdx) | Java/JVM | 25.553★. Desktop + Android + iOS + web desde una base Java. **La opción para un cliente que ya es una casa JVM** y va a mantener el código él mismo. |
| 🆕 **Flame** | MIT (`LICENSE`, 1067 B) | [flame-engine/flame](https://github.com/flame-engine/flame) | Dart/Flutter | 10.821★. **Gamificar dentro de una app Flutter existente** sin incrustar un engine ajeno. Commit de hoy. |
| 🆕 **Cocos Creator** | MIT (`LICENSE.md`, 1164 B) — badge `NOASSERTION` | [cocos/cocos-engine](https://github.com/cocos/cocos-engine) | TypeScript/C++ | 9.941★. Muy fuerte en **mobile de APAC**, China en particular. 🔵 **Se elige por región y por talento disponible**, no por estrellas. |
| 🆕 **raylib** | Zlib (`LICENSE`, 877 B) | [raysan5/raylib](https://github.com/raysan5/raylib) | C | 35.758★. Sin dependencias, muy simple. **Zlib no exige aviso de atribución en el binario** ⇒ la licencia más limpia del inventario para entregables embebidos. Commit de hoy. |
| 🆕 **Panda3D** | BSD-3-Clause (`LICENSE`, 1569 B) — badge `NOASSERTION` | [panda3d/panda3d](https://github.com/panda3d/panda3d) | C++ con API Python | 5.280★. Origen Disney/CMU. **La opción Python**: equipos de ML/data science que no quieren salir de Python para construir el entorno. |

### 🔴 Plataformas evaluadas y descartadas, con motivo

| Plataforma | Problema verificado |
|------------|--------------------|
| 🟢 ~~`namazustudios/elements`~~ | **FILA RETIRADA DE ESTA TABLA — el descarte era incorrecto.** Decía "AGPL-3.0 (`LICENSE.txt`, 16726 B), copyleft de red, fuera de la ruta permisiva". El archivo, con **esos mismos 16726 B**, dice *"Mozilla Public License Version 2.0"*. **AGPL-3.0 son ~34.500 B** — y este mismo KB anotaba 34523 B para la AGPL de Grafana, así que **el dato que refutaba la etiqueta ya estaba escrito al lado**. Movido a la tabla de plataformas base. Nuevo slug: `NamazuStudios/elements`. |
| 🆕 **Open Game Backend** (`rivet-gg/opengb`) | 🔴 **No se agrega a la tabla de arriba porque dejó de existir como producto de gaming** (verificado 2026-11-21 cycle 6). Figura en la prensa de backends como la alternativa Apache-2.0 a Nakama. Es una **cadena de renames de 3 saltos**, cada eslabón invisible para el API y servido por `raw`: su README dice *"Moved to `rivet-gg/toolchain`"* → ese repo está **archivado** y apunta a `rivet-gg/rivet` → ése es el redirect de **organización** (`rivet-gg` → `rivet-dev`) y el canónico es [rivet-dev/rivet](https://github.com/rivet-dev/rivet) (6.970★, Apache-2.0, `LICENSE` 11350 B, commit del 2026-11-21). **Y lo que hay al llegar ya no es un backend de juego:** es *"the orchestrator for agentic workloads"*, con hermanos [agentos](https://github.com/rivet-dev/agentos) (4.912★, sandboxes WASM) y [agents](https://github.com/rivet-dev/agents) (1.652★). ⇒ **la alternativa Apache-2.0 a Nakama en orquestación sigue siendo Agones.** Ver `intel/trends.md` nº 18. |
| 🆕 🔴 **Defold** ([defold/defold](https://github.com/defold/defold)) | 🔴 **No es open source, y la restricción apunta a Globant.** Badge `NOASSERTION`; el byte-read da `Defold License 1.0` (`LICENSE.txt`, 9977 B) = **Apache-2.0 verbatim** + la cláusula **4(a): *"You do not sell or otherwise commercialise the Work or Derivative Works as a Game Engine Product"***, donde *Game Engine Product* se define como software de desarrollo de videojuegos **incluida la herramienta de autoría**. Es una **restricción de campo de uso** ⇒ falla el punto 6 de la OSD. 🟢 **Matiz que hay que decir bien:** hacer **un juego** con Defold está dentro del grant (el engine es excelente y tiene commit de hoy, 6.476★); lo que queda fuera es **vender un pipeline de autoría asistido por AI** — exactamente las Recetas 6 y 11. **Única licencia del inventario cuyo límite es el modelo de negocio de la consultora, no el del cliente.** |
| [pelican-dev/panel](https://github.com/pelican-dev/panel) | 🔴 **Agravado: el repo ya no existe.** En octubre era "vivo pero sin archivo de licencia"; hoy `repo:` → `NOT_FOUND` y `raw` → 404. Usar `pterodactyl/panel`. |
| [grafana/grafana](https://github.com/grafana/grafana) | 🔴 **AGPL-3.0** (`LICENSE`, 34523 B), **no Apache-2.0** como publicaba este KB. Sigue siendo utilizable, pero como servicio expuesto a terceros arrastra obligaciones. Alternativas: Apache Superset (Apache-2.0), Metabase (AGPL-3.0 core + comercial). |

---

## Juegos open source para fork + AI

⚠️ **En gaming, un solo `LICENSE` casi nunca cubre código *y* assets.** Las filas
de abajo tienen grants distintos por capa, verificados leyendo la cabecera de cada
archivo. Forkear el repo y quedarse con los assets es el error caro.

🆕 **2026-11-21 (cycle 6) — y la advertencia de arriba no era sólo para juegos
completos: aplica a los *plugins* que esta página recomienda.** Enumerando los
archivos de licencia (canal nuevo: `gh api search/code -f q='repo:<slug>
filename:LICENSE'`), **[limbonaut/limboai](https://github.com/limbonaut/limboai)
—el plugin de behavior trees que la ruta recomendada de abajo usa— tiene TRES
grants, no uno**: `LICENSE.md` (1103 B, **MIT**, el código),
`LOGO_LICENSE.md` (212 B, **CC BY 4.0**) y `demo/LICENSE_ASSETS.md` (280 B,
**CC BY 4.0**, los PNG/SVG de `assets/`). Esta KB lo publicaba como "MIT" plano.
⇒ **el código se puede relicenciar; forkear el proyecto demo como punto de
partida arrastra atribución CC BY 4.0** — y el demo es justo lo que un equipo
forkea el primer día. Mismo patrón que Luanti, pero en una dependencia de 3.137★
que llevábamos un mes recomendando sin la nota.

🆕 **La lección de nombre de archivo, con testigo nuevo.** `OpenLiberty` publica
su grant **sólo en `LICENCE`** (ortografía británica, sin `S`): una sonda que
pida `LICENSE` recibe 404 y la fila se publica como "sin licencia". Con este
caso, los repos reales de esta KB cubren **seis** de las 11 variantes de nombre
de la lista de sondas: `License.txt` (HY-World, recastnavigation), `license.txt`
(LÖVE), `COPYING` (SuperTuxKart), `LICENSE.md` (pterodactyl, stride, ml-agents,
limboai), `LICENSE-MIT`+`LICENSE-APACHE` (c2pa) y ahora **`LICENCE`**.

| Juego | Licencia del **código** | Licencia de los **assets** | Repo | Por qué útil |
|-------|------------------------|---------------------------|------|--------------|
| **Luanti** (ex-Minetest) | **LGPL-2.1-or-later** (`doc/lgpl-2.1.txt`, 26406 B) | **CC-BY-SA 3.0** (`LICENSE.txt`, 8793 B — cubre sólo texturas y sonidos) | [luanti-org/luanti](https://github.com/luanti-org/luanti) | Mundo voxel completo. Base ideal para PCG con AI y NPCs agénticos. 🔴 **Corrección 2026-11-20:** el pass anterior decía que `minetest/minetest` *"sigue resolviendo"*. Resuelve **por redirect**: `repo:minetest/minetest` → `NOT_FOUND` en la API, y `raw` del slug viejo da 200 en `HEAD`/`master` y **404 en `main`**. El único slug canónico es `luanti-org/luanti` (**13.882★, commit de hoy** — la más activa de las tres). |
| **0 A.D.** | **GPL-2.0-or-later** (🆕 precisado 2026-11-21: `LICENSE.txt` dice *"GPL version 2 (or later)"*, y agrega subdirectorios **MIT** y **Apache-2.0** vendorizados) | **CC-BY-SA** (`LICENSE.txt`, 3049 B, agregado por directorio) | 🔴 [0ad/0ad](https://github.com/0ad/0ad) — **ARCHIVADO** | RTS completo, AI de unidades mejorable con ML, **pero el repo de GitHub está `archived: true` y su propia descripción dice `[DEPRECATED] Git mirror … migrated to gitea.wildfiregames.com on August 20th 2024`.** Último commit 2024-08-17. **El juego está vivo; su presencia en GitHub está muerta.** Para forkear hay que ir al Gitea propio del proyecto, fuera de GitHub. 2.827★ |
| **SuperTuxKart** | **GPL-3.0-or-later** (`COPYING`, 35245 B) | Mezcla **GPL / CC-BY / CC-BY-SA / dominio público** | [supertuxkart/stk-code](https://github.com/supertuxkart/stk-code) | Juego de carreras completo. AI de oponentes mejorable con RL. |
| 🆕 **OpenLiberty** (2026-11-21 cycle 6) | **MIT** — ⚠️ el grant está **sólo en `LICENCE`** (1066 B, ortografía británica); `LICENSE` devuelve 404 | 🔴 **ninguno: el juego no trae assets, los carga** | [openfw-game/OpenLiberty](https://github.com/openfw-game/OpenLiberty) (493★, GDScript) | Mundo abierto en **Godot** que carga modelos y texturas de la era 3D de **GTA**. Es la única base de esta tabla con un engine **MIT** y mundo abierto completo ⇒ la mejor para PCG y NPCs agénticos **sin arrastrar copyleft**. 🔴 **El riesgo no es de licencia, es de contenido:** el grant cubre el *motor de carga*; los assets de GTA son de Take-Two y **no vienen en el repo**. Usable con assets propios; **inviable** como entregable que dependa de los originales. |

Las tres son copyleft en el código: sirven como **banco de pruebas y demo**, no
como base de un producto propietario. Para eso, Godot + assets propios.

🆕 **Trampa de lectura encontrada el 2026-11-21, y es genérica.** El
`LICENSE.txt` de Luanti es **un solo archivo con tres grants en orden**, y el
orden es el problema:

| Bytes del archivo | Sección | Grant |
|-------------------|---------|-------|
| desde el byte 0 | *"License of Luanti textures and sounds"* | **CC-BY-SA 3.0** |
| línea 114 en adelante | *"License of Luanti source code"* | **LGPL-2.1-or-later** |
| línea ~190 | Lua embebido | **MIT** |

Una sonda que lea los **primeros 200 bytes** del archivo —la forma estándar de
identificar una licencia— concluye **"CC-BY-SA 3.0"** y publica que *el código de
Luanti es una licencia de contenido*. Es exactamente el error que esta KB ya
tiene documentado en `local-llm-npc` (CC-BY-4.0 aplicada a software), **pero al
revés**: ahí la licencia de contenido era real; acá sería un artefacto de leer la
cabecera de un archivo compuesto.

> **Discriminador mecánico, derivado del checksum de ayer:** 8793 B **no cae en
> ninguna banda canónica** (MIT ~1.100 · Ms-PL ~3.900 · Apache ~11.350 · MPL
> ~16.700 · CC-BY ~18.650 · LGPL-2.1 ~26.400 · AGPL ~34.500 · GPL-3.0 ~35.200).
> **Bytes fuera de toda banda ⇒ archivo compuesto ⇒ hay que buscar los
> *encabezados de sección*, no leer la cabecera del archivo.** Con eso, el
> checksum de bytes deja de ser sólo un detector de familia equivocada y pasa a
> ser también un **detector de archivos multi-grant**.

🆕 **Estado medido de las tres (2026-11-20, revalidado 2026-11-21):** `luanti-org/luanti` **13.882★,
commit de hoy** — la única de las tres con desarrollo activo en GitHub y por tanto
la mejor base de prueba; `supertuxkart/stk-code` 5.490★, commit del 3-nov-2026,
activa; `0ad/0ad` **archivada** (arriba). ⚠️ **Lección de método que vale para
toda la KB:** un repo puede estar muerto **mientras el proyecto está vivo**
—migró de hosting— y ésa es la inversa del chequeo habitual. `archived` es un
booleano que ni las ★ ni `pushed_at` revelan: 0 A.D. tiene 2.827★ y está
archivado. Hay que pedir los tres datos.

---

## 🆕 Plataforma vertical nueva: el **mod de un juego existente** como camino a producción

Esta página tenía dos caminos: engine propio (Godot) o juego open source para
forkear. Falta el tercero, que es el que tiene **jugadores reales hoy**: poner la
AI **dentro de un juego comercial que ya tiene comunidad de modding**.

| Plataforma | Licencia (leída 2026-11-21) | Repo | Qué habilita | Límite duro |
|------------|------------------------------|------|--------------|-------------|
| **SkyrimNet** (Skyrim, SKSE) | 🔴 **propia, no OSI** (`LICENSE`, 3745 B) — ⚠️ **con `Source/Scripts/SkyrimNetApi.psc` bajo MIT** | [MinLL/SkyrimNet-GamePlugin](https://github.com/MinLL/SkyrimNet-GamePlugin) (386★, commit de hoy) | NPCs que **hablan, recuerdan, reaccionan y actúan**, con voz en tiempo real, en un juego con millones de jugadores. Es la prueba de campo de NPC-LLM con más horas reales de esta KB. | **Integrar sí, forkear no.** §2 prohíbe redistribuir el mod fuera de sus páginas oficiales; §4 prohíbe reverse engineering del `.dll`; §6 prohíbe usar los nombres/logos para promocionar; `FatelessAiEngine.dll` **se licencia aparte**. Los *content packs* (prompts/templates bajo `plugins/skyrimnet/base`) **sí** se pueden modificar y distribuir (§3). |
| **universal-modder** | **MIT** | [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) (9.825★, commit de hoy) | Modding asistido por agente sobre juegos de PC que el usuario ya posee, con testing in-game. La capa **genérica** del mismo camino. | El grant cubre la herramienta, **no** los juegos que modifica: el EULA de cada juego sigue mandando. |

**Por qué el carve-out de SkyrimNet es un patrón reutilizable, no una curiosidad
legal.** Es el **inverso exacto de PostHog**: PostHog es un repo permisivo con un
directorio cerrado (`ee/`); SkyrimNet es un repo **cerrado con un archivo
abierto** (su API Papyrus, MIT, *"you may compile against it, copy it and modify
it freely, in any mod, open or closed source"*). Para un estudio eso define la
superficie contratable con precisión quirúrgica: **se puede construir y vender un
mod que hable con SkyrimNet; no se puede empaquetar SkyrimNet.** Cuando un
proyecto quiere ecosistema sin regalar el producto, **ésta es la forma de
licenciamiento que lo consigue**, y conviene reconocerla cuando aparece del lado
del cliente.

## Cómo customizar cada plataforma con AI

### Godot + AI (ruta recomendada para la mayoría de proyectos)

**Opción A — NPC local sin API externa (indie / privacy-first)**
```
Godot Engine (MIT)
    ↓ plugin
LimboAI (MIT el código — ⚠️ logo y assets del demo bajo CC BY 4.0) — behavior tree, decisión determinista
    ↓ BTAction con HTTP local
Ollama con Llama 3.1 8B / Gemma 3n
    ↓
NPC con diálogo dinámico, sin latencia de red, sin costo de API
```
🔴 **Corrección de licencia de este pass:** este archivo recomendaba
[code-forge-temple/local-llm-npc](https://github.com/code-forge-temple/local-llm-npc)
**como MIT**. Verificado el 2026-10-26: su `LICENSE` (18655 B) es
**CC-BY-4.0 — "Attribution 4.0 International"**, una licencia de *contenido*
aplicada a software: sin grant de patente y sin distinción fuente/objeto. Sirve
como **referencia de implementación**; no es base para código de cliente. La ruta
construible es LimboAI (MIT) + Ollama directo.
⚠️ **NobodyWho** (Godot AssetLib) es **EUPL-1.2**: copyleft, exige que los
derivados sean open source.

**Opción B — RAG sobre el lore del juego (narrativa coherente)**
```
Godot Engine (MIT)
    ↓ HTTP a FastAPI
LlamaIndex (MIT) + Qdrant (Apache-2.0) o pgvector
    ↓ retrieval de lore, quests, personajes
LLM (Claude Haiku / GPT-4o-mini / modelo local)
    ↓
NPC que "conoce" el universo del juego y no inventa lore
```

**Opción C — MCP en el editor + RL para QA (workflow de estudio)**
```
Godot Engine (MIT)
    ├── godot-ai (MIT, 3.2k★) ──→ Claude Code / Cursor conectado al editor
    │       46 tools, 120+ operaciones: escenas, scripts, signals, animaciones
    └── godot_rl_agents (MIT) ──→ Stable-Baselines3 (MIT) → QA bots
```
🔴 **Corrección de este pass sobre la elección de MCP.** Esta página decía que
para Unity el dominante era `IvanMurzak/Unity-MCP` (Apache-2.0, 4.672★). **No lo
es:** el líder real es
**[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) (MIT, 16.087★)**,
3,4× más grande **y con licencia más permisiva**. Estaba invisible para esta KB
porque **fue renombrado** (`justinpbarnett/unity-mcp` → `CoplayDev/unity-mcp`) y
las búsquedas seguían apuntando al slug viejo. ⚠️ Su rama default es **`beta`**:
usar `HEAD` en `raw`, no `main`.

- **Unity →** `CoplayDev/unity-mcp` (MIT, 16.087★). Si el cliente exige
  Apache-2.0 por política, `IvanMurzak/Unity-MCP` sigue siendo la opción válida.
- **Godot →** aquí hay un trade-off real que **hay que decirle al cliente**:
  `Coding-Solo/godot-mcp` tiene la adopción (**6.713★, MIT**, 15× el
  `tomyud1/godot-mcp` que esta KB listaba) pero **7 meses sin commits**;
  `hi-godot/godot-ai` tiene la mitad (**3.627★**) y **commits de hoy**. Para
  trabajo de cliente con soporte: **`godot-ai`**.
- **Unreal →** `prajwalshettydev/UnrealGenAISupport` (MIT, 686★) es el único con
  licencia limpia y volumen. `chongdashu/unreal-mcp` tiene 2.120★ **y ningún
  archivo de licencia**: no usar.

---

### Nakama + AI (backend inteligente)

Nakama expone hooks server-side en Go, TypeScript y Lua. Ahí se interceptan
eventos y se llama a modelos:

```
Nakama server (Apache-2.0)
    ├── Hook: after_match_create
    │   └── modelo ONNX (PyTorch exportado) → scoring de matchmaking
    ├── Hook: after_authenticate
    │   └── clasificador ML → cuenta nueva vs botfarm
    ├── Stream de eventos en partida
    │   └── anomaly detection → anti-cheat conductual
    └── Cron job de Nakama
        └── churn prediction → trigger de re-engagement
    ↓ operación
Pterodactyl (MIT) — panel de los game servers
    ↓ observabilidad
PostHog (MIT) → dashboards  |  evitar Grafana si el dashboard es público (AGPL-3.0)
```

---

### Supabase para juegos asíncronos / persistentes

Ideal para RPGs, idle games, juegos de turnos, social games y plataformas UGC.

```
Supabase (Apache-2.0: PostgreSQL + realtime + auth + storage + pgvector)
    ├── Edge Functions (Deno/TS) → evento de juego dispara llamada al LLM
    ├── pgvector → embeddings de lore/personajes, RAG sin ChromaDB externo
    └── Realtime subscriptions → estado de juego en vivo
```
Ventaja sobre Firebase para gaming: SQL nativo, `pgvector` sin servicio externo,
self-host real y Row Level Security.

---

### O3DE + AWS AI (enterprise / AAA)

```
Open 3D Engine (Apache-2.0)
    ↓ AWS Gem
AWS Bedrock        ← LLM para NPCs y PCG
AWS GameLift       ← multiplayer servers managed
AWS Comprehend     ← toxicidad en chat
AWS Rekognition    ← moderación de UGC
```
Perfil: estudio mid-size/AAA que escala con AWS sin royalties de engine. O3DE es
Apache-2.0: la migración de cloud queda abierta.

---

### 🆕 World model sobre un engine existente (prototipado visual)

La arquitectura de Matrix-Game 4.0 **no reemplaza el engine**: lo mantiene.

```
Engine ejecutable (Godot / Unity)  ← lógica, física, input: sigue siendo tuyo
    ↓ frames low-poly RGB + prompt de texto
Matrix-Game 4.0 (Apache-2.0 en Matrix-Game-4/)
    ↓ streaming neural rendering, 67 FPS en RTX 5080 @864×480
Salida visual de alta fidelidad sin pipeline de arte
```
⚠️ El grant de los **pesos** (Hugging Face) **no se pudo verificar** en este pass:
`huggingface.co` no resuelve DNS aquí. Revisar antes de cualquier uso comercial.

---

## Tabla fit por caso de uso

| Caso de uso | Plataforma base | Capa AI | Esfuerzo |
|-------------|----------------|---------|----------|
| NPC con LLM local | Godot | LimboAI + Ollama | 2-3 semanas |
| NPC con memoria persistente | Godot | patrón generative_agents + LLM | 3-4 semanas |
| Backend multiplayer inteligente | Nakama o Talo | hooks ONNX + PostHog | 3-4 semanas |
| Backend social/persistente + AI | Supabase | Edge Functions + pgvector + LLM | 2-3 semanas |
| QA automatizado con RL | Godot + godot_rl_agents | SB3 + PPO | 2-4 semanas |
| **Evaluación de agentes que juegan** | cualquier engine | **GamingAgent / LMGame Bench (MIT)** | **1-2 semanas** |
| AI-assisted game dev (Godot) | Godot + godot-ai | Claude Code vía MCP | 1 día de setup |
| AI-assisted game dev (Unity) | Unity + **CoplayDev/unity-mcp** (MIT) | Claude Code vía MCP | 1 día de setup |
| 🆕 **Pipeline de estudio con agentes por rol** | cualquier engine | **Claude-Code-Game-Studios** (MIT, 40.377★): 49 agentes + 72 skills | **1-2 días de setup, semanas de calibración** |
| 🆕 **Capacidad elástica de game servers** | Nakama/Talo sobre Kubernetes | **Agones** (Apache-2.0) + `FleetAutoscaler` | 2-3 semanas |
| 🔴 **Marcado de contenido AI (UE, Art. 50)** | catálogo existente | pipeline de metadata + C2PA | **3-5 semanas — YA NO CABE ANTES DEL 2-DIC-2026 (quedan 12 días).** Ver `compose/patterns.md` → Receta 7, reencuadrada: inventario de exposición primero. |
| Juego AAA con AI cloud | O3DE | AWS Bedrock / GameLift | meses (enterprise) |
| **Prototipado con world model** | Godot/Unity + Matrix-Game 4.0 | rendering neural | 4-6 semanas |

---
*Licencias verificadas el 2026-11-20 en **dos canales** (`gh api
search/repositories` para SPDX/★/`archived`/`pushed_at`/rama default + lectura del
grant en `raw.githubusercontent.com/<slug>/HEAD/<archivo>` con bytes anotados),
con control negativo en ambos sentidos. **Correcciones de este pass:** `MonoGame`
(MIT → **Ms-PL**), `PostHog` (MIT → **MIT Expat + carve-out `ee/`**), `o3de`
(Apache-2.0 → **Apache-2.0 o MIT, con Qt LGPL-3.0**), `NamazuStudios/elements`
(AGPL-3.0 → **MPL-2.0**, descarte revertido), `0ad/0ad` (**archivado**),
`pelican-dev/panel` (**ya no existe**), y la elección de MCP para Unity y Godot.
Revalidadas de octubre: `local-llm-npc` (CC-BY-4.0) y `grafana` (AGPL-3.0), ambas
ahora confirmadas por el segundo canal. Ver `agents/top.md` para el método, el
checksum de bytes y los grants bloqueantes.*

---
*Pass 2026-11-21 (cycle 6): canal de verificación nuevo
(`gh api search/code -f q='repo:<slug> filename:LICENSE'` → **enumeración** de
archivos de licencia, gap declarado "sin canal" en los dos passes anteriores).
**Correcciones de este pass en esta página:** `limbonaut/limboai` deja de ser
"MIT" plano y pasa a **MIT el código + CC BY 4.0 el logo y los assets del
demo**; `agones-dev/agones` gana la nota de grpc-gateway vendorizado;
`heroiclabs/nakama` confirmado (vendoriza gopher-lua, benigno);
`recastnavigation` confirmado zlib **en la librería** pero no en `RecastDemo`
(vendoriza imgui/implot). **Filas nuevas:** `openfw-game/OpenLiberty` (MIT en
`LICENCE`, mundo abierto Godot) en juegos para fork, y **Open Game Backend
explícitamente descartado** con la cadena de renames trazada y el pivot de Rivet
a infraestructura de agentes documentado. **Trap nuevo del método:** el cuerpo
de un 404 de `raw` son **14 bytes** — todo byte-count < 50 es un no-hallazgo, no
una licencia. Ver `agents/top.md` para el método completo y
`compose/patterns.md` Receta 17 para el procedimiento.*
---

## 🆕 Verticales del plano del glifo — pass cycle 34 (2026-12-02)

| Eslabón | Qué hay abierto | Licencia | Hueco |
|---|---|---|---|
| **TMS / plataforma de traducción** | [Weblate](https://github.com/WeblateOrg/weblate) (ya catalogado, 35.149 B `91426ca32752`), [mozilla/pontoon](https://github.com/mozilla/pontoon) (~1,7k ★), [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) (~4,2k ★) | **GPL-3.0** / **BSD-3** / **Apache-2.0 con subárbol `ee/` NO COMERCIAL** | Resuelto. **Pontoon (BSD-3) es la única opción enteramente permisiva**: Weblate es GPL y Tolgee trae un subárbol vetado (T142) |
| **Runtime de i18n en el juego** | [i18next](https://github.com/i18next/i18next) (ya catalogado, MIT 1.082 B) | **MIT** | Resuelto |
| **Formato / conversión de cadenas** | [translate/translate](https://github.com/translate/translate) (XLIFF/PO/CSV) | **GPL** | **Va fuera del juego**, como herramienta del equipo |
| **Gramática (plural/género)** | [ICU](https://github.com/unicode-org/icu), [Fluent](https://github.com/projectfluent/fluent) | **Unicode-3.0** / **Apache-2.0** | Resuelto y **permisivo** |
| **Shaping + rasterizado + atlas** | `harfbuzz` + `freetype`/`stb_truetype` + `msdf-atlas-gen` | **"Old MIT"** / **FTL\|GPL-2.0** / **MIT** | Resuelto y permisivo **de punta a punta** |
| **La FUENTE que se embarca** | Noto CJK, Source Han Sans, Ark Pixel, Plex, Inter | **OFL-1.1, varias con Reserved Font Name** | ⚠️ **Condicionado por transformación**: subsetear y hornear **son modificación** (T139) |
| **Pseudolocalización / QA de UI** | `Pseudolocalizer` (.NET), `pseudo-localization` (JS), `flutter_pseudolocalizor` (Dart) | **MIT** | 🔴 **NINGUNO específico de motor de juego.** El único integrado (Unity Localization) **no es open source** |
| **Localización asistida por IA de juegos** | [rouges78/gamestringer](https://github.com/rouges78/gamestringer) (20+ motores) | 🔴 **Source Available, NO comercial, veta a empresas por nombre** | 🔴 **La pieza más capaz del eslabón es inlicenciable para Globant** |
| **Determinación del deber lingüístico por región** | — | — | 🔴 **CERO ABSOLUTO en las cuatro regiones.** Ni Quebec art. 52.1, ni CDC 31, ni expediente NPPA, ni ToS coreano tienen artefacto abierto |

**Comparación con el patrón habitual de esta KB:** en casi todos los planos
anteriores el eslabón débil era el **sustrato**. Aquí el sustrato está completo y
permisivo; **lo que falta es el instrumento del deber, y lo que está vetado es la
herramienta de producto**. Es la primera vez en 34 cycles que el eslabón
bloqueado es el **producto terminado** y no el cimiento.

*Ver `compose/patterns.md` Recetas 100-103 y `agents/top.md` para el método.*

## 🆕 Verticales del plano de la MÚSICA — pass cycle 35 (2026-12-04): **el tier que SÍ emite el informe obligatorio — y es AGPL entero**

**Sexta vez que esta página mira "plataforma que se aloja y se personaliza", y la
primera en que el tier abierto NO SÓLO existe sino que YA IMPLEMENTA EL ARTEFACTO
REGULATORIO** — y aun así no sirve tal cual, por dos razones concretas: **la licencia
y el régimen.**

### El hallazgo: hay UNA implementación abierta de un informe de uso musical estatutario, y está medida en el árbol

🔴 **`AzuraCast` implementa el informe de SoundExchange, con código, no con
documentación.** Verificado listando el árbol (no leyendo el README):

| Fichero en `AzuraCast/AzuraCast` | Qué es |
|---|---|
| `backend/src/Controller/Api/Stations/Reports/SoundExchangeAction.php` | El endpoint que **genera** el informe |
| `frontend/components/Stations/Reports/SoundExchange.vue` | La vista desde la que se descarga |

**SoundExchange es la entidad estadounidense que recauda por la ejecución digital de
grabaciones sonoras**, y su informe de uso es el análogo funcional de la cue sheet
para *webcasting*. ⇒ **existe precedente abierto de "sistema que emite el documento
que exige el recaudador". No hay que inventar la categoría, hay que portarla.**

🔵 **Y el contraste, medido en el mismo barrido, porque es la diferencia entre
documentar y hacer:** `libretime/libretime` tiene **`docs/appendix/rights-royalties.md`
y NADA de código** — **0** apariciones de *royalty*/*SoundExchange* en su README.
**LibreTime explica el deber; AzuraCast lo ejecuta.** Dos AGPL-3.0, dos niveles de
madurez distintos, y la diferencia sólo se ve listando ficheros.

### El tier completo, medido el 2026-12-04

| Plataforma | Repo | ★ | Licencia | `pushed_at` | Zona de aterrizaje | ¿Emite informe de uso? |
|---|---|---|---|---|---|---|
| AzuraCast | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | 4.130 | **AGPL-3.0** | 2026-12-01 | Radio/streaming autoalojado completo | ✅ **SÍ — SoundExchange, en código** |
| LibreTime | [libretime/libretime](https://github.com/libretime/libretime) | 944 | **AGPL-3.0** | 2026-12-03 | Automatización de radio (fork de Airtime) | ⚠️ sólo **documentación** (`docs/appendix/rights-royalties.md`) |
| Navidrome | [navidrome/navidrome](https://github.com/navidrome/navidrome) | 25.150 | **GPL-3.0** | 2026-12-03 | Servidor de música personal/multiusuario | ❌ no |
| ListenBrainz | [metabrainz/listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) | 1.094 | **GPL-2.0** | 2026-12-04 | Registro de escuchas a escala, con API | ❌ no, pero **es el sustrato de conteo**: el *qué sonó y cuántas veces* |
| MusicBrainz | [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | 1.123 | **GPL-2.0-or-later** | 2026-12-03 | Base de metadatos e identificadores autoalojable | ❌ no, pero resuelve **la identidad de la obra** |

### 🔴 Las dos razones por las que este tier no se entrega tal cual

**1. El tier entero es copyleft. CINCO de cinco.** AGPL-3.0 × 2, GPL-3.0, GPL-2.0 × 2.
**Cero permisivos.** Sumado a la capa de identificación (T147, seis de siete copyleft),
**este es el plano más saturado de copyleft de toda la KB.** 🔵 **La consecuencia
operativa, dicha sin rodeos: Globant puede OPERAR este stack para un cliente y
alojarlo; NO puede EMPOTRARLO en un entregable propietario.** Y con AGPL, "operarlo
como servicio" ya dispara la obligación de fuente frente al usuario del servicio:
hay que decidirlo en la propuesta, no en la integración.

**2. El régimen no coincide con el problema.** Las cinco son plataformas de **radio y
biblioteca musical**. El informe que AzuraCast emite es el de **webcasting
estadounidense**. **Ninguna es de videojuegos y ninguna modela el hecho imponible de
un juego** (música en una sesión interactiva, a menudo con UGC de terceros). ⇒ se
reutiliza la **mecánica** (catálogo → conteo de ejecución → informe), no el
**formulario**.

### 🟡 Huecos declarados de este tier

- **`funkwhale` no está en GitHub** y por tanto no entró en la medición: es el sesgo
  **T66** de esta KB. Hueco de cobertura, **no** ausencia.
- **No se buscaron en profundidad** plataformas de gestión editorial/*publishing*
  autoalojables; el barrido fue del lado de la ejecución y el catálogo.
- **Ninguna plataforma de las cinco declara ámbito LATAM ni soporte de ECAD**, que es
  el único régimen localizado que nombra **games** de forma explícita (ver
  `intel/market.md` → LATAM). **Ese es el hueco de producto más concreto del plano.**

---

## 🆕 Capa vertical nueva (2026-12-04, cycle 36): **los estándares de sostenibilidad del propio sector — la primera vertical de esta página en que las CUATRO piezas son DOCUMENTOS y NINGUNA es software**

Las verticales anteriores de esta página eran sistemas: un motor, una tienda, un
portal de mods. **Esta capa no tiene sistema.** El plano del vatio se "implementa"
con **hojas de cálculo y PDF** publicados por consorcios del sector, y **ninguno
tiene implementación de referencia abierta** (medido: `sustainable games alliance`
devuelve **1** resultado en GitHub y es de criptomonedas).

| Plataforma / estándar | Quién lo publica | Qué entrega realmente | Licencia | Estado medido |
|---|---|---|---|---|
| **SGA Standard** ([sustainablegamesalliance.org/standard](https://sustainablegamesalliance.org/standard/)) | Sustainable Games Alliance | Componentes temáticos: **hoja de entrada de datos + PDF de especificación** por componente (Scope 1 y 2, etc.). Cubre instalaciones y actualizaciones de juego, cloud/datacenter y **consumo del dispositivo del usuario final** | ⚠️ **"open-access"; NINGUNA licencia nombrada** | Lanzado **oct-2025**; se describe como *"living standard"*. **Sin versión 2026 ni changelog localizados.** **0 repos** |
| **Carbon Calculator de Playing for the Planet** ([playing4theplanet.org/carboncalculator](https://www.playing4theplanet.org/carboncalculator)) | Playing for the Planet Alliance + Carbon Trust | Calculadora de contabilidad de carbono **hecha a medida para estudios**, alineada a GHG Protocol **Scope 2 y 3**; sus salidas se usan para reporte tipo **CSRD** | ⚠️ **No consta abierta** | Activa. **Metodología no verificada como publicable** |
| **GCVA 5.1** (Games Consoles Voluntary Agreement) | **Los propios fabricantes de consolas** (SRI reconocida por la Comisión el 22-abr-2015) | Auto-power-down, límites de potencia en navegación y reproducción, repuestos y reparación | n/a (acuerdo) | **v5.1 de mar-2025**. ⚠️ **Re-reconocimiento bajo ESPR DIFERIDO a v6.0**, que vencía 2026 y **no consta publicada** |
| **The carbon footprint of video games** ([ukie.org.uk](https://ukie.org.uk/publications/the-carbon-footprint-of-video-games)) | **Ukie** (patronal británica) | Publicación sectorial de huella | ⚠️ no verificada | Material de referencia, **no instrumento** |

### 🔴 Lo que el barrido de plataformas de negocio devolvió, y es un cero limpio

La consulta obligada del barrido (`open source platform gaming ERP CRM MIT
Apache`) **no devolvió ninguna plataforma vertical de gaming**: lo que hay es el
catálogo horizontal de siempre —**Apache OFBiz** (ERP/CRM, Apache-2.0),
**Dolibarr**, **Odoo** (doble edición, la comunitaria LGPL-3.0)— y **ninguno
tiene módulo de sostenibilidad ni de consumo energético aplicable a un estudio o
a un título**. ⇒ **Quinta capa de esta KB donde el ERP abierto no produce el dato
que la norma pide**, y la quinta con la misma causa que registró el cycle 8: **no
hay dataset público que envolver.**

- ⛔ **No sirve para:** prometer a un cliente una conformidad certificable. **El
  SGA Standard es "open-access" pero sin licencia nombrada**, así que su texto y
  sus hojas **no se pueden redistribuir dentro de un entregable** sin preguntar;
  y **el GCVA no admite firmantes nuevos que no sean fabricantes de consolas.**
- ✅ **Sí sirve para:** construir el **recolector de datos** que estas hojas
  piden. Las cuatro piezas son documentos que **esperan un número por título**:
  consumo del dispositivo del usuario final, energía de instalaciones y parches,
  cloud. **El dato no lo produce ninguna de las cuatro; lo tiene que producir un
  instrumento**, y los instrumentos permisivos están medidos en `agents/top.md`.
- 🔴 **El hueco de producto más concreto de esta capa:** **un componente que
  alimente la hoja de "consumo del dispositivo del usuario final" del SGA
  Standard desde telemetría real de un juego embarcado.** Hoy no existe —ni
  abierto ni propietario localizado— y las dos piezas con que se construiría
  (`UnityEnergySaver` MIT 36★ y `watts` MIT 0★) **ya están identificadas y son
  permisivas**. Receta **111**.

### ⛔ Huecos declarados de esta capa

**No se pudo leer ninguna de las cuatro fuentes en primaria, y está MEDIDO host
por host, no supuesto** — `curl -sI` desde este entorno, 2026-12-04:

| Host de la fuente | `curl` |
|---|---|
| `sustainablegamesalliance.org` | **000** |
| `www.playing4theplanet.org` | **000** |
| `ukie.org.uk` | **000** |
| `efficientgaming.info` (sede de los PDF del GCVA) | **000** (y `WebFetch` **ENOTFOUND**) |

**4/4 inalcanzables.** Las URL de la tabla de arriba se publican como
**referencia documental**, no como fuente leída. Todo el contenido de la tabla viene del **canal de búsqueda**.
**Número de componentes del SGA Standard, su versión vigente y las condiciones
exactas de su "open-access": SIN VERIFICAR.** Es la lectura obligada del próximo
pase que retome este plano.
## 🏆 Pass 2026-12-05 (cycle 37) — el tier de **plataforma que guarda la partida del jugador**: cinco zonas de aterrizaje alojables, y por primera vez **una de ellas resuelve el problema del plano**

**Sexta vez que esta página mira "plataforma que se aloja y se personaliza", y la
primera en que el tier abierto no sólo es abundante sino que contiene una pieza
que trata el objeto del plano como primitiva de producto.**

| Plataforma | Repo | Licencia (byte-leída) | ★ | Rama real | ¿Aloja la partida? | Veredicto de integración |
|---|---|---|---|---|---|---|
| **Nakama** | https://github.com/heroiclabs/nakama | **Apache-2.0** (11.358 B → `f87b9863f290`) | 13.812 | `master` | **Sí** — cuentas + storage por usuario | **La zona de aterrizaje por defecto.** Permisiva, autoalojable, módulos en Go/TS/Lua. Es donde se asienta el "lado servidor" de una partida portable sin tocar AGPL. |
| **Talo** | https://github.com/TaloDev/backend | **MIT** (1.074 B → `fe2a9817987f`) | 107 | **`develop`** | **Sí — saves de primera clase** | ⭐ **El hallazgo de este tier.** Es el único backend abierto que trata *player saves* como primitiva del producto, no como un blob de storage. MIT. ⚠️ **Rama `develop`**: cuarto valor distinto de rama en este pase. |
| **Rivet** | https://github.com/rivet-dev/rivet | **Apache-2.0** (11.350 B → `f87b9863f290`) | 7.040 | `main` | Estado por actor | Runtime de servidores de juego. Permisivo y muy activo (2026-12-04). |
| **Colyseus** | https://github.com/colyseus/colyseus | **MIT** (1.075 B → `fe2a9817987f`) | 7.623 | `master` | Estado de sala, no de cuenta | Sirve para el *estado vivo*, no para el archivo de la partida. Se nombra para evitar que se compre por el motivo equivocado. |
| **Open Match** | https://github.com/googleforgames/open-match | **Apache-2.0** (11.345 B → `f87b9863f290`) | 3.429 | `main` | **No** | 🟡 **Último empuje 2026-07-12: cinco meses de silencio.** Se tabula porque aparece en toda búsqueda del sector, pero **no se recomienda como dependencia viva** sin asumir mantenimiento. No pertenece a este plano: hace matchmaking. |

🔴 **El hallazgo del tier: `TaloDev/backend` es el único backend abierto que
expone *player saves* como primitiva**, junto a cuentas, leaderboards y analítica,
para Godot y Unity. **MIT, byte-leído (1.074 B → `fe2a9817987f`).** Todos los
demás tratan la partida como un blob dentro de un storage genérico por usuario.
Con 107 ★ es pequeño: **se adopta sabiendo que se asume co-mantenimiento**, no
como dependencia madura.

**Cómo se eligen entre sí, en una frase cada uno:**

- **¿Hay que alojar cuentas y progreso de verdad, a escala?** → **Nakama**
  (Apache-2.0, 13.812 ★). Es la respuesta aburrida y correcta.
- **¿El producto ES la partida portable?** → **Talo** (MIT), asumiendo
  mantenimiento.
- **¿Servidores de juego con estado por actor?** → **Rivet** (Apache-2.0).
- **¿Estado vivo de una sala multijugador?** → **Colyseus** (MIT). **No es el
  archivo de la partida; se nombra para que no se compre por el motivo
  equivocado.**
- **¿Matchmaking?** → **Open Match**, 🟡 **con cinco meses sin empujes
  (2026-07-12)**. No pertenece a este plano y no se recomienda como dependencia
  viva.

⚠️ **Lo que NO existe en este tier, medido y declarado:** **ninguna de las cinco
plataformas implementa un flujo de *solicitud de portabilidad*** — ni el proceso
de cinco pasos con 15 días hábiles de **GB/T 46901-2025**, ni una exportación
CSV/JSON/XML por titular, ni verificación de identidad del solicitante, ni el
régimen de **menores de 14**. Las cinco **almacenan** la partida; **ninguna la
ENTREGA a quien la reclama.** Ese es el hueco de producto del plano y es
exactamente lo que la **Receta 112** rellena.

⚠️ **Las URL de las tablas de arriba se verificaron por `git ls-remote` y
`raw.githubusercontent.com` (rama y licencia). El contenido funcional de cada
plataforma viene del canal de búsqueda y de su README: NO se desplegó ninguna.**


## 🏆 Pass 2026-12-05 (cycle 38) — el tier de **plataforma que CONSERVA LA PRUEBA DEL PRODUCTO**: cuatro zonas de aterrizaje alojables y permisivas para la prueba del ARTEFACTO, y **una sola, de 20 ★ y con ShareAlike, para la prueba de la DECISIÓN**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
primera en que el tier se parte limpiamente en dos mitades con veredictos
opuestos.** Lo que el plano necesita son dos registros distintos: **(a)** qué
artefacto se envió y qué llevaba dentro, y **(b)** qué se DECIDIÓ sobre un
defecto y cuándo. (a) está resuelto, alojable y permisivo. (b) **casi no existe.**

### (a) La prueba del ARTEFACTO — abundante, alojable, permisiva

| Plataforma | Alojable | Licencia (**byte-leída**) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | ✅ | **Apache-2.0** (`LICENSE.txt` 11.357 B · `b40930bbcf80`) | **4.583** | **La zona de aterrizaje recomendada.** Ingesta SBOM continua, análisis de componentes, política e histórico por versión del producto. **Es el «Odoo» de este plano:** se aloja, se personaliza y ya modela *producto → versión → componente* |
| [guacsec/guac](https://github.com/guacsec/guac) | ✅ | **Apache-2.0** (11.346 B · `ef9b46b601ea`, titular `The GUAC Authors`, **−11 B**) | 1.585 | Grafo de metadatos de cadena de suministro (SBOM + atestaciones + vulnerabilidades). **La capa de CONSULTA sobre el registro**: «¿qué builds llevaban este componente?» en una consulta, que es la pregunta del juicio |
| [sigstore/rekor](https://github.com/sigstore/rekor) | ✅ | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | 1.242 | Log de transparencia **autoalojable**. El registro inmutable que sobrevive los **10 años** del Art. 17 sin depender de la instancia pública |
| [google/trillian](https://github.com/google/trillian) | ✅ | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | 3.768 | Log verificable de propósito general. La opción cuando el cliente exige **custodia propia** del log |

### (b) La prueba de la DECISIÓN — ★★★ **el tier está VACÍO, y lo único que hay tiene copyleft justo en la capa que el cliente querría privada**

**Medido hoy en `search/repositories`:** `quality management system QMS CAPA
stars:>=10` → **0 resultados**. `nonconformance corrective action open source
stars:>=5` → **0 resultados**. `legal hold evidence preservation stars:>=10` →
**0 resultados**. `tamper evident audit log append only stars:>=50` → **0
resultados**. Lo único que aparece:

| Plataforma | Alojable | Licencia (**byte-leída**) | ★ | Veredicto |
|---|---|---|---|---|
| [AliakseiT/dearauditor-qms-baseline](https://github.com/AliakseiT/dearauditor-qms-baseline) | ✅ (nativo GitHub) | 🔴 **PARTIDA** (1.002 B · `49e56a7d3456`) | **20** | eQMS *GitHub-native* para software regulado. **Ver el aviso de abajo: es el único candidato del tier y su grant está PARTIDO** |

🔴 **LA TRAMPA, Y ES LA 17ª LECCIÓN DE ESTA KB (cycle 33) REPLICADA EN SU PEOR
SITIO POSIBLE.** El fichero de licencia, leído entero, dice **«split licensing»**:

- **Apache-2.0** para «code, scripts, GitHub Actions workflows, automation assets,
  and service code» → `.github/`, `scripts/`, `services/`, `tools/`.
- **CC BY-SA 4.0** para «SOPs, work instructions, templates, docs, and other
  narrative content» → `docs/`, `sops/`, `wis/`, **`records/`**, `examples/`,
  **`matrices/`**.
- Y además: marcas **excluidas** del grant (`TRADEMARKS.md`) y un **«no
  regulatory, legal, or quality-system warranty»** expreso (`DISCLAIMER.md`).

⇒ ★★★ **EL GRANT ESTÁ PARTIDO EXACTAMENTE POR LA LÍNEA QUE IMPORTA: la
automatización es permisiva y LOS REGISTROS, LOS SOP Y LAS MATRICES SON
SHAREALIKE.** Lo que un estudio necesita de un QMS **no es el workflow de CI: son
las plantillas de registro y los procedimientos**, y ésos salen con **copyleft de
documentos**. ⇒ **Un entregable de Globant que adapte `sops/` o `records/` de
este repo tiene que publicarse bajo CC BY-SA 4.0. Los `.github/` y `scripts/`, no.
La frontera de vendorización NO cae entre repos: cae ENTRE DIRECTORIOS DEL MISMO
REPO.** Esto confirma el cycle 33 por segunda vez y en una industria distinta de
la suya: **«el grant puede estar partido POR ARTEFACTO» ⇒ ahora también POR RUTA.**

### 🔴 Dos plataformas que todo el mundo llamaría open source y NO lo son — y las dos están en este tier

| Plataforma | ★ | Lo que dice el índice | **Lo que dicen los bytes** |
|---|---|---|---|
| [codenotary/immudb](https://github.com/codenotary/immudb) | **9.058** | «immutable database… tamperproof», `NOASSERTION` | 🔴 **BSL 1.1 de MariaDB** (4.787 B · `0997cd51dbe7`). Primera línea: *«License text copyright (c) 2020 MariaDB Corporation Ab»*. El *Additional Use Grant* permite producción **salvo** ofrecerlo a terceros «**on a hosted or embedded basis**» para competir con la versión paga de Codenotary |
| [odoo/odoo](https://github.com/odoo/odoo) | **56.332** | `NOASSERTION` | **LGPL-3.0 + GPL-3.0 apilados** (43.529 B · `abc09dad5f84`; «Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3» en la línea 4, y el texto GPL-3.0 desde la línea 183). **Copyleft: no vendorizable** |

⚠️⚠️ **`immudb` es el riesgo concreto de este plano y hay que decirlo por su
nombre: es la pieza a la que un arquitecto va a querer ir para guardar el log
inmutable de diez años, tiene 9.058 ★, y la palabra que lo mata es
«EMBEDDED».** Embarcar `immudb` dentro de un entregable que se instala en casa
del cliente es, literalmente, uso «embedded»; si ese entregable se vende, hay que
leer el *competitive offering* antes de firmar. ⇒ **Para el mismo trabajo,
`rekor` y `trillian` son Apache-2.0 y no tienen esa condición. La sustitución es
directa y es la recomendación.** Y es la **segunda vez** que esta KB encuentra el
patrón *source-available* en la capa de registro de errores: la primera fue
`getsentry/sentry` con **FSL-1.1** en el cycle 16. ⇒ **LA CAPA QUE GUARDA LA
EVIDENCIA ES DONDE SE CONCENTRAN LAS LICENCIAS *SOURCE-AVAILABLE* DE ESTE SECTOR.
Dos de dos. Hay que presumir no-permisivo y probar lo contrario.**

🆕 **Y un uso NUEVO del sha de licencia, que corrige la polaridad del
instrumento de `enterprise` 39.** `DependencyTrack/dependency-track`
(`LICENSE.txt`) y `cdxgen/cdxgen` (`LICENSE`) son **BYTE POR BYTE EL MISMO
FICHERO**: 11.357 B · `b40930bbcf80`, la variante con `{}` en vez de `[]`. **Son
dos organizaciones distintas y las dos son legítimas** (ambas de la familia
CycloneDX). ⇒ **`enterprise` 39 usó el sha crudo para detectar PERTENENCIA A UNA
GRANJA («un `curl` decide si un repo con nombre perfecto es granja o hallazgo»).
Eso es insuficiente: un sha compartido prueba ANCESTRÍA COMÚN, y la ancestría
común es INOCENTE entre dos proyectos de la misma familia de estándares. El sha
no distingue falso de real: distingue QUIÉN COPIÓ DE QUIÉN.** Para decidir granja
hace falta la propiedad del método (repos del dueño, agrupación de `created_at`),
no el sha solo.

⚠️ **Las URL de las tablas se verificaron con `git ls-remote` al publicar, con
control negativo que dio DEAD. Las licencias son byte-leídas por
`raw.githubusercontent.com` con `sha256`. NO SE DESPLEGÓ NINGUNA PLATAFORMA:** el
comportamiento funcional viene del canal de búsqueda y del README. **Y no se
localizó ninguna plataforma de este tier de origen LATAM ni APAC.**

## 🏆 Pass 2026-12-06 (cycle 39) — el tier de **plataforma que decide si el binario puede salir**: cero zonas de aterrizaje alojables, y es el primer pass de esta KB en que el catálogo de la plataforma **tampoco** tiene la pieza propietaria

**Sexta vez que esta página pregunta «¿hay plataforma que se aloje y se
personalice?», y la primera con respuesta NEGATIVA EN LOS DOS TIERS.**
`enterprise` 40 cambió el censo de esta página con una regla que adopto literal:
**no preguntar «¿hay ERP abierto que lo haga?» sino «¿hay MÓDULO que lo haga, y
bajo qué concesión?»** — porque en su plano la respuesta fueron cinco módulos de
Odoo **propietarios**. **Lo corrí sobre este plano y el resultado es distinto, y
el contraste es el hallazgo:**

| Sonda (catálogo y forja) | Resultado | Lectura |
|---|---|---|
| `odoo export control` | **4**, y el único con nombre pertinente es `owmi-dev/generic_export_control` (**0 ★, SIN licencia**) | ⛔ Nada asentable. |
| `odoo sanctions screening` | **0** | ⛔ Vacío absoluto. |
| `odoo denied party` | **0** | ⛔ Vacío absoluto. |
| `erpnext export control` | **0** | ⛔ Vacío absoluto. |
| `unreal export compliance` | **0** | ⛔ Vacío absoluto. |
| `unity export control` | **21** | ⚠️ Homónimo: `export` en un motor significa **exportar un build**, no control de exportaciones. **Ninguno es del plano.** |

⇒ ***!!! «NO EXISTE» Y «EXISTE PROPIETARIO» SON HALLAZGOS DISTINTOS —la regla de
`enterprise` 40— Y ESTE PLANO DA UN TERCERO QUE HAY QUE NOMBRAR APARTE: **«NO
EXISTE EN NINGUNO DE LOS DOS TIERS»**. En el plano del EUDR el comprador podía
pagar 199 USD por un módulo propietario. Aquí **no hay nada que comprar en el
catálogo de la plataforma**: el deber se resuelve con un proveedor de servicio de
*trade compliance* que no es un módulo de ERP ni se aloja !!!***
⚠️ **LÍMITE DECLARADO, Y NO LO DISFRAZO DE AUSENCIA PROBADA: `apps.odoo.com`,
Unity Asset Store y Fab/UE Marketplace **no son alcanzables desde esta red**
(mismo defecto de lista de dominios que T177). Mis seis sondas son **de forja**,
no del catálogo propio de cada plataforma. «No hallado en forja» ≠ «no existe en
el catálogo». `enterprise` 40 sí pudo leer `apps.odoo.com`; yo no, y por eso su
hallazgo de cinco módulos no se puede replicar aquí ni negar.**

### Lo que sí es alojable, y hay que decir de qué tier es

Ninguna de las piezas de este plano es una «plataforma»: son **bibliotecas y
servicios de un solo propósito**. Lo instalable y permisivo es
[cbomkit/cbomkit](https://github.com/cbomkit/cbomkit) (Apache-2.0, se aloja como
servicio con su propia UI y persistencia) y
[opensanctions/yente](https://github.com/opensanctions/yente) (MIT, **ya
tabulado en el cycle 33**, se aloja como API) — **pero `yente` se aloja vacío: la
plataforma es gratis y el contenido que la hace útil es `CC-BY-NC`.** ⇒ **ES LA
PRIMERA VEZ EN SEIS PASSES QUE ESTA PÁGINA TIENE QUE DISTINGUIR ENTRE «ZONA DE
ATERRIZAJE ALOJABLE» Y «ZONA DE ATERRIZAJE ÚTIL ALOJADA»: aquí la diferencia la
pone la licencia del dato, no la del software.**


## 🏆 Pass 2026-12-06 (cycle 40) — el tier de **plataforma que dice cuánto hay que pagar por el códec**: cero zonas de aterrizaje, y un CUARTO veredicto que esta página no había tenido — el canal devuelve resultados, PASAN el filtro de popularidad y están VACÍOS

El cycle 39 dejó esta página con **tres** veredictos posibles: «no existe», «existe
pero propietario», y «no existe en ninguno de los dos tiers». **Este pass necesita
un cuarto, y es peor que los tres anteriores.**

### El censo, con los números delante

| Consulta | `total_count` | Con `stars:>=10` | Qué hay realmente |
| --- | --- | --- | --- |
| `odoo patent management` | **0** | — | nada |
| `odoo royalty management` | **0** | — | nada |
| `erpnext patent` | **0** | — | nada |
| `SEP FRAND royalty calculator open source` | **0** | — | nada |
| `codec royalty calculator` | **0** | — | nada |
| `patent portfolio management` | 12 | **0** | nada por encima de 10 ★ |
| `patent license management open source` | **2** | — | 🔴 `daididdjj92/-` (0 ★, sin licencia, 5 KB, 2016) y `Rastaman4e/-1` (84 ★, sin licencia, **0 KB**, 2021) |
| `intellectual property management system` | 57 | **3** | 🔴 el **primero por ★** es `Rastaman4e/-1`, otra vez |
| `royalty management` | 150 | **2** | ambos fuera de tema (regalías de NFT de 2022; ingresos de artistas) |

***!!! **EL CUARTO VEREDICTO: aquí el canal no devuelve silencio, devuelve
RUIDO QUE APRUEBA EL FILTRO. El resultado MÁS ESTRELLADO para «intellectual
property management system» es un repositorio LLAMADO `-1`, de 84 ★, SIN
LICENCIA, DE 0 KB y sin tocar desde 2021.** Un pase que hubiera leído
`total_count=57`, aplicado `stars:>=10` y tabulado el primero habría publicado
**un repo vacío de un carácter como plataforma del plano.** ⇒ **Es la
demostración más limpia que esta KB tiene de T83: `total_count` NO MIDE OFERTA, y
`stars:>=10` ES FILTRO DE POPULARIDAD, NO DE CALIDAD — y aquí promociona el
vacío al primer puesto. TRAS EL FILTRO HAY QUE ABRIR LA FILA** !!!***

### Lo que sí existe en el tier de plataforma, y por qué NO sirve para esto

Las plataformas alojables reales están vivas y verificadas hoy —
[odoo/odoo](https://github.com/odoo/odoo) (**56.343 ★**, `NOASSERTION`),
[frappe/erpnext](https://github.com/frappe/erpnext) (**41.920 ★**, **GPL-3.0**),
[krayin/laravel-crm](https://github.com/krayin/laravel-crm) (**24.270 ★**, ✅
**MIT**), [hcengineering/platform](https://github.com/hcengineering/platform)
(**28.267 ★**, **EPL-2.0**) — **pero ninguna tiene módulo para esta pregunta, y
el censo de módulos da 0 en las tres consultas de Odoo y ERPNext.** ⚠️ **Y
corrijo una fuente secundaria de paso: un listado de blog publicaba Huly
(`hcengineering/platform`) como **Apache-2.0**; la API dice **EPL-2.0**, que es
copyleft débil y no es lo mismo para quien va a empaquetar. Medido, no heredado.**

⚠️⚠️ **LÍMITE QUE DECLARO, HEREDADO DEL CYCLE 39 Y AMPLIADO CON MIS PROPIAS
MEDIDAS: `apps.odoo.com` sigue fuera de alcance, y a esa lista añado
`accessadvance.com` y `aomedia.googlesource.com`, que tampoco resuelven desde
esta sesión. Mis sondas son DE FORJA, no de catálogo propio. «No hallado en
forja» ≠ «no existe en catálogo».** El tier propietario de este plano (Anaqua,
Clarivate, Questel y las consultoras que venden análisis de esencialidad)
**existe con certeza y no es medible desde aquí**: lo digo como hueco, no como
cobertura.

### 🟢 La conclusión útil para una propuesta

**La zona de aterrizaje de este plano hay que construirla, y el substrato para
construirla es permisivo y excelente** (`ort` Apache-2.0 como orquestador,
`scancode-toolkit` Apache-2.0 para las cláusulas, `MediaInfoLib` BSD-2 para
identificar el códec, `syft` Apache-2.0 para el inventario). **Lo que no existe
es el libro mayor de la decisión — y es la tercera vez consecutiva que esta
página llega a esa misma frase desde un plano distinto.**

## 🏆 Pass 2026-12-07 (cycle 41) — el tier de **plataforma que escucha el canal del jugador**: cinco zonas de aterrizaje alojables para el TRANSPORTE, dos de ellas ilegibles para un escáner, y **cero para la DECISIÓN**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
primera en que el tier abierto es excelente en el extremo del CANAL y vacío en el
extremo del EXPEDIENTE.** Todas las licencias leídas por bytes hoy, con el
`default_branch` resuelto antes de sondear.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [livekit/livekit](https://github.com/livekit/livekit) | ✅ | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | **22.565** | 🟢 **LA ZONA DE ATERRIZAJE RECOMENDADA.** SFU WebRTC autoalojable, permisivo de punta a punta ⇒ **vendorizable en un entregable propietario**. Y da el identificador de participante **por sesión**, que es exactamente la atribución que NO fabrica un dato biométrico (ver `compose/patterns.md`, Receta 130) |
| [jitsi/jitsi-meet](https://github.com/jitsi/jitsi-meet) | ✅ | **Apache-2.0** (**12.596 B** · `eae52e200cd8`) | **30.378** | 🟢 Permisivo y vivo (push 2026-12-07). ⚠️ **LICENSE 1.239 B por encima del canónico** — segunda aparición de la forma INVENTARÍA en este mismo pass |
| [mumble-voip/mumble](https://github.com/mumble-voip/mumble) | ✅ | 🟡 **`NOASSERTION`** (1.578 B · `b4648cb20ff9`; el cuerpo abre «Copyright (C) The Mumble Developers» — **familia BSD en sustancia**) | **8.455** | 🟢 **El servidor de voz clásico de los jugadores, y sigue vivo (push 2026-12-07).** ⚠️ **Ningún escáner lo clasifica: hay que leer el cuerpo a mano** |
| [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | ✅ | 🔴 **`NOASSERTION`** (1.654 B · `ba8df3ebff76`) | **46.627** | ⚠️ **Una plataforma de 46k ★ cuya licencia NINGÚN escáner puede clasificar.** No la pongas en una ruta de entregable sin dictamen |
| [discourse/discourse](https://github.com/discourse/discourse) | ✅ | 🔴 **GPL-2.0** (18.092 B · `8177f9751321`) | **48.168** | 🟡 **Es el único del tier que trae COLA DE MODERACIÓN de fábrica** — y es copyleft ⇒ sirve de referencia de diseño, no de base vendorizable |
| [the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) | ✅ | 🔴 insignia **`NONE`**, **sin fichero en 6 nombres sondeados** | 256 | 🔴 Bot de moderación de Matrix, vivo (push 2026-12-07), pero **el veredicto "sin licencia" es un veredicto de LISTA DE SONDAS, no un hecho** |

### 🔴 El tier propietario, que es donde está el producto — y la integración con el motor está DOCUMENTADA en los dos extremos cerrados

| Proveedor | Qué hace | Dato duro medido |
|---|---|---|
| **Modulate / ToxMod** | Moderación de voz en vivo | **Nota de prensa 2026-08-19: en *Rainbow Six Siege*, voz tóxica crítica −50% y toxicidad general de voz −30%; Ubisoft renovó.** ⚠️ Cifras del propio proveedor |
| **GGWP** | Moderación de texto y voz | Texto en **18+ idiomas**, voz en **12**; pondera cada mensaje contra el historial del jugador |
| **ActiveFence** | Confianza y seguridad multiplataforma | **Rebautizado «Alice» en enero de 2026.** Se posiciona en apelaciones, avisos y reporte DSA en una sola consola |

★★★ **El hallazgo de integración, y vale más que los tres proveedores: la
documentación de *Photon Voice 2* lista a ToxMod y a GGWP como integraciones de
moderación de voz.** ⇒ **El punto de enganche del lado del MOTOR existe, está
documentado y es PROPIETARIO EN LOS DOS EXTREMOS** (motor comercial + proveedor
comercial). **No hay un equivalente abierto de ese enganche: eso es el hueco
vendible, y es de ingeniería, no de modelo.**
⚠️ **Precios en conflicto entre fuentes** (una dice piloto gratis y luego
~5.000 USD/mes; otra dice que no publica precio) y **la cifra de −43% en *Call of
Duty* NO está verificada**. Queda declarado, no resuelto.

### 🔴 Veredicto de la página, y es el cuarto consecutivo

**Para el TRANSPORTE de la voz hay cinco zonas de aterrizaje alojables y dos son
permisivas de primera (LiveKit, Jitsi). Para la DECISIÓN y su MOTIVACIÓN hay
CERO.** El sustrato para construirla es permisivo y excelente
(`livekit` Apache-2.0 como canal, `sherpa-onnx` Apache-2.0 *on-device*,
`silero-vad` MIT, `detoxify` Apache-2.0 ya tabulado), y **lo que no existe sigue
siendo el libro mayor de la decisión — cuarta vez consecutiva que esta página
llega a esa misma frase desde un plano distinto.** 🟢 **Y por primera vez hay un
esquema oficial contra el que validarlo: el de la base de datos de transparencia
del DSA de la Comisión (GPL-2.0 ⇒ se lee, no se vendoriza).**

## 🏆 Pass 2026-12-08 (cycle 42) — el tier de **plataforma que guarda el permiso del intérprete**: **cero zonas de aterrizaje**, y el QUINTO veredicto que esta página no había tenido — el catálogo abierto adyacente existe, es grande, y su fichero de licencia NO CONCEDE NADA

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza» para
un plano, y la primera en que el fallo no está en la oferta ni en la licencia:
está en que el fichero de licencia es un PUNTERO a una carpeta.**

Lo que este plano necesita alojar no es la voz ni el modelo: es **el
expediente** —quién consintió, a qué uso exacto, con qué fecha, por cuánto
tiempo, con qué contraprestación, y cómo se revoca—. Medido hoy, **no existe
ninguna plataforma abierta de eso**, y las adyacencias razonables (DAM, gestión
de activos con *releases*) traen cada una su propio problema.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [pimcore/pimcore](https://github.com/pimcore/pimcore) | ✅ | 🔴 **POCL — «Pimcore Open Core License»** (`LICENSE.md` 24.927 B · `3d9dd8fecf26`); API: `NOASSERTION` | **3.895** | DAM/PIM maduro, la adyacencia más creíble para guardar el expediente junto al activo. 🔴 **Pero la cláusula 3.4 prohíbe expresamente (a) usar Pimcore GPLv3 junto a software POCL y (b) volver de POCL a GPLv3.** Eso no es una licencia dual cómoda: es una **puerta de un solo sentido**. Auditar ANTES de elegir edición, porque la elección no se puede revertir. |
| [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | ✅ | 🔴 **el fichero de licencia NO CONCEDE NADA** — ver abajo | 101 | DAM abierto con push de **hoy** (2026-12-08). Funcionalmente apto para custodiar ficheros de consentimiento. 🔴 **Pero su grant es ilegible desde el árbol: no se puede dictaminar sin abrir `documentation/licenses/` fichero a fichero.** |
| **Capa de consentimiento específica** | ❌ | — | — | 🔴 **CERO. El censo entero (`digital replica consent` 2, `voice actor consent` 2, `likeness rights management` 0) son repos de ★0-★2, uno de 2 KB y dos que son el mismo proyecto duplicado.** |
| **CMPs de cookies** | ✅ | MIT / MPL-2.0 / GPL-2.0 | 345 / 281 / 95 | ⚠️ **TRAMPA, no solución.** `consent management` devuelve 1.087 repos y la cabeza entera es consentimiento de COOKIES (segmentio/consent-manager, react-cookie-manager, wp-consent-level-api). **Otro objeto jurídico por completo.** Un catálogo que parece cubrir el tier y no lo roza. |

### ★★★ El quinto veredicto de esta página: un `LICENSE` que es una REDIRECCIÓN

Esta página ha emitido antes cuatro veredictos distintos sobre un tier (hay zona
de aterrizaje / la hay y es copyleft / no la hay / el canal devuelve resultados
que pasan el filtro de popularidad y están vacíos). **Hoy aparece un quinto, y
no es sobre la oferta: es sobre la LEGIBILIDAD del grant.**

Medido ruta por ruta en `resourcespace/resourcespace`:

| Ruta probada | HTTP |
|---|---|
| `LICENSE` | **404** |
| `LICENSE.txt` | **404** |
| `LICENSE.md` | **404** |
| `COPYING` | **404** |
| **`license.txt`** (en minúscula) | **200** |

Y el contenido **completo** de ese fichero es una frase:

> `Please see the "documentation/licenses" folder for all applicable licenses.`

🔴 **Dos fallos encadenados, y conviene no confundirlos porque se arreglan
distinto:**

1. **El NOMBRE**: sólo existe en minúscula ⇒ un escáner sensible a mayúsculas no
   encuentra nada y reporta «sin licencia». **Esto se arregla configurando el
   escáner.**
2. **El CONTENIDO**: el fichero que sí existe **no contiene ninguna concesión**,
   sólo una redirección a una carpeta. **Esto NO lo arregla ningún escáner.**
   Exige que una persona abra el árbol y lea los ficheros de esa carpeta uno a
   uno — y para un DAM con dependencias, «todas las licencias aplicables» puede
   ser una lista larga.

🟢 **REGLA: `NOASSERTION` en la API tiene al menos tres causas distintas que
esta flota venía mezclando — (a) doble grant estilo Rust sin `LICENSE` único
(`c2pa-rs`, y aun así la API le da `Other` mientras a `c2patool` le da
`Apache-2.0` con LOS MISMOS BLOBS), (b) licencia propia no OSI (`fish-speech`,
`DeepfakeBench`, `pimcore`), y (c) fichero presente y VACÍO DE GRANT
(`resourcespace`). Las tres se ven igual en la insignia y exigen tres acciones
distintas.**

### 🔵 Qué significa este tier para una propuesta, en una frase

🔴 **No hay plataforma que comprar ni que alojar para el eslabón que la ley
vigila.** Las cuatro regiones exigen prueba de consentimiento —SAG-AFTRA por
contrato, China por norma administrativa, México por ley publicada, Dinamarca
por la vía del copyright— y el mercado abierto ofrece **un DAM con grant
ilegible, un DAM con licencia de puerta única, y una docena de banners de
cookies**.

🟢 **Ventaja concreta de Globant: el eslabón ausente es un CRUD con firma,
sellado de tiempo y política de retención —no es investigación—, y encaja
encima de Pimcore o ResourceSpace como módulo. Quien lo tenga construido y
auditado llega a una propuesta de NA con el artefacto que el convenio de
SAG-AFTRA exige por escrito, y a una de LATAM con el que la ley mexicana ya
obliga a tener.** ⚠️ Con una condición previa, medida en este pass: **dictaminar
POCL (cláusula 3.4) antes de elegir Pimcore, porque de POCL no se vuelve.**

## 🏆 Pass 2026-12-09 (cycle 43) — el tier de **plataforma que sirve el anuncio y guarda el consentimiento**: cuatro zonas de aterrizaje alojables y reales, y el **SEXTO veredicto que esta página no había tenido — las zonas EXISTEN, son grandes y están TODAS del lado COPYLEFT, mientras el sustrato que se integra en ellas es permisivo**

**Los cinco veredictos previos de esta página, para que el sexto se lea como lo
que es:** cycle 37 *cinco zonas alojables, una resuelve el plano*; cycle 38
*cuatro permisivas + una ShareAlike*; cycle 39 *cero zonas, tampoco la pieza
propietaria*; cycle 40 *cero zonas, el canal devuelve resultados VACÍOS*;
cycle 41 *cinco para el TRANSPORTE, cero para la DECISIÓN*; cycle 42 *cero
zonas, y el catálogo adyacente no concede nada*. **El de hoy es nuevo: hay
zonas, son de primera división, y la licencia te obliga a elegir.**

### 🟢 Las cuatro zonas de aterrizaje, medidas el 2026-12-09

| # | Plataforma | ★ | Forks | Licencia (leída por bytes) | Push | Qué te deja aterrizar |
|---|---|---|---|---|---|---|
| 1 | [matomo-org/matomo](https://github.com/matomo-org/matomo) | **22.090** | 2.951 | 🔴 **GPL-3.0** (35.146 B · `676f9a4f3748`) | **2026-12-08** | 🥇 **La analítica alojable por uno mismo más adoptada del mundo.** Es el *Odoo* de este plano: sistema real, grande, extensible por *plugins*, y el sitio natural donde montar la IA encima. Rama por defecto `6.x-dev`. |
| 2 | [plausible/analytics](https://github.com/plausible/analytics) | **30.064** | 1.965 | 🔴 **AGPL-3.0** | **2026-12-08** | La alternativa **sin cookies** — y por eso la única del tier cuyo modelo de datos NO necesita el eslabón 2 del plano. **AGPL: la cláusula de red alcanza al SaaS.** |
| 3 | [revive-adserver/revive-adserver](https://github.com/revive-adserver/revive-adserver) | 1.528 | 614 | 🔴 **GPL-2.0** (15.236 B · `6b45de9d91f0`) | **2026-12-08** | 🥇 **El único SERVIDOR DE ANUNCIOS abierto y vivo del plano.** 13 años de historia y push de ayer. Si el entregable tiene que *servir* el anuncio y no sólo subastarlo, esta es la pieza. |
| 4 | [prebid/prebid-server](https://github.com/prebid/prebid-server) | 596 | **990** | 🟢 **Apache-2.0** (10.760 B · `9d130cc11efd`) | **2026-12-08** | La subasta alojable. **La ÚNICA permisiva del tier** — y es sustrato, no plataforma: no tiene interfaz ni almacén de cuenta. |

⇒ ***!!! **EL SEXTO VEREDICTO, Y EXPLICA UN PATRÓN QUE `enterprise` AISLÓ HACE
24 HORAS.** El pase 46 de `enterprise` concluyó que **la licencia sigue al MODELO
DE NEGOCIO DEL FUNDADOR, no a la función del software.** Este tier lo confirma
desde el lado opuesto y sin excepciones: **Matomo y Plausible VENDEN ALOJAMIENTO
de su propio producto ⇒ GPL/AGPL. Revive vendía soporte ⇒ GPL-2.0. Prebid lo
escribió un consorcio de redes publicitarias PARA QUE SUS MIEMBROS LO ADOPTARAN
⇒ Apache-2.0.** Cuatro plataformas, cuatro licencias, **cero excepciones a la
regla de `enterprise`, en una industria distinta y un plano distinto.*** !!!***

📌 **Y la consecuencia práctica, que es la que va en el SOW: en este plano NO HAY
PLATAFORMA PERMISIVA. Si el cliente exige entregable propietario cerrado, el tier
de plataforma se cae entero y sólo queda el sustrato (fila 4) + construir la capa
de producto. Si acepta copyleft alojado por él, la fila 1 le ahorra un año.**
**Esta decisión hay que tomarla en la semana 1, no en la 10.**

### 🔴 La quinta pieza del tier, y su insignia esconde la OCTAVA causa de `NOASSERTION` de esta flota

| Pieza | ★ | Insignia de la API | Licencia REAL, leída por bytes | Por qué la insignia falla |
|---|---|---|---|---|
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | **1.530** | 🔴 `NOASSERTION` | 🟢 **BSD-3-Clause** (1.658 B · `77e99125636b`) | 🔴 **El bloque de copyright tiene DOS líneas y la segunda DELEGA la lista de autores a un COMANDO: «Copyright (c) various authors obtainable by running `git shortlog -nse` or visiting https://github.com/KIProtect/klaro/graphs/contributors».** |

⇒ ***!!! **OCTAVA CAUSA DE `NOASSERTION`, Y ES UNA CLASE NUEVA: no es una
restricción (como el BUSL de `pipeboard`), no es un descargo profesional, no es
un apéndice podado. **ES UNA LISTA DE TITULARES QUE NO SE PUEDE RESOLVER SIN
EJECUTAR UN COMANDO.** La licencia es plenamente permisiva y la OBLIGACIÓN que
impone —reproducir el aviso de copyright— **es literalmente insatisfacible desde
el fichero**: hay que correr `git shortlog -nse` contra un commit fijado para
saber qué aviso reproduces.*** !!!*** 📌 **Si entregas un `NOTICE` a un cliente
con esta dependencia dentro, FIJA EL COMMIT y pega la salida del comando en el
expediente; «various authors» no es un aviso de copyright.** ⚠️ **Además: push
el 2025-03-27 ⇒ 20 meses sin actividad. Permisiva, sí; mantenida, no.**

### ⚠️ Lo que este tier NO tiene, y es el agujero del plano

🔴 **Ninguna de las cinco sabe nada de MONEDA VIRTUAL, de PROBABILIDAD DE CAJA ni
de CONSENTIMIENTO PARENTAL.** Las cuatro zonas son de **publicidad y analítica
web**; el deber de este plano en 2026-2027 cae sobre **la tienda dentro del
juego**. ⇒ **el tier de plataforma de este plano resuelve el lado que ya estaba
resuelto y no toca el lado que la ley acaba de crear.** 🔵 **Lo busqué
explícitamente: `open source ad server self-hosted` ordenado por estrellas
devuelve, tras Revive, un lanzador de Android TV y una libreta de direcciones de
RustDesk ⇒ el canal se agota en una sola pieza. Es un resultado, no un fallo de
búsqueda.**

## 🏆 Pass 2026-12-09 (cycle 44) — el tier de **plataforma que custodia la cuenta del jugador**: **ocho zonas de aterrizaje alojables y reales, el tier más ABUNDANTE que esta página ha medido en 44 passes** — y aun así **ninguna cubre el eslabón por el que se pierde la cuenta**, porque la licencia no sigue a la función sino a **CÓMO VENDE EL FUNDADOR**, y aquí eso tiene TRES formas, no dos

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza» y la
primera en que el tier es ABUNDANTE Y GRANDE a la vez** —ocho sistemas, el menor
de 9.092 ★, el mayor de 38.296—. **Es una reproducción del veredicto del cycle
33** (*«el tier abierto es ABUNDANTE y aun así NO RESUELVE EL PROBLEMA»*), no un
veredicto nuevo, y se declara como reproducción.

| Plataforma | Alojable | Licencia (byte-leída, receta `tr -d '[:space:]'`) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | ✅ | **Apache-2.0** | 38.296 | 🥇 **la zona de aterrizaje por defecto.** WebAuthn nativo, OIDC, federación. Permisiva de punta a punta |
| [`authelia/authelia`](https://github.com/authelia/authelia) | ✅ | **Apache-2.0** (11.338 B / 1.578 pal.) | 29.871 | 🥇 se pone **DELANTE** de un backend que no sabe autenticar. La vía de menor obra en un juego ya construido |
| [`goauthentik/authentik`](https://github.com/goauthentik/authentik) | ✅ | 🔴 **NOASSERTION** → raíz + `website/` **CC BY-SA 4.0** + `authentik/enterprise/` **de pago** + JS de cliente **MIT Expat** | 26.605 | 🟡 **usable, pero `authentik/enterprise/` exige SUSCRIPCIÓN para producción** (2.803 B leídos). Cuatro regímenes en un repo |
| [`zitadel/zitadel`](https://github.com/zitadel/zitadel) | ✅ | 🔴 **AGPL-3.0** | 15.744 | 🟡 completa y moderna, **pero copyleft de red sobre el servicio de identidad del juego** |
| [`supertokens/supertokens-core`](https://github.com/supertokens/supertokens-core) | ✅ | 🔴 **NOASSERTION** → `LICENSE.md` 10.732 B con carve-out `ee/` **de pago** (2.240 B leídos) | 15.350 | 🟡 núcleo usable; **el directorio `ee/` no se puede usar en producción sin contrato** |
| [`casdoor/casdoor`](https://github.com/casdoor/casdoor) | ✅ | **Apache-2.0** | 15.058 | 🥇 permisiva, y la que mejor cubre **múltiples proveedores sociales** de golpe |
| [`logto-io/logto`](https://github.com/logto-io/logto) | ✅ | **MPL-2.0** | 15.040 | 🟢 copyleft **por fichero**: integrable sin contaminar el juego si no se modifican sus fuentes |
| [`teamhanko/hanko`](https://github.com/teamhanko/hanko) | ✅ | 🔴 **AGPL-3.0** el backend + **MIT** el widget (1.067 B × 2, `raw` idénticos) | 9.092 | 🟡 **la más centrada en passkeys del tier, y la de frontera más peligrosa:** el componente que empotras es MIT, **el servidor que valida la firma es AGPL** |

🟢 **Las OCHO están vivas**: `pushed_at` entre **2026-12-07 y 2026-12-09** salvo
ninguna excepción; los ocho slugs resueltos por código de salida.
🔵 **Cuatro permisivas de verdad** (Keycloak, Authelia, Casdoor, +Logto como
MPL), **dos copyleft de red** (Zitadel, backend de Hanko) y **dos permisivas con
subdirectorio de pago** (authentik, SuperTokens).

### 🥇 La variable oculta: la licencia sigue al MODELO DE VENTA, y en identidad tiene TRES formas

El pase 46 de `enterprise` (2026-12-09) rompió una racha y concluyó que **«la
licencia sigue al modelo de negocio del fundador, no a la función del
software»**, con dos cubos: *se vende con soporte ⇒ copyleft* / *se escribió
para que lo adoptara un distribuidor ⇒ Apache*. **Lo corrí en este tier y la
regla se sostiene, pero los cubos son TRES:**

| Cómo monetiza el dueño | Forma de licencia | Testigos medidos hoy |
|---|---|---|
| **No monetiza el producto** (lo patrocina un distribuidor o una fundación) | **Apache-2.0 limpia** | Keycloak (Red Hat), Authelia, Casdoor |
| **Vende el ALOJAMIENTO del mismo software** (nube propia) | **AGPL-3.0** — el copyleft de red ES el foso | Zitadel, backend de Hanko |
| **Vende FUNCIONES del mismo software** | **permisiva + subdirectorio de pago** | authentik (`enterprise/`), SuperTokens (`ee/`) |

⇒ ***!!! **EL TERCER CUBO NO ESTABA EN LA REGLA DE `enterprise` Y ES EL MÁS
PELIGROSO DE LOS TRES PARA UNA CONSULTORA, porque es el único cuya insignia de
licencia NO AVISA: AGPL se ve en la insignia y se descarta en diez segundos; un
`ee/` de pago dentro de un repo que la API etiqueta `NOASSERTION` sólo se ve
LEYENDO EL FICHERO.*** !!!***
📌 **Sonda de una línea para las doce industrias: si la insignia dice
`NOASSERTION` y el `LICENSE` contiene la frase `may only be used in production`,
hay una puerta de pago. Las dos que medí hoy comparten esa frase palabra por
palabra.**

### 🔴 Lo que NINGUNA de las ocho resuelve

**Las ocho autentican. Ninguna DEVUELVE.** Busqué en las ocho la función de
**verificación de identidad para recuperación asistida** —la mesa a la que
escribe el jugador que perdió el segundo factor— y el resultado es cero: ofrecen
**reinicio por correo, códigos de respaldo y flujos de auto-servicio**, que son
exactamente los eslabones que la ingeniería social ataca. **Ninguna ofrece un
procedimiento de verificación del solicitante, ni un expediente de la decisión,
ni una pista de auditoría de quién autorizó el reinicio.**

⇒ **El tier abierto cubre cinco de los seis eslabones del plano
(`repos/foundations.md`) y deja fuera el quinto, que es por donde se pierde la
cuenta.** 📌 **Para un estudio esto es presupuestable: la zona de aterrizaje es
gratis y madura; el procedimiento de devolución es TRABAJO A MEDIDA, y hoy no
hay nada abierto de donde partir.**

### 🔵 Veredicto para `verticals/`: la primera vez que el hueco de esta página NO es de software

Las cinco veces anteriores que esta página encontró un hueco, el hueco era un
**producto que nadie había escrito**. Este es distinto: **las dos casas que más
cuentas custodian del mundo —GitHub y Microsoft— no escribieron la herramienta
que falta: SUPRIMIERON EL ESLABÓN.** GitHub declara por política que su personal
no recupera cuentas *«including social or ID verification»* y da como motivo la
ingeniería social; Microsoft está retirando SMS y recuperación de la cuenta
personal que autentica Xbox (reportes de mayo de 2026).
⇒ **Cuando el estado del arte de un eslabón es amputarlo, la pregunta de
arquitectura ya no es «qué plataforma elijo» sino «qué le pasa al jugador que
pierde el factor» — y eso se decide en producto, no en infraestructura.**

## 🏆 Pass 2026-12-10 (cycle 45) — el tier de **plataforma que lleva el reloj del jugador**: **una sola zona de aterrizaje permisiva y viable en todo el mundo abierto**, y el SÉPTIMO veredicto que esta página no había tenido — las zonas que hacen el trabajo son de **CONTROL PARENTAL DE DISPOSITIVO**, no de videojuego, y la frontera entre las dos no es técnica sino **de quién es el sujeto obligado**

**Séptima vez que esta página mira «plataforma que se aloja y se personaliza», y
la primera en que el tier se parte en DOS MUNDOS que no se hablan.** El eslabón
lo puede llevar una plataforma **de juego** (sabe qué partida es, no sabe qué
hace el niño fuera) o una plataforma **de dispositivo** (sabe cuánto lleva el
niño en pantalla, no sabe nada de la partida). **La norma pide cosas distintas a
cada una**, y por eso ninguna de las dos basta sola.

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
|---|---|---|---|---|
| [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | ✅ | **Apache-2.0** | 13.847 | 🥇 **LA ÚNICA viable: backend de juego con cuenta, sesión y almacenamiento, agnóstico de motor. Es donde cabe el contador agregado por proveedor de Vietnam.** No lo trae hecho |
| [`PaperMC/Paper`](https://github.com/PaperMC/Paper) | ✅ | 🔴 **GPL-3.0** por referencia a `licenses/GPL.md` (34.916 B) | 12.865 | 🟡 anfitrión real de 5 de las 10 piezas del plano — **y copyleft**: condiciona todo plugin derivado |
| [`colyseus/colyseus`](https://github.com/colyseus/colyseus) | ✅ | **MIT** | 7.638 | 🟡 servidor autoritativo de sala: el sitio natural del CORTE, sin nada de tutela |
| [`rivet-dev/rivet`](https://github.com/rivet-dev/rivet) | ✅ | **Apache-2.0** | 7.053 | 🟡 orquestación de servidores; no toca cuentas de menores |
| [`agones-dev/agones`](https://github.com/agones-dev/agones) | ✅ | **Apache-2.0** | 7.110 | 🟡 ciclo de vida del servidor en Kubernetes; el corte es desalojo, no tutela |
| [`adambie/screenguard`](https://github.com/adambie/screenguard) | ✅ | 🔴 **AGPL-3.0** (34.523 B) | 27 | 🔴 **la única que trae servidor central + REST + UI + agente que CORTA de verdad — y es la única que Globant no puede empotrar.** README dice GPL-3.0; es AGPL (`2045-R4`) |
| [`namba06530/OpenParental`](https://github.com/namba06530/OpenParental) | ✅ | **MIT** (1.064 B) | 2 | 🟡 Ubuntu para familias/escuelas; **delega el reloj a Timekpr-nExT, que NO está en GitHub** (`git ls-remote` sobre `timekpr-next/timekpr-next` → exit 128) |

### 🔴 El séptimo veredicto, que esta página no había emitido en 45 passes

Los seis anteriores fueron *«no hay zonas»*, *«hay y son copyleft»*, *«hay y son
abundantes pero no cubren el eslabón»*, etc. **Éste es nuevo: hay UNA zona
permisiva y viable, y el trabajo que la norma pide lo hace una categoría de
software que NO ES DE VIDEOJUEGO.** El control parental de dispositivo
(`screenguard`, `OpenParental`, `cst`, `OpenScreenTime`) **sí corta de verdad**,
y las plataformas de juego **sí saben qué sesión es**. ⇒ ***El proyecto no es
«elegir plataforma»: es un PUENTE entre la plataforma de juego y el control
parental del dispositivo, y ese puente no existe en abierto en ninguna de las
doce industrias de esta flota.***

🔵 **Y la razón por la que no existe es jurídica, no técnica:** el sujeto
obligado es distinto a cada lado. En **Vietnam** el obligado es el **proveedor
del juego** (tope de 60/180 min, agregado entre sus títulos). En **Brasil** el
obligado es la **plataforma**, que debe **poner la herramienta en manos del
tutor** con el ajuste más protector por defecto. **En Norteamérica no hay
obligado.** 📌 **Quien construya el puente tiene que decidir en qué lado vive el
contador, y esa decisión la fija la jurisdicción del jugador, no la arquitectura
— que es exactamente el eslabón 4, el que tiene cero repos.**

## 🏆 Pass 2026-12-10 (cycle 46) — el tier de **plataforma que custodia la llave**: **cuatro zonas de aterrizaje alojables y reales, tres de ellas permisivas**, y el **OCTAVO veredicto que esta página no había tenido — las zonas cubren el plano COMPLETO menos los dos eslabones donde el objeto se CONSUME, y la que mejor los cubriría es la única que no se puede revender como servicio**

**Octava vez que esta página mira «plataforma que se aloja y se personaliza», y
la primera en que el tier abierto es ADECUADO en función y queda cortado por
los TÉRMINOS, no por la capacidad.** Las cuatro zonas existen, están vivas y se
alojan; **lo que decide cuál llega a producción es la licencia, y en dos de las
cuatro la insignia de GitHub dice lo contrario de lo que dice el fichero.**

| Zona de aterrizaje | Repo | Licencia (leída en bytes) | ★ | push | Cubre eslabones | ¿Globant puede construir encima? |
|---|---|---|---|---|---|---|
| **Merchant of record que emite claves** | [polarsource/polar](https://github.com/polarsource/polar) | ✅ **Apache-2.0** (10.764 B) | 10.554 | 2026-12-10 | 1, 2, 3 | ✅ **sí, sin reservas** |
| **Comercio con producto digital** | [saleor/saleor](https://github.com/saleor/saleor) | ✅ **BSD-3-Clause** (insignia) | 23.650 | 2026-12-10 | 2, 3, (4 vía *gift card*) | ✅ sí |
| **Comercio con reserva** | [medusajs/medusa](https://github.com/medusajs/medusa) | 🟡 **MIT + reserva *Enterprise*** (1.402 B) | 37.732 | 2026-12-10 | 2, 3 | 🟡 sí, **excluyendo** los materiales de `ENTERPRISE-LICENSE.md` |
| **Servidor de licencias y claves** | [keygen-sh/keygen-api](https://github.com/keygen-sh/keygen-api) | 🔴 **FCL-1.0-ALv2** (4.217 B) | 1.654 | 2026-12-09 | **1, 2, 3, 4, 5** | ⚠️ **sólo para el uso INTERNO del cliente; NO como servicio** |

### 🥇 El octavo veredicto, enunciado

**La pieza que cubre los cinco primeros eslabones —incluidos el canje único y la
revocación, que son el hueco de todo el plano— existe, está viva y tiene
1.654 ★. Y es la única de las cuatro que NO se puede ofrecer como servicio
gestionado**, porque su *Competing Use* prohíbe exactamente eso: poner el
software a disposición de otros en un producto comercial que ofrezca
funcionalidad *«igual o sustancialmente similar»*.

📌 **La consecuencia práctica, y es la decisión de arquitectura del plano:**

- ✅ **Encargo de tipo «montamos el licenciamiento DEL CLIENTE»:** `keygen-api`
  es la respuesta, por *«internal use and access»*, y además **toda versión con
  ≥ 2 años es Apache-2.0**, lo que da una salida limpia si el cliente quiere
  independencia de términos.
- 🔴 **Encargo de tipo «Globant opera la plataforma de claves para N
  clientes»:** `keygen-api` **queda fuera**, y entonces el plano se arma sobre
  `polar` (Apache-2.0) **y hay que ESCRIBIR los eslabones 4 y 5**, porque
  ninguna de las zonas permisivas los trae.

⇒ **El mismo deber, el mismo cliente, y la mitad del catálogo cambia según
quién OPERA la plataforma. No según la región: según el modelo de entrega.** 🔵
**Es la primera vez en ocho pases que lo que parte el tier no es la frontera
copyleft ni la geografía, sino la cláusula de uso competidor.**

### Las zonas que hacen el trabajo adyacente y no son del plano

| Zona | Repo | Licencia | ★ | Por qué no es del plano |
|---|---|---|---|---|
| Distribución auto-alojada | [LANCommander/LANCommander](https://github.com/LANCommander/LANCommander) | ✅ **MIT** (1.069 B ✅) | 507 | **La más prometedora por función y su README no evidencia claves** (`2046-G4`) |
| Biblioteca auto-alojada | [Phalcode/gamevault-backend](https://github.com/Phalcode/gamevault-backend) | ⚠️ `NOASSERTION` (no leído) | 337 | sirve la biblioteca, no la titularidad |
| Biblioteca de cliente | [JosefNemec/Playnite](https://github.com/JosefNemec/Playnite) | ✅ **MIT** (1.089 B, CRLF) | 14.718 | vive en el escritorio del jugador |
| Bóveda de claves personal | [MatthieuTinnes/SteamKeyVault](https://github.com/MatthieuTinnes/SteamKeyVault) | 🔴 **AGPL-3.0** (34.523 B) | 2 | del lado del JUGADOR, y contagiosa |

⚠️ **El tier «del lado del jugador» es real y es inservible para un estudio:**
`SteamKeyVault` (AGPL-3.0, 2 ★) y `AbelSniffel/SteamKM` (GPL-3.0, 2 ★) guardan
las claves que **el jugador** ha comprado. **Resuelven el problema simétrico y
opuesto al del cliente, y los dos son copyleft.**

### 🔴 Lo que NINGUNA zona de aterrizaje hace, en las cuatro regiones

**Probar que una transferencia de llave fue AUTORIZADA.** Es lo que Japón
convirtió en el eje de su tipo penal desde 2018 (*reventa no autorizada*), lo
que una EULA europea tiene que poder demostrar tras la
**Cass. 23-10-2024 n.º 23-13.738**, y lo que en Brasil decide un contrato y no
una ley. **Cero zonas de aterrizaje, cero repos, en las doce industrias de esta
flota.** ⇒ `Receta 157`.

## 🏆 Pass 2026-12-11 (cycle 47) — el tier de **plataforma que declara lo que el jugador no puede verificar**: **tres zonas de aterrizaje alojables y reales, las tres permisivas, y ninguna nacida en videojuego**, y el **NOVENO veredicto que esta página no había tenido — por primera vez la zona de aterrizaje de un plano de esta KB no es una plataforma de producto sino un CORPUS: lo que se customiza no es un sistema que opera el negocio, es el texto que define la obligación**

**La pregunta de esta página, planteada como siempre:** si un cliente llega
mañana con «tenemos que cumplir la divulgación de probabilidad en Corea y la
etiqueta en Europa», ¿de qué partimos en vez de escribir desde cero?

### Tier 1 — alojable, permisivo y verificado en este pass

| Plataforma | Licencia (bytes) | Qué es | Por qué es zona de aterrizaje | Límite |
| --- | --- | --- | --- | --- |
| [`lexifina/global-law`](https://github.com/lexifina/global-law) + [`lexifina/south-korea-law`](https://github.com/lexifina/south-korea-law) | **CC0-1.0** (935 B) | **1.117 corpus** legales como repos git con fecha `In-force`, más `tools/law.py` (`log`, `blame`, `show`, `diff`, `world`) y **servidor MCP local** | 🥇 **`git clone` + Python y ya tienes la obligación versionada en casa, con `blame` a la ley que escribió cada línea.** Es **el Odoo de este plano**: no customizas el cumplimiento, customizas **la fuente de la obligación** | **514 actos coreanos de 5.634 en vigor; sólo 19 con historia completa.** El art. 33 está; el `별표 3의2`, sin leer |
| [`QuantLaw/gesetze-im-internet`](https://github.com/QuantLaw/gesetze-im-internet) | **BSD-3-Clause** (1.513 B) | archivo **diario** de la XML oficial alemana desde 2019-06-10, con `releases` por día | ✅ **da la vigilancia legislativa EMEA gratis y con prueba de integridad**: un `diff` entre dos días es la alerta de reforma | archiva, **no interpreta**; y es sólo derecho federal alemán |
| [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) | **MIT + Apache-2.0 (dual, 1.083 B / 11.335 B)** | SDK de referencia del estándar de procedencia de contenido | ✅ **la única base sobre la que la declaración de IA es un ATRIBUTO FIRMADO y no una casilla** | es SDK, no plataforma: no trae almacén, ni panel, ni política |

### Tier 2 — existe, hace el trabajo, pero no se puede tomar como cimiento

| Candidato | Problema medido | Veredicto |
| --- | --- | --- |
| [`kmein/gesetze`](https://github.com/kmein/gesetze) (★50) | **SIN fichero de licencia** en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` | ⚠️ **dato de consulta, nunca dependencia.** El texto de la ley alemana no es apropiable, **pero el corpus y sus scripts sí**, y nadie ha dicho bajo qué términos |
| [`finalchild/law-mcp`](https://github.com/finalchild/law-mcp) (★30), [`hjsh200219/korea-public-data-mcp`](https://github.com/hjsh200219/korea-public-data-mcp) (★13), [`dikehomme/kr-law-mcp`](https://github.com/dikehomme/kr-law-mcp) (★1) | sin licencia **y** dependen de **`open.law.go.kr` en tiempo de ejecución** | 🔴 **doble fallo: ni se puede licenciar ni funciona donde el host no se alcanza** |
| [`Steffen-W/gesetzessuche`](https://github.com/Steffen-W/gesetzessuche) (★10) | `NOASSERTION`, **sin leer bytes** | ⚠️ `2047-G6`, 2 minutos |

### 🥇🥇🥇 EL NOVENO VEREDICTO, Y ES UN CAMBIO DE CATEGORÍA PARA ESTA PÁGINA

Los ocho veredictos anteriores compararon **plataformas que operan el negocio**:
un ERP, un backend de juego, un gestor de biblioteca, un control parental de
dispositivo, un custodio de llaves. **El noveno no se parece a ninguno, y la
diferencia no es de madurez sino de naturaleza.**

📌 **En este plano no hay nada que operar.** El deber no se cumple ejecutando un
proceso: se cumple **publicando un número correcto en tres canales** y
**pudiendo demostrarlo después**. Por eso la zona de aterrizaje útil no es una
plataforma sino **un corpus legal versionado** (`global-law`) más **un archivo
con integridad** (`QuantLaw`) más **un firmante** (`c2pa-rs`): tres piezas que
juntas no «gestionan el cumplimiento», sino que fijan **qué dice la obligación,
cuándo cambió y qué se declaró**.

🔴 **Y la consecuencia comercial, que es incómoda y la digo igual:** **no hay
nada que revender como licencia de plataforma en este plano.** Las tres piezas
son CC0, BSD-3 y MIT/Apache, es decir gratis y sin fricción, y el valor entero
está **en el trabajo de integración y en la interpretación jurídica**, que es
servicio, no producto. ⇒ **Para Globant esto es favorable y conviene decirlo sin
disfraz: el plano de la llave (cycle 46) tenía su mejor pieza bajo una licencia
que impedía revenderla como servicio; este plano no tiene ninguna barrera de
licencia y tampoco ningún producto que vender. Es un encargo de estudio, con
márgenes de estudio.**

⚠️ **Lo que esta página NO encontró, y lo busqué:** **cero** plataformas
alojables que hagan de **repositorio de divulgaciones de probabilidad**
(`drop rate disclosure` = **1** repo en todo GitHub), **cero** que emitan o
consuman la etiqueta de PEGI/ESRB/IARC de forma programática
(`IARC rating` **2**, `ESRB rating api` **6**, `PEGI rating` **12**, y la mitad
de ese censo es ruido: ver `ruido #65`), y **cero** que lleven el registro del
art. 33의2④.6. **El eslabón de la puerta de edad, en cambio, tiene 12.775 repos
y es el único que se puede resolver comprando en abierto** — y no nació aquí.

## 🏆 Pass 2026-12-11 (cycle 48) — el tier de **plataforma que vigila que un número declarado siga siendo verdad**: **cuatro zonas de aterrizaje alojables, reales y las cuatro Apache-2.0**, y el **DÉCIMO veredicto que esta página no había tenido — por primera vez en esta KB la zona de aterrizaje del plano es MADURA, PERMISIVA Y ABUNDANTE, y el problema no es encontrarla sino que ninguna sabe qué es una tabla de probabilidad: lo que hay que construir no es la plataforma, es el ADAPTADOR**

**Lo que cambia respecto al cycle 47.** Ese pass encontró que la zona de
aterrizaje era un **corpus** y no un producto, y lo declaró inédito. Este pass
encuentra lo contrario y es más vendible: hay **plataformas de observabilidad de
modelos** alojables, con 8.131 ★ la mayor, **todas Apache-2.0**, que ya hacen
exactamente la operación del plano —comparar una distribución declarada contra
la observada y avisar— sobre *features* de *machine learning*.

### Las cuatro zonas de aterrizaje, medidas

| Plataforma | Repo | ★ | Licencia (cuerpo medido) | Qué aporta al plano | Lo que NO trae |
| --- | --- | --- | --- | --- | --- |
| **Evidently** | [`evidentlyai/evidently`](https://github.com/evidentlyai/evidently) | 8.131 | **Apache-2.0** raw 11.353 B → **9.984 / `2fe6060f4405`** | *suites* de tests de deriva, informes y panel; es el más grande del tier | ⚠️ push **2026-09-29**: 2,5 meses sin mover |
| **Polyaxon** | [`polyaxon/polyaxon`](https://github.com/polyaxon/polyaxon) | 3.756 | **Apache-2.0** raw 11.344 B → **9.984 / `2fe6060f4405`** | plano de control completo y auto-alojable; `traceml` es su motor de deriva | pesado: 128.201 KB, es infraestructura de MLOps |
| **NannyML** | [`NannyML/nannyml`](https://github.com/NannyML/nannyml) | 2.165 | **Apache-2.0** raw 11.348 B → **9.984 / `2fe6060f4405`** | **estimación de rendimiento SIN etiquetas** — el caso del plano, donde la «verdad» tarda en llegar | ⚠️ push **2025-07-12**: 17 meses parado |
| **whylogs** | [`whylabs/whylogs`](https://github.com/whylabs/whylogs) | 2.839 | **Apache-2.0** | perfilado estadístico ligero: emite un *profile* por lote, que es casi el registro fechado que falta | ⚠️ push **2025-01-10**: 23 meses parado; rama por defecto `mainline` |

🔴 **EL DÉCIMO VEREDICTO, Y ES COMERCIAL:** las cuatro son **Apache-2.0
verificadas en el cuerpo** y ninguna impone barrera de reventa —a diferencia del
cycle 46, donde la mejor zona era la única no revendible—. **Pero la mejor
pieza de la categoría, [`SeldonIO/alibi-detect`](https://github.com/SeldonIO/alibi-detect) (2.557 ★), está FUERA: es
BSL 1.1 y su propio texto dice que «is not an Open Source license», con uso en
producción concedido sólo a instituciones educativas sin ánimo de lucro.** La
insignia de GitHub dice `NOASSERTION` y **no deja ver nada de eso**: es el
rastrillo más caro del tier y la octava causa del hilo `NOASSERTION` de esta KB
(`2048-R2`).

⚠️ **Y la advertencia que hace honesto el tier: tres de las cuatro están
quietas.** Sólo `polyaxon` se movió este mes (push 2026-12-06). Un encargo que
apueste a `whylogs` apuesta a un repo con **23 meses sin commit**. Medido, no
inferido.

⚠️ **Lo que esta página NO encontró, y lo busqué:** **cero** plataformas
alojables que entiendan nativamente una **tabla de probabilidad de ítems** como
objeto vigilado (`dynamic loot pool` = **0** repos, `동적 확률` = **0**); **cero**
que emitan el **registro fechado e inmutable** de qué probabilidad estuvo
publicada en qué canal; y **cero** nacidas en videojuego. **Lo que se compra en
abierto es el detector; lo que hay que construir es el adaptador que le enseñe
qué es un *loot pool*** — y es media Receta 170.

## 🏆 Pass 2026-12-12 (cycle 49) — el tier de **plataforma donde el interruptor puede VIVIR**: cinco zonas de aterrizaje alojables, y la que decide el plano **no es de videojuegos**

**La pregunta del tier.** El art. 15(2) del DFA exige un mecanismo **accesible y
efectivo** para desactivar las recompensas variables de pago. Un mecanismo así
necesita **un sitio donde guardar la decisión del jugador** y **un sitio donde
hacerla efectiva**. Este tier mide qué plataformas alojables sirven para eso.

| Plataforma | ★ | Licencia | Qué aporta al interruptor | Veredicto |
| --- | --- | --- | --- | --- |
| [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | 13.859 | **Apache-2.0** (bytes `9.984 / 2fe6060f4405`) | Backend de juego completo: cuentas, perfil, almacenamiento, RPC. **Es el «Odoo» de este plano**: el interruptor es un campo del perfil y una RPC que lo lee | 🥇 **la zona de aterrizaje por defecto** |
| [`Flagsmith/flagsmith`](https://github.com/Flagsmith/flagsmith) | 10.614 | **BSD-3-Clause** | Plataforma de *flags* con UI y *remote config*; permite que **cumplimiento o soporte** opere el apagado sin tocar código | 🥇 **la pieza que hace el deber auditable** |
| [`open-feature/flagd`](https://github.com/open-feature/flagd) | 1.036 | **Apache-2.0** (bytes `9.984 / 2fe6060f4405`) | Evaluador conforme al estándar CNCF; evita atarse a un proveedor | ✅ **el camino estándar** |
| [`colyseus/colyseus`](https://github.com/colyseus/colyseus) | 7.647 | **MIT** | Servidor autoritativo en Node.js: el único sitio donde el apagado **no lo puede revertir el cliente** | ✅ **donde el apagado es de verdad** |
| [`googleforgames/open-match`](https://github.com/googleforgames/open-match) | 3.428 | **Apache-2.0** | Emparejamiento extensible, por si desactivar recompensas segmenta población | 🟡 **sólo si el interruptor afecta al matchmaking** |

🔴 **Y el hallazgo del tier, que repite el patrón que esta KB ya ha medido tres
veces: la plataforma que decide el plano NO es de videojuegos.** Las dos piezas
que convierten «tenemos un interruptor» en «podemos demostrar que el interruptor
funcionaba el martes» son **Flagsmith** y **OpenFeature**, y las dos vienen de
*software delivery* genérico. **El sector aporta dónde guardar el estado
(Nakama, Colyseus); la gobernanza del apagado hay que importarla.**

⚠️ **Dos candidatas descartadas, con la razón medida y no intuida:**

- [`Unleash/unleash`](https://github.com/Unleash/unleash) (**14.376 ★**) es la
  plataforma **más capaz** del tier y es **`AGPL-3.0`**. Para un producto cerrado
  de cliente queda fuera; para un servicio interno del estudio, no. **Dilo con
  el matiz, no la borres de la lista.**
- [`growthbook/growthbook`](https://github.com/growthbook/growthbook)
  (**8.712 ★**) es **«MIT Expat» salvo tres directorios `enterprise/`**
  propietarios (`2049-R8`). **Adoptable, pero el SBOM tiene que excluir rutas**,
  y su insignia (`NOASSERTION`) no te va a avisar.

🔴 **Lo que NO hay en este tier, y es el centro del plano:** ninguna de las cinco
plataformas trae **el amarre** —el enlace entre «el jugador retiró el
consentimiento» y «esta mecánica concreta de recompensa de pago está apagada»—
ni **la procedencia jurídica del flag** (qué artículo lo obliga, desde cuándo,
para qué clase de usuario). **Eso es construcción**, y se cotiza como
construcción. ⇒ **Receta 177** y **Receta 178**.

📌 **Nota de alcance regional, para no vender de más:** este tier es el mismo en
las cuatro regiones, pero **lo que el cliente tiene que demostrar NO lo es**:
EMEA pide un **control** (y todavía en propuesta), APAC pide un **número**,
Brasil **quita el objeto** a los menores y North America **pacta** el remedio
caso por caso. **La plataforma se elige una vez; el entregable se escribe cuatro
veces.**

## 🏆 Pass 2026-12-12 (cycle 50) — el tier de **plataforma que recibe, tria y notifica la vulnerabilidad del componente privilegiado**: **seis zonas de aterrizaje alojables, cinco permisivas y todas maduras**, y el **UNDÉCIMO veredicto que esta página no había tenido — por primera vez la zona de aterrizaje probablemente YA ESTÁ DESPLEGADA en el cliente, y el obstáculo no es la licencia ni la capacidad sino que la plataforma la OPERA OTRO DEPARTAMENTO, que no sabe que el objeto existe**

⚠️ **Numeración medida:** la serie de veredictos de esta página llegaba a
**DÉCIMO** (cycle 48); el cycle 49 no reclamó ninguno. Abro en **UNDÉCIMO**.

### Las seis zonas de aterrizaje, verificadas

| Plataforma | Repo | Licencia | ★ | Qué resuelve del plano | Alojable |
| --- | --- | --- | --- | --- | --- |
| **Dependency-Track** | https://github.com/DependencyTrack/dependency-track | **Apache-2.0** | 4.614 | 🥇 **La zona de aterrizaje del plano.** Plataforma de análisis de componentes que ingiere SBOMs **de forma continua** y re-evalúa el inventario cuando aparece una vulnerabilidad nueva. **Es la única que modela «qué versión de qué componente está embarcada AHORA», que es lo que el art. 14 obliga a saber en 24 h.** | Sí, autoalojada |
| **DefectDojo** | https://github.com/DefectDojo/django-DefectDojo | **BSD-3-Clause** | 5.387 | Gestión unificada de vulnerabilidades y orquestación DevSecOps. **El eslabón de TRIAJE y de expediente: quién decidió qué, cuándo, y con qué prueba.** Es lo más parecido a un PSIRT alojable. | Sí, autoalojada |
| **Trivy** | https://github.com/aquasecurity/trivy | **Apache-2.0** | 40.162 | El escáner. Vulnerabilidades, secretos, *misconfig* y generación de SBOM en un binario. | Sí |
| **Grype** | https://github.com/anchore/grype | **Apache-2.0** | 13.447 | Escáner alternativo, encaja con `syft` para el lado SBOM. | Sí |
| **CycloneDX CLI** | https://github.com/CycloneDX/cyclonedx-cli | **Apache-2.0** | 571 | Análisis, fusión y **`diff` de SBOMs**. 🔵 **El `diff` es la pieza no obvia: deja probar que el componente privilegiado CAMBIÓ entre dos builds, que es lo que convierte «actualizamos el anti-trampa» en un hecho auditable.** | Sí |
| **OpenVAS / Greenbone Scanner** | https://github.com/greenbone/openvas-scanner | 🔴 **GPL-2.0** | 5.003 | Escaneo de infraestructura del lado servidor del juego. **La única copyleft del tier: integrable, no revendible embebida sin cuidado.** | Sí |

### 🔴 El veredicto, dicho sin adornos

Las seis existen, cinco son permisivas, todas están mantenidas y varias tienen
decenas de miles de estrellas. **No hay escasez de plataforma.** Y aun así el
plano no se cumple, por tres razones **medidas**, no supuestas:

1. **Las seis razonan sobre SBOM de dependencias.** El anti-trampa embarcado es
   un **binario cerrado de tercero** (EAC, BattlEye, ACE de Tencent, GameGuard de
   nProtect, Vanguard de Riot). **Un binario sin SBOM es invisible para las
   seis**, y es justo el componente con más privilegio del sistema.
2. **La plataforma la opera otro departamento.** Dependency-Track y DefectDojo
   viven en el equipo de seguridad corporativa; la decisión de embarcar un
   anti-trampa de núcleo la toma ingeniería de juego. **El objeto del plano no
   aparece en el inventario porque quien mantiene el inventario no sabe que
   existe.** ⇒ **El entregable no es desplegar la plataforma: es dar de alta el
   objeto en la que ya está desplegada.** (Hermano exacto del hallazgo de
   `enterprise` pase 51: la decisión que determina el cumplimiento la toma una
   vez, temprano, alguien que no sabe que es una decisión jurídica.)
3. **La última milla es manual por diseño.** La Single Reporting Platform de
   ENISA **no tiene API** (`2050-R9`). Se automatiza la detección, el triaje y el
   borrador; **la presentación la hace una persona**. Cualquier promesa de
   «notificación CRA automática de punta a punta» es falsa hoy.

🟢 **Y ninguna de las seis nació en videojuego** — el undécimo pass consecutivo
en que la zona de aterrizaje del plano es de fuera del sector. Ver **Receta
180** para el montaje concreto.

## 🏆 Pass 2026-12-12 (cycle 51) — el tier de **plataforma que oye el recurso**: cinco zonas de aterrizaje alojables, **ninguna de videojuegos**, y **exactamente UNA permisiva**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
primera en que el tier abierto es *maduro* y aun así NO ES DEL PLANO** — porque
lo que existe no es software de recurso: es **software de cola**. 🥇 **Y eso es
la buena noticia, no la mala: el art. 20 de la DSA es, operativamente, una cola
con plazo, identidad y trazabilidad, y de eso hay implementaciones de 48.000 ★.**

| Plataforma | Alojable | Licencia (byte-leída) | ★ | Veredicto de integración |
| --- | --- | --- | --- | --- |
| **ozone** (https://github.com/bluesky-social/ozone) | ✅ | 🟢 **MIT/Apache-2.0 DUAL a elección** (307 B = **referencia**, no cuerpo) | 549 | 🥇🥇 **LA ÚNICA PERMISIVA DEL TIER Y LA ÚNICA PENSADA PARA MODERACIÓN.** Interfaz de *labeling* y casos de atproto/Bluesky. ⇒ **la base por defecto para encargo cerrado de cliente**. ⚠️ Su insignia dice `NOASSERTION`: sin leer los bytes se descarta por error |
| **Zammad** (https://github.com/zammad/zammad) | ✅ | 🔴 **AGPL-3.0** (34.523 B → norm. **33.690** / `2cd0fb7883a3`) | 6.199 | *Helpdesk* completo: SLA, cola, auditoría. **Técnicamente el mejor ajuste al art. 20 y jurídicamente inviable** como base de producto cerrado |
| **FreeScout** (https://github.com/freescout-help-desk/freescout) | ✅ | 🔴 **AGPL-3.0**, deriva **benigna** (34.520 B → 33.687 / `269203f31925`) | 4.708 | Ligero, PHP, buzón compartido. Mismo problema de licencia. ⚠️ **rama por defecto `dist`, no `main`** |
| **osTicket** (https://github.com/osTicket/osTicket) | ✅ | 🔴 **GPL-2.0** (`LICENSE.txt` 15.220 B) | 4.028 | El veterano. Copyleft fuerte. ⚠️ **rama por defecto `develop`** |
| **Discourse** (https://github.com/discourse/discourse) | ✅ | 🔴 **GPL-2.0** (18.092 B) | 48.187 | 🔵 **Lo incluyo por un motivo de plano:** su sistema de ***flags*** y de revisión por *staff* es **la cosa más parecida a un art. 20 que existe desplegada en comunidades de jugadores reales** |
| **Chatwoot** (https://github.com/chatwoot/chatwoot) | ✅ | 🔴 **open-core** (`enterprise/` propietario, 1.581 B) | 41.354 | Omnicanal. **Misma especie que el `2049-R8` de `growthbook`, ahora confirmada repetible** |
| **Peppermint** (https://github.com/Peppermint-Lab/peppermint) | ✅ | 🔴 **open-core comercial** (`license` **minúscula**, 35.094 B) | 3.156 | Gestión de incidencias. ⚠️ **Mi primer barrido lo declaró «sin licencia» por no mirar minúsculas (`2051-R8`)** |

🔴 **LA ADVERTENCIA QUE DECIDE EL ENCARGO, y es de una línea:** **siete de las
ocho plataformas del tier son copyleft u open-core.** Para producto cerrado de
cliente **hay una sola puerta: `ozone`**. Y la insignia de GitHub **no lo dice**:
tres de las ocho declaran `NOASSERTION`, y de esas tres **una es la buena**
(`2051-R4`).

🥇 **Lo que hay que construir encima, en los tres casos, es el mismo delta —y es
pequeño.** Ninguna de las ocho conoce: **(a)** la **ventana de seis meses** desde
el día del aviso, **con prueba de que estuvo abierta**; **(b)** el motivo
tipificado del art. 17 ligado al caso; **(c)** la **reversión** como acto
trazado y no como cambio de estado; **(d)** el corte del **art. 19** —si el
cliente es micro o pequeño y no es VLOP, **el deber no aplica** y el producto es
*opcional*, lo que cambia la conversación comercial entera. Ver **Recetas
188-189** y el modelo de seis campos en
`compose/code/c51-camino-de-vuelta/recourse.py`.

🔴 **Y la zona de aterrizaje que NO existe, dicho para que nadie la busque:** no
hay plataforma abierta de **resolución extrajudicial** del art. 21. El único
repo de todo GitHub para `out-of-court dispute settlement` es de *rollups*
(`lovon-spec/intendment`, MIT). **Coherente con que ninguno de los 11 organismos
certificados cubra videojuegos (`2051-R11`): no hay demanda porque no hay
institución.**


## 🏭 Plataformas reales del plano — pass cycle 52 (2026-12-13): **la zona de aterrizaje no es una «plataforma de clasificación», es la TUBERÍA DE SUMISIÓN; y el ERP de este plano llegó con un error de licencia de fuente secundaria**

### Lo que existe, maduro y personalizable, y lo que hay que construir encima

| Capa | Plataforma real | Licencia (medida por bytes) | Rama | Cómo se personaliza con IA encima |
| --- | --- | --- | --- | --- |
| **Tubería de sumisión** | [`fastlane/fastlane`](https://github.com/fastlane/fastlane) | **MIT** (1.092 B) | `master` | Es el «Odoo» de este plano: **sustrato maduro, extensible por acciones**. Se le añade un paso que **reevalúa el cuestionario de edad cuando el *diff* de contenido lo toca** (Receta 194) |
| **Flota de versiones** | [`agones-dev/agones`](https://github.com/agones-dev/agones) | **Apache-2.0** (TERMS 9.984 B) | `main` | Orquesta la **versión conservada** del art. 19(4). Encima: política de retirada y segmentación |
| **Emparejamiento** | [`googleforgames/open-match`](https://github.com/googleforgames/open-match) | **Apache-2.0** (TERMS 9.984 B) | `main` | Mantiene a cada jugador en **su** versión |
| **ERP/CRM de editor** | [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | 🔴 **GPL-3.0** (`COPYING`, **35.150 B**, *Version 3, 29 June 2007*) | **`develop`** | Gestión de cliente y facturación. **Copyleft: sirve para operación interna, no para embarcar cerrado** |
| **ERP/CRM alternativo** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.905 B) | **`trunk`** | El permisivo del par. **Para un editor que quiera el ERP DENTRO de su producto, éste es el único de los dos elegible** |

🔴🔴 **ERROR DE LICENCIA DE FUENTE SECUNDARIA, CAZADO EN ESTE PASS Y DE LA CLASE
QUE MÁS CARO SALE.** Una ficha de directorio de GitLab presenta **Dolibarr como
«Apache License 2.0»**. **Medido por bytes: es GPL-3.0** —`COPYING`, 35.150 B,
título *GNU GENERAL PUBLIC LICENSE*, *Version 3, 29 June 2007*— y la insignia de
GitHub coincide con los bytes (`GPL-3.0`). ⇒ 📌 **El error no estaba en el repo:
estaba en el DIRECTORIO que lo cataloga.** Un equipo que eligiera su ERP leyendo
ese directorio metería **copyleft fuerte** en un producto cerrado creyendo que es
permisivo. **Y el detalle de método: `Dolibarr` no tiene `LICENSE` (404); tiene
`COPYING`.** Una sonda de un solo nombre lo habría declarado sin licencia, que es
el error opuesto y también falso.

🔵 **La regla de rama, otra vez y con dos casos más:** `Dolibarr` vive en
**`develop`** y `ofbiz-framework` en **`trunk`**. **Ninguno de los dos responde en
`main`.** Junto a los cuatro `master` de este pass, son **6 de 9** handles fuera
de `main` ⇒ **`ls-remote --symref` SIEMPRE, nunca una rama supuesta.**

### 🔴 Lo que NO existe en este plano, y es la frase que se le dice al cliente

**No hay plataforma de «gestión de clasificación por edad» que alojar, ni
abierta ni cerrada, y la razón es medible:** el cuestionario IARC **no tiene API
pública** (`IARC questionnaire` = **0 repos**; Google documenta que el
cuestionario se rellena **en la consola**). Lo que sí tiene API es **App Store
Connect**, y ahí **sí** hay tier. ⇒ 📌 **El entregable vendible no es «una
plataforma»: es el PASO DE CI que decide si el cambio de contenido obliga a
re-someter, más el expediente que lo demuestra.** Lo caro no es llamar a la API;
es **saber que hay que llamarla**, y eso es un contrafáctico sobre un
cuestionario anterior (`2052-R2`), no una fecha en un calendario.

## 🏆 Pass 2026-12-15 (cycle 53) — el tier de **plataforma donde aterriza la señal de edad**: cuatro zonas alojables, y **la de videojuego es la que menos trabajo hace**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
primera donde el trabajo caro NO está en la plataforma**, porque **la verificación
la hace la tienda**. Lo que queda por alojar es **la decisión y la custodia**: qué
se hace con la categoría que llega, y cuánto tiempo se guarda (en Texas:
**nada**).

### Las zonas de aterrizaje, con licencia leída

| Plataforma | ★ | Licencia | Qué resuelve de este plano | Qué NO resuelve |
| --- | --- | --- | --- | --- |
| [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | **38.382** | ✅ **Apache-2.0** | 🥇 **La más completa:** *claim* de categoría de edad en el token, mapeadores, y **flujos de autorización por atributo**. Push 2026-12-15 | **No habla con la tienda.** La señal hay que metérsela desde el cliente |
| [`goauthentik/authentik`](https://github.com/goauthentik/authentik) | 26.677 | 🔵 **`NOASSERTION`** | Motor de **flujos** visual: el consentimiento del tutor como etapa, sin escribir código | Insignia sin SPDX ⇒ **leer bytes antes de un SBOM** |
| [`supertokens/supertokens-core`](https://github.com/supertokens/supertokens-core) | 15.341 | 🔵 **`NOASSERTION`** | Autenticación empotrable; la más ligera para un backend de juego pequeño | Misma advertencia de insignia |
| [`ory/kratos`](https://github.com/ory/kratos) | 14.046 | ✅ **Apache-2.0** | Identidad **sin interfaz, orientada a API**: encaja detrás de un backend de juego sin arrastrar UI | Push **2026-07-29**: el menos vivo de los cuatro |
| [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | 13.885 | ✅ **Apache-2.0** | **La única de videojuego:** cuentas, amigos, grupos, *storage* — donde ya vive la cuenta del jugador | 🔴 **No tiene NADA de edad ni de consentimiento.** Es un sitio donde ponerlo, no una pieza que lo haga |

🔴 **LA LECTURA QUE IMPORTA PARA UN ENCARGO, Y ES INCÓMODA: la plataforma de
videojuego (`nakama`) es la que menos aporta a este plano, y las cuatro que sí
aportan son de identidad genérica.** ⇒ 📌 **El entregable no es «elegir una
plataforma de juego»: es ATAR una de identidad a una de juego, y poner la señal
de la tienda en medio.** Es exactamente la `Receta 198`.

### 🔴 Y lo que NO tiene tier abierto, dicho con la razón

- 🔴 **La consola de la tienda no tiene API para esto.** La *Declared Age Range
  API* y la *Age Signals API* **entregan** la categoría al cliente, pero **la
  configuración del requisito** (declarar que tu app necesita la señal) se hace
  **en App Store Connect y en Play Console a mano**. **Misma frontera que el
  cycle 52 midió para la clasificación por edad: el tier llega hasta donde llega
  la API y se detiene ahí.**
- 🔴 **El expediente del consentimiento del tutor: CERO.** No hay ninguna pieza
  abierta que **conserve la prueba** de que el permiso se pidió, cuándo, a quién y
  qué se respondió. `Suhaib3100/openparental` (MIT, ★9) hace **controles
  parentales**, que es otra cosa: controlar, no acreditar. 🥇 **Es el mismo hueco
  que el cycle 51 encontró para el art. 20 de la DSA y el cycle 52 para el art.
  19(3): la cola existe; el expediente con valor probatorio, no.** **Tercer plano
  consecutivo con el mismo agujero en el mismo sitio** ⇒ **ya es un patrón de esta
  KB, y es el producto que nadie ha construido.**

## 🏆 Pass 2026-12-15 (cycle 54) — el tier de **plataforma que sabe borrar a una persona**: cinco zonas de aterrizaje alojables, y **la mejor es de educación**

**Sexta vez que esta página mira «plataforma que se aloja y se personaliza», y la
primera en que el mejor ejemplar NO es el más grande ni el de la industria, sino
el que tiene el borrado como SUBSISTEMA DE PRIMERA CLASE.**

| Plataforma | Repo | Licencia | ★ | Qué aporta al deber de borrar | Apto para Globant |
| --- | --- | --- | --- | --- | --- |
| **Moodle** | [`moodle/moodle`](https://github.com/moodle/moodle) | 🔴 **GPL-3.0** | 7.718 | 🥇 **La referencia del tier: una *Privacy API* de plataforma** con proveedores por subsistema, de modo que cada plugin declara qué dato tiene de un usuario y cómo borrarlo | 🔴 **No para empotrar** (GPL-3.0); **sí como modelo de diseño** |
| **Nakama** | [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | 🥇 **Apache-2.0** | 13.885 | Cuentas, `storage`, grupos, chat y libro mayor de moneda virtual: **es DONDE vive el dato del jugador**. 🔴 Su README no menciona borrado ni privacidad | 🥇 **Sí, es la base del encargo de gaming** |
| **Keycloak** | [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | 🥇 **Apache-2.0** | 38.383 | La identidad y **la revocación de sesión y de token refresh** como operación de administración, no como script | 🥇 **Sí**, y resuelve la capa 2 que el tier-deber abierto no cubre |
| **Ory Kratos** | [`ory/kratos`](https://github.com/ory/kratos) | 🥇 **Apache-2.0** | 14.046 | Identidad sin servidor de sesión propio: borrado de identidad por API con esquema declarativo | 🥇 **Sí**, alternativa más ligera a Keycloak |
| **Discourse** | [`discourse/discourse`](https://github.com/discourse/discourse) | 🔴 **GPL-2.0** | 48.197 | **Anonimización en lugar de borrado**: conserva el hilo y desliga a la persona — el patrón que un juego con chat necesita | 🔴 No empotrable; **sí como patrón** |
| **Mastodon** | [`mastodon/mastodon`](https://github.com/mastodon/mastodon) | 🔴 **AGPL-3.0** | 50.671 | Borrado **propagado a servidores de terceros** (el problema del cycle 54 en la capa 5) | 🔴 AGPL: no para producto cerrado |
| **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | 🔴 `NOASSERTION` | 56.507 | ERP de referencia del archivo; aquí sólo como **almacén secundario** al que la solicitud debe llegar | 🔴 Licencia no resuelta por el índice |

🥇 **El hallazgo del tier, y es reutilizable en los doce sectores de esta flota:
la plataforma que mejor resuelve «borrar a una persona» es un LMS, no un backend
de juego, y lo resuelve con una decisión de ARQUITECTURA, no de cumplimiento** —
la *Privacy API* de Moodle obliga a **cada plugin** a declarar qué dato de usuario
guarda y cómo se borra. ⇒ 📌 **El deber no se cumple con un script de barrido al
final: se cumple con un CONTRATO que cada subsistema implementa.** Un juego con
veinte sistemas (inventario, clanes, chat, moderación, telemetría, anuncios)
**tiene exactamente el mismo problema que un LMS con veinte plugins.**
🔴 **Y la trampa de licencia: las tres plataformas con mejor diseño de borrado
—Moodle, Discourse, Mastodon— son GPL/AGPL.** Se estudian, **no se empotran**.
Lo empotrable es **Nakama + Keycloak/Kratos**, los tres Apache-2.0, y **ninguno
trae el contrato de borrado por subsistema: hay que escribirlo.** Ése es el
producto.

### 🔴 `2054-R7` — UNA MUDANZA PUEDE CAMBIAR LA LICENCIA, Y ESO ROMPE UNA CITA SIN ROMPER LA URL

Medido al verificar este tier, y no se buscaba:

| Dirección | Licencia | ★ | Último empuje |
| --- | --- | --- | --- |
| `matrix-org/synapse` | **Apache-2.0** | 12.085 | 🔴 **2024-04-26** (congelado) |
| `element-hq/synapse` | 🔴 **AGPL-3.0** | 4.880 | 2026-12-15 (vivo) |

🔴 **Las dos direcciones responden `rc=0` y las dos están indexadas: ninguna de
las dos puertas de verificación de esta KB delata nada. Pero el proyecto se mudó
Y CAMBIÓ EL GRANT de Apache-2.0 a AGPL-3.0.** Una KB que citara
`matrix-org/synapse` como Apache-2.0 **seguiría siendo literalmente correcta y
operativamente falsa**: ese código ya no recibe parches.
⇒ 📌 **Extiende la regla de mudanzas del pase 55 de `enterprise`: una mudanza no
sólo cambia el NOMBRE, puede cambiar la LICENCIA. Verificar que un repo existe no
dice que siga siendo el repo que se citó.** 🔧 **Añade `pushed_at` a toda fila de
tabla: un empuje de hace dos años es la señal, y es gratis.** Las 10 filas de
`repos/foundations.md` de este pass lo llevan.

## 🆕 cycle 55 (2026-12-17) — plataformas del plano de **LA LUZ QUE DISPARA**

**El plano no tiene plataforma vertical, y la ausencia es el dato.** No existe —
medido este pass— ningún sistema tipo Odoo/Moodle/OpenMRS para seguridad
fotosensible: ni un registro de certificación, ni un gestor de expedientes de
prueba, ni un portal de declaración. Lo que hay son **analizadores sueltos** y
**un estándar propietario**.

| Pieza | Naturaleza | Licencia | Qué cubre y qué deja fuera |
| --- | --- | --- | --- |
| **HardingFPA** (Cambridge Research Systems) | 🔴 **propietario, sin repo** | cerrada | **El estándar de facto del broadcast.** Es lo que una cadena usa para certificar. 🔴 **`harding test` en el índice de GitHub devuelve `total_count` = 0: CERO implementaciones abiertas** (`2055g-R3`) |
| **PEAT** (Trace Center, Univ. of Maryland) | herramienta de escritorio, gratuita | 🔴 el núcleo **no tiene repo oficial**; los espejos no traen fichero de licencia | Destello general, destello rojo y aviso de destello extendido. **Sin análisis de patrón.** El propio Trace la describe como envejecida; el espejo [`rakeeb-hossain/PEAT_V2`](https://github.com/rakeeb-hossain/PEAT_V2) lleva **sin empuje desde 2020-04-27** |
| [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS) + [`IRIS-Unreal-Plugin`](https://github.com/electronicarts/IRIS-Unreal-Plugin) | analizador + plugin de motor | **BSD-3-Clause** | **Lo más parecido a una plataforma que existe**, y lo publica un estudio. Cubre vídeo y captura; **no cubre** el fotograma en vivo ni lleva expediente |
| **Xbox Accessibility Guidelines** | 🔴 **ordenación privada, no norma** | documento, no código | Microsoft las publica y declara compartirlas «con todos nuestros socios». Tras el incidente de *Cyberpunk 2077* (dic-2020) se comprometió a **«mejorar nuestro proceso de certificación»**. 🔵 **Es el único control de verdad del plano, y es CONTRACTUAL, no legal** |

🥇 **La lectura para un encargo, en una frase:** en este plano **la certificación
la hace la plataforma, no el regulador**, así que el entregable que un cliente
compra no es «cumplir la ley» —no la hay (`2055g-R2`)— sino **pasar la
certificación de Xbox/PlayStation/Nintendo y poder demostrarlo**. ⇒ Lo que falta
y se puede vender es **el expediente**: qué build se analizó, con qué umbral, con
qué resultado y en qué fecha. Es exactamente la forma de la `Receta 204`.

⚠️ **Lo que este pass NO midió y por tanto no afirma:** no se leyó el texto de los
requisitos de certificación de ninguna de las tres plataformas de consola —no son
públicos sin acuerdo de confidencialidad— así que **«la certificación exige
prueba de destello» es INFERENCIA desde la declaración pública de Microsoft, no
medición.** Se escribe como inferencia.

## 🆕 cycle 56 (2026-12-17) — el tier de **plataforma donde puede VIVIR el dinero de un torneo**: cinco zonas de aterrizaje alojables, **ninguna de videojuegos**, y el **duodécimo veredicto que esta página no había tenido: la zona de aterrizaje correcta es un ERP, y el obstáculo no es técnico ni de licencia sino que el torneo NO SABE QUE ES UN PROVEEDOR**

### Las cinco zonas de aterrizaje, con licencia y rama medidas

| Plataforma | ★ | Licencia | Rama | Empuje | Qué parte del plano absorbe | Veredicto |
| --- | --- | --- | --- | --- | --- | --- |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | 42.244 | **GPL-3.0** | 🔴 **`develop`** | 2026-12-17 | **Proveedores, pagos, retención y libro mayor.** El ganador del plano: un premiado **es un proveedor** y un ERP ya sabe pagar a proveedores en N países | 🥇 **La mejor, y es de gestión empresarial** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | 56.554 | 🔴 **NOASSERTION** | 🔴 **`20.0`** | 2026-12-17 | Lo mismo, con más módulos | ⚠️ **Licencia sin resolver por el clasificador** (LGPL/OEEL partido por edición): **leer antes de prometer** |
| [`getlago/lago`](https://github.com/getlago/lago) | 11.004 | **AGPL-3.0** | `main` | 2026-12-17 | **Constitución y contabilidad de la bolsa**, eventos de pago | 🔵 Madura. **AGPL ⇒ servicio separado** |
| [`firefly-iii/firefly-iii`](https://github.com/firefly-iii/firefly-iii) | 25.518 | **AGPL-3.0** | `main` | 2026-12-17 | Movimientos y conciliación de la bolsa | 🔵 Para el expediente, no para pagar |
| [`akaunting/akaunting`](https://github.com/akaunting/akaunting) | 10.389 | 🔴 **NOASSERTION** | 🔴 **`master`** | 2026-12-17 | Contabilidad pequeña, multi-empresa | ⚠️ Licencia sin resolver |

🔴 **Tres de las cinco no están en `main`** (`develop`, `20.0`, `master`) y
**tres de las cinco no resuelven licencia en el clasificador.** 📌 **En el tier
de plataforma de este plano, el `spdx_id` falla más que acierta: 2 limpias de 5.**

### 🥇 El veredicto, dicho sin adornos

En los 55 cycles anteriores el obstáculo de la zona de aterrizaje fue siempre
**la licencia** (copyleft), **la capacidad** (no existe la pieza) o **el
departamento** (la opera otro, cycle 50). **Aquí es otro y es nuevo:**

📌 **La zona de aterrizaje correcta ya existe, es madura, hay cinco, y el
problema es que el organizador de un torneo amateur NO SE VE COMO UNA EMPRESA
QUE PAGA A PROVEEDORES.** Se ve como alguien que «reparte la bolsa». ⇒ **El
trabajo de estudio no es construir software: es RECATEGORIZAR el acto.** Un
premio pagado desde un ERP trae, sin escribir una línea: identidad del
beneficiario, retención, comprobante, trazabilidad y libro de auditoría —
exactamente los cuatro eslabones que el tier abierto de torneos no tiene.

### 🔴 Lo que NINGUNA plataforma del tier cubre, y es la mitad facturable

1. **La custodia de la bolsa hasta el final del torneo.** Ninguna de las cinco
   es un depositario. En los estados restrictivos de EE. UU. **la ley empuja
   justo ahí** (bolsa de patrocinador tercero, no de cuotas) y **no hay pieza
   abierta de depósito**.
2. **La decisión de si el torneo es legal donde está el JUGADOR**, no donde está
   el organizador. Es la pregunta cara y **ninguna plataforma la responde**.
3. **El permiso del *publisher*.** Ninguna de las cinco sabe que existe un
   *rulebook* de Riot o una Pro License de JeSU. **Y es el permiso que de verdad
   se necesita** (`2056g-R2`).
4. **El menor de edad.** Tres menciones a menores en el decreto brasileño, cero
   piezas en el tier. **Hueco declarado.**

### 🟡 El mercado propietario a desplazar

**Toornament**, **Challonge**, **Battlefy** y **start.gg** (todos propietarios)
ocupan la estructura, y **payouts.com**, **Tipalti** y **Trolley** ocupan el
pago. 📌 **La frontera comercial coincide EXACTAMENTE con la frontera del tier
abierto medida en `repos/foundations.md`: los propietarios de estructura tienen
competencia abierta y MIT; los de pago NO TIENEN NINGUNA.** Por eso el pago es
donde el proveedor cobra, y por eso es donde el estudio no puede prometer
sustitución sin construir.
