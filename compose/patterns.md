---
industry: gaming
region: Global
updated: 2026-12-24
---

## 🆕 Receta 229: **El `assist_profile` que ningún anti-trampa tiene** (Global) — declarar la tecnología asistiva ANTES de que el detector la vea

**Medido antes de recetar.** Los dos anti-trampas abiertos más usados **no nombran
el concepto humano ni una vez**, con **control positivo VERDE** en los mismos
ficheros:

| Token (frase exacta) | `GrimAnticheat/Grim` | `NoCheatPlus/NoCheatPlus` |
| --- | --- | --- |
| `"accessibility"` | **0** | **0** |
| `"assistive technology"` | **0** | **0** |
| `"disabled player"` | **0** | **0** |
| `"adaptive controller"` | **0** | **0** |
| `"switch access"` | **0** | **0** |
| **CONTROL `check`** | ✅ **433** | ✅ **392** |
| **CONTROL `player`** | ✅ **627** | ✅ **283** |
| **CONTROL `violation`** | ✅ **151** | ✅ **103** |

🔴 **Y el cohorte se LEYÓ, no se contó** (regla `68-L2` de `enterprise`): los
conteos crudos **no eran cero** —`accessib` daba 23 y 11, `disab` 116 y 43— y
**todos son homógrafos**: `accesswidener` de Fabric, `setAccessible` de la
reflexión de Java, y `disable`/`disabled` de configuración. **Contar habría dicho
«sí lo nombra»; leer dice que no.**

**La receta.** No se parchea el anti-trampa (es GPL-3.0: se lee, no se enlaza). Se
mete un **estado declarado aguas arriba**, del lado permisivo:

1. **Sustrato** — `libsdl-org/SDL` (**Zlib**, 884 B `1c040b8271b3`): es el único
   punto por el que pasan mando, teclado y HID, y es **embarcable**.
2. **Firma del dispositivo** — enumerar VID/PID por `SDL_GameController`; para el
   Xbox Adaptive Controller, la forma canónica abierta es
   `gdsports/xac_joystick_pipico` (**MIT**, 1.078 B `caa08fe9deb3`).
3. **Estado** — `assist_profile { device_signature, declared_at, attested_by,
   expires_at }`, firmado por la plataforma de identidad del estudio
   (`keycloak/keycloak`, **Apache-2.0**, 11.358 B `cfc7749b96f6` — reproducido
   este pase).
4. **Cola** — separar **cola asistida** de **cola competitiva** (es la decisión de
   producto, no de cumplimiento) con `googleforgames/open-match` (**Apache-2.0**).
5. **Y el paso que hace la diferencia jurídica:** el `assist_profile` se adjunta al
   **expediente de apelación**, no al motor de detección. El anti-trampa sigue
   marcando; lo que cambia es que **la apelación se resuelve con un dato previo al
   baneo y no con la palabra del jugador** — que es exactamente lo que faltó en
   los tres incidentes de 2026.

⚠️ **Lo que esta receta NO resuelve, dicho por delante:** no impide el baneo. Los
tres casos medidos (CoD, ARC Raiders, Apex) se resolvieron —cuando se
resolvieron— **por presión pública**. Sin deber regional, el `assist_profile` es
**prueba**, no **derecho**.

---

## 🆕 Receta 230: **El dictamen de ámbito de la EAA en cuatro preguntas** (EMEA) — el entregable no es software, es saber si el cliente está dentro

**Medido en texto PRIMARIO** (espejo `lexifina/european-union-law`, primera lectura
de EMEA en 36 pases; `eur-lex` sigue en `connect_rejected` 403):

1. **¿Es tecnología asistiva?** → **art. 3 (37)**, `art-003.md` (**10.813 B**,
   `9ba3aa950c28`). La definición cubre *«any item, piece of equipment, service or
   product system including software»* que mantenga o mejore capacidades
   funcionales. **Un QuadStick y un remapeador entran.**
2. **¿Es el cliente un sujeto en ámbito?** → **art. 3 (38)** (sistema operativo) y
   **(39)** (hardware informático de uso general: PC, portátil, smartphone,
   tableta). 🔑 **La plataforma y el SO SÍ; el juego NO está nombrado — 0 de 4
   ficheros, control positivo verde.**
3. **¿Qué requisito exactamente?** → **art. 4 (1)-(3)**: **todos** remiten al
   **Anexo I**. ⚠️ **El espejo no trae anexos: esta pregunta NO se puede cerrar por
   este canal, y la propuesta debe decirlo en vez de fingir.**
4. **¿Hay salida?** → **art. 4 (5)**: **microempresas de servicios exentas**; y
   **art. 4 (9)**: la Comisión puede completar el Anexo I con actos delegados
   *«such as requirements related to interoperability»* ⇒ **la propia Directiva
   admite que el requisito de interoperabilidad puede no ser autoejecutable.**

**Entregable:** un árbol de decisión de cuatro nodos + la cita del artículo en
cada uno + **la declaración expresa del nodo 3 como no verificado**. Es vendible
tal cual, y es honesto tal cual.

---

## 🆕 Receta 231: **La escalera v2.1 y el verificador de doble corte** (Global) — cómo auditar licencias sin que el instrumento propio invente datos

**Por qué existe:** la **v2** se nominó para re-auditar **las doce industrias** y
falló **cuatro veces** en este pase, **tres de ellas a favor del badge de GitHub**
(`AutoHotkey` GPL-2.0 publicado como GPL-3.0; `SDL` Zlib como INDETERMINADO;
`xdotool` BSD-3 como INDETERMINADO).

**Las piezas, con test y sin red:**

- `escalera_anclada_v2_1.py` — lee la **versión** de la GNU en la **ventana de
  título** (título + 2 líneas), añade peldaños **Zlib** y **BSD-2/3 por cláusula**,
  y devuelve **`"DESCONOCIDO"`** en vez de `None` para que nadie lo imprima como
  «no». **11 tests, incluidos 3 de no-regresión de la v2.**
- `doble_corte.py` — publica **toda** cifra de bytes en sus dos convenciones
  (`crudo` / `rstrip`) y **marca la fila de control**: si `delta == 0`, el fichero
  **no distingue** las convenciones y **no puede validar ninguna**.
- `censo_orillas.py` — metadatos por **`search/repositories`** (no por
  `repos/{owner}/{repo}`, que da **403** fuera de los repos adjuntos) + bytes por
  `raw.githubusercontent.com`; distingue **`422` (el slug NO EXISTE)** de
  **`ENUM=0` (no hay fichero)**, que son dos hechos distintos.

**Cómo se usa en una auditoría de cliente, en orden:**

```
python3 -I escalera_anclada_v2_1.py          # 11 tests en verde, sin red
python3 -I censo_orillas.py owner/repo ...   # censo con licencia por BYTES
python3 -I doble_corte.py <url> ...          # reproducir un valor publicado
```

🔑 **Y la regla que esta receta impone a todas las demás recetas de licencia de
esta KB:** una cifra de bytes **sin su corte** no es reproducible, y una fila que
reproduce **no valida la convención** salvo que haya **al menos un fichero sin
salto final** en el lote. Este pase tiene tres: `NoCheatPlus` (35.819 B),
`Pryaxis/TShock` (35.146 B) y `AreWeAntiCheatYet` (1.069 B), todos **delta 0**.


## 🆕 Receta 226: **El `delegation_state` que Nakama no tiene** (Global) — un estado, un reloj y una atestación sobre primitivas que ya existen

**Medido antes de recetar:** `heroiclabs/nakama` → `server/core_account.go`
(**32.916 B, `sha256₁₂ faec09932f8c`** — 🔁 **reproduce exactamente** lo publicado
por el `cycle 61`) contiene `disable_time` **×4**, `DeleteAccount`, `ExportAccount`
— y **`on_behalf`, `delegat`, `automation`, `bot_account`, `is_bot`, `agent_play`,
`assisted`, `macro`, `proxy_play` = 0**. Igual en `server/core_session.go`
(**3.677 B, `f5bb30b3374b`**) y en `keycloak` →
`UserRepresentation.java` (**8.286 B, `a6beccbca2d7`**). **No falta biblioteca:
falta estado.**

**Piezas, todas verificadas por bytes este pase:**

| Capa | Pieza | Licencia (bytes) | Qué aporta |
| --- | --- | --- | --- |
| Backend de cuenta | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | ✅ Apache-2.0 (11.358 B, `cfc7749b96f6`) | `disable_time`, `ExportAccount`, `DeleteAccount` como primitivas del estado |
| Atestación firmada | [keycloak/keycloak](https://github.com/keycloak/keycloak) | ✅ Apache-2.0 (11.358 B, `cfc7749b96f6`) | Emisión y revocación del permiso, con caducidad |
| Entrada / remapeo | [godotengine/godot](https://github.com/godotengine/godot) | ✅ MIT (1.149 B, `b0435e3b3e4e`) | Donde el jugador declara el dispositivo |
| Colas | [googleforgames/open-match](https://github.com/googleforgames/open-match) | ✅ Apache-2.0 (11.345 B, `ae990e18adda`) | Separar asistido de competitivo **sin expulsar** |
| Especificación del detector | [GrimAnticheat/Grim](https://github.com/GrimAnticheat/Grim) | 🔴 GPL-3.0 (35.149 B, `3972dc9744f6`) | **Se LEE, no se enlaza** |

**Cómo se cablea:**

1. **El titular declara**, en Keycloak, una delegación con cuatro campos que las
   normas de NA ya exigen para que una designación sea oponible (`cycle 61`,
   `GS 36F-4`): **alcance**, **caducidad**, **revocable en todo momento** y
   **consentimiento afirmativo y distinto** — *fuera* del EULA, nunca dentro.
2. **Nakama guarda el estado** junto a `disable_time`: `delegation_state` con
   `{titular, agente, alcance, expira_en, revocado_en, motivo}`. Es un campo, no
   un subsistema: las transiciones ya existen.
3. **Keycloak emite una atestación firmada** por sesión, y el juego la adjunta al
   *handshake*. **El anti-trampa recibe un hecho en vez de adivinar.**
4. **Open Match lee la atestación y encola aparte.** 🥇 **Ésta es la pieza que
   convierte la receta en producto: la salida de los dos baneos documentados no era
   «permitir» ni «expulsar», era UNA COLA DISTINTA.**
5. **Godot expone el perfil de entrada** y marca si sustituye un movimiento físico
   (hardware asistivo) o si decide por el jugador (automatización) — **la única
   distinción operativa que existe, y la escribió una guía de juego limpio**.
6. **Revocación:** `revocado_en` apaga la atestación sin tocar la cuenta. El
   titular recupera el mando sin pasar por soporte.

🔴 **Lo que esta receta NO resuelve, dicho por delante:** no da **ninguna
protección jurídica**. En las cuatro regiones la frontera la sigue trazando el
EULA, y en Corea del Sur el *boosting* **comercial** es delito con independencia de
lo bien atestado que esté. **Esta receta reduce el falso positivo y la expulsión
injusta; no legaliza nada.**

---

## 🆕 Receta 227: **La escalera de licencia que no miente sobre godot** (Global) — auditoría de licencia por bytes con la VÍA publicada junto al veredicto

**El problema, medido:** la escalera anclada al título de `enterprise` 67
(`67-L1`) **falla en 3 de 8 repos reales (37,5 %)** — y falla en
`godotengine/godot`, **122.656 ★**, el repo más importante de esta KB.

**Las dos causas, con su byte:**

- **La línea 1 puede estar vacía.** Apache-2.0 circula en **tres** formas:
  **11.345** (`ae990e18adda`), **11.357** (`c71d239df917`) y **11.358**
  (`cfc7749b96f6`). La diferencia 11.357→11.358 está en el **offset 0** (`cmp`:
  *differ: char 1, line 1*). En la forma de 11.358 B —**3 de 5 repos Apache
  medidos**— `lines[0]` es la cadena vacía.
- **El MIT canónico no tiene título.** `godot` (1.149 B) y `rlcard`
  (`LICENSE.md`, 1.075 B) **abren con la línea de copyright**. La API declara
  `MIT`; la v1 devolvía `INDETERMINADO`.

**La pieza:** `compose/code/c62-el-agente-que-juega-por-ti/escalera_anclada_v2.py`
— **MIT-compatible, sin dependencias, con tests que se corren por defecto**.

**Cómo se usa en una auditoría de estudio:**

```
printf '%s\n' owner/repo1 owner/repo2 | python3 -I escalera_anclada_v2.py --medir
```

Devuelve, por repo: **rama real** (`ls-remote --symref`), **fichero**, **bytes**,
`sha256₁₂`, **peldaño**, **VÍA** (`titulo` / `clausula-de-concesion`),
**`completo`** y **forma conocida**. Cuatro reglas que la hacen utilizable:

1. **Descarta blancos antes de anclar** (si no, falla la forma Apache más común).
2. **Cae a la cláusula de concesión** si el ancla es un copyright (MIT canónico).
3. **`es_texto_completo` viaja al lado del peldaño:** `ml-agents` (572 B,
   `21169a6cd5de`) devuelve Apache-2.0 **y** `completo=False`, porque es un
   **AVISO**, no la licencia. **Un peldaño correcto sobre un fichero que no es la
   licencia sigue siendo una respuesta sobre otra cosa.**
4. **Compara contra el CONJUNTO de formas**, nunca contra una: una forma inédita
   se **anota**, no descarta el repo.

🥇 **Cierra la deuda `2067-G2`:** sobre `frappe/erpnext` `license.txt` (título en
L1, **35.149 B crudo**) la escalera da **GPL-3.0, no AGPL**. **La re-auditoría de
12 industrias nominada por `energy` puede proceder en ese punto** — pero **con la
v2**, porque la v1 habría devuelto `INDETERMINADO` en todo MIT canónico y en la
forma Apache de 11.358 B.

⚠️ **Y la trampa que esta receta obliga a mirar:** `minerllabs/minerl` → API
`NOASSERTION`, bytes **`Attribution-NonCommercial-ShareAlike 4.0`** (20.850 B,
`e66c269d4819`). **NO ADOPTABLE.** Quien audite por badge y no por bytes adopta un
**no comercial** creyendo que no hay licencia declarada.

---

## 🆕 Receta 228: **La cola que no expulsa** (North America · LATAM) — el entregable mínimo que un estudio puede vender hoy en dos regiones con dos argumentos distintos

**Por qué dos regiones y no una:** el trabajo es el mismo y **el argumento de
venta no**.

- 🇺🇸 **NA:** CVAA deja los mandos **fuera de ámbito**, así que esto **no es
  cumplimiento**: se vende como **riesgo reputacional ya materializado** —
  RICOCHET baneando a un jugador del QuadStick (revertido), ARC Raiders baneando
  de forma permanente a usuarios de mandos de accesibilidad.
- 🌎 **LATAM:** la reglamentación brasileña del Marco Legal pide accesibilidad en
  los **mecanismos de protección y seguridad**. 🥇 **Aquí sí se cita la norma** —
  con su límite dicho: **«sempre que possível»** y sólo para el público
  **infantojuvenil**.

**Las tres piezas, en orden de coste creciente:**

1. **Ruta de apelación con inversión de la carga** (*días*). Hoy el expulsado
   demuestra su inocencia. Se invierte: ante un perfil de entrada declarado, el
   baneo **se suspende, no se aplica**, hasta revisión humana. **Es política, no
   código, y es lo que habría evitado los dos casos documentados.**
2. **Perfil de entrada declarado** en Godot (MIT) (*semanas*), distinguiendo
   **sustituye-un-movimiento** de **decide-por-el-jugador**.
3. **Cola separada** en Open Match (Apache-2.0) (*un trimestre*), con la
   atestación de Keycloak. **Ni permitir ni expulsar: emparejar aparte.**

🔴 **Lo que no se promete:** `Grim` (GPL-3.0) **no se puede derivar** para esto sin
liberar el derivado, y un anti-trampa público es un anti-trampa resuelto para el
tramposo. **La lógica de detección hay que escribirla; de `Grim` sólo se lee la
especificación.** 📌 **Por eso el tier comercial de anti-trampa no tiene
competencia abierta, y por eso esta receta empieza por la política y no por el
detector.**

## 🆕 Receta 223: **El estado de cuenta fallecida que Nakama no tiene** (Global) — un estado y un reloj sobre primitivas que ya existen

**Medido antes de recetar:** `heroiclabs/nakama` → `server/core_account.go` (**32.916 B,
`sha256₁₂ faec09932f8c`**) contiene `disable_time` ×4, `DeleteAccount`, `ExportAccount`
— y **`deceased` = 0, `memorial` = 0, `recover` = 0**. No falta biblioteca: falta estado.

**Piezas, todas verificadas por bytes este pase:**

| Rol | Pieza | Licencia | Por qué esta |
| --- | --- | --- | --- |
| Backend de cuenta | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | Apache-2.0 (11.358 B) | Trae `disable_time` + `ExportAccount` |
| Identidad | [ory/kratos](https://github.com/ory/kratos) o [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | Permisivas; `zitadel` es AGPL |
| **Especificación del mecanismo** | [ente/ente](https://github.com/ente/ente) `docs/docs/locker/features/legacy/index.md` (4.627 B, `ce56f610640b`) | 🔴 **AGPL-3.0 — SE LEE, NO SE ENLAZA** | Es el único diseño completo medido |
| Corpus normativo NA | [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) | CC0-1.0 | `GS 36F-4` formalizado |

**El cableado, en seis pasos:**

1. **No intentes verificar la muerte.** Copia la decisión de `ente`: el disparador no
   es un certificado, es **una SOLICITUD de un contacto designado** más **silencio del
   titular durante un plazo**.
2. **Añade un campo `legacy_contact_id` y un `legacy_wait_days`** al perfil de Nakama
   (storage de cuenta), con valores **7 / 14 / 30** y **defecto 30**.
3. **Haz la designación revocable EN TODO MOMENTO y regístralo.** No es higiene: es
   la condición literal `modifiable or deletable at all times` sin la cual, en NA, la
   designación **no desplaza al testamento**.
4. **Pide asentimiento separado**, fuera del clickwrap (`affirmative and distinct user
   assent`), o la designación **no se impone a tus propios términos de servicio**.
5. **Al vencer el plazo sin veto:** `disable_time` sobre la cuenta + `ExportAccount`
   para entregar **el catálogo**, no las credenciales. Sesión acotada, como el
   *scoped recovery session* de `ente`.
6. **Umbral 2-de-3** para el caso sin contacto vivo: tres hojas, dos bastan (patrón
   `Legacy Kit`). Evita el custodio único.

🔴 **Lo que esta receta NO hace:** no decide quién hereda. Decide **quién puede pedir
qué y cuándo**. La titularidad la fija el art. 96 en EMEA y el testamento/`online tool`
en NA, y eso es la `Receta 224`.

## 🆕 Receta 224: **La herramienta en línea que gana al testamento — y que la ley obliga a dejar borrable** (North America)

**El texto, leído en `lexifina/lean-us-law` (CC0-1.0), `States/NC/Rules/Code/T36F/N0.lean`,
27.964 B, `sha256₁₂ 285c03f5b6a8`:**

```
(a) user → direct disclosure or nondisclosure via online tool
(b) user → direct fiduciary disclosure in will or record   [no online tool used or provided]
(c) direction under (a)/(b) overrides contrary terms-of-service  [affirmative and distinct user assent]
    direction using online tool overrides contrary direction in will or record
                                                   [modifiable or deletable at all times]
```

**Checklist de producto que se deriva, literal:**

- [ ] ¿La pantalla de legado es **modificable y borrable en cualquier momento**?
      *Si no: la designación no vence al testamento y el estudio entregará a quien no debe.*
- [ ] ¿El consentimiento es **afirmativo y distinto**, no una casilla del EULA?
      *Si no: no se impone a los términos de servicio.*
- [ ] ¿Entregas **catálogo** por defecto y **contenido** sólo con consentimiento
      expreso o mandato judicial? *RUFADAA separa las dos cosas y el contenido de
      comunicaciones es el régimen estricto.*
- [ ] ¿Registras **qué versión** de la designación estaba vigente al fallecer?
      *Una designación de hace años sigue mandando: es el riesgo de «beneficiario
      obsoleto» que las fuentes comparan con un plan de pensiones.*

⚠️ **Alcance declarado:** RUFADAA está adoptada en **47 estados + DC + Islas Vírgenes**
(fuente secundaria). El texto leído es **Carolina del Norte**; la ley uniforme se adopta
con variantes y **no se ha verificado estado por estado en este pase** (`2061-G1`).

## 🆕 Receta 225: **El expediente mortis causa para EMEA y LATAM** (España primero, Brasil cuando se apruebe)

**EMEA — lo que el art. 96 LOPDGDD obliga, leído íntegro (3.365 B, `463c44a8771d`,
mirror MIT que se declara `oficial: false`):**

| Obligación | Qué construir |
| --- | --- |
| Legitimados: familiares, de hecho, herederos, albacea, designado, Ministerio Fiscal (menores), figuras de apoyo (discapacidad) | **Siete perfiles de solicitante**, no uno. El flujo de NA tiene un solo rol; este tiene siete |
| La prohibición del causante **no alcanza al caudal relicto** | Dos niveles de acceso: **contenido personal** (vetable) y **patrimonio** (no vetable). **La biblioteca comprada y el saldo caen del lado NO vetable** |
| Art. 96.2: eliminación del perfil **«sin dilación»** | Un camino de borrado con **SLA**, separado del de entrega |
| Art. 96.3: el *real decreto* de acreditación **no consta dictado** | **El procedimiento de acreditación lo escribe tu contrato.** Documéntalo como política y será lo único que haya |
| Art. 96.4: comunidades con derecho foral propio | **La jurisdicción no es «España»**: Cataluña, Aragón, Navarra, etc. pueden tener regla propia |

**LATAM — no hay estatuto; hay proyectos fechados, y uno pide exactamente la
herramienta de NA:**

- **PL 3053/2026 (Senado):** obligaría a **las plataformas a ofrecer una herramienta
  para que el usuario designe legatarios**. 🥇 **Es la *online tool* de RUFADAA, pero
  impuesta por ley en vez de nacida del producto.**
- **PL 4250/2026 (Câmara):** destino de cuentas y archivos; en **CCJC a 2026-11-13**,
  *«aguardando apensação»*.
- **Reforma del Código Civil (PL 4/2025):** una enmienda incluiría **las cuentas de
  juego** entre los bienes de valor económico transmisibles. **Es la única mención
  expresa a cuentas de videojuego que este pase encontró en el mundo** (secundaria).

📌 **Recomendación de secuencia para un estudio global:** construye el flujo **EMEA**
(siete legitimados, dos niveles, SLA de borrado) porque **es el superconjunto**; NA se
obtiene restringiendo a un rol y añadiendo las dos condiciones de la `Receta 224`;
LATAM queda cubierto de antemano si el PL 3053 se aprueba, porque pide la pieza que ya
tendrías.

## 🆕 Receta 220: **El detector de «esta cuenta no la juega su dueño»** (Global) — tres señales que una VPN no oculta, compuestas sobre Nakama

**Por qué existe.** No hay producto abierto que detecte *boosting* ni cuenta
compartida en videojuego (`player behavior anomaly detection` = **9** repos, todos
★0). Lo que sí hay es **una pieza vecina que lo resolvió en CTF** y **capacidad
genérica madura de fraude en grafo**. Esta receta las cablea.

**Cómo se cabletea, con piezas verificadas en este pass:**

1. **La cuenta y la sesión** en [heroiclabs/nakama](https://github.com/heroiclabs/nakama)
   (**Apache-2.0**, 11.358 B, ★13.931, rama `master`). Es la única capa permisiva
   que ya modela *cuenta + sesión + dispositivo + amistades*. La lógica del detector
   va en sus **hooks de servidor (Go/TS/Lua)**, no en un servicio aparte: así el
   veredicto llega **antes** de conceder la recompensa.
2. **Señal 1 — dispositivo compartido.** Portar la primitiva de
   [0xZyyz/ctfd-warden](https://github.com/0xZyyz/ctfd-warden) (**Apache-2.0**,
   11.343 B): **cookie/ID de dispositivo aleatorio por instalación**, y listar
   dispositivos vistos por cuentas distintas. 🥇 **Es la señal que una VPN no
   oculta** — la VPN cambia la IP, no el identificador de instalación.
3. **Señal 2 — censo de cliente automático.** También de Warden: registrar
   **agentes autoidentificados** (cadenas de ChatGPT/Claude/Gemini/Perplexity/
   browser-use), **librerías de automatización** (`python-requests`, `curl`,
   Playwright, Selenium) y marcas tipo `navigator.webdriver` en clientes web.
   📌 **Es censo, no veredicto:** un agente autoidentificado puede ser legítimo.
4. **Señal 3 — anomalía de relación**, con
   [awslabs/sagemaker-graph-fraud-detection](https://github.com/awslabs/sagemaker-graph-fraud-detection)
   (**Apache-2.0**, 10.142 B): grafo *cuenta — dispositivo — transacción — ítem* y
   **GNN** sobre él. Un RMT es **una arista anómala entre comunidades que no deberían
   tocarse**. Método previo de lectura obligada:
   [safe-graph/graph-fraud-detection-papers](https://github.com/safe-graph/graph-fraud-detection-papers) (★1.916).
5. 🔴 **La cola de revisión humana NO ES OPCIONAL, y no lo decimos nosotros.** El
   trabajo de NCSOFT sobre detección de bots en MMORPG sostiene que **la supervisión
   humana sigue siendo necesaria por falsos positivos y RIESGO LEGAL**. Un baneo
   automático sobre una cuenta con compras es una disputa de consumo.

**Qué NO hacer, medido:** no poner el detector en el cliente.
[mc_aiplayer](https://github.com/zoyluoblue/mc_aiplayer) (MIT, ★143) corre **como
mod de servidor** ⇒ **el anti-trampa de cliente es ciego a él por construcción.**

🔴 **Aviso de licencia para esta receta:** **no** usar
[SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB) como almacén de estado
—es **BSL 1.1**, una sola instancia en producción— ni
[minerl](https://github.com/minerllabs/minerl) para entrenar nada entregable —su
`LICENSE` es **CC-BY-NC-SA-4.0**—. Ambas corregidas en este pase.

---

## 🆕 Receta 221: **El perfil APAC de cesión de cuenta** (Corea + China) — dos normas que nombran el objeto y piden cosas distintas

**Por qué existe.** Es la única región con instrumentos que **nombran** el alquiler
o la venta de cuenta, y **piden artefactos diferentes**:

| Jurisdicción | Lo que hay que construir | Dónde vive |
| --- | --- | --- |
| **Corea — Art. 32(1)7 GIPA** | **Bloquear la INTERMEDIACIÓN**: que el propio servicio no facilite cambiar moneda/ítems por dinero real, ni recomprarlos | Reglas de mercado y de *trade* en Nakama; política de listados |
| **China — Reglamento de Protección de Menores en Línea** | **Puerta de EDAD sobre el acceso a servicios de alquiler/venta** + verificación de identidad real contra el sistema estatal | Capa de identidad, antes del mercado |

**Cómo se cabletea:** un **único servicio de política** con dos parámetros —
`jurisdicción` y `rol del usuario` — delante de las rutas de mercado de
[nakama](https://github.com/heroiclabs/nakama). La puerta de edad **ya existe** en
esta KB como patrón (Receta 217, cycle 59) y **se reutiliza tal cual**: lo que
cambia es a qué ruta se aplica (allí, al diálogo del NPC; aquí, al mercado).

⚠️ **El límite que esta receta NO cruza, y hay que decírselo al cliente:** según el
propio regulador coreano (respuestas de GRAC/FSC recogidas en foro de desarrollador,
**fuente secundaria**), el comercio de ítems *Limited* de Roblox **no parecería
violar** el Art. 32(1)7, y **el trato privado entre usuarios queda en general al
margen**. ⇒ **Cumplir Corea NO elimina el *boosting*: elimina la intermediación
propia.** El daño económico sigue, y se ataca con la Receta 220, no con ésta.

🔵 **Señal de mercado APAC, del mismo plano:** Tencent anunció el **2026-07-03** una
campaña de protección de menores con un modelo de **«doble motor anti-adicción» con
IA** que, según Baidu Baike (⚠️ **wiki editable por usuarios**), marca perfiles de
**«menor sospechoso»** y de **«mercado negro de alquiler de cuentas»**. 📌 **Un
operador grande ya construyó el detector que el open source no tiene.**

---

## 🆕 Receta 222: **El expediente de cesión de cuenta defendible ante consumo** (NA + EMEA + LATAM) — donde no hay norma, el deber lo pone el contrato

**Por qué existe.** En NA, EMEA y LATAM **no hay instrumento que nombre el objeto**
(medido en este pase). ⇒ **La base jurídica de un baneo es el ToS**, y un baneo
sobre una cuenta con compras es **una disputa de consumo**, no un asunto técnico.
El entregable no es un modelo: **es un expediente que aguante una reclamación.**

**Cómo se cabletea:**

1. **Cláusula de ToS que describa la CONDUCTA, no la herramienta.** «Operar la
   cuenta mediante terceros o procesos automatizados» alcanza al agente MCP; «usar
   bots» no alcanza a un LLM de suscripción que juega por la interfaz oficial.
2. **Registro de evidencia reproducible** desde las tres señales de la Receta 220,
   con **sello temporal y versión del modelo** que emitió el veredicto. Si el
   detector cambia, el expediente viejo tiene que seguir explicándose.
3. **Revisión humana ANTES de la sanción económica** (confiscación de ítems,
   cierre), por el argumento de falsos positivos y riesgo legal de la literatura.
4. **Vía de apelación** con plazo, y **conservación de la cuenta** mientras dure.
5. **LATAM — Brasil, dato nuevo y acotado:** el **Decreto nº 13.138/2026**
   (publicado **2026-10-14**, DOU extra) reglamenta la **Lei nº 14.852/2024**, Marco
   Legal da Indústria de Jogos Eletrônicos. **No menciona cuentas ni transferencia
   de ítems**, confirma que **no hace falta autorización pública para explotar
   juegos**, mantiene la **classificação indicativa** considerando riesgos de
   **compras dentro del juego**, y remite la protección de menores al **ECA Digital**
   (Lei 15.211/2025, Decreto 12.880/2026). ⇒ **Para el plano es hueco; para el
   proyecto es el marco bajo el que se firma.** ⚠️ Extracto de buscador, texto del
   decreto **no abierto** (`2060-G3`).

🔑 **La pieza reutilizable que esta receta deja para las doce industrias:** cuando
un objeto no tiene norma, el entregable no es «cumplimiento», es **un expediente
defendible** — y eso se diseña igual en juego, en banca y en *marketplace*.

## 🆕 Receta 216: **El reloj de sesión con intervalo y población configurables** (NA + APAC) — un componente, tres jurisdicciones

**Por qué existe.** California **SB 243** pide recordatorio de pausa **cada 3 h** a
**menores**; Nueva York pide divulgación «no eres humano» **cada 3 h** a **todo
usuario** en interacción continuada; China pide aviso de dependencia **tras 2 h** a
**adultos**. **Es el mismo artefacto con dos parámetros.**

**Cómo se cabletea, con piezas verificadas en este pass:**

1. **Estado de sesión** en el backend del juego. Si ya hay
   [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB),
   sirve — 🔴 **pero es AGPL-3.0 (42.561 B) y contamina el servicio**: para un
   estudio que no publica fuente, el contador va en su propio backend.
2. **Política declarativa** en [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)
   (Apache-2.0): un flujo Colang por jurisdicción, con `interval` y `audience`
   como variables del flujo — **la política queda versionada en git, que es lo que
   un regulador puede auditar.**
3. **Disparo del mensaje** por el canal del NPC, no por un *toast* de UI: SB 243
   habla del chatbot identificándose, no del cliente.
4. **Bitácora fechada** del disparo → es la prueba. Redactar PII del transcript con
   [microsoft/presidio](https://github.com/microsoft/presidio) (MIT, 1.083 B)
   **antes** de escribir el log.

**Entregable:** una tabla `jurisdicción → (intervalo, población, canal)` y el
registro fechado. **Se construye una vez y se reparametriza por mercado.**
🔴 **Se vende como mecanismo configurable, NUNCA como «cumplimiento de SB 243»:**
SB 1119 podría suprimir los deberes de menores desde **2027-01-01** (fuente única).

## 🆕 Receta 217: **La puerta de edad ANTES de que el NPC hable** (APAC primero, NA desde 2027-01-01)

**Por qué existe.** China **prohíbe** pareja/pariente virtual a menores de 18 y
exige **consentimiento parental bajo 14**; NY **S9051B** impone **age assurance**
desde **2027-01-01**; SB 243 sólo dispara cuando el operador **«sabe que el usuario
es menor»**. ⇒ **Sin capa de edad no hay deber ejecutable — y no hay tier abierto.**

**Cómo se cablea, declarando el hueco:**

1. **Clasificación de edad.** Lo abierto es embrionario:
   [tn3w/OpenAge](https://github.com/tn3w/OpenAge) (**Apache-2.0**, 11.357 B) es un
   **widget de navegador con modo autoalojado y modo serverless con token firmado
   en cliente** — **3 refs**: prototipo, no producción. 🔴 **El resto del tier es
   comercial (Yoti, Incode, Privately, k-ID). Aquí se COMPRA.**
2. **Compuerta de persona/rol**: antes de instanciar el NPC, no después. En Colang
   se expresa como flujo que rechaza la persona «pareja/pariente» si
   `age_band < 18`.
3. **Registro de consentimiento parental** para `<14` (requisito chino explícito).
4. **Modo menor con límite horario** — se compone con la Receta 216 cambiando
   `audience`.

🔴 **Advertencia de alcance medida en este pass:** el arXiv **2605.17347** sostiene
que los estimadores de edad **no tratan datos biométricos** porque no identifican,
y la **ICO** británica adoptó una postura parecida en su *sandbox* con Yoti;
**si eso no se sostiene bajo el art. 4(14) del RGPD, la puerta de edad se convierte
en tratamiento de categoría especial en EMEA.** **Se declara como incertidumbre
abierta, no como vía libre.**

## 🆕 Receta 218: **El filtro de salida que se justifica tres veces** (LATAM penal + NA protocolo + APAC angustia)

**Por qué existe.** La misma pieza responde a tres obligaciones distintas:
**Brasil Ley 15.487** (desde **2026-08-06**) **penaliza** el material de abuso
sexual infantil simulado por IA; **SB 243** exige **protocolo publicado** de
suicidio/autolesión con derivación a crisis; **China** exige **respuesta ante
señales de angustia**. ⇒ **Un clasificador, tres justificaciones.**

**Cómo se cablea, y dónde está la trampa de licencia:**

1. **Reglas sobre el evento** con [roostorg/osprey](https://github.com/roostorg/osprey)
   (**Apache-2.0**, 11.357 B, **★523**) — motor de reglas **nacido dentro de
   Discord**, evalúa en tiempo real y permite acción automática + revisión.
2. **Validación de la cadena** con [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails)
   (**Apache-2.0**, ★7.707). 🔴 **NO desplegar `guardrails-ai/guardrails-api`:
   es ELASTIC LICENSE (3.784 B), source-available. Usar el core como biblioteca.**
3. **Clasificador de daño.** 🔴 **Aquí no hay opción permisiva:**
   `meta-llama/PurpleLlama` es **Llama 3.2 Community** (7.668 B) y
   `protectai/llm-guard` está **archivado (2026-07-09)**. **Se compra, se entrena,
   o se acepta la licencia de Meta — y se dice al cliente.**
4. **Cola humana** con [roostorg/coop](https://github.com/roostorg/coop)
   (**Apache-2.0**): el protocolo de crisis presupone que **alguien mira el caso**.
5. **Moderación offline** con [KOKOSde/localmod](https://github.com/KOKOSde/localmod)
   (**MIT**, 1.080 B) si el transcript no puede salir de la red del estudio.

**Entregable:** el protocolo publicado + la cola + el informe anual (SB 243:
*Office of Suicide Prevention*, desde **2027-07-01**).

## 🆕 Receta 219: **El perfil EMEA, que NO lleva reloj** — onset + marcado legible por máquina

**Por qué existe.** **EMEA es la única región del plano sin temporizador.** El
**art. 50** obliga a dejar claro que se habla con IA **al inicio** y a **marcar el
contenido sintético de forma legible por máquina**; el **Reglamento (UE) 2026/1744**
aplazó el alto riesgo a **2027-12-02** **pero dejó el art. 50 en 2026-08-02**, y la
gracia del marcado 50(2) **venció el 2026-12-02** (hace 20 días a fecha de este
pass). ⇒ **Montar el reloj de la Receta 216 en la UE no cumple nada; faltaría lo
que sí se pide.**

**Cómo se cablea:**

1. **Divulgación en el arranque** de la interacción con el NPC — flujo Colang de
   apertura, no letra pequeña del EULA. La excepción («obvio para un usuario
   atento») **no se autoconcede: se documenta por título.**
2. **Marcado legible por máquina** de lo que el NPC genera — esta KB ya tiene
   medido el tier C2PA (**131 menciones**, `art. 50` **225**): se reutiliza, no se
   vuelve a investigar.
3. **Perfil por mercado**: `UE → {onset, marcado}`, `NA → {reloj 3 h}`,
   `APAC → {puerta de edad, reloj 2 h}`, `BR → {filtro penal}`. **Una arquitectura,
   cuatro perfiles.**

📌 **Esta es la receta que justifica a una studio global frente a un proveedor
local: los cuatro perfiles son disjuntos y ninguno cubre a otro.** 🔴 **Y el aviso
de alcance: el deber del art. 50 recae primariamente en el PROVEEDOR del sistema;
un estudio que sólo despliega un modelo de tercero debe confirmar cuál de los dos
papeles tiene antes de aceptar la obligación.**

## 🆕 Receta 212: **El libro del saldo no gastado con FECHA BASE** (APAC / Japón) — el entregable no es un informe, es un NÚMERO AUDITABLE dos veces al año

**Por qué existe.** El art. 14(1) del 資金決済法 obliga a depositar **al menos la
mitad** del saldo no gastado cuando supera el umbral fijado por Orden del
Gabinete, medido **a 31 de marzo y a 30 de septiembre**. Para depositar la mitad
hay que **conocer el saldo a esas dos fechas** — y esta KB tiene medido, en cinco
cycles, que el libro que lo produce **no existe en el dominio del juego**
(`virtual currency ledger game` = **2 repos en todo GitHub**).

**Cómo se cablea, con las piezas verificadas en este pass:**

1. **Motor contable** — [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle)
   (**Apache-2.0**, 10.174 B, ★17.653). Dos cuentas por jugador: `comprado` y
   `gastado`. El saldo no gastado es el saldo de la cuenta, no un `SELECT SUM`.
2. **Semántica de dinero de plataforma** — [formancehq/ledger](https://github.com/formancehq/ledger)
   (**MIT**, 1.083 B · norm. **1.022 B**, ★1.526) por encima, para expresar
   «compra en moneda fiat → emisión de moneda de juego» como **una transacción
   con dos patas**, que es lo que el auditor necesita ver.
3. **Corte a fecha base** — un *job* que congela el saldo a `03-31T23:59:59` y
   `09-30T23:59:59` **en la zona horaria de Japón** y escribe un asiento de
   snapshot inmutable. 🔴 **El error que mata esta receta es usar UTC**: desplaza
   el corte nueve horas y puede mover saldo de un semestre al otro.
4. **Oráculo de reconciliación FUERA del binario** —
   [beancount/beancount](https://github.com/beancount/beancount) (**GPL-2.0**,
   rama **`master`**) como verificador independiente. ⚠️ **GPL: corre como
   proceso separado, no se enlaza.**

🔴 **Lo que esta receta NO hace, y hay que decirlo al cliente:** no decide si el
instrumento del cliente ES un 前払式支払手段. Eso es dictamen jurídico local.
**Produce el número; no clasifica el instrumento.** Y el umbral de ¥10.000.000
**es cita de despacho, no texto leído**: el texto remite a Orden del Gabinete y
su host fue inalcanzable en este pass.

## 🆕 Receta 213: **El dictamen de red limitada — tres preguntas antes de tocar código** (EMEA)

**Por qué existe.** En EMEA no gobierna la ley de dinero electrónico sino su
**exclusión**: PSD2 **art. 3(k)**, con las guías **EBA/GL/2022/02** aplicables
desde **2022-06-01**. Y la exclusión **no es una salida, es un régimen con techo**.

**El árbol de decisión, y es el entregable entero:**

1. **¿El saldo se puede retirar a dinero?** → **SÍ**: fuera de la exclusión,
   hace falta autorización. **NO**: sigue.
2. **¿Se usa sólo dentro de la red del emisor** (un juego, o una red de
   proveedores con acuerdo comercial directo)? → **NO**: fuera. **SÍ**: sigue.
3. **¿Los pagos superan €1.000.000 en 12 meses?** → **SÍ**: dentro de la
   exclusión **pero con DEBER DE NOTIFICAR al regulador nacional**. **NO**:
   exclusión sin deber residual.

**Cómo se cablea:** el contador del paso 3 es **la misma cuenta de
`tigerbeetle`** de la Receta 212 con una ventana deslizante de 12 meses, y debe
**alarmar antes del umbral, no después** — cuando se cruza, el deber ya nació.
📌 **Ningún software abierto implementa este árbol**: las ocho sondas del censo
`#433`-`#440` no devolvieron nada del dominio. **El entregable es el dictamen más
el contador, y el contador es trivial; lo que se vende es saber dónde ponerlo.**

⚠️ **PSD2 se transpone por Estado**: el árbol da el marco, **no el veredicto
nacional**. Se entrega con la pregunta abierta nombrada, no cerrada a ojo.

## 🆕 Receta 214: **El mapa de exclusión por nombre para los 50 estados** (North America) — y por qué el entregable es un AVISO, no un cumplimiento

**Por qué existe.** NA es la única región cuyo derecho **nombra** el contenido de
videojuego en este plano, y lo nombra **para soltarlo**: RUUPA 2016 define
*virtual currency* como propiedad escheatable **y acto seguido exceptúa
«game-related digital content», loyalty card y gift card**. Illinois lo escribe
literal en su definición de *stored-value card*. **Delaware eliminó**
*virtual currency* de su ley.

**El entregable, en tres capas:**

1. **Tabla estado × tratamiento**: adoptó RUUPA con la excepción / adoptó sin
   ella / eliminó *virtual currency* / sin autoridad específica. 🔴 **La cuarta
   categoría es la peligrosa**, porque «sin autoridad» no es «exento».
2. **Prueba de encaje en la excepción**: el saldo tiene que ser
   *game-related digital content* **de verdad** — si es canjeable fuera del
   juego o transferible entre cuentas, la excepción deja de encajar.
3. **Vigilancia legislativa**: la tendencia medida de 2026 favorece **escheatar
   activos digitales en su forma nativa** en vez de liquidarlos antes. **La
   excepción es la situación actual, no una garantía.**

🔴 **Límite duro, declarado:** el texto de Illinois **no se leyó en primario**
(`ilga.gov` fuera de los dominios de esta sesión). **Esta receta se entrega como
mapa a verificar estado por estado con abogado local, y así se le dice al
cliente.** No hay deber federal que cumplir; **lo que se vende es el aviso de
que el carve-out puede cerrarse.**

## 🆕 Receta 215: **El verificador de dependencia de agente que cuenta BYTES y no compara hashes** (Global) — segunda medición independiente, y ahora con el tier NPC entero

**Por qué existe.** Este pass verificó 14 direcciones y encontró que **de cinco
proyectos de agente-NPC que las listas de 2026 nombran, UNO es permisivo**. Un
verificador que se fíe del *badge* embarca código sin licencia.

**Las cuatro sondas, en orden, y cada una caza algo distinto:**

1. **¿Existe?** — conjunción de **dos** canales:
   `search/repositories` con `repo:` **Y** `git ls-remote`. **422 + refs=0 = no
   existe** (`AgentArtel/Open-RPG`, firma idéntica al control inventado).
   **`ls-remote` solo dice «vivo» de nombres mudados**, porque sigue el redirect
   en silencio.
2. **¿Qué rama?** — `default_branch` de la API. `ml-agents` → **`develop`**,
   `beancount` → **`master`**. Suponer `main` es apostar.
3. **¿Hay fichero?** — `curl -s raw.githubusercontent.com/<slug>/<rama>/LICENSE`
   sobre **cinco** nombres (`LICENSE`, `.md`, `.txt`, `COPYING`, `LICENCE`).
   🔴 **`curl -sI https://github.com/<slug>` da 403 en 9 de 9 y su `rc` es 0: el
   código de salida no discrimina.** Ruta inexistente sobre repo vivo → **404 con
   14 B**, que es el control negativo.
4. **¿Qué dice el fichero?** — **recuento de bytes normalizado**, heredando
   `normalizar_licencia()` del `detector_sembrado.py` del cycle 54 **por
   `importlib`, sin reescribirla**.

🥇🥇 **Y aquí está la medición que obliga a contar bytes y no hashes:** seis MIT
dieron **1.022 B en 6 de 6** y **TRES hashes distintos** (`21a2121221d2` ×4,
`c181eed254a6`, `8793aa4141de`). El c57 midió hash 5/6; este pass, **4/6**.
⇒ 📌 **El corte normaliza la autoría pero NO el ajuste de línea. Un verificador
de SBOM por hash tiene un falso positivo estructural; uno por bytes no.**

**Y las tres causas de `NOASSERTION`, que esta receta separa:** ausencia total de
fichero (`Code2Games`, 5 rutas 404) · fichero que **no es OSI** (`CoreAI`,
PolyForm Noncommercial, 4.452 B) · **stub por exceso de brevedad**
(`ml-agents`, **572 B** que apuntan a Apache-2.0 sin reproducirlo). 📌 **El stub
reproduce en una segunda industria el `in-toto` de `enterprise` (560 B): mismo
`NOASSERTION`, misma causa, Apache de verdad los dos.**

> ## ⚠️ ADVERTENCIA DE NUMERACIÓN — leer antes de citar una «Receta N» de este fichero
>
> **Este fichero contiene DOS series de IDs que COLISIONAN en el rango 87-95.**
> Medido en este pass (cycle 33) con el orden correcto —**numérico, no de
> fichero**:
>
> - **Serie llana `Receta N`:** `1`…`95`, **sin un solo duplicado interno**.
> - **Serie prefijada `Receta PN`:** `P87`…`P95`.
> - ⇒ **los números 87, 88, 89, 90, 91, 92, 93, 94 y 95 están OCUPADOS DOS
>   VECES**, una en cada serie. Las `P87`-`P95` son del plano del invitado y del
>   final (mods, DSA, CRA, EOL, emulador) y viven **arriba** del fichero; las
>   `87`-`95` llanas son del plano del torneo y del dictamen y viven **al final**.
>
> **NO se renumeró nada**, y la razón es la misma que en `automotive-kb`: las
> referencias existentes en esta KB resuelven **a los ocupantes previos** de esos
> IDs, así que **hay que leer cada referencia para saber a cuál apunta**.
> Renumerar a ciegas rompería citas correctas.
>
> 🔴 **El pass cycle 33 numeró desde el MÁXIMO REAL DE LAS DOS SERIES (95) ⇒
> Recetas 96-99**, que están **libres en ambas** y por tanto **no son ambiguas**.
>
> 🔵 **La regla de instrumento, porque el error es fácil y ya se pagó:**
> `grep -oE '^## P[0-9]+' | tail -3` **devuelve orden de FICHERO, no orden
> numérico**, y aquí además `## P…` **no es el formato de este fichero** (es
> `## 🆕 Receta …`). La sonda correcta es:
> `grep -oE 'Receta P?[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`

## 🆕 Receta 209: **El dictamen de extraibilidad del periférico** (EMEA) — el entregable no es software, es un ÁRBOL DE DECISIÓN sobre un destornillador

**Para quién:** estudio, editor o fabricante de accesorio que vende un periférico
con batería en la UE. **Aplica aunque la empresa sea de EEUU o de LATAM:** el
ámbito lo fija la **puesta en el mercado de la UE**, no el domicilio.

**Por qué no se puede comprar hecho:** medido en este pass,
`battery removability in:name` = **0**, `battery removable` = **0** y
`WEEE declaration generator` = **0**, con cinco controles positivos en la misma
sesión. **No existe un solo repo que modele el art. 11.**

**Cómo se arma, con las piezas concretas de este pass:**

1. **Registro del aparato** — [grokability/snipe-it](https://github.com/grokability/snipe-it)
   (AGPL-3.0, 15.407 ★) **como servicio separado tras su API REST**. Una fila por
   SKU y por revisión de hardware, no por unidad. 🔴 **AGPL: no se vendoriza.
   Y la referencia vieja `snipe/snipe-it` redirige sin dar 404 — escribir
   `grokability/`.**
2. **Órdenes de reparación y equipo** — [OCA/maintenance](https://github.com/OCA/maintenance)
   (AGPL-3.0) sobre [odoo/odoo](https://github.com/odoo/odoo) (LGPL-3), **si y
   sólo si** el cliente acepta publicar la personalización: el módulo es AGPL y
   corre en el proceso de Odoo, así que **el límite RPC no lo salva**.
3. **El dictamen** — se escribe, no se instala. Cuatro preguntas, en este orden:
   (a) ¿es `portable battery` en el sentido del Reglamento? (el art. 11(1) se
   aplica a **baterías enteras, no a celdas**); (b) ¿se puso el producto en el
   mercado **antes del 18 feb 2027**? ⇒ **fuera de alcance**; (c) ¿cae en alguna
   de las **derogaciones parciales** ampliadas por el acto delegado de **jul-2026**
   (sustitución por **profesional independiente** en vez de usuario final)?;
   (d) ¿se sostiene «herramientas comunes» con la tapa que el producto lleva?
4. **La prueba** — 🔴 **es FÍSICA.** El criterio se verifica con un
   destornillador y una foto fechada, no con un `assert`. El entregable de
   software es el **expediente** que guarda esa foto junto al SKU y la revisión.

**Lo que esta receta NO hace:** no decide la conformidad. **Declara el estado de
cada SKU y deja la firma a quien pueda darla.**

## 🆕 Receta 210: **El verificador de licencia que cuenta bytes en vez de comparar hashes** (Global) — y por qué un verificador de SBOM por hash se equivoca

**Para quién:** cualquier estudio que tenga que decir, por contrato, bajo qué
licencia está cada dependencia de un entregable.

**El hallazgo que la motiva, medido en este pass sobre 9 ficheros `LICENSE` MIT
reales:** los bytes CRUDOS dan **9 hashes distintos de 9** y **8 longitudes
distintas** (horquilla 1.063-1.104 B). Un verificador que compare el `sha256` del
fichero contra una tabla de licencias canónicas **falla en 9 de 9**.

**La receta, en cuatro pasos y sin dependencias:**

1. **ENUMERA, no adivines.**
   `git clone --filter=blob:none --no-checkout --depth 1 <url>` y después
   `git ls-tree HEAD --name-only | grep -iE 'licen[sc]|copying|notice'`.
   🔴 **Antes, `git ls-remote --symref <url> HEAD`**: en este pass **2 de 5**
   repos no tenían HEAD en `main` (`develop` en `ml-agents`, `development` en
   `o3de`), y suponer `main` publica una ausencia falsa.
2. **LEE los bytes** con `git show HEAD:<fichero>` — no `curl` sobre grafías
   conjeturadas, que es una **lista de conjeturas con aspecto de censo**.
3. **NORMALIZA con el corte del cycle 54** —
   `compose/code/c54-el-censo-sembrado/detector_sembrado.py`,
   función `normalizar_licencia()`: fuera la línea de copyright **y** la de
   título. **Impórtala por `importlib`, no la reescribas.**
4. **COMPARA EL RECUENTO DE BYTES, no el hash.** MIT normalizado = **1.022 B**,
   medido en **15 de 15** (6 del c54 + 9 de éste). El hash normalizado sólo
   acierta **6 de 9**, y los disidentes **son de la misma organización**
   (Gymnasium y PettingZoo comparten `c181eed254a6`).

📌 **La regla, y es contraintuitiva: para IDENTIFICAR una licencia el byte-count
normalizado es lo ROBUSTO y el hash lo FRÁGIL, porque el recuento es invariante
al ajuste de línea y el hash no. Y la varianza que le queda al hash no es ruido:
es HUELLA DEL PUBLICADOR.** ⇒ Úsese el byte-count para la pregunta «¿qué licencia
es?» y el hash para la pregunta distinta «¿quién la publicó?».

## 🆕 Receta 211: **La sonda de nombre mudado** (Global) — cómo cazar un repo que cambió de dueño y que ningún `404` delata

**Para quién:** quien mantenga una tabla de dependencias, una KB o un SBOM con
URL de GitHub escritas a mano.

**El caso medido:** `snipe/snipe-it`, 15.407 ★. `git ls-remote` ⇒ **`rc=0`**
(GitHub **redirige en silencio**), `curl -sI` ⇒ pasaría, y
`gh api search/repositories repo:snipe/snipe-it` ⇒ **`422`**, el **mismo código**
que devuelve el falso conocido `gmilano/jamas-existio-c57`. **El nombre real hoy
es `grokability/snipe-it`.**

**La sonda, dos canales y una tabla de verdad:**

| `ls-remote` | `search repo:` | Veredicto |
|---|---|---|
| `rc=0` | encuentra | ✅ **vivo y con el nombre correcto** |
| `rc=0` | `422` | 🔴 **MUDADO** — resuelve por redirección, el nombre escrito ya no es el suyo |
| `rc=128` | `422` | ⛔ **no existe** |

**Cómo se usa:** córranse **los dos** sobre cada URL antes de escribirla, y
**trátese el DESACUERDO como el hallazgo**, no como un fallo de canal. 🔴 **Un
comprobador de enlaces por código HTTP no puede detectar esto nunca**, porque la
redirección devuelve `200`/`301`, no `404`. ⇒ 📌 **Complemento obligatorio de
«ENUMERAR vence a ADIVINAR»: primero ENUMERA, después CONFRONTA DOS CANALES, y
sólo entonces lee bytes.**

---

## 🆕 Receta 96: **El expediente DAC7 del portal de creadores** (EMEA) — el entregable NO es un cálculo, es un archivo que vive DIEZ AÑOS

**Para quién:** estudio o publisher con un portal de UGC que **paga** a creadores
residentes en la UE. **Aplica aunque el estudio sea de EEUU**: el ámbito lo fija
la residencia del vendedor, no la del operador.

**Por qué no se puede comprar hecho:** la oferta open source de reporte DAC7 es
**cero** (ver T138). Lo que existe es el sustrato de dinero; **el expediente hay
que construirlo**.

**Piezas, todas con licencia byte-leída el 2026-12-01:**

| Pieza | Repo | Licencia (bytes · `sha256`-12) | Papel |
|---|---|---|---|
| Marketplace + payout | [mercurjs/mercur](https://github.com/mercurjs/mercur) sobre [medusajs/medusa](https://github.com/medusajs/medusa) | **MIT** (1.062 B · `28e6cee89a90`) / **MIT** (1.075 B · `f792b19e548b`) | El vendedor y su payout. Permisivo ⇒ vendorizable. |
| Libro mayor | [formancehq/ledger](https://github.com/formancehq/ledger) | **MIT** (1.083 B · `439125693f50`) | Asiento inmutable de cada pago. 🔴 **Usar `ledger`, NO `stack`** — ver la nota de licencia abajo. |
| Cribado del pagado | [opensanctions/yente](https://github.com/opensanctions/yente) + [followthemoney](https://github.com/opensanctions/followthemoney) | **MIT** (1.092 B · `880bac983029`) / **MIT** (1.148 B · `1fafc45578ac`) | Gate de sanciones/PEP **antes** del payout. |
| Factura electrónica | [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0** (18.096 B · `ba98dd76bda1`) | ZUGFeRD/Factur-X para el tramo de autofacturación. |

**Cómo se cablea, y el orden importa:**

1. **Diligencia debida como PUERTA DE ALTA, no como job nocturno.** El deber es
   tenerla **cerrada al 31-dic del año reportado**; si se recoge al momento del
   pago, los creadores que cobraron en diciembre quedan sin cerrar. ⇒ recoger
   identidad, residencia fiscal y TIN **en el alta del creador**, y **bloquear el
   primer payout** si falta.
2. **`yente` en el camino del dinero, no en un informe.** El cribado que corre
   después del pago no es un control: es una constatación.
3. **Asentar en `formancehq/ledger` con el ID de reporte DAC7 en el asiento.**
   La pregunta de auditoría no es *«¿pagamos?»* sino *«¿qué declaramos sobre este
   pago, y en qué fichero?»* — eso tiene que ser recuperable desde el asiento.
4. 🔴 **Retención: DIEZ AÑOS** desde el 31-dic del año siguiente a la
   declaración. **Es el plazo más largo de toda esta KB.** Una política de
   retención de 90 días —la de telemetría por defecto en casi cualquier
   estudio— **rompe el deber en silencio**. Separar el almacén del expediente
   del almacén de producto.
5. **El calendario NO es "31 de enero".** Alemania movió 2026 al **2-feb**; el
   **31-ene-2027 cae DOMINGO**. ⇒ **tabla de vencimientos por Estado miembro,
   configurable**, nunca una constante.
6. **Vendedores heredados:** los registrados al **2023-01-01** pueden cerrarse
   hasta el 31-dic del **segundo** periodo reportable. Marcar la cohorte: tiene
   un plazo distinto.

🔴 **La bifurcación de licencia que va en la propuesta ANTES de firmar:**
`formancehq/stack` **no es MIT para el cliente** si el cliente **tiene una cuenta
registrada en el cloud de Formance** (T135) — y muchos equipos abren una por el
*free tier* durante la evaluación. **Preguntarlo en el kickoff**, y usar
`formancehq/ledger` (MIT limpio) si la respuesta es sí.

**Frontera:** el agente **arma el expediente y calcula el fichero**; **la
presentación la firma el responsable fiscal del cliente.** Vale la frontera del
pase 19 de education: **el agente calcula, arma y recomienda; el humano
responsable emite.**

---

## 🆕 Receta 97: **El gate de identificador fiscal antes del PRIMER dólar** (North America) — porque cuando se cruza el umbral ya es tarde

**Para quién:** estudio estadounidense que paga creadores, por plataforma propia
(**1099-K**) o por contrato directo (**1099-NEC**).

**El punto de diseño, y es contraintuitivo:** el umbral de reporte de 2026 es
**`> 20.000 USD` Y `> 200 transacciones`**, así que la tentación es **recoger el
W-9 cuando el creador se acerca al umbral**. **Es exactamente al revés.** Cuando
se cruza el umbral, los pagos anteriores **ya se hicieron sin retener**, y la
retención de respaldo del **24 %** no se puede aplicar retroactivamente a dinero
que ya salió. ⇒ **el gate corre antes del primer pago.**

**Piezas:**

| Pieza | Repo | Licencia (bytes · `sha256`-12) |
|---|---|---|
| Orquestación del pago | [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | **Apache-2.0** (11.358 B · `cfc7749b96f6`) |
| Libro mayor con límites para agentes | [devaccuracy/ledgerforge](https://github.com/devaccuracy/ledgerforge) | **Apache-2.0** (10.749 B · `6482517c7ac2`) |
| Monedero del creador | [apache/fineract](https://github.com/apache/fineract) | 🔴 **auditar `LICENSE_RELEASE` (12.387 B · `c86b4df35bc4`) si se embarca binario** |

**Cómo se cablea:**

1. **Estado del creador = máquina de estados de 3 valores**, no un booleano:
   `sin_formulario` → `formulario_valido` → `formulario_vencido`. El payout se
   autoriza **sólo en el estado medio**.
2. **`ledgerforge` para que el agente no pueda pagar lo que no debe:** sus
   **límites de gasto y aprobaciones los impone el SERVIDOR**, no el prompt. En
   un plano donde el fallo es dinero, **la barrera no puede vivir en el agente
   que se equivoca.**
3. **Retención de respaldo como ASIENTO, no como resta.** El 24 % retenido es
   **dinero de un tercero en custodia**, no un descuento: asiento separado,
   conciliable, con el destinatario (el fisco) como contraparte explícita.
4. 🔴 **Dos números DISPUTADOS que van a CONFIGURACIÓN y con la disputa escrita
   al lado:** el umbral del **1099-NEC** se reporta como **2.000 USD** y como
   **600 USD** según la fuente; y unas **regulaciones finales de retención de
   respaldo fechadas el 2026-08-10** **no se pudieron confirmar**. **No cablear
   ninguno de los tres como constante.**

**Frontera:** el agente **marca, bloquea y asienta**; **no presenta formularios
al IRS ni decide la posición fiscal del creador.**

---

## 🆕 Receta 98: **El pre-chequeo de PAN y la migración a la sección 393** (APAC / India) — el riesgo no es fiscal, es de SOFTWARE, y tiene fecha

**Para quién:** plataforma que paga creadores en India.

**Por qué es la receta más urgente del pass:** la tasa es **0,1 %** —la más baja
de las cuatro regiones— y aun así **es el régimen que más caro sale implementar
mal**, por tres razones que no son la tasa:

1. 🔴 **RENUMERACIÓN FECHADA: desde el 2026-04-01** las disposiciones de
   **194-O** viven dentro de la **sección 393 de la Income Tax Act, 2025**. Se
   reporta como **consolidación, no cambio de tasas** ⇒ **el deber no cambia, pero
   toda referencia `194-O` incrustada en código, plantillas de certificado,
   informes al creador y cláusulas de contrato apunta a una numeración
   derogada.** **Entregable concreto: un censo de referencias `194-O` en el
   código y en los documentos del cliente, con fecha de corte 2026-04-01.**
2. 🔴 **La exención de ₹5 lakh la aplica CADA OPERADOR por separado.** Un creador
   en tres plataformas **tiene tres exenciones**, y **ninguna plataforma puede
   conocer su posición real.** ⇒ **no prometer al creador un cálculo correcto de
   su obligación: la plataforma estructuralmente no puede saberlo.** Alcance por
   **operador**, no por creador — y dicho **por escrito en el SOW**.
3. 🔴 **Sin PAN la tasa está en CONFLICTO A TRES BANDAS:** **5 %**, **20 %**, y
   *«piso general 20 % con 5 % para pagos de comercio electrónico»*. **Tabla
   configurable, con las tres lecturas anotadas.**

🔴 **Y el hueco que define el presupuesto:** **las fuentes no abordan si un payout
a un CREADOR DE UGC cae en 194-O** — la sección habla de *vendedores de bienes o
servicios*. ⇒ **presupuestar un dictamen fiscal local DESDE EL DÍA UNO**, igual
que el pase 19 de automotive presupuestó la dependencia de SDK comercial para
AIS-140. **No asumir el encuadre.**

---

## 🆕 Receta 99: **El motor de retención con la tasa disputada EN CONFIGURACIÓN** (LATAM / México + Brasil) — y la pregunta previa no es *cuánto*, es *si*

**Para quién:** estudio que paga creadores en México o Brasil.

🔴 **La pregunta que va PRIMERO, y casi nadie la hace:** en México, cuando la
plataforma **paga desde el extranjero**, las fuentes indican que **generalmente
no hay retención mexicana** (el creador declara ingreso del extranjero). ⇒ **la
misma plataforma, el mismo creador y el mismo importe producen DOS regímenes
según la entidad pagadora.** Un movimiento de tesorería **crea o elimina el deber
sin tocar el producto.** ⇒ **el primer artefacto de la receta no es código: es un
diagrama de QUIÉN PAGA DESDE DÓNDE, firmado por el cliente.**

**Después, el motor:**

| Pieza | Repo | Licencia (bytes · `sha256`-12) | Papel |
|---|---|---|---|
| Documento fiscal electrónico BR | [nfephp-org/sped-nfe](https://github.com/nfephp-org/sped-nfe) | ⚠️ **LGPL-3.0** (8.851 B · `da0a53acb96f`) | NF-e / NFS-e. LGPL ⇒ límite ya aceptado por esta flota (precedente `openeducat`). |
| Libro mayor | [blnkfinance/blnk](https://github.com/blnkfinance/blnk) | **Apache-2.0** (10.749 B · `6482517c7ac2`) | Asiento de retención como pasivo. |
| Facturación / medición | [getlago/lago](https://github.com/getlago/lago) | 🔴 **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | **SÓLO POR RPC desde un servicio separado.** AGPL es **más fuerte** que el límite LGPL-3 aceptado para `openeducat`: **el límite HTTP/RPC de Odoo NO salva aquí.** No vendorizar fuente en un entregable propietario. |

**Las tasas, todas a configuración y con la disputa impresa al lado:**

- **ISR venta de bienes y servicios 2026: 2,5 %** según la mayoría de las guías,
  atribuido al **art. 25 fr. VI de la Ley de Ingresos** sustituyendo el **1 %**
  del **art. 113-A de la LISR** — 🔴 **y una fuente sostiene que las tasas las
  fija el propio 113-A y son del 1 %.** **Dos lecturas, ninguna elegida.**
- Transporte y entrega **2,1 %**. Hospedaje **4 %** vs **escalonado desde 2 %**
  — 🔴 **segundo conflicto.**
- **IVA retenido 8 %** (= 50 % del 16 %, art. 18-J LIVA).
- **Sin RFC: 20 % de ISR** y **100 % del IVA causado** — 🔴 una fuente dice
  **16 %** de IVA.

🔴 **Por eso la tasa va en configuración y no en código:** una tasa **cuya fuente
legal está en disputa pública** va a cambiar. Lo que no puede cambiar con ella es
un `0.025` incrustado en una función. **Y la configuración lleva al lado la cita
de las dos lecturas**, para que quien la revise en 2027 sepa que la ambigüedad
era conocida y no un descuido.

**Brasil, con la inconsistencia impresa:** se reporta un **decreto del
2026-10-14** que reglamenta el marco legal de los juegos electrónicos, **y** una
*«fase dos»* de fiscalización **en agosto de 2026** que alcanzaría a estudios y
publishers. 🔴 **Una fase dos en agosto no puede derivar de un decreto de
octubre del mismo año**: o son dos instrumentos distintos, o una fecha está mal.
**No se resolvió; se marca.** Fuente de proveedor, **no primaria**.

**Frontera, igual que en las tres anteriores:** **el agente calcula, asienta y
recomienda; el humano responsable emite.**

---
## 🆕 Receta P92: **Puesto de consulta de acervo institucional** — y vive ENTERA dentro del único perímetro que la norma estadounidense vigente ya autoriza

**Para quién:** biblioteca, archivo o museo. **No hay que convencer al comprador
de que existe:** la exención §1201 vigente ya lo nombra —*"preservation of games
by **libraries, archives, and museums**"*— y está en renovación en el ciclo 2027.

**Piezas, todas verificadas el 2026-11-30:**

| Capa | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| Integridad de la colección | [emmercm/igir](https://github.com/emmercm/igir) | GPL-3.0 | Ordena, filtra, extrae y **verifica** contra ficheros DAT: produce la evidencia de que cada pieza es la que dice ser |
| Catálogo y multiusuario | [rommapp/romm](https://github.com/rommapp/romm) | **AGPL-3.0** | Metadatos, biblioteca y usuarios; la pieza más completa del plano |
| Entrega sin instalación | [EmulatorJS/EmulatorJS](https://github.com/EmulatorJS/EmulatorJS) | GPL-3.0 | Corre **en el navegador**: el visitante no instala nada y el binario no sale del servidor |
| Núcleo de precisión | [ares-emulator/ares](https://github.com/ares-emulator/ares) | **ISC** | La única pieza de emulación **permisiva** del plano: si algo debe embarcarse o modificarse sin publicar, va aquí |

**Cómo se cablea:** `igir` normaliza y verifica la colección contra DAT y emite
el manifiesto de integridad → ese manifiesto es la fuente de verdad del catálogo
de `RomM` (no al revés: el catálogo no debe inventar procedencia) → `RomM` sirve
metadatos y control de acceso → `EmulatorJS` ejecuta en el navegador del puesto
→ **el control de acceso se hace en el borde de la red de la institución, no en
la aplicación**, porque el perímetro es justamente lo que define la legalidad.

🔴 **NEGATIVAS ESCRITAS, y son el núcleo de la receta, no el apéndice:**
1. **Nada de acceso REMOTO.** La ampliación para acceso remoto de bibliotecas la
   pidieron la VGHF y la SPN y fue **DENEGADA** en el 9º ciclo (regla final en
   vigor 2024-10-28). On-premises es terreno firme; remoto no está disponible.
2. **Nada de eludir controles de acceso** mientras la Class 10 no se conceda.
3. **RomM es AGPL-3.0 y se sirve por red**: cualquier modificación que la
   institución despliegue **debe publicarse**. Esto se dice en la propuesta, no
   en la fase de integración.
4. **No usar `duckstation` ni `DevilutionX`** en este stack: CC-BY-NC-ND y
   Sustainable Use License respectivamente. Ver P95.

---

## 🆕 Receta P93: **El verificador de port con el emulador como ORÁCULO** — primer uso medido de un agente que entra DENTRO del proceso emulado

**El problema real:** se porta o se reimplementa un título y nadie puede
demostrar que el comportamiento coincide con el original. Es juicio humano
contra capturas de pantalla.

**La pieza que lo cambia:** [drhelius/Gearboy](https://github.com/drhelius/Gearboy)
(1.236 ★, GPL-3.0, push 2026-11-29) **trae servidor MCP embebido**, igual que
sus hermanos [Gearsystem](https://github.com/drhelius/Gearsystem) (403 ★),
[Geargrafx](https://github.com/drhelius/Geargrafx) (266 ★) y
[Gearcoleco](https://github.com/drhelius/Gearcoleco) (146 ★). El agente no mira
el binario desde fuera: **lee memoria, pone breakpoints y conduce la ejecución.**

**Cómo se cablea:**
1. Un guion de entradas **determinista** (misma secuencia, mismos frames) se
   aplica al ROM original dentro de Gearboy vía MCP.
2. El agente captura **estado de memoria en direcciones declaradas** y el
   framebuffer en frames fijados — no "se ve igual", sino valores.
3. El mismo guion se aplica al port.
4. El entregable es un **informe de divergencia por dirección y por frame**.
5. Referencia de contraste cuando existe decompilación *byte-matching*:
   [tangosdev/sm64ds-decomp](https://github.com/tangosdev/sm64ds-decomp) (279 ★,
   MIT) para la clase de títulos que la tienen.

**Métrica correcta, tomada de la forma del plano y no de la productividad:** no
es "horas ahorradas", es **divergencias detectadas por frame determinista**. Un
verificador que no diverge nunca no está midiendo.

🔴 **NEGATIVAS:** Gearboy es **GPL-3.0** → es **herramienta interna de
verificación**, no componente embarcable; y `zeldaret/oot` y `pret/pokered`
(10.868 ★ combinadas) **no tienen concesión alguna** → se leen como oráculo y
**jamás entran como material de entrenamiento ni de *retrieval***.

---

## 🆕 Receta P94: **Dossier de fin de vida (EOL) para llegar ANTES de que se escriba el código voluntario de la Comisión**

**La ventana, y es estrecha:** la Comisión declinó la obligación el
**2026-06-16** y se comprometió a sentarse con consumidores y editores **antes
de finales de 2026**. **A 2026-11-15 el código voluntario no estaba publicado.**
Quien llegue con un plan **implementado** fija el estándar; quien llegue con una
posición lo hereda.

**El entregable NO es un documento, son tres capacidades demostrables:**

| Capacidad | Prueba de que existe | Referencia construible |
|---|---|---|
| **Modo sin red** | El título arranca y es jugable con la interfaz de red **apagada a nivel de sistema**, no simulada | Es la pregunta exacta que la ICE planteó |
| **Protocolo de servidor documentado** | Un tercero levanta un servidor mínimo **sólo con la documentación entregada** | [PretendoNetwork/account](https://github.com/PretendoNetwork/account) (AGPL-3.0) y [thepeacockproject/Peacock](https://github.com/thepeacockproject/Peacock) (AGPL-3.0) como forma de referencia |
| **Export de datos del jugador** | Fichero legible y completo, generado por el propio juego | Deber adyacente ya existente en protección de datos |

**Cómo se vende, y esto es lo que corrige la intuición:** **no es cumplimiento,
porque no hay obligación.** Se vende como ingeniería de producto y como
posición ante un estándar que aún se está redactando — y, en EMEA, con el
argumento añadido de que este plano **no dispara el Art. 50 del AI Act** (no
genera medios sintéticos), así que la carga de conformidad de IA es nula.

🔴 **NEGATIVAS:** (a) **no citar el código voluntario como si estuviera
publicado** — no lo está; (b) **no prometer que la enmienda al Digital Fairness
Act prosperará**: es presión de campaña sobre un instrumento publicado el
2026-11-11 (COM(2026) 1100), no un texto acordado; (c) **no vender esto en NA
como cumplimiento**: allí el instrumento es una exención, no un deber.

---

## 🆕 Receta P95: **El cortafuegos de licencia del plano del final — siete sondas antes de firmar.** COPIAR A TODAS LAS KB

Este plano produjo, **en una sola medición**, dos trampas que suman **21.159 ★**
y parecen open source sin serlo, un permiso de **90 bytes** no transferible, y
el **primer falso positivo dentro de la banda MIT** en siete industrias. Un
filtro por SPDX no detecta ninguna de las tres cosas.

| # | Sonda | Qué caza | Caso real de este pass |
|---|---|---|---|
| 1 | Si la API dice `NOASSERTION`, **leer los bytes de la raíz** | Todo lo demás de esta tabla | 9 de 28 repos del plano |
| 2 | Pesar el fichero **y leer su primera línea** | Falso positivo dentro de banda conocida | `xemu` a **1.177 B**, dentro de la banda MIT, y es nota **GPL-2.0** de QEMU |
| 3 | Un fichero de **~3,6 KB** es sospechoso de **fair-source no-OSS** | BSL 1.1 **y** Sustainable Use License | `DevilutionX` 3.629 B = SUL 1.0 (BSL 1.1 = 3.653 B: **24 B de diferencia**) |
| 4 | Un fichero **enorme** no implica restrictivo | Heurística de tamaño | `ruffle` a **108.294 B** es **MIT OR Apache-2.0** |
| 5 | Un fichero **diminuto** (<600 B) suele ser **puntero** | Grant que vive en tags SPDX por fichero | `dolphin`: `COPYING` de **494 B** → `LICENSES/` + tags |
| 6 | En una **distro**, auditar grants de **PAQUETE**, no la raíz | Concesiones nominativas sin SPDX | `batocera`: permiso de **90 B** a nombre de batocera |
| 7 | Resolver existencia con **`ls-remote`**, no con la API | 403 fuera de scope, 422 por renombrado o slug mal conjeturado | `Emudeck/EmuDeck` muerto; el real es `dragoonDorise/EmuDeck`. **ES-DE no está en GitHub: está en GitLab** |

**Las dos piezas que esta sonda bloquea en este plano, y conviene nombrarlas
para que nadie las vuelva a proponer:**
[stenzek/duckstation](https://github.com/stenzek/duckstation) (11.093 ★,
**CC-BY-NC-ND-4.0**: sin uso comercial y sin derivados) y
[diasurgical/DevilutionX](https://github.com/diasurgical/DevilutionX) (10.066 ★,
**Sustainable Use License 1.0**: sólo uso interno o no comercial).

**Las cinco que la sonda aprueba:**
[ruffle](https://github.com/ruffle-rs/ruffle) (MIT OR Apache-2.0, 19.004 ★),
[CorsixTH](https://github.com/CorsixTH/CorsixTH) (MIT),
[ares](https://github.com/ares-emulator/ares) (ISC),
[OpenLoco](https://github.com/OpenLoco/OpenLoco) (MIT) y
[daggerfall-unity](https://github.com/Interkarma/daggerfall-unity) (MIT).

## 🆕 Receta P87: **Host de mods no confiables 100% permisivo** — y la receta TERMINA donde empieza la distribución

**Problema.** El cliente quiere abrir su juego a mods (o ya los tiene como DLL
inyectadas) sin que un mod pueda leer el disco del jugador, abrir sockets,
colgar el servidor o tocar el estado del juego fuera de lo permitido. Y sin
meter en el repo nada que no pueda embarcar.

**Cableado, con las licencias leídas en bytes el 2026-11-30.**

| Paso | Pieza | Licencia | Por qué esta |
|---|---|---|---|
| 1. Elegir el aislamiento | **Wasmtime** (`LICENSE` 12.243, Apache-2.0) si hay JIT disponible; **wasm3** (1.092, MIT) si la plataforma prohíbe memoria ejecutable (iOS, consolas); **WAMR** (12.242, Apache-2.0, org `wasm-micro-runtime/`) para huella chica | Apache-2.0 / MIT | Los tres permisivos. La decisión es de plataforma, no de licencia. |
| 2. No escribir el host a mano | **Extism** (1.457, BSD-3-Clause) — SDK de host en 10 lenguajes, `max_pages` + `timeout_ms` deny-by-default | BSD-3-Clause | Evita reimplementar fuel/epoch/límites. El SDK .NET sirve los mismos 1.457 B byte a byte. |
| 3. Fijar el ABI | **Copiar la forma de `hordeforge/7dtd-wasm`** (MIT 1.080): callbacks `on_enable`/`on_tick`/`on_player_join`/`on_shutdown`, **fuel por callback**, tope de memoria verificado **en load** (no en runtime), tope de tamaño de módulo, y **cero objetos de juego, cero Reflection, cero tipos del host** expuestos al guest | MIT | Es la única implementación de referencia completa del plano. **0 ★: se cita como prueba de que el patrón cierra, no como dependencia.** |
| 4. Si la comunidad ya escribe scripts | **Luau** (1.124 + 1.068, MIT) con VM separada por nivel de confianza, vía **mlua** (1.182, MIT prefaciado) si el host es Rust; **QuickJS-ng** (1.212, MIT) si ya escriben JS | MIT | Luau está diseñado para esto: superficie de API recortada de fábrica. |
| 5. Si el aislamiento de runtime no alcanza | **Hyperlight** (`LICENSE.txt` 10.719, Apache-2.0) — micro-VM, aislamiento por hardware | Apache-2.0 | Para mods que *deben* correr código nativo. Cuesta más por llamada. |

**El paso que nadie pone y es el que ahorra el incidente:** el tope de memoria se
verifica **al cargar el módulo**, contra el declarado en el `.wasm`, y se
**rechaza** el módulo si lo excede. Verificarlo en runtime significa que el
servidor ya reservó la memoria.

⛔ **Lo que esta receta NO promete.** Aísla **ejecución**, no **distribución**:
no dice nada sobre cómo llega el mod al jugador, quién responde por su
contenido, ni quién decide si se publica. Eso es P88 y P90, y ahí **se acaba lo
permisivo**.

⚠️ **Y un gate obligatorio antes de fijar la versión:** correr P89. El runtime
de este stack tiene un aviso de escape de sandbox con deber de reporte encima.

---

## 🆕 Receta P88: **El expediente DSA de un portal de mods** — y la bifurcación AGPL que hay que poner en la propuesta ANTES de firmar

**Problema.** El cliente aloja (o quiere alojar) contenido hecho por jugadores
que se difunde a otros jugadores. Eso lo convierte en **plataforma en línea** bajo
el DSA, con deberes que no son de producto sino de **procedimiento**: reglas de
moderación publicadas, canal de reporte de contenido ilícito, **declaración de
motivos por cada restricción**, reclamaciones internas y transparencia.

**La bifurcación, y es de licencia, no de arquitectura.** Hay tres caminos y hay
que elegir en la propuesta:

| Camino | Qué se entrega | Coste real |
|---|---|---|
| **A. Alojar `thunderstore-io/Thunderstore`** (AGPL-3.0, `LICENSE` 34.520 `76a97c878c9c`) | Catálogo, API, comunidades por juego, dependencias, moderación — ya construidos | 🔴 **AGPL-3.0 sobre el servicio entero.** El fuente del derivado se ofrece a sus usuarios. Viable sólo si el entregable es **operar**, con el valor en la operación y el dictamen. |
| **B. Adoptar `ebkr/r2modmanPlus`** (MIT 1.067, push 2026-11-30) y no alojar registro | Cliente de escritorio multi-juego, cero carga de licencia | La distribución —y el expediente— quedan en Thunderstore. El cliente **no controla ni responde**, y tampoco puede exigir. |
| **C. Integrar mod.io** (servicio cerrado; SDK C++ MIT+BSL-1.0, plugin UE MIT 1.062) | Consola resuelta y moderación incluida | Se hereda el expediente de un operador que el cliente **no audita**. |

**El entregable que no se puede comprar**, y es el mismo hallazgo que el cycle 26
hizo en moderación: el **registro de declaraciones de motivos**. Ningún manager,
registro ni loader del tier lo produce. Se construye: cada decisión sobre un mod
(rechazo, retirada, despublicación) escribe una fila con el motivo, la regla
invocada, quién decidió, cuándo, y el canal de apelación — y esa tabla **es** el
cumplimiento.

🔴 **El reloj, y es el más corto de este plano.** Si el cliente es, o se parece
a, una plataforma UGC grande en la UE: **Roblox fue designada VLOP el
2026-08-31** con **46,6 M de usuarios UE** contra un umbral de **45 M**, plazo de
**cuatro meses** (fin-dic-2026 / principios-ene-2027, las fuentes discrepan),
coordinador **ACM** neerlandés. El margen estrecho es el dato accionable: **otras
plataformas UGC están cerca del umbral y no lo han modelado.** Medir usuarios
medios mensuales UE es una conversación de una semana y evita una designación
sin preparar.

⚠️ **Honestidad de alcance:** hay disputa académica sobre cuánto del DSA alcanza
a los juegos (KU Leuven, *"Digital games, a missed target of the DSA?"*). La
designación de Roblox es un hecho; el alcance general no está cerrado. **Va en
la propuesta como tal.**

---

## 🆕 Receta P89: **El gate CRA del sustrato de sandbox** — cuando el deber no es parchear sino DECIDIR POR ESCRITO si el escape es alcanzable

**Problema.** Desde el **2026-09-11** rigen las obligaciones de reporte del CRA.
El **Art. 13(5)** impone **diligencia debida al integrar componentes de
terceros, incluido FOSS no puesto en el mercado comercialmente** — es decir, el
runtime y el loader de P87. Y una vulnerabilidad activamente explotada en un
componente de terceros se reporta **si es explotable en el producto propio**.

**El caso concreto, con los datos primarios:**

```
RUSTSEC-2026-0269  /  CVE-2026-115392  /  GHSA-vqjp-4c8c-hfgg
fecha        2026-08-20
paquete      wasmtime
título       "Filesystem sandbox escape when paths or symlinks contain trailing slashes"
parcheado    >=24.0.13 <25 | >=36.0.14 <37 | >=46.0.3 <47 | >=47.0.4
hermano      RUSTSEC-2026-0268 / CVE-2026-115391  (heap del host controlado por el guest,
             streams WASIp3; unaffected <46.0.0)
```

**Los cinco pasos, y el tercero es el entregable:**

1. **Enumerar la versión REAL, no la del README.** `cargo tree -i wasmtime` o el lockfile. Extism `main` pide `wasmtime = "49"`; el **artefacto publicado** que consume el proyecto puede pedir otra. **La rama es la versión y la versión es la exposición.**
2. **Comprobar la línea major.** 🔴 **No hay release parcheada en la línea 43.x**: quien esté ahí no tiene arreglo dentro de su major y tiene que saltar de versión. Eso es presupuesto, no un bump.
3. 🟢 **ESCRIBIR LA DECISIÓN DE ALCANZABILIDAD.** *"El host no monta filesystem en el guest; los imports del ABI son `<lista>`; no hay ninguno que acepte una ruta; por lo tanto el escape de filesystem de 0269 no es alcanzable desde este producto."* **Fechada, firmada, con la lista de imports adjunta.** Eso es lo que el CRA pide y lo que nadie tiene.
4. **Volver a correrla cuando cambie el ABI**, no cuando cambie el runtime. El ABI es lo que determina la alcanzabilidad.
5. **No publicar el score de terceros.** El aviso trae un **vector CVSS 4.0 y ningún número**. El "8.8" que circula es cálculo ajeno: en un expediente regulatorio se cita el vector.

**Por qué se vende solo:** el cliente que embarca un sandbox cree que el sandbox
*es* el control. El CRA no pregunta si hay sandbox: pregunta si se hizo
diligencia sobre el componente y si se evaluó la explotabilidad **en el producto
propio**. Son dos párrafos y un anexo, y hoy no existen.

---

## 🆕 Receta P90: **El dictaminador de mods** — la pieza que hay que CONSTRUIR porque la industria tiene quien escribe mods y nadie que los revise

**El hueco, medido el 2026-11-30:** `mod review agent stars:>5` → 15 filas, **0
del plano**. `plugin security agent stars:>5` → 89 filas, **0 del plano** (todo
el volumen es seguridad de agentes AI genéricos: 1.457 + 1.133 + 1.022 ★).
Mientras tanto `universal-modder` **escribe** mods con 9.809 ★. **El agente que
falta no es el que programa: es el que dictamina.**

**Qué dictamina, y es lo que lo hace construible en vez de aspiracional.** No
"¿es este mod malicioso?" —pregunta abierta, sin criterio de parada— sino
**cuatro preguntas cerradas y mecánicas sobre el artefacto**:

| Pregunta | Instrumento | Veredicto |
|---|---|---|
| ¿Qué imports del host pide el módulo? | `wasm-objdump -x` / sección de imports del `.wasm` | **Diff contra la lista blanca del ABI.** Un import fuera de la lista = rechazo automático, sin modelo. |
| ¿Declara más memoria que el tope? | cabecera del `.wasm`, en load | rechazo automático |
| ¿Trae grant y es compatible con la distribución? | el árbol del paquete + `cat-file`, **nunca** el campo del clasificador (ver P91) | rechazo o escalado |
| ¿Qué hace lo que queda? | **acá, y sólo acá, entra el LLM**: resumen del comportamiento declarado contra el comportamiento observable en los imports | **propone, nunca decide** |

**El cableado concreto:** host de P87 → extractor de imports (`wasm-objdump`,
sección 2) → diff contra el ABI declarado en el repo → si pasa, el LLM redacta
el **motivo** → la fila entra en el registro de declaraciones de motivos de P88.
Para mods de script (Luau/JS) el equivalente del diff de imports es el conjunto
de globals alcanzables, que `AegisLua/AegisVM` (MIT 1.072) ya recorta y es la
única pieza medida que nombra **código generado** como su caso de uso.

🔴 **La regla que no se negocia: propone, nunca decide.** En EMEA una retirada de
contenido necesita **declaración de motivos** y **canal de apelación**; un
rechazo automático sin motivo legible es incumplimiento, no eficiencia. El
rechazo mecánico (imports, memoria, tamaño) **sí** puede ser automático porque su
motivo es citable en una línea: *"importa `fd_write`, que no está en el ABI"*.

---

## 🆕 Receta P91: **El inventario de grants de este plano**, con direcciones de aceptación asertadas para que un pass posterior sepa si se corrió de verdad

**Procedimiento** (sustituye cualquier escalera de nombres literales de archivo):

```bash
git ls-remote --symref https://github.com/OWNER/REPO HEAD     # vive + rama default
gh api -X GET search/repositories -f q='repo:OWNER/REPO'      # metadatos: repos/ da 403 en esta sesión
git clone --filter=blob:none --no-checkout --depth 1 URL d    # árbol sin blobs
git -C d ls-tree HEAD                                         # filtrar type==blob y (licen[cs]e|copying|notice), excluir .svg/.png/.jpg/.gif
git -C d cat-file -s SHA ; git -C d cat-file -p SHA | sha256sum
```

**Las cuatro razones por las que se mide así y no con `raw`:** (1) `cat-file -s`
es el tamaño del objeto git — **ninguna captura puede recortarlo**; (2) no hay
trampa de mayúsculas (`License.txt` ≠ `LICENSE.txt` en `raw`); (3) **el centinela
de 404 no puede aparecer** como grant de 14 B, porque no hay respuesta HTTP; (4)
el filtro del árbol encuentra nombres que ninguna lista predice — `MIT-LICENSE`,
`lua_LICENSE.txt`, `LICENSE.Harmony`, `THIRD-PARTY-NOTICES.md`.

**Direcciones de aceptación asertadas el 2026-11-30.** Un inventario que
reproduzca estas cifras está midiendo bien; uno que no, está leyendo a través de
un canal que recorta y **todos** sus números son dudosos:

| Dirección | Archivo | Bytes | sha256-12 |
|---|---|---|---|
| `bytecodealliance/wasmtime` | `LICENSE` | **12.243** | `268872b9816f` |
| `wasm-micro-runtime/wasm-micro-runtime` | `LICENSE` | **12.242** | `0a274df3755e` |
| `RimSort/RimSort` | `LICENSE.md` | **35.149** | `3972dc9744f6` |
| `BepInEx/Il2CppInterop` | `LICENSE` | **42.802** | `5eecce16e59e` |
| `thunderstore-io/Thunderstore` | `LICENSE` | **34.520** | `76a97c878c9c` |
| `modio/modio-sdk` | `LICENSE` | **2.848** | `9c5cb97fc177` |

**Tres gates que salen de esos seis valores:**

1. **wasmtime 12.243 y WAMR 12.242 difieren en UN byte** y tienen digests
   distintos. Ambos medidos con `cat-file`, donde nada se recorta: **la
   diferencia es real**, no el artefacto de captura que esta KB persiguió cuatro
   passes. Un gate que trate "−1 B" como señal de instrumento defectuoso se
   equivoca acá.
2. **Si el inventario reporta `Il2CppInterop` como "sin licencia" o
   "NOASSERTION" y para ahí, no se corrió.** Son 42.802 B que contienen
   **addendum LGPL-3.0 (7.653 B) + GPL-3.0 completa (35.149 B, byte-idéntica a
   RimSort)**, en ese orden. El clasificador falla ante una concatenación.
3. **Si reporta `modio/modio-sdk` como no permisivo, no se corrió.** Son MIT
   (bytes 0–1.070) **+ atribuciones BSL-1.0** de zlib y de un módulo CMake —
   ambas permisivas. `NOASSERTION` es del clasificador. El plugin Unreal del
   mismo publisher sale `MIT` limpio en 1.062 B: **mismo publisher, dos grants,
   y el mal clasificado es el que se empotra en el binario.**
## 🆕 Receta 84: **Stack de audio espacial de coste marginal cero — y la receta TERMINA donde termina lo permisivo**

**Problema.** El cliente quiere audio 3D creíble (fuentes posicionadas, oclusión
tras paredes, HRTF en auriculares) sin que el coste del middleware escale con sus
ingresos y sin meter en el repo nada que no pueda embarcar.

**Lo que NO se puede hacer, medido en este pass:** embarcar propagación acústica
real. [`pygsound`](https://github.com/GAMMA-UMD/pygsound) es **no comercial** por
notice de UNC Chapel Hill y **prohíbe expresamente pasar el software a un
tercero** —y un integrador de sistemas **es** un tercero—;
[`I-Simpa`](https://github.com/Universite-Gustave-Eiffel/I-Simpa) y
[`openPSTD`](https://github.com/openPSTD/openPSTD) son **GPL-3.0**; y el único
permisivo del tier, [`AcousticSimulator`](https://github.com/thecodeboss/AcousticSimulator)
(**MIT**), tiene **42 ★ y dos años sin push**.

**Cableado concreto:**

| # | Pieza | Licencia verificada en bytes | Rol en el pipeline |
|---|---|---|---|
| 1 | [hoene/libmysofa](https://github.com/hoene/libmysofa) | ✅ **BSD-3** sin título (1.450 B, `06d872db1eeb`) | **Entrada del dato HRTF**: lee los sets **AES69/SOFA**. Primer eslabón porque define qué oído se está modelando |
| 2 | [ValveSoftware/steam-audio](https://github.com/ValveSoftware/steam-audio) | ✅ **Apache-2.0** (11.357 B, `58d1e17ffe51`) | **El corazón, y el tier que se posee**: HRTF, oclusión y reflexiones. v4.8.1 |
| 3 | Wwise **o** FMOD **o** CRIWARE | ⛔ comercial, **precio según el tamaño del comprador** | **Autoría y mezcla: se ADOPTA, no se construye.** `steam-audio` entra como **plug-in** (FMOD 2.0+, Wwise 2023.1+), así que esta elección **no bloquea** la del punto 2 |
| 4 | [kcat/openal-soft](https://github.com/kcat/openal-soft) **o** [AmplitudeAudio/sdk](https://github.com/AmplitudeAudio/sdk) | 🟡 **LGPL-2.0** (23.329 B) / ✅ **Apache-2.0** (10.172 B) | **Motor y mezclador** cuando NO hay middleware comercial. LGPL-2.0 es copyleft **de biblioteca**: enlazable sin absorber el producto |
| 5 | [ddiakopoulos/libnyquist](https://github.com/ddiakopoulos/libnyquist) | ✅ **BSD-2** (1.301 B, `42fb1e151ace`) | Decodificación de formatos de entrada (wav/ogg/flac/mp3) |
| 6 | [stechyo/godot-steam-audio](https://github.com/stechyo/godot-steam-audio) | ✅ **MIT** (1.063 B) | Sólo si el motor es **Godot**: el binding que Valve no publica |
| 7 | [EYamanS/fmod-studio-mcp](https://github.com/EYamanS/fmod-studio-mcp) | ✅ **MIT** (1.076 B) | La capa agéntica **encima del middleware adoptado** (ver Receta 85) |

**Las tres negativas que se escriben en la propuesta** (y que son el valor del
entregable, no su límite):

1. **No incluye propagación acústica simulada.** El tier está bloqueado y se dice
   así; si el cliente la necesita de verdad, el camino es **licenciamiento con la
   Office of Technology Commercialization de UNC**, no un build.
2. **No reemplaza la herramienta de autoría.** No existe open source de ese tier,
   ni genérico ni de juegos, y proponerlo es falsable en diez minutos.
3. **No se embarca `Cavern`** —618 ★, el más fresco del plano— porque su licencia
   propia **prohíbe vender cualquier parte** y exige **permiso del autor para uso
   público**. Es la pieza que un desarrollador encontraría primero y la que hay
   que descartar por escrito.

**La cláusula de contrato que habilita:** *"la capa de espacialización se entrega
bajo Apache-2.0 y es propiedad intelectual del cliente; la herramienta de autoría
es licencia de terceros a nombre del cliente, cuyo tier depende de sus propios
ingresos y no de la arquitectura entregada; el pipeline termina en «sonido
colocado y mezclado» y no incluye simulación de propagación."*

---

## 🆕 Receta 85: **El adaptador MCP del middleware que el cliente YA tiene** — el hueco de 17 estrellas

**Problema.** El equipo de audio del cliente pasa horas en tareas mecánicas de
Wwise/FMOD (crear eventos, nombrar y versionar banks, cablear RTPCs, auditar
sonidos huérfanos) y quiere un agente que las haga. No hay producto.

**El tamaño del hueco, medido:** del lado **generación** los agentes de audio
suman **1.390 ★**; del lado **runtime/autoría**, **18 ★** en total
([`fmod-studio-mcp`](https://github.com/EYamanS/fmod-studio-mcp) 17 ★,
[`wwise-mcp`](https://github.com/linnn-nb/wwise-mcp) 1 ★). **Asimetría de 77 a 1.**
No es un mercado disputado.

**Cableado concreto, en este orden porque el paso 1 puede cancelar el proyecto:**

| # | Paso | Herramienta / artefacto | Qué produce |
|---|---|---|---|
| 1 | **Compuerta de licencia del puente existente** | `git log --since=2023-06-01 --until=2023-08-08` sobre [alessandrofama/wwise-godot-integration](https://github.com/alessandrofama/wwise-godot-integration) | 🔴 **T108**: su `LICENSE` asigna a **Audiokinetic** el copyright de todo lo creado en esa ventana de 69 días. **Esto no se responde leyendo el archivo de licencia** — y decide si el puente se puede reusar o hay que reescribirlo |
| 2 | **Compuerta de configuración de build** | `framework/include/saf.h` si entra [`Spatial_Audio_Framework`](https://github.com/leomccormack/Spatial_Audio_Framework) | **T107**: el repo es **ISC o GPL-2.0 según qué módulos se habiliten**. El artefacto auditable es el build, no el repo |
| 3 | **Forma de referencia** | [`fmod-studio-mcp`](https://github.com/EYamanS/fmod-studio-mcp) (MIT) · [`wwise-mcp`](https://github.com/linnn-nb/wwise-mcp) (MIT) | La superficie de herramientas MCP que ya funciona: se adopta la forma, se amplía la cobertura |
| 4 | **Adaptador propio** | MCP sobre la API de autoría del middleware del cliente | El entregable. **Uno por herramienta**, porque no hay abstracción común entre Wwise, FMOD y CRIWARE |
| 5 | 🔴 **El caso APAC** | **CRIWARE / ADX2 (CRI Middleware, Tokio)** | **No existe adaptador MCP alguno.** Si el cliente es japonés, el paso 3 no tiene referencia y el alcance es mayor — hay que cotizarlo distinto |
| 6 | **Arnés de evaluación** | fixtures de banks + comparación de mezcla antes/después | Lo que hace aceptable un agente que toca la mezcla: el agente **propone**, un diseñador de sonido **aprueba** |

**La negativa que va escrita:** el adaptador **no mezcla en producción sin
revisión humana**. La mezcla es juicio artístico y el fallo es audible para todos
los jugadores a la vez. Es la misma forma de la lista de rechazos que esta KB
viene usando desde el plano de datos: **el agente propone, el humano firma.**

---

## 🆕 Receta 86: **Expediente de marcado de audio sintético (Art. 50) — separando el runtime, que no marca, de la generación, que sí**

**Problema.** El cliente genera SFX, música o voz de NPC con modelos y necesita
saber **qué** tiene que marcar, **cuándo** y **qué entrega** como prueba. El plazo
del **marcado legible por máquina del Art. 50(2)** vence el **2-dic-2026**.

**El error que esta receta evita:** tratar *"audio con IA"* como una sola cosa. La
línea que importa es la que separa las dos mitades del plano, y la industria ya la
nombró (KPMG: las integraciones profundas serán **back-end**, no de cara al
jugador):

| Salida de audio | ¿Es contenido sintético a efectos del Art. 50? | Qué se hace |
|---|---|---|
| HRTF, oclusión, reflexiones, mezcla, atenuación (`steam-audio`, `openal-soft`, `AmplitudeAudio`) | 🟢 **No.** Procesa un sonido que ya existe; no lo genera | **Nada.** Y es el argumento de que esta mitad se puede desplegar **sin carga de conformidad** |
| SFX, música o voz **generados** (`audio-studio-mcp`, `music-skill`, `lumina-sfx`, voz de NPC) | 🔴 **Sí, el audio está explícitamente cubierto** | Marcado + divulgación + inventario |

**Cableado concreto del expediente:**

| # | Pieza | Rol |
|---|---|---|
| 1 | **Clasificador de salidas** | Recorre el pipeline de audio y etiqueta cada salida como *procesada* o *generada*. **Es el entregable que define el alcance de todo lo demás** |
| 2 | **Inventario de modelos de audio** | Qué modelo, qué versión, qué pesos, qué licencia de pesos (⚠️ en audio generativo el código suele ser permisivo y **los pesos no**) |
| 3 | **Marcado en capas** | Según el **Código de Práctica**: metadatos firmados + marca de agua imperceptible + *fingerprinting*. ⚠️ **No es vinculante**, pero se espera que sea la vara del regulador |
| 4 | **Divulgación de NPC conversacional** | Deber **ya vigente desde el 2-ago-2026**: al jugador se le dice que habla con una IA. No espera al 2-dic |
| 5 | **Adapter de etiquetado de China** | Esta KB ya lo tiene del cycle 21: la etiqueta **va embebida en el archivo y se escribe al encodear**. **Mecánica distinta de la europea** ⇒ un adapter por régimen, no uno global |
| 6 | **Nota de política interna** | Decisión explícita tipo **Games Workshop (enero 2026, prohibición total a empleados)**, porque el riesgo de *review-bombing* es de marca, no de norma |

**Las negativas que van escritas:**

1. **No se certifica conformidad.** Se produce el expediente con el que el cliente
   y sus abogados la sostienen. ⚠️ Todas las fechas de esta receta vienen de
   **blogs jurídicos y de proveedores verificados en modo extendido**, **no del
   Diario Oficial**: `eur-lex.europa.eu` no resuelve en esta sesión.
2. **No se marca el runtime.** Marcar un HRTF como *"contenido generado por IA"*
   **inventa un deber que el cliente nunca aceptó** — el mismo error que esta KB
   se prohibió en el plano de reclamos de automotive.
3. **No se promete que el marcado sobreviva la recompresión.** Es una propiedad
   medible del pipeline del cliente y se mide, no se afirma.

---


## 🆕 Receta 80: **Pipeline de píxel 100% permisivo, con el reescalado detrás de una interfaz** — la receta que resuelve el cuello cerrado del cycle 27

**Problema.** El cliente quiere calidad visual moderna (reescalado, *frame
generation*, denoising) y un entregable que Globant pueda mantener, sin EULA de
fabricante en el repositorio del producto.

**Lo que NO se puede hacer, medido:** poner `FidelityFX-SDK`, `intel/xess` o
`NVIDIA/DLSS` dentro del repo del cliente. Los tres son **binario-solamente**,
los tres prohíben **ingeniería inversa**, AMD acota la responsabilidad a **US$10**
y NVIDIA exige que quien acepte sea **mayor de edad**.

**Cableado concreto:**

| # | Pieza | Licencia verificada | Rol en el pipeline |
|---|---|---|---|
| 1 | [shader-slang/slang](https://github.com/shader-slang/slang) | Apache-2.0 WITH LLVM-exception (1.490 B) | **lenguaje único de shading**. La excepción LLVM libera de 4(a)/4(b)/4(d) lo *"embedded into an Object form"*: escrita para el shader compilado que se distribuye |
| 2 | [KhronosGroup/SPIRV-Tools](https://github.com/KhronosGroup/SPIRV-Tools) + [SPIRV-Cross](https://github.com/KhronosGroup/SPIRV-Cross) | Apache-2.0 (12.900 B / 11.358 B) | validar y optimizar SPIR-V; traducir a HLSL/MSL para las plataformas que no lo toman |
| 3 | [bkaradzic/bgfx](https://github.com/bkaradzic/bgfx) **o** [DiligentGraphics/DiligentEngine](https://github.com/DiligentGraphics/DiligentEngine) | BSD-2 (1.299 B) / Apache-2.0 (10.173 B) | abstracción de API. bgfx si el equipo es C++ puro; Diligent si hay que llegar a WebGPU |
| 4 | [NVIDIA-RTX/Streamline](https://github.com/NVIDIA-RTX/Streamline) | ✅ **MIT** (1.591 B) | **la única pieza permisiva del tier de reescalado**: una interfaz, tres backends |
| 5 | DLLs de DLSS/FSR/XeSS | ⛔ EULA de cada fabricante | **dependencia de runtime, NO vendorizada**: se descargan en build/instalación, nunca entran al repo |
| 6 | [RenderKit/oidn](https://github.com/RenderKit/oidn) | Apache-2.0 (11.358 B) | denoising; el único del tier que **sí** es permisivo |
| 7 | [wolfpld/tracy](https://github.com/wolfpld/tracy) + [baldurk/renderdoc](https://github.com/baldurk/renderdoc) | BSD-3 (1.618 B) / MIT (1.205 B) | la medición, que es lo que hace vendible el punto 4 |

**La cláusula de contrato que esta receta habilita:** *"ningún binario sujeto a
EULA de fabricante se incorpora al repositorio ni al artefacto de build; la
integración de reescalado se realiza contra la interfaz MIT de Streamline, con
degradación verificada a un camino sin reescalado"*. Es la misma forma del
*escape hatch* del cycle 25 — y **el fallback no es cortesía: es lo que permite
firmar esa cláusula.**

---

## 🆕 Receta 81: **Auditoría de alcance cuando la licencia lleva su propia lista de archivos (canal 15)** — el procedimiento de 943 líneas

**Cuándo.** Cuando el archivo de licencia abre con *"applies to all files
**except as noted below**"* o equivalente. Medido en
`GPUOpen-LibrariesAndSDKs/FidelityFX-SDK` (`docs/license.md`, 65.681 B).

**Por qué no alcanza leer el grant.** Hay **dos** grants en el archivo: el
restrictivo (default) y MIT (excepción). **Qué grant cubre un archivo dado es una
pregunta de pertenencia a un conjunto de 943 elementos**, no de lectura.

**Procedimiento:**

1. **Localizar el grant.** Raíz `ENUM=0` **no** es "sin licencia": probar
   `docs/`, `license/`, y variantes de caja (`License.txt`, `LICENSE.TXT`) —
   **T104**.
2. **Extraer la lista** de entradas enumeradas (acá: líneas que empiezan con
   `` - ` ``). Contarlas y **declarar el número** en el informe (943).
3. **Normalizar separadores.** La lista usa `\` de Windows. **Un matcher POSIX
   falla en el 100% de las entradas y produce un falso "no está en la
   excepción"** — es decir, el error cae del lado de declarar propietario lo que
   es MIT, y el equipo descarta código que podía usar.
4. **Enumerar el árbol** del checkout en la **misma rama** que se midió (**canal
   11**: la rama es la versión y la versión es la licencia).
5. **Diferencia de conjuntos.** Lo que está en el árbol y no en la lista queda
   bajo el grant restrictivo. **Clasificar por extensión** y reportar: en
   FidelityFX la excepción cubre **358 `.h` + 179 `.cpp` + 110 `.hlsl` + 27
   `.hpp` + 17 `.hlsli` = 691 archivos de código**.
6. **Comparar el aviso de terceros contra la versión del producto.** Acá:
   `3rdpartynotice.md` dice **"FSR™ SDK 2.4.0"** y el README anuncia **4.1.2**.
   **Dos versiones mayores de desfase ⇒ el archivo que nombra a los terceros
   describe otro software**, y eso se escribe en el informe.
7. **Fijar el commit.** La respuesta vale para el HEAD medido. Registrarlo
   (`7539ae8b6568`).

**Resultado entregable:** una tabla de tres columnas —ruta, grant que la cubre,
evidencia— y **no** una frase del tipo "el SDK es MIT" ni "el SDK es
propietario". **Las dos son falsas.**

---

## 🆕 Receta 82: **Resolver un repo cuya licencia es un índice REUSE** (`KTX-Software`)

**Cuándo.** El archivo de licencia es **prosa que admite pluralidad**: `LICENSE.md`
de `KhronosGroup/KTX-Software` (1.796 B) dice *"there are many other licenses in
use in this repository"* y, crucialmente, *"**with rare exceptions** all are open
source licenses that we believe to be mutually compatible"*.

**Lo que esa frase significa, sin adornos:** el proyecto **declara que hay
excepciones no open source adentro y no las enumera**. Ninguna lectura del
archivo de licencia puede cerrar la pregunta. **Es tabulable como procedimiento,
no como licencia** — y el badge dice `NOASSERTION`, que acá sí es honesto.

**Procedimiento:**

1. Clonar la rama default (`main`) y **fijar el commit** (`983695c10561`).
2. Enumerar `LICENSES/*.txt` — es el índice real que el `LICENSE.md` nombra.
3. Correr el **comprobador REUSE** (el propio proyecto declara que el repo pasa
   REUSE, lo que significa que **cada archivo lleva su SPDX o está cubierto por
   `REUSE.toml`**). Eso convierte la pregunta en una consulta mecánica por
   archivo.
4. **Listar las "rare exceptions"**: todo SPDX del inventario que no esté en la
   lista permisiva del cliente. Ésas son las que el README admite y no nombra.
5. Decidir por **subconjunto de uso**: si sólo se necesita leer/escribir KTX2, el
   subconjunto es la librería, no las herramientas ni los tests.

**Aplicable también a:** `GPUOpen-Tools/compressonator` (7 subcarpetas de
terceros: astc, directxtex, etcpack, imgui, json, opencv, openexr) y
`PixarAnimationStudios/OpenUSD` (**60 secciones de terceros** en un archivo).
**Regla transversal del plano del píxel: en esta capa el acondicionamiento de
assets vendoriza terceros por diseño, y el inventario por archivo es el único
instrumento.**

---

## 🆕 Receta 83: **El gate de SBOM para licencias sin identificador SPDX** (TOST, Prosperity, y el `NOASSERTION` inocente)

**Problema.** El pipeline de conformidad del cliente exige un SPDX ID por
componente. Tres casos medidos en este pass **rompen ese requisito de tres
maneras distintas**, y hay que distinguirlas porque **la respuesta correcta es
distinta en cada una**:

| Caso | Repo | Qué pasa | Qué se escribe en el SBOM |
|---|---|---|---|
| **No hay ID** | `OpenUSD` 7.683 ★ · `OpenSubdiv` 3.092 ★ | **TOST 1.0**: permisiva, difiere de Apache sólo en la Sección 6, renombrada a pedido de la ASF, **no está en SPDX** | `LicenseRef-TOST-1.0` + texto adjunto + nota *"Apache-2.0 con Sección 6 distinta"*. 🔴 **`Apache-2.0` es un dato falso** |
| **El ID existe y es prohibitivo** | `lygia` 3.532 ★ | **Prosperity-3.0.0**: noncommercial, trial comercial de **30 días para toda la empresa**, no por persona | `Prosperity-3.0.0` + 🔴 **excluir del entregable**. El badge decía `NOASSERTION`: **el canal no distingue noncommercial de desconocido** |
| **El ID falta pero el grant es impecable** | `shaderc` 2.203 ★ · `tracy` 17.199 ★ | `NOASSERTION` por **preámbulo o archivos múltiples**, con Apache verbatim / BSD-3 limpio adentro | el SPDX **real leído del archivo** + sha256 como evidencia. **No escalar: no hay hallazgo** |

**Gate ejecutable, en orden:**

1. `git ls-remote --symref` → existe, rama default, HEAD. **Único árbitro de
   existencia** (y recordar **T95/T106**: `total=0` en el canal de búsqueda
   significa **fork**, no ausencia — `gamescope`, 5,2k ★, es invisible).
2. Leer el archivo **en bytes** sobre esa rama, probando **variantes de caja**
   (T104). Guardar **tamaño + sha256₁₂**.
3. **Buscar la cláusula operativa, nunca el título** (el grant puede no tener
   título, ser un puntero, estar en el README o venir en un comentario de C —
   T105).
4. Clasificar en una de las **tres filas** de la tabla de arriba.
5. Sólo entonces decidir. **Un `NOASSERTION` no abre un ticket; un `Prosperity`
   cierra una puerta; un TOST exige un `LicenseRef` y una nota.**

🔵 **Y el control de integridad que esta receta hereda de la Receta 21:** guardar
el `sha256` permite detectar el cambio que **no mueve el tamaño** (el Change
Date de SpacetimeDB, cycle 24) **y el delta de 1 byte que es un typo en el
grant** (`compressonator/license/sdklicense.txt`: falta la `s` de *"is"*,
1.097 B contra 1.098 de sus cinco hermanos byte-idénticos). **Un diff de
licencias por `size` no ve ninguno de los dos.**

## 🆕 Recetas del pass cycle 26 (2026-11-28) — el plano del expediente

### 🧩 Receta 76: **El expediente de moderación conforme al DSA** — el entregable que no se puede comprar

**Problema.** El cliente ya tiene un clasificador (cycle 13: Detoxify, NeMo
Guardrails) y ya tiene una puerta (cycle 22). Lo que no tiene es lo que el **DSA
Art. 17** exige: que cada silenciamiento, suspensión o expulsión llegue al
jugador con **motivos**, y que el **Art. 20** le dé un **reclamo interno**.
Medido este pass: **0 repos** en todo GitHub producen ese artefacto.

**Cableado concreto.**

1. **Ingesta del reporte** → `RykoTheDev/PlayerConnect` (**CC0-1.0**, 60 ★) si
   el cliente está en Godot, o `therealPaulPlay/OpenReport` (**MIT**, 2 ★) como
   formulario agnóstico. Ambos son diminutos: se adoptan como **esquema de
   datos**, no como producto.
2. **Señal automatizada en paralelo** → `Stream-AD/MIDAS` (**Apache-2.0**,
   10.172 B) sobre el grafo cuenta↔dispositivo↔IP para multi-cuenta y *bot
   farms*. `safe-graph/DGFraud` (**Apache-2.0**) sólo como referencia de
   algoritmos: **está dormido desde 2022-04-20**, no se adopta como dependencia.
3. **Clasificación con SPAN, no con etiqueta** → `yuanzhe-jia/toxic-language-detection`
   (**MIT**, 1.062 B). 🔴 **Esta elección es la que hace posible la receta:** el
   Art. 17 pide motivos específicos, y un *score* de 0,87 no es un motivo. **Un
   span citable sí.**
4. **Redacción antes del humano** → `data-privacy-stack/presidio` (**MIT**,
   12.102 ★) sobre el paquete de evidencia. ⚠️ **Fijar la dirección nueva**: ya
   **no** es `microsoft/presidio`.
5. **Cola y decisión** → `chatwoot/chatwoot` (**MIT Expat**, 40.725 ★) como mesa,
   con colas y campos propios. ⛔ **No vendorizar `enterprise/`.** Rama default
   **`develop`**.
6. **El artefacto** — lo que se construye, y es el 70 % del esfuerzo: por cada
   decisión, un registro inmutable con **política aplicada**, **span de
   evidencia**, **clasificador + versión**, **revisor** (humano o automático,
   declarado), **timestamp**, **texto de motivos enviado**, y **estado de
   apelación**.
7. **Apelación** → cola separada en la misma mesa, con **SLA distinto** y
   **revisor distinto del que decidió**.

**Las dos negativas que la receta se impone.**
- ⛔ **Nunca** se declara "revisado por un humano" si lo decidió un clasificador.
  Es la única afirmación del expediente que, si es falsa, convierte un problema
  de compliance en un problema de fraude.
- ⛔ **No** se promete "conformidad DSA": se entrega **el expediente y su
  trazabilidad**. La calificación jurídica es del cliente y de su asesor.

**Dónde aplica.** La **exención del Art. 19(1)** saca a micro y pequeñas empresas
del Art. 20 — **preguntarlo antes de dimensionar**: para un cliente indie la
receta se reduce a los pasos 1-4 y 6.

---

### 🧩 Receta 77: **La mesa de soporte de juego sobre base genérica** — cerrando el "cero" del cycle 15

**Problema.** El cycle 15 declaró *"soporte al jugador: oferta cero"*. Es cierto
para una mesa **nativa de juegos** y falso como enunciado sobre la oferta: hay
40.725 ★ de mesa genérica adoptable. La receta es el *binding*.

**Cableado.**

1. **Base** → `chatwoot/chatwoot` (MIT Expat + carve-out condicional). Alternativa
   si se requiere Apache: `polonel/trudesk` (**Apache-2.0 por apéndice**, 555 B —
   `NOASSERTION` era falso negativo).
2. **Lo que hay que construir, porque es lo que la mesa genérica no sabe:**
   identidad de jugador ↔ cuenta de plataforma (Steam/PSN/Xbox/Nintendo), estado
   de *entitlement* (atar con el camino del dinero del cycle 20), historial de
   sanciones, y **el estado del dispositivo/build**.
3. **Tier 1** → `RasaHQ/rasa` (**Apache-2.0**). ⚠️ **Rama default `3.6.x`**: un
   *ladder* `{main,master}` lo reporta sin grant.
4. **Señal de reviews hacia el backlog** → `Matrix030/SteamLensAI` (MIT, 6 ★) y
   `hawkmill/app-pain-skill` (MIT, 3 ★). Se adoptan como **ejemplo de pipeline**,
   no como producto: 6 y 3 ★ no sostienen producción.
5. ⚠️ **Si se evalúa Typebot** para el flujo conversacional: **FSL-1.1-Apache-2.0**.
   Permitido *"in connection with professional services that you provide to a
   licensee"* — es decir, **Globant puede construir con él para un cliente
   licenciatario**, y **no** puede ofrecerlo como servicio propio. Convierte a
   **Apache-2.0 a los 2 años** por versión.

⛔ **Descartados con motivo, no por gusto:** `uvdesk/community-skeleton`
(19.661 ★, **OSL-3.0** recíproca), `zammad` y `frappe/helpdesk` (**AGPL-3.0**,
34.522 B, mismo hash), `GroundedCoreAI/nexusdesk` (199 ★ con **3 forks** a dos
meses: ★ sin adopción).

---

### 🧩 Receta 78: **El gate de nombre canónico (canal 14)** — 5 minutos antes de escribir una URL en un SOW

**Problema.** Dos proyectos de este pass cambiaron de owner sin aviso:
`microsoft/presidio` → `data-privacy-stack/presidio` y `web-mech/badwords` →
`nyvorin/badwords`. `git ls-remote` sirve **los dos** nombres con el **mismo
HEAD**, así que una verificación de liveness **no detecta la mudanza**. Y lo que
cambia no es la URL: es **quién mantiene el proyecto**.

**Procedimiento, por dirección que entre a un SOW.**

1. `git ls-remote --symref https://github.com/<owner>/<repo> HEAD` → vivo, rama
   default, y HEAD.
2. `gh api -X GET search/repositories -f q='repo:<owner>/<repo>'`:
   - `total=1` → **ése es el nombre canónico**.
   - **HTTP 422 "Validation Failed"** → **el repo se movió**. La búsqueda no
     sigue renames; git sí.
3. Si hubo 422: `WebFetch` de `https://github.com/<owner>/<repo>` → la página
   sirve el **owner nuevo**. Leer el README: Presidio dice *"has moved to a new
   home!"*.
4. Confirmar identidad comparando **HEAD** y **sha256 de la licencia** por los
   dos nombres. Iguales ⇒ es el mismo repo, no un fork.
5. 🔴 **Escribir en el SOW el owner nuevo y el hecho de la mudanza.** *"Mantenido
   por Microsoft"* dejó de ser cierto para Presidio: pasó a una org comunitaria.

⚠️ **Límite del instrumento en este harness, medido este pass:** `gh api
repos/<owner>/<repo>` devuelve **403 "not enabled for this session"** fuera del
set de repos adjuntos, mientras `search/repositories` responde de todo GitHub.
**Por eso el paso 2 usa `repo:` en search y no el endpoint por repo.**

---

### 🧩 Receta 79: **El triaje de licencia *source-available*** — dos preguntas que reemplazan a "¿es OSI?"

**Problema.** Este pass encontró la **7ª forma** del defecto de licencia: un
archivo que **nombra Apache** y **concede** algo más estrecho (`typebot.io`,
FSL-1.1). El pass automotriz encontró la misma forma con un veredicto **opuesto**
(`sovity/edc-ce`, Elastic License 2.0). Un detector de SPDX devuelve
`NOASSERTION` en los dos casos y un grep por `Apache License` acierta en los dos
y **se equivoca en los dos**.

**Procedimiento.**

1. **Comparar bytes contra la longitud canónica de la licencia que NOMBRA**, no
   contra un umbral fijo. Apache-2.0 canónico medido en esta KB: **10.141–11.559 B**.
   Typebot = 3.755 B = **un tercio** ⇒ no es Apache, es otra cosa que lo menciona.
   *(La regla automotriz decía "bajo ~2 KB"; Typebot está encima y aun así es un
   puntero-con-condiciones: el umbral fijo era la parte débil de la regla.)*
2. **Leer el archivo entero si es corto.** Corto **no** significa inválido:
   `polonel/trudesk` (555 B) y `samvera/hyku` (682 B) son **grants válidos** por
   apéndice prescrito.
3. **Las dos preguntas que deciden:**
   - ¿Hay **carve-out de servicios profesionales**? FSL-1.1: **sí, por escrito**.
     Elastic 2.0: **no**.
   - ¿**Convierte**, y cuándo? FSL-1.1: **Apache-2.0 al 2º aniversario** de cada
     versión. Elastic 2.0: **nunca**.
4. **Carve-out por directorio:** si el archivo nombra un directorio (`enterprise/`,
   `ee/`, `Extras`), el grant está **partido**. Verificar si la cláusula es
   **condicional** (*"if that directory exists"*, Chatwoot) y excluir ese
   directorio del *vendoring* y del build.
5. 🟡 **Un hash de Apache que coincide no acredita nada.** `43070e2d4e53` /
   11.356 B apareció en **4 owners inconexos** este pass: identifica la
   **plantilla de GitHub**, no al publicador ni al mantenedor.

## 🆕 Recetas del pass cycle 25 (2026-11-25) — el plano del cuerpo

### 🧩 Receta 72: **Cross-play competitivo 100 % permisivo** — determinismo primero, red después

**Problema.** El cycle 24 dejó el cable resuelto y el rollback sin líder. Un
título competitivo con jugadores a 150–250 ms (el caso LATAM y el caso
intra-APAC) necesita rollback, y el rollback necesita que **las dos máquinas
calculen el mismo estado**. Si se elige la física antes que el determinismo, el
proyecto se entera tarde.

**Stack, todo con licencia leída en bytes:**

| Eslabón | Pieza | Licencia **medida** | Por qué esta |
|---|---|---|---|
| Simulación + rollback | [xpTURN/Klotho](https://github.com/xpTURN/Klotho) | **Apache-2.0** (11.336 B) | Trae `FP64` 32.32, `FPPhysicsWorld`, `FPNavMesh`, HFSM, replay **y** los tres modelos de red, con adaptadores Unity y Godot (.NET) |
| Transporte | [RevenantX/LiteNetLib](https://github.com/RevenantX/LiteNetLib) (C#) o [skywind3000/kcp](https://github.com/skywind3000/kcp) | **MIT** (1.090 B · 1.091 B) — medidas en el cycle 24 | Klotho transporta **sólo inputs**: no hace falta replicación de estado |
| Matchmaking | [googleforgames/open-match](https://github.com/googleforgames/open-match) | **Apache-2.0** (11.345 B) — cycle 24 | Ya inventariado; encaja sin cambios |
| Servidores elásticos | [agones-dev/agones](https://github.com/agones-dev/agones) | **Apache-2.0** — cycle 4 | El modo *server-driven* de Klotho necesita un servidor por sala |
| Verificación | `SyncTestRunner` + `DeterminismVerificationRunner` (dentro de Klotho) | — | **El único instrumento de verificación de determinismo medido en 25 passes** |

**Cómo se cablea, en orden (y el orden es la receta):**
1. **Primero el analizador, no el gameplay.** Activar el `DeterminismAnalyzer` de
   Klotho en el build **antes** de escribir la primera regla: marca `float` y
   APIs no deterministas en el código de simulación. Un proyecto que lo activa en
   el mes 6 ya tiene coma flotante repartida por todo el dominio.
2. Modelar el estado como componentes del ECS de Klotho (`[KlothoComponent]`),
   con **toda** la aritmética en `FP64` / `FPVector3`.
3. Elegir modelo de red **por género**: lucha/acción → rollback con predicción;
   estrategia → lockstep P2P; shooter/MMO → server-driven autoritativo.
4. Conectar el transporte: LiteNetLib si el cliente es .NET puro; kcp si hay un
   dedicado en C/C++.
5. Correr `SyncTestRunner` en CI **en cada plataforma de destino** (es ahí donde
   el determinismo se rompe: distinto chip, distinto compilador).

⚠️ **Riesgo que hay que escribir en la propuesta:** Klotho tiene **88 ★ y un
mantenedor** (último push 2026-10-31). Mitigación medida: el grant es Apache-2.0
(forkable sin fricción) y el núcleo es **C# puro agnóstico de engine**, de modo que
un fork interno es viable. Alternativa comercial si el cliente no acepta bus
factor 1: **Photon Quantum** (no OSI).

---

### 🧩 Receta 73: **Locomoción y animación aprendidas, sin disparar el Art. 50 del AI Act**

**Problema.** El cliente EMEA quiere resultados de IA **este trimestre** y el
plazo del **Art. 50(2)** vence el **2026-12-02**. Todo lo que genere audio,
imagen, vídeo o texto entra en el marcado legible por máquina. Un personaje que
**se mueve mejor** no genera contenido sintético.

**Stack, todo Apache-2.0 o MIT, medido hoy:**

| Paso | Pieza | Licencia **medida** | Rol |
|---|---|---|---|
| 1. Entrenar | [newton-physics/newton](https://github.com/newton-physics/newton) | **Apache-2.0** (10.173 B) | Física GPU diferenciable, **Linux Foundation**, 1.0 GA en GTC 2026 |
| 1b. Alternativa de entrenamiento | [mujocolab/mjlab](https://github.com/mujocolab/mjlab) sobre [google-deepmind/mujoco_warp](https://github.com/google-deepmind/mujoco_warp) | **Apache-2.0** (11.352 · 11.357) | El patrón Isaac-Lab **sin** Isaac Sim ⇒ sin EULA |
| 2. Entorno / API | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | **MIT** (1.104 B) | La API de entorno; multi-agente con [PettingZoo](https://github.com/Farama-Foundation/PettingZoo) (MIT 1.073 B) |
| 3. Exportar movimiento | [guillaumeblanc/ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | **MIT** (1.183 B) | Runtime esqueletal agnóstico de engine + toolchain desde glTF/FBX/Collada |
| 4. Mezclar en runtime | `Prowl.Motion` vía [ProwlEngine/Anthology](https://github.com/ProwlEngine/Anthology) | **MIT** (1.065 B) | Grafos de estado, capas, IK, retargeting humanoide. NuGet v3.9.3, **única dependencia `Prowl.Vector`** |
| 5. Si hace falta *motion matching* | [JLPM22/MotionMatching](https://github.com/JLPM22/MotionMatching) | **MIT** (1.081 B) | **El upstream real** — no el fork de 1 ★ que devuelven los buscadores |

**Por qué cumple sin expediente:** ninguno de los 6 componentes produce audio,
imagen, vídeo ni texto sintético de cara al jugador. Lo que produce es **una
política de control** y **clips de animación**. 🔵 Esto convierte a la capa en el
**único destino de inversión en IA que esta KB puede recomendar a 7 días del
plazo** sin añadir carga de conformidad.

⛔ **Las dos trampas de licencia de esta receta, medidas:**
- **No usar `isaaclab_mimic`.** Arrastra **cuRobo**, cuya licencia (17.482 B)
  es revocable, prohíbe derivados, exige GPU NVIDIA + Isaac Lab y obliga a
  cooperar con una auditoría.
- **No empaquetar los assets de `mani-skill/ManiSkill`**: el código es
  Apache-2.0, **los assets son CC BY-NC 4.0**. Y el personaje de demo de
  `kinema-motion-matching` es **Mixamo**, fuera de su MIT.

---

### 🧩 Receta 74: **Canal 12 + canal 13 — el censo de una capa que no vive sólo en GitHub**

**Problema.** Esta KB mide con instrumentos de GitHub. En esta capa eso produjo
**dos ceros falsos** y **una atribución equivocada**: la física determinista de
referencia para Godot está en GitLab, la biblioteca de animación reutilizable
está en un repo distinto al del engine que la publica, y un grant estaba en el
subdirectorio del paquete.

**Procedimiento, cuatro comandos:**

```bash
# 1. ¿El repo existe de verdad? (el árbitro, no el buscador)
git ls-remote --exit-code "https://github.com/$SLUG" HEAD >/dev/null && echo EXISTE

# 2. Si el buscador devuelve 0 ítems -> es un FORK; si devuelve 422 -> fue RENOMBRADO
gh api -X GET search/repositories -f q="repo:$SLUG"              # 0 ítems
gh api -X GET search/repositories -f q="repo:$SLUG fork:true"    # aparece => fork

# 3. Fuera de GitHub: la API del host (canal 12)
curl -s "https://gitlab.com/api/v4/projects/${NS}%2F${REPO}" |
  python3 -c "import json,sys;d=json.load(sys.stdin);print(d['star_count'],d['forks_count'],d['last_activity_at'],d['default_branch'],d.get('license'))"

# 4. Procedencia real: el registro de paquetes (canal 13)
#    nuget.org / npm / crates.io declaran version, licencia, dependencias
#    y el REPOSITORIO del publicador, que puede no ser el que todos citan.
```

**Resultados medidos con esto en este pass:**

| Sonda | Lo que decía el instrumento viejo | Lo que midió el canal nuevo |
|---|---|---|
| `Genesis-Embodied-AI/Genesis` | buscador **422** ⇒ "no existe" | **Renombrado** a `genesis-world` (**30.310 ★**) |
| `erincatto/JoltPhysics` (lo citaba una búsqueda web) | buscador **0 ítems** ⇒ "no existe" | **Existe**: fork de **2 ★** del autor de Box2D. **El proyecto es `jrouwe/JoltPhysics`** |
| física determinista para Godot | **nada en GitHub** | **GitLab**: 53 ★ / **159 forks**, MIT 1.062 B |
| `Prowl.Motion` | atribuido al engine (**1.322 ★**) | NuGet declara [ProwlEngine/Anthology](https://github.com/ProwlEngine/Anthology) (**39 ★**) |
| `Nekuzaky/kinema-motion-matching` | 5 sondas en la raíz ⇒ "sin grant" | MIT en **`Packages/com.nekuzaky.kinema/LICENSE.md`** |

📌 **Copiar esta receta a todas las KBs de la familia.** Los dos canales nuevos no
son específicos de gaming: cualquier capa con bibliotecas publicadas en un
registro (npm, PyPI, NuGet, Maven, crates) tiene el mismo punto ciego.

---

### 🧩 Receta 75: **Auditoría de un stack de simulación antes de firmar** — el checklist de 7 sondas que este pass ejecutó

**Problema.** Un stack de simulación se ve permisivo desde el badge y puede
contener una EULA revocable, un carve-out por directorio, assets no comerciales,
un repo sin mantenimiento con push de ayer y un grant que apunta a un host
inalcanzable. Las cinco cosas aparecieron **en este pass**.

| # | Sonda | Comando / canal | Lo que atrapó hoy |
|---|---|---|---|
| 1 | **Carve-out en el propio grant** | `curl -s .../HEAD/LICENSE.txt \| head -3` | `bullet3`: zlib **excepto `Extras/` y `examples/ThirdPartyLibs`** (1.022 B) |
| 2 | **Licencias por dependencia dentro del repo** | leer la sección `## License` del README y **seguir cada ruta** | `IsaacLab` → `LICENSE-mimic` (Apache) + **cuRobo EULA 17.482 B** + Isaac Sim con términos en un PDF externo |
| 3 | **Assets vs código** | buscar `CC BY`, `NC`, `Mixamo`, `assets` en README y `LICENSE*` | `ManiSkill` (assets **CC BY-NC 4.0**) · `kinema` (**Mixamo**) |
| 4 | **Mantenimiento real ≠ `pushed_at`** | `curl .../README.md \| head -8` | `libfixmath`: **888 ★**, push 2026-11-19, README: *"Not actively maintained"* (**T100**) |
| 5 | **Grant propio vs heredado** | sondear 14 nombres de archivo **y** leer la sección de licencia | `Kimbatt/unity-deterministic-physics`: **557 ★, cero archivos**, base bajo **Unity Companion License** |
| 6 | **Fork disfrazado de upstream** | `search/repositories` sin y con `fork:true` (**T95**) | `appsinacup/godot-box2d` (fork muerto 2024) · `asik/FixedMath.Net` (fork muerto 2018) |
| 7 | **El último salto del grant** | `curl -sI` al host que la licencia nombra | `ViZDoom` → `zdoom.org` **000** · Unity Companion License → `unity.com` **000** ⇒ **cadena no verificable** |

**Criterio de decisión que sale de las 7 sondas:**

- 🟢 **Firmable tal cual:** Jolt, Box2D, PhysX, Chrono, Newton, Warp, Brax,
  Gymnasium, PettingZoo, ozz, Anthology, recastnavigation, DotRecast, Klotho y el
  stack `mrdav30` (con el `NOTICE` de marca cumplido).
- 🟡 **Firmable con condición escrita:** `bullet3` (excluir `Extras/` y
  `examples/ThirdPartyLibs` del paquete) · `IsaacLab` (sin `isaaclab_mimic`,
  ruta Newton/mjlab) · `ManiSkill` (código sí, assets no) · `ml-agents` (tomar el
  texto de `main`, no el aviso corto de `develop`).
- 🔴 **No firmable para producto:** `ViZDoom` (alcance del MIT indeterminable) ·
  `Kimbatt/unity-deterministic-physics` (sin grant propio) · `cuRobo` (EULA) ·
  `alice-physics` (**no verificable en este entorno**).

## 🆕 Recetas del pass cycle 24 (2026-11-25) — el plano del cable

### 🧩 Receta 68: **Canal 11 — el censo de RAMAS, para detectar una relicenciación por versión mayor**

**Problema.** Un repo declara una licencia y la declaración **es cierta en una
rama y falsa en otra**. Caso medido este pass:
`Unity-Technologies/com.unity.netcode.gameobjects` es **MIT** en `develop` y
`release/1.0.0`, y **Unity Companion License** en `release/2.0.0` y en
`develop-3.x.x` (**la rama default**). Los diez canales anteriores de esta casa
—incluido leer el archivo en bytes— **devuelven la respuesta de una sola rama**, y
si esa rama es la vieja, el veredicto se invierte.

**Por qué los canales previos no lo ven.** El canal de grant lee
`raw.githubusercontent.com/{slug}/{branch}/LICENSE`. **La rama es un parámetro
obligatorio del canal**, y hasta este pass se elegía por convención
(`master`, luego `main`). Para NGO **las dos convenciones dan 404** sobre un repo
vivo de 2.3k ★.

**Procedimiento ejecutable.**

```bash
SLUG=Unity-Technologies/com.unity.netcode.gameobjects
RAW=https://raw.githubusercontent.com

# 1. La rama default NO se adivina: se lee de la página del repo.
#    (WebFetch sobre github.com responde 200 donde curl da 403 — ver paso 4)
#    Para NGO la default es develop-3.x.x, ni main ni master.

# 2. Censo: el MISMO archivo en TODAS las ramas candidatas, en bytes de archivo.
for B in develop develop-3.x.x develop-2.x.x release/1.0.0 release/2.0.0 main master; do
  for F in LICENSE.md LICENSE LICENSE.txt LICENCE.md LICENCE; do
    C=$(curl -sI -o /dev/null -w '%{http_code}' "$RAW/$SLUG/$B/$F")
    if [ "$C" = 200 ]; then
      curl -s -o lic.bin "$RAW/$SLUG/$B/$F"
      printf "%-18s %-12s %6s B  %s\n" "$B" "$F" \
        "$(wc -c < lic.bin | tr -d ' ')" "$(head -1 lic.bin)"
    fi
  done
done

# 3. Dos pesos distintos en dos ramas vivas = relicenciación. Localizar la frontera
#    por el número de version de las ramas release/*.
```

**Salida real de este pass** (es el patrón a reconocer):

```
release/1.0.0      LICENSE.md     1075 B  MIT License
develop            LICENSE.md     1075 B  MIT License
release/2.0.0      LICENSE.md      501 B  Unity Companion License (UCL License)
develop-3.x.x      LICENSE.md      501 B  Unity Companion License (UCL License)   <- default
main / master      404
```

**Regla de salida.** Toda afirmación de licencia de esta KB sobre un repo con
ramas de versión **lleva la rama o la versión donde se midió**. Sin ese
calificador la afirmación es incompleta, y la parte que falta puede invertir el
veredicto.

---

### 🧩 Receta 69: **Enumerar licencias sin producir falsos ENUM=0 ni falsos UNKNOWN**

**Problema.** Tres fallas reales de este pass, todas con el procedimiento
"correcto" de esta casa, todas reproducibles:

1. **`lucasteles/Backdash` → "sin grant"**, cuando es MIT: el archivo se llama
   **`LICENCE.md`** (ortografía británica). 18 rutas probadas, sólo esa existe.
2. **`lsalzman/enet` → "UNKNOWN"**, cuando es MIT: el texto **no lleva título**;
   arranca en `Copyright (c) 2002-2024 Lee Salzman`.
3. **`gschup/ggrs` → "Apache-2.0"**, cuando es **dual MIT/Apache a elección del
   usuario**: el `LICENSE` de **216 B** es un **puntero** que nombra ambos.

**Procedimiento ejecutable.**

```bash
# A. Enumerar en LAS DOS ORTOGRAFÍAS, y con sufijos.
NAMES="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt \
       COPYING COPYING.txt LICENSE-MIT LICENSE-APACHE MIT-LICENSE NOTICE \
       license license.md License License.md .github/LICENSE docs/LICENSE"

# B. Clasificar por CLÁUSULA OPERATIVA, nunca por título.
grant_of () {   # $1 = archivo de licencia ya descargado
  grep -qi "Permission is hereby granted, free of charge" "$1" && echo "MIT-o-ISC"
  grep -qi "Permission to use, copy, modify, and/or distribute" "$1" && echo "ISC"
  grep -qi "Redistribution and use in source and binary" "$1" && echo "BSD"
  grep -qi "Licensed under the Apache License" "$1" && echo "Apache-2.0"
  grep -qi "Mozilla Public License Version 2.0" "$1" && echo "MPL-2.0"
  grep -qi "Business Source License" "$1" && echo "BUSL — leer Additional Use Grant"
  grep -qi "Unity Companion License" "$1" && echo "UCL — PROPIETARIA"
}
# MIT e ISC comparten el incipit en una variante: desambiguar por la línea
# "The ISC License" o por "and/or distribute". netplayjs es ISC (742 B), no MIT.

# C. Si el archivo es CORTO y NOMBRA otro archivo => es un PUNTERO: resolver hermanos.
if [ "$(wc -c < lic.bin)" -lt 600 ] && grep -qiE "see |\./LICENSE|licenses/" lic.bin; then
  echo "PUNTERO — no concluir; resolver los destinos"; cat lic.bin
fi
```

**Las dos subfamilias de MIT medidas este pass**, que explican la falla nº2:

| Subfamilia | Rango | Detectable por título |
|---|---|---|
| Con línea `MIT License` | 1.036 – 1.149 B | ✅ |
| **Sin título**, arranca en `Copyright (c)` | 1.060 – 1.065 B | ❌ `enet` · `godot-rollback-netcode` · `Facepunch.Steamworks` |

⚠️ **Los rangos se solapan: el peso NO distingue las subfamilias.** Sólo la
cláusula operativa lo hace.

#### Corrección de instrumento que acompaña a esta receta

```bash
bytes=$(curl -s "$URL" | wc -c)          # ❌ -1 byte si el archivo termina en \n
curl -s -o f.bin "$URL"; wc -c < f.bin   # ✅ el byte real
```

La sustitución de comandos **come los `\n` finales**. El primer barrido de este
pass midió `open-match` en 11.344 B contra los 11.345 B del registro de la KB; la
KB tenía razón. **Un byte de diferencia no es deriva de licencia hasta haber
descartado el idioma de la herramienta.**

---

### 🧩 Receta 70: **Stack de multijugador de acción, 100% permisivo, con el gate de licencia por delante**

**Para.** Un juego de acción/pelea donde la latencia decide el género (el caso
LATAM por excelencia: ver `intel/market.md` → *Opportunities by region* → LATAM).

**Lo que decide la arquitectura, antes de elegir piezas:** el rollback **no es
intercambiable** con la interpolación servidor-autoritativa. Rollback para
≤4 jugadores con simulación determinista; autoritativo para todo lo demás.

**Las piezas, con licencia leída en bytes y rol exacto.**

| Eslabón | Pieza elegida | Licencia **medida** | Por qué ésta |
|---|---|---|---|
| **Rollback** | [HeatXD/GekkoNet](https://github.com/HeatXD/GekkoNet) | **BSD-2** (1.305 B) | 69 ★, pero **el único que trae espectador + replay + detección de desync de fábrica**. En Rust: [gschup/ggrs](https://github.com/gschup/ggrs) (dual MIT/Apache, 707 ★) |
| **Transporte** | [ValveSoftware/GameNetworkingSockets](https://github.com/ValveSoftware/GameNetworkingSockets) | **BSD-3** (1.488 B) | 10.1k ★, cifrado incluido, **sin dependencia de Steam**. Alternativa mínima: [lsalzman/enet](https://github.com/lsalzman/enet) (MIT 1.060 B) |
| **Árbitro de transporte** | [JohannesDeml/NetCoreNetworkBenchmark](https://github.com/JohannesDeml/NetCoreNetworkBenchmark) | **MIT** (1.070 B) | 🔵 **Mide** los candidatos bajo la misma carga en vez de elegir por estrellas |
| **Relay (cuando el P2P no conecta)** | [coturn/coturn](https://github.com/coturn/coturn) | **BSD-3** (1.621 B) | TURN propio. Embebible como lib: [pion/turn](https://github.com/pion/turn) (MIT 1.093 B) |
| **Matchmaking** | [googleforgames/open-match](https://github.com/googleforgames/open-match) | **Apache-2.0** (11.345 B) | 3.4k ★, *match functions* propias: entra el modelo del cliente |
| **Rating** | [vivekjoshy/openskill.py](https://github.com/vivekjoshy/openskill.py) | **MIT** (1.068 B) | Weng-Lin. Alimenta las *match functions* de Open Match |
| **Sesión / persistencia** | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | **Apache-2.0** (11.358 B) | Identidad, storage, leaderboards, chat |
| **Capa alta (si es Unity)** | [MirrorNetworking/Mirror](https://github.com/MirrorNetworking/Mirror) | **MIT** (1.149 B) | 6.4k ★. ⛔ **No NGO v2/v3 (UCL), no FishNet (no-competencia)** |
| **Capa alta (si es Bevy)** | [bevy_replicon](https://github.com/projectharmonia/bevy_replicon) + [lightyear](https://github.com/cBournhonesque/lightyear) | dual **MIT/Apache** | Replicon no trae I/O por diseño: se enchufa al backend |

**El cableado, en orden de dependencia.**

```
                   ┌─ openskill.py ──► rating ──┐
cliente ──► GekkoNet (rollback, BSD-2)          ├─► open-match (Apache-2.0)
              │                                 │        │
              └─► GameNetworkingSockets (BSD-3) │        ▼
                    │        │                  │   Agones: asigna el servidor
                    │        └── si falla NAT ──►│        │
                    │            coturn (BSD-3)  │        ▼
                    └────────────────────────────┴──► Nakama (Apache-2.0)
                                                      identidad · storage · chat
```

**El gate que va PRIMERO, antes de escribir código** (y que es el entregable
vendible del pass, Receta 68 + 69):

```bash
# Barrido de licencia sobre el stack de red del cliente. Resultado binario.
#  ⛔ FishNet                -> §2.b prohíbe entregables de red. BLOQUEANTE si
#                               el producto es un SDK/middleware/plataforma.
#  ⛔ NGO v2/v3              -> UCL (501 B), condicionada a "Unity-dependent projects".
#     NGO v1                 -> MIT (1075 B), pero línea que Unity ya no desarrolla.
#  ⛔ SpacetimeDB            -> BUSL: UNA instancia en producción.
#  🟠 libdatachannel/libjuice-> MPL-2.0: copyleft débil POR ARCHIVO. Usable en
#                               binario cerrado si no se modifica la librería;
#                               si se modifica, se publica el archivo modificado.
#                               Gemelo permisivo: pion/webrtc (MIT).
#  🔴 Backroll               -> MIT impecable y ARCHIVADO 2022-11-16. Licencia ≠ latido.
```

---

### 🧩 Receta 71: **Elegir P2P o relay como decisión de protección de datos, no de latencia**

**Problema.** En P2P la **IP de cada jugador llega a los demás jugadores**. En
relay, llega al relay. La misma decisión que se toma por milisegundos **fija quién
trata un dato personal y quién debe poder borrarlo**.

**Lo medido, con las dos caras y su límite.**

| Fuente | Qué dice exactamente |
|---|---|
| Documentación de **Unity Relay** | Recoge por defecto **IP address** + **Authentication Player ID**; **Unity = *processor*, el estudio = *controller***; retención **30 días**; 🔴 *"no native functionality to support data deletion requests. You, the developer, are responsible for actioning them"* |
| **DPA de Hesse** (archivos EDPB, `dehe_2020-11`) | Sobre un ataque al matchmaking P2P: la **IP dinámica no se almacena** en el servidor de matchmaking ⇒ **no era brecha notificable** (Art. 33/34 GDPR) |

⚠️ **El límite, explícito:** la decisión de Hesse **corta en contra** de la lectura
intuitiva, pero es **una autoridad nacional sobre hechos concretos**, no una regla
general de que exponer IPs entre pares sea indiferente. Se usa como **dato con su
alcance**, no como permiso.

**Procedimiento de decisión.**

```
1. ¿El juego es ≤4 jugadores, determinista, y la latencia decide el género?
   NO  -> servidor autoritativo (Mirror/Colyseus/lightyear + Agones). FIN:
          la IP del jugador nunca llega a otro jugador.
   SÍ  -> sigue.

2. ¿El estudio puede ser controller de las IPs de sus jugadores
   (registro de tratamiento, base legal, ruta de borrado ejecutable)?
   NO  -> relay OBLIGATORIO.
   SÍ  -> P2P admisible; documentar que los pares ven la IP.

3. Si relay: ¿propio o gestionado?
   PROPIO     -> coturn (BSD-3) o pion/turn (MIT) en infraestructura del cliente.
                 El borrado es ejecutable porque el log es propio.
                 🔵 En EMEA suma el argumento de soberanía (prioridad 2026 de EGDF).
   GESTIONADO -> el estudio SIGUE siendo controller y el proveedor NO ejecuta
                 borrados por él. Hay que construir esa ruta igual.

4. Frontera de datos por región (ver intel/market.md):
   - APAC/Vietnam: Ley de Ciberseguridad 2025 desde 2026-07-01, localización
     RETENIDA, decreto PENDIENTE -> el relay regional es parámetro de diseño HOY.
   - APAC/China:   no hay regla de servidor medida; la restricción real es el
     socio de publicación licenciado. El relay chino va del lado del socio.
   - EMEA:         sin obligación de arquitectura; coturn propio por soberanía.
   - NA / LATAM:   sin norma medida de arquitectura de red.
```

**Lo que esta receta entrega.** Un diagrama de flujo de datos donde, para cada
región, está escrito **qué pieza ve la IP, cuánto la retiene y quién ejecuta el
borrado** — y donde la respuesta no es *"usamos un relay"* sino *"usamos
`coturn` BSD-3 en infraestructura del cliente porque el borrado tiene que ser
ejecutable por el controller"*.

---
## 🆕 Recetas del pass cycle 23 (2026-11-25) — el plano del dispositivo

### 🧩 Receta 64: **Canal 10 — medir el grant de un repo cuyo host es inalcanzable, por censo de forks**

**Problema.** La pieza fundacional de una capa vive en un host que el entorno no
alcanza (aquí: `gitlab.freedesktop.org`, **curl 000 / `connect_rejected`**). Sin
licencia leída, la pieza no puede entrar al catálogo — y es **el runtime de
referencia de la capa**, así que omitirla vacía el pass.

**Procedimiento ejecutable.**

```bash
# 1. Confirmar que el host está muerto y NO el recurso. Tres hosts de la familia:
for u in https://gitlab.freedesktop.org/ https://monado.freedesktop.org/ \
         https://monado.pages.freedesktop.org/monado/; do
  printf "%-50s " "$u"; curl -s -o /dev/null -w "%{http_code}\n" --max-time 20 "$u"
done
# 000 en los tres => host policy-dead, no 404 de recurso.

# 2. Censar forks en el host que SÍ responde.
gh api -X GET search/repositories -f q="monado in:name" -f sort=stars -f order=desc \
  --jq '.items[] | "\(.stargazers_count)\t\(.full_name)\t\(.license.spdx_id)\t\(.pushed_at[0:10])"'

# 3. Leer el LICENSE de CADA fork en bytes y exigir convergencia.
for r in mateosss/monado shinyquagsire23/monado SimulaVR/monado \
         konsti219/frame-monado alvr-org/Monado-ALVR; do
  printf "%-32s " "$r"
  curl -s "https://raw.githubusercontent.com/$r/main/LICENSE" | wc -c
done
```

**Resultado medido:** `1280` cinco veces, Boost Software License 1.0 las cinco.

**Criterio de aceptación.** **n ≥ 3 forks no coordinados con byte-count idéntico**
⇒ el grant se publica, citando el método. **n = 1** ⇒ no se publica (ese fork pudo
relicenciar). Divergencia entre forks ⇒ **no se publica nada**, se escribe la
divergencia como hallazgo.

**Límite que hay que declarar.** El canal mide **el grant que el fork
distribuye** —que es exactamente lo que importa para integrar— y **no** prueba qué
dice el `HEAD` del upstream hoy. Se escribe así en la ficha.

⇒ 🔵 **Copiar a toda KB cuya capa tenga upstream fuera de GitHub** (freedesktop,
Savannah, Gitea propio, SourceHut).

---

### 🧩 Receta 65: **Distinguir un canal muerto de un recurso muerto, antes de borrar un catálogo**

**Problema.** El procedimiento de ingesta manda `curl -sI` sobre cada URL. En este
entorno eso devuelve **403 para las 46 direcciones del pass**, incluidas las que
acababan de entregar su `LICENSE` byte a byte. Un pass que lea ese 403 como un 404
**descarta el catálogo completo** y escribe "no se encontraron repos".

**Procedimiento: la prueba de los dos canales.**

```bash
r="libsdl-org/SDL"
# Canal mandado (HTML de github.com) -- aquí muerto:
curl -sI -o /dev/null -w "HTML: %{http_code}\n" "https://github.com/$r"
# Canal A: raw => prueba repo + rama + archivo + CONTENIDO
curl -s -o /tmp/l -w "RAW:  %{http_code} " "https://raw.githubusercontent.com/$r/main/LICENSE.txt"; wc -c </tmp/l
# Canal B: índice de GitHub resuelve el slug exacto
gh api -X GET search/repositories -f q="repo:$r" --jq '.total_count'
```

**Salida medida:** `HTML: 403` · `RAW: 200 884` · `1`.

**Regla de decisión.**

| Patrón | Diagnóstico | Acción |
|---|---|---|
| **Todas** las URLs fallan con el **mismo** código | **Canal muerto** | Sustituir el canal. **No tocar el catálogo** |
| Unas pasan y otras dan 404 | **Recurso muerto** | Investigar cada 404: rename, borrado o conjetura propia |
| 403 en un canal + 200 en otro para el mismo repo | **Canal muerto, probado** | Documentar los dos canales en la auditoría |

> 🔴 **Un 403 uniforme es un diagnóstico del canal; un 404 es un diagnóstico del
> recurso. Confundirlos borra catálogos.** La prueba fue poder leer 884 B de
> `SDL/LICENSE.txt` **en el mismo minuto** en que `curl -sI` daba 403 sobre el
> mismo repo. ⇒ **Copiar a todas las KBs.**

---

### 🧩 Receta 66: **Experiencia XR 100 % permisiva, multi-headset, sin lock-in de engine**

**Problema.** Un cliente quiere una experiencia XR que corra en Galaxy XR, Quest y
PC, sin atarse al runtime de un fabricante ni a un engine propietario, y con el
expediente de licencias listo para auditoría.

**Stack, todo con licencia leída en bytes:**

| Rol | Pieza | Licencia **medida** |
|---|---|---|
| Estándar / loader | https://github.com/KhronosGroup/OpenXR-SDK | **Apache-2.0** (11.358 B) |
| Engine | **Godot 4** + https://github.com/GodotVR/godot_openxr_vendors | **MIT** (1.108 B) |
| Entrada / mando / háptica | https://github.com/libsdl-org/SDL | **Zlib** (884 B) |
| Runtime propio (si hay hardware raro) | fork de Monado, vía Receta 64 | **BSL-1.0** (1.280 B) |
| Transporte a standalone | https://github.com/alvr-org/ALVR | **MIT** (1.093 B) |
| **Prueba de conformidad** | https://github.com/KhronosGroup/OpenXR-CTS | **Apache-2.0** (11.358 B) |

**Cableado.**

1. El juego enlaza **sólo el loader de OpenXR**. Ningún `#include` de un SDK de
   fabricante. Esa es la línea que compra la portabilidad.
2. **Godot, no Unity**, por una razón medible y no estética: en Unity la capa de
   entrada (`InputSystem`, **491 B, Unity Companion License**) **no es open
   source** y su grant está condicionado a *"Unity-dependent projects"*. En Godot
   la cadena entera es MIT.
3. **SDL** para mando y háptica en el modo escritorio; dentro de XR, las acciones
   van por los *action sets* de OpenXR.
4. **Correr el CTS como paso de CI**, no como auditoría final. Es Apache-2.0 y
   ejecutable: pasa a ser un *gate* de pipeline.
5. Si el cliente embarca hardware propio ⇒ fork de Monado y driver `xrt_device`.
   **BSL-1.0 exime al código objeto del aviso de atribución** ⇒ menos carga de
   cumplimiento en el binario que MIT o BSD-3.

**Trampas, todas medidas en este pass.**

- 🔴 **No usar WiVRn** si el entregable es cerrado: **GPL-3.0, 35.149 B**.
- 🔴 **No partir de `godot_openxr_for_godot_3.x`**: dice *"(Maintenance mode)"* y
  no tiene push **desde 2022-12-18**. El repo vivo es `godot_openxr_vendors`.
- 🔴 **No proponer `PadForge`** para nada de mandos: **CC-BY-NC-SA-4.0**,
  NonCommercial, por mucho que tenga push de ayer.
- ⚠️ **`spatial containers`**: Khronos publicó dos extensiones el **19-oct-2026**
  (Android XR, Spatial API Level 4+), pero **Unity y Godot ponen la escena entera
  en un único contenedor primario**. Si el diseño necesita varios contenedores
  simultáneos, hoy eso es **OpenXR nativo**, no engine.

---

### 🧩 Receta 67: **Expediente CRA + RED para un producto XR vendido en la UE — con el reloj ya vencido**

**Problema.** El estudio embarca un producto XR en la UE. Dos relojes ya corren y
uno de ellos venció hace meses; el cliente cree que el CRA es "para 2027".

**El reparto de sujetos, que es el núcleo de la receta.**

| Sujeto | Quién es aquí | Obligación | Desde |
|---|---|---|---|
| **Fabricante** | **El estudio** que publica el producto | Reportar vulnerabilidades **activamente explotadas** e incidentes graves vía *Single Reporting Platform* de ENISA | 🔴 **11-sep-2026 — vencido** |
| **Open-source steward** | Khronos, el proyecto Monado, SDL | Art. 24(3) vía Art. 71(2), **sin sanciones** | 11-dic-2027 |

> 🔴 **La obligación no sube por la cadena: aterriza en quien empaqueta.** Que
> Monado y SDL sean *stewards* con fecha 2027 y sin multa **no protege al estudio**:
> el estudio es fabricante desde el día que vende.

**Pasos.**

1. **SBOM del stack XR** con la licencia **leída en bytes**, no tomada del badge:
   loader OpenXR (11.358 B Apache), runtime (1.280 B BSL-1.0), entrada (884 B
   Zlib), transporte (1.093 B MIT ALVR **o** 35.149 B GPL-3.0 WiVRn).
2. **Decidir ALVR vs WiVRn por escrito**, con el byte-count como evidencia. Es la
   única decisión de esta capa que puede obligar a liberar el producto.
3. **Proceso de reporte** contra la plataforma de ENISA, con responsable nombrado.
   Ya es exigible.
4. **Si hay radio en el objeto** (mando o headset inalámbrico): RED +
   **ciberseguridad del Reg. Delegado 2022/30, aplicable desde 1-ago-2025**, con
   las normas **EN 18031** (DOUE 30-ene-2025, **publicadas con restricciones** ⇒
   leer la guía de la Comisión sobre condiciones de uso). Tres partes: red, datos
   personales/privacidad, fraude.
5. **Cargador:** USB-C obligatorio desde **28-dic-2024** y **los headsets/
   auriculares están en alcance**. 🔵 **Los mandos de videojuego NO lo están
   todavía** — la Comisión encargó un estudio sobre mandos y periféricos ⇒ **es un
   alcance que puede cambiar; se audita, no se asume.**
6. **Si el producto se vende también fuera de la UE**, abrir **expediente por
   región**: FCC (NA), **Giteki + PSE** (Japón; y leer la **ordenanza en vigor
   24-jul-2026** sobre autoconfirmación, **cuyo alcance para mandos y headsets las
   fuentes no establecen**), **ANATEL** (Brasil, **Ato 14.448/2017**, validez ~2
   años). **Ninguna acepta el certificado de otra**: KC no vale en Japón, y CE/FCC
   no tienen efecto legal allí.

**Lo que esta receta NO resuelve, y hay que decirlo al cliente.** ⚠️ El reparto
fabricante/steward **tiene un conflicto de fuentes sin resolver**: Red Hat y
Greenbone sostienen que los *stewards* reportan desde sep-2026; OpenSSF y la
Comisión, que no. **La página primaria de la Comisión no resuelve DNS en este
entorno**, así que no se pudo verificar contra el original. La receta adopta la
lectura Comisión/OpenSSF **porque es la más cercana al texto citado del
Art. 71(2)**, y marca el punto como abierto. **Esto afecta sólo a la fecha del
upstream — la del estudio como fabricante no está en disputa.**

---

## 🆕 Recetas del pass cycle 22 (2026-11-25) — el plano de la puerta

### 🧩 Receta 60: **Puerta 100 % permisiva** — age gate real sin un solo componente restringido

**Problema.** Un título tiene que clasificar al jugador por edad en EE.UU. (SB
2420), probar edad en la UE y no retener el dato. Los vendors (k-ID, Yoti) lo
resuelven como servicio; el cliente quiere **control del dato y sin lock-in**.

**Stack, todo Apache-2.0/MIT medido en bytes:**

```
Cliente del juego (Unity/Unreal)
   │  ① el ÚNICO componente a construir: no existe con grant (ver §7 de agents/top.md)
   ▼
Keycloak  (Apache-2.0, 11.358 B)        ← github.com/keycloak/keycloak
   │  ② SPI de authenticator en Java: un nodo nuevo en el flujo de login
   ▼
zk-age-verifier (Apache-2.0, 11.391 B)  ← github.com/pipe23-org/zk-age-verifier
   │  ③ verifica la prueba Longfellow sobre mdoc por W3C Digital Credentials API
   ▼
longfellow-zk (Apache-2.0, 11.386 B)    ← github.com/google/longfellow-zk
       el esquema que el Annex A §A.8 de la UE declara ÚNICO conforme
```

Del lado del jugador, la credencial viaja en **ISO mdoc**, con
`openwallet-foundation-labs/identity-credential` o `davidz25/multipaz` (ambos
Apache-2.0, 11.358 B) como implementación de referencia.

**Cómo se cablea, concretamente:**

1. **Keycloak** como IdP del título. Se escribe un `Authenticator` SPI que, para
   los flujos marcados, inserta un paso `age-proof-required`.
2. Ese paso **no** pide fecha de nacimiento: emite un *presentation request* de
   credencial con un predicado `age_over_18` y delega en `zk-age-verifier`
   como sidecar HTTP.
3. `zk-age-verifier` valida contra `longfellow-zk`. **Se pinea el commit**, como
   hace `longfellow-go`: `61a8a735964d1b22bccf79bf14ef6767249cdf92` (`v0.9-177`).
4. Keycloak recibe **un booleano y una marca de tiempo**, y escribe en el token
   un claim `age_category` — **no** la edad. Esto satisface de un tiro el deber
   de **borrado** de SB 2420 y la contradicción conservar-vs-borrar de la
   **Receta 21** (cycle 13): se conserva la categoría derivada y el reloj.
5. El juego lee `age_category` del token. **Nunca ve un documento.**

🔴 **Lo que esta receta NO resuelve, y hay que decirlo en la propuesta:** el paso
① . No existe un cliente OIDC + presentación de credencial con licencia usable
para Unity o Unreal (medido: `Funtaptic/UnityOIDCAuth` **sin grant**, AccelByte
propietario). Es trabajo de construcción, y es **el entregable con más valor** de
un engagement de esta capa.

---

### 🧩 Receta 61: **Un deber, cuatro arquitecturas** — el gate que no se puede unificar

**El hallazgo que la hace necesaria.** Las cuatro regiones piden "verificá la
edad" y **cada una lo pide en un punto distinto del stack**. Un diseño único
falla en tres de las cuatro.

| Región | Dónde vive la verificación | Pieza que la implementa | Qué recibe el juego |
|---|---|---|---|
| **North America** | En el **sistema operativo / la tienda** | AB 1043 (CA), SB 26-051 (CO), SB 2420 (TX), Utah | Una **señal de categoría** que el OS entrega. El juego **consume**, no verifica |
| **EMEA** | En el **wallet del jugador** | Perfil AV de la UE + `longfellow-libzk-v1` | Una **prueba criptográfica** de un predicado |
| **APAC** | En un **registro estatal** | Real-name system del NPPA (China): integración obligatoria para aprobación | Un **veredicto remoto** y, en la práctica, una ventana horaria |
| **LATAM** | En la **plataforma**, con cuenta parental vinculada | ECA Digital (Lei 15.211/2025), supervisa ANPD | Un **vínculo de cuenta** y, para loot boxes, un interruptor de producto |

**Receta de arquitectura:** una sola **interfaz interna** (`AgeDecision`) con
cuatro *adapters*, y la regla de que **el juego sólo habla con la interfaz**.

```
                       ┌── NA  adapter: lee la señal del OS/tienda (consume)
AgeDecision ───────────┼── EMEA adapter: zk-age-verifier + longfellow-zk (prueba)
 { category, clock,    ├── APAC adapter: cliente del registro estatal (veredicto + ventana)
   source, expires }   └── LATAM adapter: vínculo de cuenta parental + switch de producto
```

🔴 **El campo que casi siempre falta y es el que importa: `source`.** Las cuatro
rutas producen la misma categoría con **fuerza probatoria distinta**. Un puerto
seguro de TX se apoya en "estándares de industria ampliamente adoptados"; una
prueba ZK de la UE es criptográfica; una ventana horaria china es un veredicto de
tercero. **Si el juego no sabe de dónde vino la decisión, no puede defenderla.**

**Interruptor de producto, no de legal (y ya está medido en esta KB):** el cycle
19 encontró que en Brasil **bloquear loot boxes por default exime de verificar
edad**. ⇒ El adapter LATAM debería poder devolver `category=unknown` **y que el
juego siga siendo compliant**, porque la feature está apagada. Es la ruta más
barata de las cuatro, y la única que no necesita identidad.

---

### 🧩 Receta 62: **No usar estimación facial como control primario** — y qué hacer si ya se usa

**El dato que la motiva.** `serengil/deepface` (MIT, 1.077 B) es la opción que
cualquier equipo elige primero. Su base **VGG-Face** tiene un **sesgo positivo
documentado de ±7–15 años en rostros jóvenes** (fuente: el README de
`matefs/adult-age-face-check`, que lo cita como la razón de haberla abandonado).
El sesgo es **hacia arriba**: estima de más ⇒ **deja pasar al menor**. Es la
dirección exactamente equivocada para un control de protección infantil.

**La receta:**

1. **Estimación facial = señal de *triage*, nunca veredicto.** Sirve para decidir
   *a quién pedirle* una prueba fuerte, no para conceder acceso.
2. **Ordenar las señales por costo para el jugador**, de menos a más:
   | Orden | Señal | Costo para el jugador | Fuerza |
   |---|---|---|---|
   | 1 | **Antigüedad/actividad de la cuenta** | Cero | Media — y es el precedente de Xbox |
   | 2 | **Señal del OS/tienda** (AB 1043, SB 2420) | Cero: ya la dio una vez | Alta en NA, con puerto seguro |
   | 3 | **Prueba ZK desde wallet** | Baja, una vez | Alta y sin entrega de datos |
   | 4 | **Estimación facial** | Media (cámara) | 🔴 **Sesgada en menores** |
   | 5 | **Documento / tarjeta de crédito** | Alta; excluye | Alta, pero ver abajo |
3. **Y la 5 tiene un veredicto regulatorio reciente, no una opinión:** eSafety
   (Australia) consideró que pedir **una tarjeta de crédito australiana** como
   método único **difícilmente cumpla el requisito de "fairness"**. ⇒ Un método
   único, por fuerte que sea, puede ser no conforme por **excluyente**.
4. Si ya hay DeepFace en producción: **medir el sesgo sobre la población propia**
   antes de tocar el umbral, y mover el umbral **hacia arriba** (pedir prueba
   fuerte a más gente), no hacia abajo.

---

### 🧩 Receta 63: **Resolver una licencia-PUNTERO** (canal 9 del método de esta casa)

**Cuándo se dispara.** El archivo de licencia de la raíz mide **menos de ~500
bytes**. Eso ya no significa "MIT o similar": puede ser un **redirect**.

**Procedimiento, en orden:**

1. **Leer el archivo completo**, no su tamaño. Si nombra otra ruta o una URL,
   **no es el grant**: es un puntero.
   - `paemuri/brdoc` → 206 B → `"See LICENSES/MPL-2.0.txt"`.
   - `eu-digital-identity-wallet/av-doc-technical-specification` → 227 B → URL a
     `creativecommons.org/licenses/by/4.0/` (**CC-BY-4.0**, licencia de
     documento, no de software).
2. **Buscar la cláusula de precedencia por archivo.** `brdoc` declara: *"If a
   file contains its own license notice, that notice applies to that file
   instead."* ⇒ **el aviso por archivo le gana a la raíz**. Sin leer esa frase,
   un censo de licencias de ese repo es incorrecto por construcción.
3. **Seguir el puntero y medir el destino** (`LICENSES/MPL-2.0.txt`), y recién
   entonces registrar la licencia.
4. **Distinguir grant de software de licencia de documento.** Una spec CC-BY se
   puede implementar libremente, pero **CC-BY no otorga licencia de patentes**.
   En este stack la protección de patentes **la da Apache-2.0 §3 de la
   biblioteca** (`longfellow-zk`), **no la norma**. Para un cliente que pregunta
   "¿esto me cubre?", esa distinción es la respuesta.

**Resultado del canal 9 en este pass:** 2 punteros detectados de 38 direcciones.
Las dos veces, un lector que contara bytes habría concluído "licencia permisiva
corta" y **las dos veces se habría equivocado**.

## 🆕 Recetas del pass cycle 21 (2026-11-25) — el plano del espectador

Las cuatro recetas usan **sólo repos verificados en este pass**: existencia y
**rama default real** por `git ls-remote --symref`, licencia y byte-count leídos
con `curl` sobre `raw.githubusercontent.com` **en esa rama**. Donde una pieza no
existe, se dice que no existe.

🔴 **Las cuatro comparten una premisa que esta KB no había tenido antes:** en esta
capa **no hay stack permisivo de captura**. El lado píxel es copyleft sin
excepción (12 repos medidos, 0 permisivos). Por eso la Receta 56 es el
prerrequisito de las otras tres: define **cómo se toca el copyleft** sin que
alcance al producto del cliente.

---

### Receta 56 — Separación por proceso: usar OBS/FFmpeg/Sunshine sin heredar su copyleft

**Cuándo:** siempre, en cuanto el proyecto capture o encodee video. Es el paso 0
de las Recetas 57-59 y del plano del espectador entero.

**El problema concreto:** el cliente quiere un producto cerrado y la única capa de
captura que existe es GPL. Si se enlaza `moonlight-common-c` (GPL-3.0) o se
escribe un plugin de OBS (GPL-2.0, como `obs-backgroundremoval`), **el producto
hereda**. Si se invoca el binario, no.

**La línea que decide, y no es opinión:** la obligación viaja por **enlace y obra
derivada**, no por **ejecución**. Entonces:

| ❌ Lo que contagia | ✅ Lo que no |
|---|---|
| Enlazar `moonlight-common-c` (GPL-3.0) en el cliente | Hablar el **protocolo** contra `Sunshine` desde un binario propio |
| Escribir un plugin dentro de OBS (hereda GPL-2.0) | Manejar OBS desde afuera por [`obsproject/obs-websocket`](https://github.com/obsproject/obs-websocket) (GPL-2.0, 4.400 ★) |
| Enlazar `libav*` en el ejecutable propietario | Invocar el **ejecutable** `ffmpeg` y leer su salida |

**Piezas y licencias medidas:**

```
PRODUCTO DEL CLIENTE (cerrado)
   │  (socket / CLI / cola — NUNCA enlace)
   ├─► obs-websocket (GPL-2.0) ──► OBS Studio (GPL-2.0, 80.061★, 2026-11-23)
   ├─► ejecutable `ffmpeg`  (LGPL-2.1+ por default — ver Receta 57)
   └─► protocolo Moonlight ──► Sunshine (GPL-3.0, 35.149 B) | Wolf (MIT, 2.322★)
TRANSPORTE Y SERVIDOR — todo permisivo, acá sí se enlaza libremente
   ├─ pion/webrtc (MIT, 1.093 B, 16.922★)
   ├─ livekit/livekit (Apache-2.0, 11.358 B, 22.381★)
   ├─ ossrs/srs (MIT, 1.086 B, 29.454★)   [rama default `develop`]
   └─ coturn/coturn (BSD-3, 1.622 B, 14.590★)   ← obligatorio para NAT
```

**Pasos:**

1. Dibujar la frontera: todo lo que toca píxeles corre **en su propio proceso o
   contenedor**, con su licencia declarada en el aviso del producto.
2. El producto del cliente habla con esos procesos por **socket, CLI o cola**.
3. Si hay que tocar píxeles **desde código propio**, usar
   [`selkies-project/selkies`](https://github.com/selkies-project/selkies)
   (**MPL-2.0**, 16.725 B, 2.637 ★): copyleft **por archivo**, así que los
   archivos nuevos quedan propietarios. Es **la única puerta permisiva-compatible
   del lado píxel** medida en este pass.
4. Si hay que **modificar** el host de streaming, la base correcta es
   [`games-on-whales/wolf`](https://github.com/games-on-whales/wolf) (**MIT**,
   1.113 B, rama **`beta`**), **no** Sunshine (GPL-3.0).
5. Dejar fuera
   [`AirenSoft/OvenMediaEngine`](https://github.com/AirenSoft/OvenMediaEngine)
   (**AGPL-3.0**, 34.453 B): es servidor y el AGPL se dispara **por uso en red**.
   Sustitutos con más ★: `srs` (MIT), `mediamtx` (MIT), `livekit` (Apache-2.0).

**Entregable:** diagrama de procesos con la licencia de cada uno + el aviso de
terceros del producto + la justificación escrita de por qué cada frontera es
ejecución y no enlace.

---

### Receta 57 — Gate de licencia **por flag de compilación**: el control que ningún gate anterior de esta KB tiene

**Cuándo:** el proyecto embarca FFmpeg (propio, de la distro, o dentro de una
imagen de Docker). Es decir: casi siempre.

**El problema:** las Recetas 10, 14, 17, 20, 21 y 46 auditan **repos y árboles**.
Para FFmpeg eso **da la respuesta equivocada**, porque la licencia la decide
`./configure`:

| Flag | Licencia efectiva del binario |
|---|---|
| *(ninguno)* | **LGPL-2.1-or-later** |
| `--enable-gpl` | **GPL-2.0-or-later** |
| `--enable-version3` | **(L)GPL-3.0** |
| `--enable-nonfree` | 🔴 **NO REDISTRIBUIBLE** |

**Pasos:**

1. **No auditar el repo: auditar el binario.** Sobre el que realmente se embarca:
   ```
   ffmpeg -hide_banner -buildconf | tr ' ' '\n' | grep -E 'enable-(gpl|version3|nonfree)'
   ```
2. **Regla de corte, dura:** si aparece `--enable-nonfree`, **el build se
   detiene**. No es una advertencia de licencia: ese binario **no se puede
   entregar** (texto literal del `LICENSE.md` de FFmpeg). El caso que lo pisa en
   esta capa es encodear audio **AAC con FDK**.
3. Si aparece `--enable-gpl` y el producto es cerrado, hay dos salidas:
   recompilar sin el flag (se pierden filtros GPL — la lista exacta está en el
   `LICENSE.md`), o consumir el binario **por proceso** (Receta 56).
4. **Auditar también el filtro invocado, no sólo el flag:**
   `libavfilter/vf_lensfun.c` está documentado como **GPL-3 o posterior** dentro
   de una lista que por lo demás es GPL-2+. Un solo filtro mueve la versión.
5. Pinchar el resultado en CI: el `buildconf` del binario se compara contra una
   lista blanca y el pipeline falla si cambia. **Porque quien cambia los flags no
   es el cliente: es el empaquetador de la imagen base.**
6. Extender el mismo gate a `GStreamer`: su grant se parte **por conjunto de
   plugins** (`good`/`bad`/`ugly`) y `ugly` trae elementos GPL — el núcleo es
   **LGPL-2.1** (`LICENSE`, 26.431 B).

**Entregable:** el `buildconf` de cada binario de medios embarcado, con su
licencia efectiva derivada, y el gate de CI que lo congela.

---

### Receta 58 — Procedencia embebida al encodear: **un solo paso que cumple China y el Art. 50(2) de la UE**

**Cuándo:** el producto publica al público **cualquier** contenido generado por AI
—casteo sintético, overlay, clip automático, escena generada— y opera en EMEA o
APAC. Las dos obligaciones caen en el mismo punto del pipeline, así que es **una
receta, no dos**.

**Por qué funciona una sola vez:** China exige etiqueta **visible + metadato
embebido** (norma obligatoria **GB 45438-2025**, en vigor desde el 1-sep-2025,
**con enforcement activo**); la UE exige marcado legible por máquina del contenido
generado (**Art. 50, en vigor 2-ago-2026; marcado del 50(2) vence el
2-dic-2026**). **El metadato se escribe donde se escribe el contenedor: en el
encoder.**

**Piezas (todas ya verificadas en esta KB):**

```
GENERACIÓN            → marca de origen por activo (voz AI / overlay AI / clip AI)
   │
ENCODE  (el punto de control, y es el lado copyleft — ver Receta 56)
   ├─ ejecutable `ffmpeg`  → escribe metadato de procedencia en el contenedor
   └─ C2PA (MIT *o* Apache-2.0, ya en esta KB) → firma la procedencia
   │
OVERLAY VISIBLE  → obs-browser (GPL-2.0) o composición propia = la etiqueta visible
   │
TRANSPORTE (permisivo) → srs (MIT) | livekit (Apache-2.0) | owncast (MIT)
   │
ARCHIVO → el VOD conserva el metadato ⇒ auditable después del directo
```

**Pasos:**

1. **Inventario primero** (es lo único que se cierra en 7 días, y el Art. 50(2)
   vence en 7): qué superficies del catálogo emiten contenido generado al público.
2. Marcar **por activo** en el momento de generarlo, no al final: la voz
   sintética, el overlay y el clip llevan cada uno su marca.
3. En el encode, escribir el metadato **y** firmarlo con C2PA. El visible va por
   overlay.
4. **Separar el segmento patrocinado del de comentario** con marca distinta: en
   NA la excepción de comentario **no cubre** lo patrocinado (ver
   `intel/market.md`, NA).
5. Donde no se llega a tiempo, **apagar por defecto** la superficie generativa
   (patrón del "interruptor de oferta", Receta 50). Un flag apagado es cumplimiento
   y es más barato que un sprint.
6. Para publicar en tienda en China: verificar la **capacidad de etiquetado antes
   de listar** — es un **bloqueante de lanzamiento**, no un riesgo de multa.

⚠️ **Límite declarado:** no encontré provisión específica de videojuegos o
live-streaming dentro de las Medidas chinas más allá de la verificación de escenas
virtuales generadas; las fuentes son compliance comercial con fechas inconsistentes.
**El texto del CAC y GB 45438-2025 se leen en original** antes de comprometer
cumplimiento contractual.

**Entregable:** inventario fechado + pipeline de procedencia + plan con fechas
para lo que no entra. **No** un certificado de cumplimiento.

---

### Receta 59 — Clipper y co-caster AI: la tier que **hay que construir** porque no existe para comprar

**Cuándo:** cliente de esports, publisher con programa de creadores, o UA basada
en clips. Hoy evalúa Medal.tv / Allstar / Overwolf / Opus Clip, **todos SaaS
propietario**.

**Por qué se construye:** medido en este pass, la tier open source de highlights y
casteo **no tiene nada adoptable**: 6 repos, **4 con 0 ★**, **3 sin archivo de
licencia** (4 nombres probados cada uno), el líder
([`showlab/livecc`](https://github.com/showlab/livecc), 485 ★) **sin licencia y 13
meses dormido**, y el único MIT
([`zicojiao/worldcupvoice`](https://github.com/zicojiao/worldcupvoice), 111 ★) atado
al SDK **propietario** de Agora. Pero **las piezas con que se construye sí son
permisivas**.

**La decisión de arquitectura que define la receta:** no detectar el momento
mirando **píxeles**. Un clipper que mira píxeles adivina; uno que lee el **replay**
sabe. Esa es la ventaja que los SaaS propietarios **no** tienen en títulos con
replay abierto.

```
ENTRADA
 ├─ replay / demo del título  ──► evento ESTRUCTURADO  (la señal buena)
 │    ├─ LaihoE/demoparser (MIT, 746★, CS2, bindings Python)
 │    ├─ markus-wa/demoinfocs-golang (MIT, 1.077★, CS)
 │    ├─ skadistats/clarity (BSD-3, 775★, Dota 2)
 │    ├─ pnxenopoulos/awpy (MIT, 640★, métricas ya calculadas)
 │    └─ odota/core (MIT, 1.640★, la plataforma de dato completa)
 ├─ audio del casteo ──► ggml-org/whisper.cpp (MIT, 55.496★) → timestamp + texto
 └─ video ──► streamlink (BSD-2, 11.998★) | yt-dlp (Unlicense, 210.483★)
FUSIÓN  → ranking de momentos: evento estructurado + pico de audio + palabra clave
CORTE   → ejecutable `ffmpeg` (Receta 57: auditar los flags) ⇒ corte sin recodificar
CO-CASTER (opcional) → LLM sobre el evento estructurado → TTS
          → livekit (Apache-2.0, 22.381★): el agente es PARTICIPANTE de la sala
SALIDA  → Receta 58 (procedencia firmada) → owncast (MIT) | srs (MIT)
```

**Pasos:**

1. Parser de replay del título → stream de eventos con timestamp. **Si el título
   no tiene replay abierto, esta receta pierde su ventaja** y conviene decirlo
   antes de venderla.
2. `whisper.cpp` sobre el audio del caster: el pico de emoción y la palabra clave
   son la segunda señal, independiente de la primera.
3. Ranking por fusión de las dos señales. Recién acá entra un modelo, y entra
   sobre **features**, no sobre píxeles: es barato y es explicable ante el cliente.
4. **La voz, con su registro de consentimiento.** Voz sintética genérica para
   comentario; para clonar una voz real hace falta consentimiento documentado, y
   el **segmento patrocinado va con marca distinta** porque queda afuera de la
   excepción de comentario en NA (ver `intel/market.md`).
5. Corte con `ffmpeg` por proceso (Receta 56) y **sin recodificar** donde el corte
   caiga en keyframe: es lo que hace viable el costo por clip.
6. Salida por Receta 58, **siempre**: la procedencia no se puede retrofitear a un
   catálogo de clips ya publicado.

**Dónde estrenarlo:** LATAM (pt-BR / es). Es el único lugar con **48,8 % de
aceptación de AI por el jugador contra ~85 % de rechazo global** y, hoy, **sin
obligación de etiquetado que condicione el diseño** — con la procedencia firmada
igual desde el día uno.

🔴 **Lo que NO se debe usar en esta receta, y por qué:**
[`Aseiel/VideoHighlighter`](https://github.com/Aseiel/VideoHighlighter) (507 ★) es
**AGPL-3.0**: ofrecerlo como servicio obliga a liberar el servicio entero. Sirve
como **referencia de diseño** de scoring multi-señal, **no** como dependencia.
Y los 3 repos de casteo **sin archivo de licencia** no son "de licencia
desconocida": sin grant son **todos los derechos reservados**, es decir código
mirable y no usable.


## 🆕 Recetas del pass cycle 20 (2026-11-25) — el camino del dinero

Las cuatro recetas de abajo usan **sólo repos verificados en este pass** (existencia
por `git ls-remote --symref`, licencia y byte-count leídos por
`raw.githubusercontent.com` sobre la rama default real). Donde una pieza no existe,
se dice que no existe.

---

### Receta 52 — Webshop D2C para un juego móvil, stack 100 % permisivo

**Cuándo:** el cliente quiere cobrar fuera de la tienda (habilitado en EE.UU., UE,
Japón y Brasil — ver `intel/market.md`) y hoy evalúa Appcharge / Xsolla / Tebex,
todos SaaS propietario.

**Piezas, todas permisivas:**

| Rol | Repo | Licencia (bytes) |
|---|---|---|
| Escaparate: catálogo, bundles, precios por región, promos | [`medusajs/medusa`](https://github.com/medusajs/medusa) (rama **`develop`**) | MIT (1.402 B) |
| Enrutado de pago entre PSPs por región | [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch) | Apache-2.0 (11.358 B) |
| Otorgar el derecho al jugador | [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) | Apache-2.0 (11.358 B) |
| Libro mayor de moneda virtual | [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) | Apache-2.0 (10.174 B) |

**El cableado, y el punto exacto donde se enchufa:**

```
jugador → Medusa (catálogo + carrito)
            │
            ├─ pago → Hyperswitch → PSP por región (reintento + fallback)
            │                           │
            │                      webhook de PSP
            │                           ▼
            │   Nakama: proveedor IAP REGISTRADO POR EL RUNTIME
            │   server/iap_provider_registry.go
            │     RuntimeIAPProviderNotificationFunction  ← el webhook entra acá
            │     RuntimeIAPProviderPurchaseFunction      ← valida y otorga
            │                           ▼
            └────────────────── TigerBeetle: asiento de doble entrada
                                (idempotente por transaction id)
```

🔴 **Por qué esta receta es viable y no era hace un año:** Nakama incorporó en
2026 el **registro de proveedores IAP enchufables**
(`server/iap_provider_registry.go`, cabecera `Copyright 2026 The Nakama Authors`),
con `RuntimeIAPProviderPurchaseFunction`, `…SubscriptionFunction` y
`…NotificationFunction`. Un webshop propio **no es una tienda conocida**, así que
antes había que parchear el servidor; ahora **se registra como proveedor** desde el
runtime. Restricción medida del nombre del proveedor:
`^[a-zA-Z0-9_-]{1,128}$` (regex `iapProviderNameRegex`) — sin puntos ni espacios.

⚠️ **Dos cosas que hay que construir** (no las trae ninguna pieza): el **mapeo
SKU de Medusa → ítem de Nakama**, y la **idempotencia de extremo a extremo**. El
webhook del PSP **se reintenta**: si el asiento en TigerBeetle no está clavado al
id de transacción del PSP, se entrega dos veces. Es el riesgo nº1 de la receta y
se prueba con un test que reenvía el mismo webhook 3 veces.

---

### Receta 53 — Validar recibos de las tiendas que la ley acaba de crear

**Cuándo:** el cliente publica en un marketplace alternativo (UE por DMA, Japón por
MSCA, Brasil por el acuerdo CADE) y necesita validar compras de una tienda para la
que **no existe SDK oficial**.

**Lo que Nakama ya trae nativo, verificado leyendo `iap/iap.go`:**
`ValidateAppleJwsSignature`, `ValidateLegacyReceiptApple`,
`ValidateLegacyReceiptAppleWithUrl`, `ValidateReceiptGoogle`,
`ValidateSubscriptionReceiptGoogle`, `ValidateReceiptHuawei`,
`ValidateReceiptFacebookInstant`, más `iap/iap_samsung.go`.

**Lo que hay que escribir, y con qué base:**

| Si el backend es… | Base de validación | Licencia (bytes) |
|---|---|---|
| Go (o Nakama como runtime) | [`awa/go-iap`](https://github.com/awa/go-iap) — Apple, Google, Amazon, Huawei | MIT (1.082 B) |
| Servicio aparte, auto-hospedado | [`imariman/iapstack`](https://github.com/imariman/iapstack) — verificación **+ entitlement**, Go + PostgreSQL, modelo neutral de tienda | Apache-2.0 (11.357 B) |
| PHP | [`aporat/store-receipt-validator`](https://github.com/aporat/store-receipt-validator) | Apache-2.0 (11.325 B) |
| Laravel (con ciclo de vida de suscripción) | [`imdhemy/laravel-in-app-purchases`](https://github.com/imdhemy/laravel-in-app-purchases) (rama **`1.x`**) | MIT (1.067 B) |

**Patrón:** un validador por tienda, todos detrás de la **misma interfaz de
proveedor de Nakama**, de modo que agregar una tienda sea agregar un proveedor
registrado y no tocar el servidor.

⚠️ **`imariman/iapstack` se declara en desarrollo temprano (4 tags).** Para un
entregable de cliente va como **referencia de modelo de datos** —su separación
transacción/entitlement neutral de tienda es buena— no como dependencia de
producción. `awa/go-iap` tiene **192 tags** y es la base conservadora.

---

### Receta 54 — Autodistribución: operar tienda propia y entregar parches

**Cuándo:** post-DMA / MSCA / CADE, el cliente quiere distribuir fuera de la tienda
de plataforma (en Brasil, además, con **Notarization** de Apple, y en Android con
**desarrollador verificado obligatorio desde el 30-sep-2026**).

| Rol | Repo | Licencia (bytes) |
|---|---|---|
| Repositorio de apps propio (construir, firmar, publicar) | [`f-droid/fdroidserver`](https://github.com/f-droid/fdroidserver) | 🔴 **AGPL-3.0** (34.520 B) |
| Parcheo diferencial del build | [`itchio/butler`](https://github.com/itchio/butler) | MIT (1.104 B) |
| Protocolo de diff/patch subyacente | [`itchio/wharf`](https://github.com/itchio/wharf) | MIT (1.104 B) |
| Auto-updater del cliente de escritorio | [`velopack/velopack`](https://github.com/velopack/velopack) (rama **`develop`**) | MIT (1.091 B) |

🔴 **La frontera de licencia, que es lo que decide si esta receta se puede
vender:** `fdroidserver` es AGPL-3.0, pero es **infraestructura de publicación del
estudio**: corre en los servidores del cliente, **no se distribuye a los jugadores
y no se linkea en el juego**. El juego publicado a través de un repo F-Droid **no
se vuelve AGPL**. Lo que queda bajo AGPL es **el servidor de repositorio y las
modificaciones que se le hagan** — y si el cliente lo expone como servicio, debe
ofrecer su fuente. **Esa es la conversación con legales, y se tiene antes de
escribir código, no después.**

⚠️ **`itchio/wharf` tiene 0 tags** (butler tiene 347): el protocolo no se releasea.
**Pinear por SHA**, no por tag.

⚠️ **Lo que esta receta NO resuelve:** iOS. `SideStore/SideStore` (AGPL-3.0) y
`ImranR98/Obtainium` (GPL-3.0) son **clientes de usuario final**, no herramientas
de publicación, y sirven de referencia —no de base— para un entregable. **No existe
equivalente open source de `fdroidserver` para iOS**, y los *alternative
marketplaces* de la DMA y de Brasil son justamente de iOS. **Es el gap más caro de
este pass.**

---

### Receta 55 — Checkout agéntico de bienes in-game (exploratoria, con su riesgo escrito)

**Cuándo:** el cliente pregunta por "comercio agéntico" — que un agente AI compre
ítems o monedas en nombre del jugador.

| Capa | Spec / repo | Licencia (bytes) |
|---|---|---|
| Checkout | [`agentic-commerce-protocol/agentic-commerce-protocol`](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) (Stripe + OpenAI) | Apache-2.0 (10.947 B) |
| Autorización del pago | [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) (donado a FIDO) | Apache-2.0 (11.359 B) |
| Movimiento del pago | [`x402-foundation/x402`](https://github.com/x402-foundation/x402) ⚠️ **no** `coinbase/x402` | Apache-2.0 (11.324 B) |
| Límites de gasto y aprobaciones del agente + MCP | [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | Apache-2.0 (10.749 B) |

**Composición:** AP2 autoriza → x402 mueve → ACP cierra el checkout → LedgerForge
impone **límites de gasto del lado del servidor** y expone un **servidor MCP** para
que el agente consulte saldo y pida aprobación. El derecho comprado se otorga por
la misma vía de la Receta 52 (proveedor IAP registrado en Nakama).

🔴 **Riesgo declarado, y es grande:** las tres especificaciones son **capa de
protocolo, no producto**. ACP tiene **0 tags** y se versiona **por carpeta**
(`2026-04-17`) ⇒ **no se puede pinear como dependencia**; AP2 tiene 2 tags;
`ledgerforge` tiene 2 tags. **Ninguno publica SDK de Unity ni de Unreal.** Esta
receta se propone como **prueba de concepto con fecha de revisión**, no como
arquitectura de producción, y el cliente tiene que oír esa frase.

⚠️ **Trampa de recomendación (T75):** casi toda la prensa linkea `coinbase/x402`,
que **su propio README declara "development fork"** desde que el protocolo pasó a
la Linux Foundation. No está archivado, conserva nombre, licencia y byte-count
idéntico (11.324 B) y tiene 53 tags contra 1.538 del canónico. **Usar
`x402-foundation/x402`.**

---

### 🔴 Dos reglas de esta capa que valen para todas las recetas de arriba

1. **La comisión es configuración, no constante.** Al 2026-11-25 el porcentaje en
   EE.UU. está ante la Corte Suprema y en Brasil las fuentes se contradicen
   (10 %/21 % vs 25 %/10 % + 5 %). Tabla de comisiones **por región y con fecha de
   vigencia**, y capacidad de **reconciliar hacia atrás**.
2. **La idempotencia es el requisito, no una optimización.** Todo este camino está
   hecho de webhooks que se reintentan. El asiento contable se clava al id de
   transacción del proveedor y se prueba reenviando el mismo evento. Es la
   diferencia entre un ledger y una pérdida.

# Patrones de composición — Gaming AI

> Recetas concretas: repos reales, licencias verificadas, cómo se cablean.
> Última actualización: **2026-11-22 (cycle 19)** (passes previos: 2026-11-22
> cycles 18/17/16/15/14/13/12/11/10, 2026-11-21 cycles 9/8/7/6/5, 2026-11-20, 2026-10-26, 2026-07-02).
>
> 🆕 **Las del cycle 19 son la 48** (plano de decisión 100 % permisivo: flags,
> experimentos, recomendación y LTV sin un componente restringido), **la 49**
> (*gate de carve-out* — canal 7: medir qué **proporción** del repo no es libre y
> si crece), **la 50** (el **interruptor de oferta**: un flag, cuatro jurisdicciones
> que piden cosas incompatibles, apagado por defecto) y **la 51** (salir de Unleash
> sin heredar la AGPL).
>
> 🆕 **Las del cycle 18 son la 46** (auditoría de licencias **por árbol completo** —
> el canal 6 reemplaza el paso de enumeración de las Recetas 10/14/17/20, que probaba
> rutas y por construcción no podía saber si faltaban) **y la 47** (contratar un world
> model separando **el modelo** del **banco de pruebas**: en Matrix-Game el modelo es
> MIT/Apache y su benchmark contiene un componente **CC BY-NC 4.0**).
>
> 🆕 **Las del cycle 16 son la 41** (plano de datos del jugador sin una sola
> licencia restringida — y el motivo por el que se vende antes que las demás capas)
> **y la 42** (partición de telemetría por jurisdicción y banda etaria: la mitad de
> almacenamiento que le faltaba a la Receta 33).
>
> ⚠️ **Deuda conocida de esta página:** la *Tabla resumen* del final llega sólo
> hasta la receta 28. Las recetas 29-42 existen como secciones completas y **no
> están en esa tabla**. No se backfilleó en este pass; queda anotado para que nadie
> lea la tabla como un índice completo.
>
> 🆕 **Las del cycle 15 son la 39** (equivalencia voz↔texto como un solo
> componente: cumple el CVAA, habilita la accesibilidad y resuelve la moderación
> de voz, que no tiene oferta open source) **y la 40** (gate de sucesión: la
> licencia del reemplazo se verifica ANTES de aceptar la migración de un repo
> archivado).
>
> 🆕 **Las del cycle 14 son la 36** (auditoría de **clausura** de licencias: el
> gate que corre ANTES de los otros, porque la restricción que detecta no vive
> dentro del repo — dos repos de 27.514 ★ sumadas pasan los tres canales de esta
> casa y no son comerciales), la **37** (fábrica de assets 100% permisiva, con
> **procedencia por artefacto** — el manifiesto que sirve a la vez para el
> etiquetado chino, el Art. 50 europeo y la due diligence de un publisher) y la
> **38** (elegir generador 3D **por jurisdicción de publicación**, con la causa
> medida en cada ⛔).
>
> 🆕 **Las del cycle 13 son la 33** (el dato de edad como parámetro de runtime:
> un solo campo y tres jurisdicciones incompatibles — Texas obliga a borrar lo
> que Connecticut obliga a conservar), la **34** (capa de moderación de chat y
> NPC 100% MIT/Apache, que hay que **construir** porque está medido que no existe
> para comprar) y la **35** (diálogo → voz → idioma con la licencia decidida
> **antes** del motor: con Yarn Spinner, el port que elegís decide si tu licencia
> es MIT o YSPL).
>
> 🆕 **Las del cycle 12 son la 29** (NPC on-device: la arquitectura que *apaga*
> la obligación de topología de datos en vez de documentarla), la **30** (triage
> cuando la enumeración devuelve **cero** — el resultado ambiguo que la Receta 17
> no cubría), la **31** (stack indie 100% MIT con Talo, y el repo del propio
> proyecto que hay que dejar afuera) y la **32** (gate por **tipo de entregable**:
> el eje que PolyForm Shield introduce y que ningún gate anterior detecta).
>
> **Dieciocho recetas.** Las del cycle 6 son la **16** (gate de licencia para
> packs de skills y prompts — la ruta de contaminación por `cp -r` que el gate
> de build no ve), la **17** (auditoría de grant **por enumeración** en vez de
> por sonda, con el inventario de componentes vendorizados y el cierre de la
> licencia de pesos vía el modelo base) y la **18** (clasificación de audiencia
> **por edad** antes del sprint del Art. 50, porque la obligación europea
> depende de a quién apunta el juego).
>
> Nueve recetas originales. Las seis primeras vienen del pass de julio con sus cifras y
> licencias corregidas; **las recetas 7, 8 y 9 son nuevas** y responden a cambios
> concretos de este ciclo: una fecha límite regulatoria en la UE, world models
> jugables ejecutables en hardware de consumidor, y la aparición del primer
> benchmark publicado de agentes que juegan.

## 🆕 Receta 48: **Plano de decisión 100 % permisivo** — el *flag* como punto de control auditable, sin un solo componente restringido

**Para qué:** un juego live necesita cambiar configuración, contenido y ofertas sin
sacar un build, y necesita **poder probar** qué vio cada jugador. Esta receta arma
esa capa sin ningún grant con reservas y sin SaaS.

**Piezas, todas verificadas el 2026-11-22:**

| Rol | Repo | ★ | Licencia (byte-read) | Dónde corre |
|---|---|---|---|---|
| Contrato de API (el que te des-casa del vendor) | [open-feature/spec](https://github.com/open-feature/spec) | 1.299 | **Apache-2.0** (11.352 B) | especificación |
| Evaluador de flags | [open-feature/flagd](https://github.com/open-feature/flagd) | 1.029 | **Apache-2.0** | *sidecar* junto al backend |
| SDK servidor (Go: el lenguaje de Nakama) | [open-feature/go-sdk](https://github.com/open-feature/go-sdk) | 257 | **Apache-2.0** | backend de juego |
| SDK .NET (vía más corta a Unity) | [open-feature/dotnet-sdk](https://github.com/open-feature/dotnet-sdk) | 143 | **Apache-2.0** | cliente / servicios .NET |
| Estado de los flags sin base de datos | [thomaspoignant/go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) | 2.145 | **MIT** (1.072 B) | lee S3/Git/HTTP |
| Consola + segmentos (si el cliente la quiere) | [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | 8.533 | **BSD-3-Clause** (1.556 B) | self-host |
| Estadística del experimento | [growthbook/growthbook](https://github.com/growthbook/growthbook) | 8.645 | **MIT Expat**, ⚠️ **excluyendo** `packages/{back-end/src,front-end,shared/src}/enterprise` | self-host |
| Recomendación | [gorse-io/gorse](https://github.com/gorse-io/gorse) | 9.927 | **Apache-2.0** (11.356 B) | servicio |
| Uplift (a quién le cambia la conducta) | [uber/causalml](https://github.com/uber/causalml) | 6.047 | **Apache-2.0** (561 B) | batch |
| LTV / CLV bayesiano | [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | 1.314 | **Apache-2.0** (11.357 B) | batch |

**Cableado:**

```
Godot/Unity ──(evaluación de flag con contexto: player_id, banda_etaria, país)──┐
                                                                               ▼
                                            flagd  (Apache-2.0, sidecar)  ◀── flags.json en Git
                                                 │        (el cambio entra por PR y queda firmado)
                        ┌────────────────────────┴───────────────────┐
                        ▼                                            ▼
      GrowthBook (MIT core): asignación + estadística      gorse (Apache-2.0): ranking
                        │                                            │
                        └──── eventos ──▶ Nakama / plano de datos (cycle 16) ──▶ causalml + pymc-marketing (batch)
```

**Pasos:**

1. Programá **contra OpenFeature**, nunca contra el SDK del proveedor. Es lo que
   hace que cambiar de evaluador más adelante sea una línea de configuración.
2. El estado de los flags vive en **Git**, no en una consola: el *quién, cuándo y
   por qué* lo da el historial del repo, que es la evidencia que piden las cuatro
   regiones de `intel/market.md`.
3. Si el cliente exige consola, **Flagsmith** (BSD-3 sin carve-out) antes que
   GrowthBook, y GrowthBook sólo si hace falta el motor de estadística.
4. **Pasá la Receta 49 (gate de carve-out) antes de fijar GrowthBook en el
   contrato**, y dejá por escrito que los tres directorios `enterprise/` quedan
   fuera del entregable.
5. ⚠️ **El último metro hay que escribirlo:** no existe SDK Unity ni Unreal
   permisivo para esta capa (gap medido, cycle 19). El camino es un cliente delgado
   sobre el protocolo OpenFeature; `dotnet-sdk` es el punto de partida para Unity.

**Licencia del entregable:** 100 % Apache-2.0/MIT/BSD-3 si se respetan las dos
exclusiones (los `enterprise/` de GrowthBook y **nada de Unleash v8**).

---

## 🆕 Receta 49: **Gate de carve-out (canal 7)** — medir qué proporción del repo NO es libre, y si está creciendo

**Para qué:** las Recetas 36, 44 y 46 verifican *qué dice* la licencia. Ninguna
verifica **cuánto del repo** cubre el pedazo propietario ni **hacia dónde va**. Un
núcleo *"MIT con un directorio enterprise"* puede ser 0,7 % o 4,6 % del árbol, y la
diferencia decide si el componente es adoptable.

**Los comandos (sobre el clon *blobless* que ya pide la Receta 46):**

```bash
git clone --filter=blob:none --no-checkout https://github.com/<owner>/<repo> r && cd r

# 1) ¿hay carve-out? (enumerar TODOS los archivos de licencia, no sólo la raíz)
git ls-tree -r --name-only HEAD | grep -iE '(^|/)(licen[cs]e|copying)[^/]*$'

# 2) censo de hoy: archivos bajo el carve-out / archivos totales
git ls-tree -r --name-only HEAD | grep -cE '(^|/)(enterprise|ee)/'
git ls-tree -r --name-only HEAD | wc -l

# 3) DERIVA: lo mismo año por año, mismo clon
for y in 2022 2023 2024 2025 2026; do
  c=$(git rev-list -1 --before=$y-01-01 HEAD) || continue
  [ -n "$c" ] && echo "$y $(git ls-tree -r --name-only $c | grep -cE '(^|/)(enterprise|ee)/') / $(git ls-tree -r --name-only $c | wc -l)"
done

# 4) fechar la decisión que lo movió
git log --follow --format='%h %ad %s' --date=short -- LICENSE
```

**Criterio de decisión (y es el aporte de esta receta):**

| Lectura | Veredicto |
|---|---|
| Carve-out **plano o decreciente en proporción** | Adoptable: el proveedor está ampliando el núcleo libre más rápido que el cerrado (**PostHog**: 7,35 % → 1,12 %) |
| Carve-out **creciente en proporción** | 🟡 Adoptable **con exclusión escrita** y revisión en cada renovación (**GrowthBook**: 0,73 % → 4,55 %) |
| Carve-out que toca la **ruta crítica** del entregable | ⛔ No adoptable: la exclusión no es implementable |
| **Sin** archivos de licencia fuera de la raíz | ✅ Limpio (**Flagsmith**: BSD-3, cero carve-out medido) |

**Lo que hay que leer además del conteo:** el texto del carve-out. El de GrowthBook
(2.333 B) dice que las modificaciones y parches que escribas sobre ese código
**quedan en propiedad del licenciante** — una cláusula que no aparece en ningún
conteo y que decide si el equipo del cliente puede contribuir.

**Regla para copiar a toda la familia de KBs:** *el conteo absoluto de archivos
propietarios no es un indicador; la proporción sí, y la derivada de la proporción
es el riesgo.* Un informe que dice "el carve-out se cuadruplicó" sin la proporción
puede estar describiendo un repo que se volvió **más** libre.

---

## 🆕 Receta 50: **El interruptor de oferta** — un flag, tres jurisdicciones que piden cosas incompatibles, apagado por defecto

**Para qué:** Brasil (Decreto 12.880/2026) puede exigir que la funcionalidad de
loot box esté bloqueada o ausente para menores —y **si está apagada por defecto,
exime de verificar edad**—; China (reglas de precios de plataforma, 10-abr-2026)
prohíbe precio distinto por el mismo bien y exige poder **documentar las reglas de
ranking**; EE.UU. tiene cuatro estados con leyes de *surveillance pricing*
(Maryland en vigor desde 1-oct-2026) escritas para retail y de alcance incierto
sobre juegos; la UE pone la oferta dirigida a jugadores vulnerables bajo el Art. 5
en la lectura sectorial de *gambling*. **Las cuatro se satisfacen con la misma
pieza.** Es la Receta 33 (el dato de edad como parámetro de runtime) llevada de la
telemetría a la **monetización**.

**El contrato del flag (una sola decisión, tres salidas):**

```
entradas:  banda_etaria (de la Receta 33)  +  jurisdicción_de_publicación  +  consentimiento
          │
          ▼
offer_personalization = {
   content_variation : bool   # qué se muestra  (lo permitido casi en todas partes)
   price_variation   : bool   # cuánto cuesta   (DEFAULT FALSE SIEMPRE)
   randomised_items  : bool   # loot box        (DEFAULT FALSE si menor o si jurisdicción=BR)
}
```

**Matriz de configuración por defecto:**

| Jurisdicción | `content_variation` | `price_variation` | `randomised_items` | Por qué |
|---|---|---|---|---|
| **Brasil** (menor o edad desconocida) | ✅ | ⛔ | ⛔ **apagado** | Decreto 12.880/2026; apagado por defecto **dispensa la verificación de edad** ⇒ es la opción barata *y* la conforme |
| **China** | ✅ | ⛔ **uniforme** | según aprobación | Reglas de 10-abr-2026: mismo precio en condiciones similares + reglas de ranking exportables + *filing* del algoritmo |
| **UE** | ✅ con registro | ⛔ para perfiles de vulnerabilidad | con divulgación | Art. 5 (lectura sectorial) + Digital Fairness Act sobre diseño adictivo y mecánicas aleatorizadas |
| **EE.UU.** | ✅ | ⛔ **por diseño** | con consentimiento expreso (orden FTC/Epic) | Cuatro estados con leyes de *surveillance pricing*; alcance sobre juegos **no establecido** ⇒ no variar precio es la postura defendible |

**Implementación concreta:**

1. `flagd` (Apache-2.0) evalúa el flag con el contexto; el archivo de reglas vive en
   **Git** (Receta 48, paso 2) ⇒ cada cambio tiene autor, fecha y revisor.
2. `price_variation` **no existe como capacidad** en el cliente: el precio viene del
   catálogo, no del motor de decisión. Lo que no se puede encender no hay que
   defenderlo.
3. La recomendación (`gorse`, Apache-2.0) corre **auto-hospedada** para poder
   exportar las reglas de ranking como documento — requisito explícito de China que
   un recomendador SaaS no puede cumplir de forma creíble.
4. **Salida del proyecto (el entregable que se cobra):** la matriz de arriba
   instanciada para el título, el `flags.json` versionado, y un registro de cambios
   exportable. Eso es lo que se le muestra a un regulador: un registro, no una
   declaración.

⚠️ **Conflicto de fuentes que esta receta NO resuelve** (declarado en
`intel/market.md`): tres lecturas distintas de si el ECA Digital brasileño **prohíbe**
las loot boxes o sólo las somete a transparencia, y la definición de *"juego dirigido
a niños"* no pudo leerse en la fuente primaria en esta sesión. La receta diseña para
el escenario más restrictivo porque además es **el más barato** (dispensa de
verificación).

---

## 🆕 Receta 51: **Salir de Unleash sin heredar la AGPL** — el caso concreto de un cliente que ya lo tiene instalado

**El problema:** `Unleash/unleash` (14.337 ★) pasó de Apache-2.0 a **AGPL-3.0** el
**2026-05-26** (commit `34b5661eb`, PR #12086) y el cambio rige **desde v8**; el
paquete `unleash-server` 8.3.1 declara `"license": "AGPL-3.0-or-later"`. Un cliente
que lo instaló en 2025 lo tiene como Apache-2.0 y no lo sabe; el día que actualice,
cambia de régimen.

**Árbol de decisión:**

| Situación | Acción | Por qué |
|---|---|---|
| Está en **v7.x** y no hay que actualizar | **Quedarse**: v7.6.4 (2026-05-14) es el último release Apache-2.0 | El grant de la versión que ya tenés no cambia retroactivamente |
| Está en v7.x y hay que actualizar | **Migrar a flagd o go-feature-flag** antes de subir a v8 | La actualización es lo que importa el copyleft de red |
| Ya está en **v8** y el servidor es interno | 🟡 Evaluar: AGPL + uso interno **no** dispara distribución | Pero sí la dispara si el servidor se entrega al cliente como parte del producto |
| Ya está en v8 y el servidor va **dentro del entregable** | ⛔ Reemplazar | Es copyleft de red en un componente que se distribuye |
| Lo que está enlazado son **los SDKs** | ✅ **Nada que hacer** | `unleash-node-sdk`, `-go-sdk`, `-java-sdk`, `-dotnet-sdk`, `-ruby-sdk` son **Apache-2.0**; `-python-sdk` y `-php-sdk`, **MIT** |

**Pasos de la migración (una tarde, no un trimestre):**

1. Introducir **OpenFeature** como fachada en el código del cliente (`go-sdk`,
   `dotnet-sdk`, `java-sdk`: Apache-2.0). A partir de acá el proveedor es
   reemplazable.
2. Exportar las definiciones de flags de Unleash y traducirlas a **`flagd`**
   (Apache-2.0) o a **`go-feature-flag`** (MIT) — ambos leen un archivo, así que la
   migración es un script, no una plataforma.
3. Verificar con la **Receta 44** (canal 5) la historia de licencia del reemplazo
   **antes** de firmarlo, y con la **Receta 49** si trae carve-out.
4. ⚠️ Corregir las referencias: los SDKs **se renombraron** a
   `unleash-<lenguaje>-sdk`. Los slugs viejos (`unleash-client-go`,
   `unleash-proxy-client-js`) devuelven **422** y sobreviven sólo como redirect.
5. ⚠️ Un dato que circula y que **no se pudo verificar en la fuente primaria**: que
   *"la versión open source se apaga el 31-dic-2026"*. Esa fecha corresponde a
   **Unleash Edge OSS**, no al servidor, y viene de la comparativa de un
   **competidor**; `getunleash.io` y `docs.getunleash.io` no resuelven desde esta
   sesión. **No usar ese dato en una propuesta sin confirmarlo.**


## 🆕 Receta 43: **Fábrica de build 100% permisiva** — la capa que estaba entre la Receta 37 (assets) y la 19 (QA) y no estaba escrita

**Caso de uso**: un estudio donde el arte ya se genera (R37), los NPC ya hablan
(R35) y el agente ya juega (R19), pero **el build sale a mano**: alguien abre el
engine, exporta, sube el zip. Es el punto donde los pilotos de IA mueren en el mes 3,
porque nada de lo anterior entra en una cadencia.

**Por qué ahora**: esta KB midió este pass que las seis categorías del carril —
versionado binario, CI, caché, tracking, QA de UI, publicación— **tenían cero filas
en 16 passes**, y que una de ellas (CI de Unreal) **no tiene opción permisiva**.

### Variante A — cliente Unity (ruta 100% MIT/Apache)

```
repo del juego (Git)
  ├── binarios      git-lfs/git-lfs            MIT (2.818 B)          ← assets no fusionables
  ├── datasets      treeverse/dvc              Apache-2.0 (11.340 B)  ← sólo si hay ML propio
  └── CI            GitHub Actions
        ├── game-ci/docker            MIT (1.071 B)   imagen base del runner
        ├── game-ci/unity-builder     MIT (1.097 B)   build por plataforma
        ├── game-ci/unity-test-runner MIT (1.097 B)   Unity Test Framework
        └── mozilla/sccache           Apache-2.0      caché de compilación (nativo/IL2CPP)
              ↓ artefacto jugable
        ramenvr/autopilot (Apache-2.0)   ← Receta 19, corrida nocturna sobre el build de la noche
              ↓ crash + telemetría
        GlitchTip (MIT)                  ← Receta 41, cycle 16
```

🔴 **Los dos pasos que no se pueden saltar:**

1. **`game-ci` es MIT; Unity no.** Hay que inyectar la licencia de Unity como secreto
   del runner. Decirlo en la estimación: no es un bloqueo, es una línea de costo y una
   conversación con el cliente sobre su contrato de Unity.
2. **Nunca empezar por `game-ci/unity-actions`** (1.097★, **último commit 2023-03-04**),
   que es el que devuelve la mayoría de las guías. El vivo es `unity-builder`.

### Variante B — cliente Unreal (y por qué cuesta más)

```
Perforce (propietario)  ──►  Horde (fuente bajo EULA de UE, CI sin soporte de Git/SVN, UE 5.4+)
        ó
Git + TeamCity (propietario, free tier) + JetBrains/teamcity-unreal-engine-plugin (Apache-2.0, 21★)
        ó
Git + Actions a mano con BuildGraph/UAT  ← sin plugin permisivo que lo envuelva
```

⇒ **El presupuesto de pipeline de un proyecto Unreal no es igual al de uno Unity, y
la diferencia no es de horas: es de licencias de terceros.** Esta receta existe para
que eso aparezca en la estimación y no en el mes 3.

**Esfuerzo**: 1-2 semanas (Unity) · 3-5 semanas (Unreal, incluyendo el server de CI).
**Entregable**: cadencia nocturna build → test → playtest con agente → reporte, con
cada pieza del lado permisivo salvo las dos declaradas.

**Por región**: en **EMEA** la variante A es además la que da trazabilidad para el
inventario del Art. 50(2) (la R7 necesita saber qué build contiene qué asset generado).
En **LATAM** y **APAC**, donde el cliente típico tiene equipo chico, la variante A
reemplaza una persona de release. En **North America**, Steam exime las herramientas
de desarrollo: **esta receta no dispara disclosure ni backlash**.

---

## 🆕 Receta 44: **Gate de canal 5** — verificar la HISTORIA de la licencia antes de adoptar, y recuperar la última versión permisiva

**Caso de uso**: una dependencia pasa el gate de la Receta 10/20 (badge + archivo +
checksum), entra al stack, y **seis meses después el área legal del cliente descubre
que el proyecto se relicenció el año pasado** y que la versión que corre en producción
ya no es la que se auditó.

**Por qué ninguna receta anterior lo detecta**: las Recetas 10, 14, 17, 20 y 21 leen
**el archivo de hoy**. Un relicenciamiento **no deja rastro en el archivo resultante**.

**El gate, mecánico (2 minutos por repo, sin dependencias):**

```bash
slug=ynput/ayon-backend
git clone -q --filter=blob:none --single-branch https://github.com/$slug /tmp/ch5
cd /tmp/ch5

# 1. ¿cambió la licencia alguna vez?
git log --follow --date=short --pretty='%h %ad %s' -- LICENSE LICENSE.md LICENSE.txt COPYING

# 2. si cambió: ¿cuál fue el último tag ANTES del cambio? (= última versión permisiva)
for t in $(git tag --sort=creatordate); do echo "$(git log -1 --date=short --pretty=%ad $t) $t"; done

# 3. ¿qué dice la cláusula de conversión? (FSL y BSL la tienen; MIT/Apache no)
grep -iE "future license|change date|second anniversary" LICENSE
```

**Los cuatro resultados posibles y qué hacer con cada uno:**

| Resultado | Lectura | Acción |
|---|---|---|
| Un solo commit, inicial | licencia estable desde el día 1 | ✅ adoptar; **y poder afirmarlo** en el entregable |
| Cambios sólo de año/copyright | estable; **puede haber cambio de dueño** | 🟡 leer el diff: `Iterative, Inc.` → `Treeverse.` es un cambio de dueño sin cambio de grant |
| Cambio de familia de licencia | relicenciamiento | 🔴 fechar el corte, identificar la última versión permisiva, decidir congelar o esperar |
| Hay cláusula de conversión | FSL / BSL | 🔴 calcular la fecha de conversión **por versión**, no por proyecto |

**Caso trabajado (medido este pass):** `ynput/ayon-backend` — Apache-2.0 desde
2022-02-28, **FSL-1.1-ALv2 desde el commit `97627e27` del 2025-01-27**; última release
Apache-2.0 **1.6.1 (2025-01-09)**; primera FSL **1.7.0 (2025-01-30)**, que **convierte
a Apache-2.0 el 2027-01-30**. Las dos salidas son congelar en 1.6.1 o esperar; no hay
una tercera, y las dos se dicen en una línea de propuesta.

**Dónde conecta**: es el paso 0 de la Receta 23 (gate de BSL/Change Date) — la FSL es
la misma estructura con conversión a Apache-2.0 a los 2 años — y el complemento de la
Receta 40 (gate de sucesión): la 40 verifica al **reemplazo**, la 44 verifica al
**pasado del titular**.

**Copiar a toda la familia de KBs.** El costo es un clone sin blobs; el ahorro es una
renegociación de contrato.

---

## 🆕 Receta 45: **Adoptar una plataforma con grant PARTIDO** — servidor restringido, cliente permisivo

**Caso de uso**: la mejor plataforma de la categoría tiene el servidor bajo licencia
source-available y los clientes bajo Apache-2.0 (AYON es el caso medido; el patrón se
repitió este mismo año en el plano de datos con Snowplow, Receta 41).

**El reparto que hay que escribir en la propuesta:**

| Pieza | Licencia | Quién la toca | Qué se puede prometer |
|---|---|---|---|
| Servidor (`ayon-backend`, `ayon-frontend`) | **FSL-1.1-ALv2** | se **despliega** en la infra del cliente, sin modificar | uso interno ✅ · servicios profesionales a un licenciatario ✅ *(Permitted Purpose nº4, textual)* · ofrecerlo como producto gestionado ⛔ |
| Clientes y SDK (`ayon-core`, `ayon-launcher`, `ayon-python-api`) | **Apache-2.0** | acá vive **todo** lo que escribe Globant | entregable limpio, del cliente, sin restricción |
| Addons propios | **la que elija el cliente** | repo del cliente | — |

**Regla de diseño:** *si una funcionalidad obliga a parchear el servidor, está del lado
equivocado del corte.* Rediseñarla como addon sobre la API Apache-2.0 o no hacerla.

**Pregunta para la reunión de arranque (una sola):** *"¿el entregable tiene que poder
redistribuirse bajo licencia permisiva, o alcanza con que se pueda operar y extender?"*
La primera respuesta obliga a congelar en la última versión permisiva (AYON 1.6.1) o a
esperar la conversión (2027-01-30); la segunda no obliga a nada.

**Por región**: en **EMEA** —donde nacieron las dos plataformas de esta capa, Ynput
(Chequia) y CGWire (Francia)— es además la conversación de soberanía: las dos se
despliegan on-prem. En **North America** el reflejo del cliente va a ser comprar
ShotGrid/ftrack; el argumento no es precio, es **que el pipeline no se lleva el dato
del estudio a un SaaS de un competidor**.

---

## 🆕 Receta 41: **Plano de datos del jugador sin una sola licencia restringida** — y el motivo por el que se vende primero

**Problema.** Todas las capas que esta KB fue añadiendo —NPC, assets, voz,
accesibilidad, QA— **producen eventos o consumen datos del jugador**, y ninguna se
puede medir, facturar ni defender ante un regulador sin un plano de datos debajo.
El cliente ya tiene uno. La pregunta nunca es si se construye: es **bajo qué
licencia corre el que ya tiene**.

🔴 **Y hay una probabilidad alta de que esté fuera de términos hoy.** Si usa el
pipeline de Snowplow, `stream-collector` y `enrich` están bajo **SLULA 1.1**, cuyo
§1.1 concede la licencia *"only for Non-Production Use or Non-Commercial Use"*, y
cuyo §1.2.2 define *Non-Production Use* como procesar **datos de prueba o
sintéticos para evaluar** el software. No es una cláusula anti-SaaS: **es la
prohibición de usarlo en producción.** Relicencia del core: **8-ene-2024** — hay
estudios corriéndolo desde antes que nunca releyeron el archivo.

### El stack, componente a componente, con la licencia leída byte a byte

```
  SDK en el juego                 ⟶  snowplow-javascript-tracker  BSD-3-Clause (1.546 B)
        │                             (el tracker SÍ es permisivo — ver nota del eje cliente/servidor)
        ▼
  Ingesta HTTP                    ⟶  opensnowcat/opensnowcat-collector   Apache-2.0 (11.358 B)  81★
        │
        ▼
  Validación + enriquecido        ⟶  opensnowcat/opensnowcat-enrich      Apache-2.0 (11.359 B)  40★
        │   └─ esquemas de evento ⟶  opensnowcat/opensnowcat-iglu-server Apache-2.0  ⚠️ dormido 2024-08
        ▼
  Almacén de eventos              ⟶  ClickHouse/ClickHouse               Apache-2.0        51.060★
        │
        ├─ BI / exploración       ⟶  apache/superset                     Apache-2.0        75.615★
        ├─ Trazas del game server ⟶  open-telemetry/opentelemetry-collector Apache-2.0      7.793★
        ├─ Observabilidad unif.   ⟶  ClickHouse/ClickStack               MIT (1.077 B)     10.061★
        └─ Crash / errores        ⟶  GlitchTip (GitLab)                  MIT (1.067 B)
                                      · protocolo compatible con los SDK de Sentry
```

**Ruta ligera**, si el volumen no justifica el pipeline completo:
[`tx7do/go-wind-uba`](https://github.com/tx7do/go-wind-uba) (MIT, 1.061 B, 51 ★ —
25 modelos de analítica con telemetría de juego nombrada explícitamente, Kafka →
ClickHouse/Doris) o [`mirlan-irokez/rawbbit`](https://github.com/mirlan-irokez/rawbbit)
(Apache-2.0, 11.349 B, 11 ★ — eventos → NATS JetStream → Parquet en tu object
storage, con un MCP de sólo lectura que deja a un agente consultar la telemetría).

**Modelo de eventos de juego:** [`GameTuner`](https://github.com/GameTuner/collector)
(Apache-2.0, 10 repos) como **referencia** de qué instrumentar en un juego móvil
—ID único multi-dispositivo, latencia de datos offline, eventos de progresión—.
⚠️ **No como dependencia:** 0 ★ y sin commits desde feb-2024, sólo GCP/pubsub, y
**antes de forkearlo hay que verificar si el snapshot de Snowplow que lleva dentro
es anterior al 8-ene-2024** (ver el límite declarado en `repos/foundations.md`).

### ⛔ Lo que NO se pone en este stack, y qué se rompe si se pone

| Tentación | Licencia medida | Qué se rompe |
|---|---|---|
| `getsentry/sentry` | **FSL-1.1-Apache-2.0** (3.785 B) | El grant Apache-2.0 es *"effective on the second anniversary"* de **cada versión**: la que querés desplegar es, por construcción, la que aún no convirtió. **Usar GlitchTip, que habla el mismo protocolo.** |
| `grafana/grafana` · `rybbit-io/rybbit` | **AGPL-3.0** | Copyleft de red. Si el entregable se expone al cliente o a terceros, arrastra. **Usar Superset.** |
| `metabase/metabase` | **AGPL + Metabase Commercial** (855 B) | Carve-out en `enterprise/`. |
| `openreplay/openreplay` | multi-licencia, `ee/` propietario (36.511 B) | Carve-out en `ee/`. |
| `Countly/countly-server` | **AGPL §7 modificada** (1.025 B) | AGPL **más** prohibición de quitar el logo: afecta al *white-label*, que es justo lo que un estudio quiere. |
| `snowplow/stream-collector` · `snowplow/enrich` | **SLULA 1.1** | Producción prohibida. |

### El checkpoint que convierte esto en una propuesta defendible

**Una cláusula de licencia en la propuesta, por componente, que responda una sola
pregunta: *¿qué pasa si el cliente redistribuye el entregable?*** Es la diferencia
entre un stack permisivo y uno que **parece** permisivo, y es barata de escribir
ahora y carísima de descubrir en la revisión legal del cliente.

⚠️ **Y una advertencia honesta sobre `iglu-server`:** es el registro de esquemas
—la pieza que define qué es un evento válido— y lleva **más de dos años sin un
commit**. Se usa, se fija la versión y **se asume el mantenimiento en el
presupuesto**. Decirlo en la propuesta; no descubrirlo en el mes cuatro.

### Por qué se vende antes que las otras capas

Es la única donde el argumento **no es de oportunidad sino de riesgo ya
contraído**. No hay que convencer a nadie de adoptar IA generativa —y según la GDC
2026 el 52% de los desarrolladores ya cree que le hace mal a la industria—: hay que
mostrar que el pipeline que corre hoy está fuera de los términos de su licencia, y
que la migración a OpenSnowcat es **un reemplazo componente a componente**, no una
reescritura.

---

## 🆕 Receta 42: **Partición de telemetría por jurisdicción y banda etaria** — la mitad de almacenamiento que le falta a la Receta 33

**Problema.** La [Receta 33](#) resolvió el dato de edad **en runtime**: no
persistir `age`, persistir `ageBand` + `isMinor` + la cadencia como parámetro, y
descartar la fuente. Correcto, y **incompleto**: esos eventos se escriben en algún
lado, y ahí vuelven a ser un problema, porque el **borrado** que exige Texas
SB 2420 y la **retención** que exigen otros regímenes se ejecutan sobre **tablas**,
no sobre variables de sesión.

Y hay un tercer régimen nuevo que cae exactamente sobre esta decisión: las medidas
chinas sobre **IA antropomórfica**, en vigor desde el **15-jul-2026**, que
prohíben ofrecer a menores servicios de IA construidos sobre **relaciones
virtuales** y que —a diferencia de otras leyes de *companion AI*— **no excluyen
los videojuegos**. *(Fuente secundaria, Stanford CodeX 19-nov-2026, sin verificar
en origen — ver `intel/market.md` → APAC.)*

### La decisión de esquema, que cuesta barata hoy y carísima después

**Paso 1 — particionar por los dos ejes que mandan los reguladores, no por fecha.**

```sql
-- ClickHouse (Apache-2.0)
CREATE TABLE player_events (
    event_time    DateTime,
    jurisdiction  LowCardinality(String),  -- 'EU','US-TX','US-CT','CN','BR',...
    age_band      LowCardinality(String),  -- '<13','13_15','16_17','adult'  (R33: categoría, NUNCA la edad)
    player_key    String,                  -- seudónimo rotable, no el ID de cuenta
    event_name    LowCardinality(String),
    payload       String
)
ENGINE = MergeTree
PARTITION BY (jurisdiction, age_band, toYYYYMM(event_time))
ORDER BY (event_name, event_time);
```

> **`PARTITION BY (jurisdiction, age_band, …)` es la receta entera en una línea.**
> Un `DROP PARTITION` borra exactamente el conjunto que un regulador pide y **nada
> más**. Con una partición global por fecha, atender ese mismo pedido es un
> `DELETE` masivo que bloquea la tabla y que nadie puede demostrar que fue
> completo.

**Paso 2 — TTL por partición, nunca global.** Los regímenes piden plazos distintos
y uno de ellos obliga a **borrar** lo que otro obliga a **conservar** (el conflicto
que la R33 ya documentó). Un TTL único de tabla no puede satisfacer a los dos:

```sql
ALTER TABLE player_events
  MODIFY TTL event_time + INTERVAL 30 DAY  DELETE WHERE age_band = '<13',
             event_time + INTERVAL 90 DAY  DELETE WHERE age_band IN ('13_15','16_17'),
             event_time + INTERVAL 730 DAY DELETE WHERE age_band = 'adult';
```

**Paso 3 — los eventos de NPC-compañero van a su PROPIA tabla.** Diálogo emocional
sostenido, memoria del NPC, vínculo persistente: es la categoría que la norma china
señala y **la primera que un regulador va a pedir**. Mezclada en el flujo general
es imposible de aislar después; separada, tiene su propio TTL, su propia partición
y su propia respuesta.

**Paso 4 — la banda etaria es un campo del ESQUEMA, no una convención de nombres.**
Se declara en `opensnowcat/opensnowcat-iglu-server` (Apache-2.0), de modo que un
evento sin `age_band` **no valida y no entra**. Es la única forma de que la
partición no se degrade en seis meses.

**Paso 5 — el consentimiento y el opt-out se resuelven en el SDK**, antes de la
ingesta. Un evento que no debió recolectarse no se arregla en el almacén.

**Paso 6 — la salida que compra el cliente:** un informe por jurisdicción desde
**Apache Superset** (Apache-2.0) que un DPO pueda leer sin saber SQL: qué
categorías de evento existen, de qué bandas etarias, con qué retención y cuándo se
ejecutó el último borrado.

### ⚠️ El límite honesto, y va en la propuesta

**No existe un estándar de auditoría para telemetría de menores en videojuegos.**
Los plazos del paso 2 son un punto de partida razonable, **no** un umbral
normativo: lo fija el regulador aplicable o el asesor legal del cliente. **Decirlo
por escrito en la propuesta** es lo que separa esta receta de una promesa de
cumplimiento que nadie puede sostener — y es lo que hace que el equipo legal del
cliente pase de bloqueante a patrocinador.

**Esfuerzo:** 1-2 semanas sobre un plano de datos que ya existe (Receta 41);
3-4 semanas si hay que migrarlo primero.

---

## 🆕 Receta 39: **Equivalencia voz ↔ texto como un solo componente** — la pieza que cumple el CVAA, habilita la accesibilidad y resuelve la moderación de voz

**El problema que resuelve de verdad:** tres necesidades que todo estudio trata
como tres proyectos distintos —accesibilidad del chat, cumplimiento del CVAA y
moderación del canal de voz— **se satisfacen con el mismo componente**. Y la
tercera no tiene oferta open source: medida este pass, la moderación de voz
arroja **1 candidato de 0 ★**. Transcribir convierte un problema sin oferta en
uno que esta KB ya tiene resuelto desde el cycle 13.

**Disparador:** el juego tiene chat de voz, o chat de texto, y se distribuye en
EE. UU. (CVAA, vigente desde el 1-ene-2019) o en la UE (EAA, aplicable desde el
28-jun-2025, **ya litigado en Francia**).

### Cableado

```
  Canal de voz del juego
        │
        ├─► STT  ──► transcripción ──┬─► 1. SALIDA DE TEXTO del chat de voz   [CVAA]
        │                            │
        │                            ├─► 2. unitaryai/detoxify (Apache-2.0)   [moderación]
        │                            │      + guardrails-ai (Apache-2.0)
        │                            │
        │                            └─► 3. captions en pantalla              [EAA / EN 301 549]
        │
  Canal de texto del juego
        │
        └─► TTS  ──► audio ──────────► 4. SALIDA DE VOZ del chat de texto      [CVAA]
                                          │
                                          └─► AccessKit (Apache-2.0 OR MIT) en Godot ≥ 4.5
                                              o ethindp/prism (MPL-2.0) fuera de Godot
```

### Piezas, con licencia leída byte a byte

| Pieza | Repo | Licencia | Nota |
|---|---|---|---|
| Lector de pantalla (Godot ≥ 4.5) | [AccessKit/accesskit](https://github.com/AccessKit/accesskit) | **Apache-2.0 OR MIT** (9.723 B + 1.023 B) | **Ya viaja en el binario.** Elegir Apache-2.0 por la concesión expresa de patentes |
| Abstracción TTS / lector, fuera de Godot | [ethindp/prism](https://github.com/ethindp/prism) | **MPL-2.0** (15.504 B) | Copyleft **por archivo**: usable en juego propietario, obliga a publicar las modificaciones de los archivos MPL |
| Accesibilidad de UI en Unity | [mikrima/UnityAccessibilityPlugin](https://github.com/mikrima/UnityAccessibilityPlugin) | **Apache-2.0** (11.357 B ✅) | ⚠️ 3,5 años sin push: adoptar con los ojos abiertos o construir sobre la API oficial de Unity |
| Moderación de texto | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | **Apache-2.0** | Ya en esta KB. Corre local, sin API |
| Validadores de salida | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | **Apache-2.0** | Ya en esta KB |
| STT / TTS | *capa de voz del cycle 13* | ver `agents/top.md` | Las licencias de esa capa ya están verificadas y **particionadas por pesos**: el código permisivo no implica pesos permisivos |
| Captions direccionales — referencia de diseño | [jumpingmushroom/Earshot](https://github.com/jumpingmushroom/Earshot) | **MIT** (1.069 B) | Mod de Valheim: captions de sonidos **con flecha de dirección**. Es el patrón a copiar, no la dependencia a importar |

### Pasos

1. **Inventario ACS** — enumerar cada canal de comunicación (voz, texto, *party*,
   clan, emotes) y marcar cuál tiene equivalente en la otra modalidad. Dos semanas.
2. **Elegir el eje por engine, no por librería** — Godot ≥ 4.5 ya trae la
   primitiva; Unity obliga a decidir entre UAP estancado y la API oficial cuyo
   sample **no es open source** (Unity Companion License).
3. **Etiquetado semántico y exclusiones explícitas.** Sin esto la primitiva
   **lee de más**: hay un caso reportado de un `TextureRect` usado como cursor
   que el Narrador de Windows 11 leía en voz alta.
4. **Declarar la atribución de Chromium.** AccessKit incorpora porciones
   derivadas de Chromium bajo **BSD-3-Clause**: el aviso y el disclaimer deben
   reproducirse en la distribución binaria.
5. **Enchufar la transcripción a la moderación** antes de construir nada propio
   de moderación de voz.

### ⛔ Lo que esta receta NO promete

- **No cubre el EAA entero.** El alcance del EAA para videojuegos está en disputa
  (ver `intel/market.md`): el IGDA sostiene que los juegos en general no están
  cubiertos y que lo exigido es sobre todo el chat de texto junto al de voz —que
  es justamente lo que esta receta entrega—, mientras un proveedor sostiene que
  aplica todo EN 301 549. **Se entrega la intersección, y se dice.**
- **No usar v4.1.1 como requisito contractual** hasta verificar su cita en el DOUE.
- **No cubre exportación web de Godot**: comportamiento no medido, riesgo abierto.

---

## 🆕 Receta 40: **Gate de sucesión** — verificar la licencia del reemplazo ANTES de aceptar la migración de una dependencia archivada

**El problema que resuelve:** esta KB midió **dos** casos en los que el sucesor
de un repo archivado es **menos libre** que el original, y en ninguno el
mantenedor menciona la licencia al explicar el cambio:

| Original | Sucesor | Movimiento |
|---|---|---|
| [m1maker/SRAL](https://github.com/m1maker/SRAL) — **MIT**, archivado 2026-08-05 | [ethindp/prism](https://github.com/ethindp/prism) — **MPL-2.0** | permisiva → copyleft **por archivo** |
| `Piper` — **MIT**, archivado *(cycle 13)* | sucesor — **GPL-3.0** | permisiva → copyleft **fuerte** |

El riesgo es de **secuencia**: la migración se decide por razones técnicas (el
repo está muerto, hay que salir), el reemplazo lo nombra el propio README del
muerto, y **la licencia se descubre después de que el código ya está integrado**.

### El gate, cinco comprobaciones mecánicas

```bash
# 1. ¿El repo actual está archivado o muerto?
gh api -X GET search/repositories -f q="repo:$SLUG" \
  --jq '.items[] | "archived=\(.archived) pushed=\(.pushed_at)"'

# 2. ¿A quién remite? (el README del archivado nombra al sucesor)
curl -s "https://raw.githubusercontent.com/$SLUG/main/README.md" | head -40

# 3. Licencia del SUCESOR, leída byte a byte — NO el badge
curl -s "https://raw.githubusercontent.com/$NEW_SLUG/main/LICENSE" | head -5
curl -s -o /tmp/l -w '%{size_download}\n' \
     "https://raw.githubusercontent.com/$NEW_SLUG/main/LICENSE"

# 4. ¿Es Markdown? Entonces el checksum de bytes NO aplica (defecto 6º)
#    .md o primera línea con '#' ⇒ leer el encabezado, no comparar bytes

# 5. ¿El grant del sucesor es compatible con el tipo de entregable?
#    (reusa el eje de la Receta 32: librería interna ≠ binario embarcado)
```

### Criterio de decisión

| Sucesor | Veredicto | Acción |
|---|---|---|
| Permisiva (MIT / Apache-2.0 / BSD) | 🟢 Migrar | Registrar la atribución si aplica |
| **MPL-2.0** | 🟡 Migrar **declarando** | Usable en producto propietario; obliga a publicar las modificaciones de los **archivos MPL**. Ponerlo en la propuesta, no en la integración |
| **GPL-2.0 / GPL-3.0 / AGPL** | 🔴 No embarcar | Sólo herramienta interna. Si el original archivado era permisivo, **evaluar hacer fork del archivado** antes que migrar |
| Sin archivo de licencia | ⛔ No migrar | Un sucesor sin grant es peor que un original muerto con grant |

> **La pregunta que hay que hacerse y casi nadie hace:** si el original es
> permisivo y está archivado pero **funciona**, un fork mantenido puede costar
> menos que la obligación que impone el sucesor. **Archivado no es lo mismo que
> inservible** — esta KB ya lo midió con ViZDoom en el cycle 11.

## 🆕 Receta 46: **Auditoría de licencias por árbol completo (canal 6)** — la que reemplaza a las Recetas 10, 14, 17 y 20 en el paso de enumeración

**Qué resuelve.** Las Recetas 10/14/17/20 enumeran grants **probando rutas**. Una
sonda no distingue *"no existe"* de *"no se me ocurrió"*: aplicada a
`SkyworkAI/Matrix-Game` encontró **7** archivos de licencia y declaró que no podía
saber si había más. **Hay 28**, y el nº 28 es `CC BY-NC 4.0`. Esta receta hace el
paso de enumeración **completo y mecánico**.

**Cuándo se corre.** Antes de poner cualquier repo en una propuesta, y **de nuevo**
antes del primer entregable (un `third_party/` nuevo entra con un `git pull`).

### Implementación

```bash
#!/bin/bash
# canal 6 — enumeración completa de grants. Uso: ./c6.sh owner/repo
slug="$1"; d="/tmp/c6/$(echo "$slug" | tr '/' '_')"
rm -rf "$d"

# 1. clon BLOBLESS: baja el árbol, cero contenido de archivos.
#    Matrix-Game = 2.765 archivos listados sin descargar el repo.
git clone --filter=blob:none --no-checkout --depth 1 \
    "https://github.com/$slug" "$d" || { echo "NO CLONE: $slug"; exit 1; }
cd "$d" || exit 1

# 2. enumerar. El filtro va sobre el BASENAME COMPLETO con `contains`:
#    un ancla inicial (^licen...) pierde MG4CF-LICENSE, TAEHV-LICENSE,
#    SAL-LICENSE.txt, mediamtx-reader.LICENSE -> 23 en vez de 28. (T68)
git ls-tree -r --name-only HEAD \
  | grep -iE '[^/]*(licen[cs]e|copying|notice|legal)[^/]*$' \
  | grep -viE '\.(py|js|ts|go|cs|h|cpp|rs|java|meta|png|jpg)$' \
  | while read -r p; do
      bytes=$(git cat-file -p "HEAD:$p" | wc -c)
      lines=$(git cat-file -p "HEAD:$p" | wc -l)
      inc=$(git cat-file -p "HEAD:$p" | grep -m1 -vE '^\s*$' | cut -c1-70)
      printf '%-8s %-6s %-70s %s\n' "$bytes" "$lines" "$p" "$inc"
    done
```

### Triage del resultado — **en este orden**, que es el inverso del habitual (T69)

| # | Dónde mirar | Por qué primero |
|---|---|---|
| 1 | `third_party/` · `external/` · `vendor/` | Es donde está el 95% del volumen **y el 100% de las sorpresas** |
| 2 | `eval/` · `benchmark/` · `test*/` · `*Score/` | 🔴 **Donde vivía el único `NonCommercial` de 41 repos.** El benchmark no es el producto, pero se entrega igual |
| 3 | `assets/` · `weights/` · `models/` · `demo/` | Grants por **tipo de medio** (`limboai`: código MIT, logo CC BY 4.0) |
| 4 | Subdirectorios de producto (`Matrix-Game-4/`, `com.unity.*/`) | Grant partido por versión o por paquete |
| 5 | La raíz | **Último.** Es el único que el equipo legal ya miró |

### Clasificar cada archivo encontrado

```bash
# ¿NO COMERCIAL? -> exclusión dura, no hay mitigación
grep -ci 'noncommercial\|non-commercial' "$f"

# ¿copyleft fuerte? -> GPL/AGPL. Mirar si está en el build o sólo en bench/
grep -m1 -i 'GNU GENERAL PUBLIC\|AFFERO' "$f"

# ¿Apache-2.0 íntegro? NO por bytes (son >=4 válidos: 9723/10197/11335/11557).
# Por LÍNEAS + el literal de cierre: (T70)
wc -l < "$f"                                   # 201 con apéndice, ~176 sin
grep -c 'END OF TERMS AND CONDITIONS' "$f"     # debe ser 1

# ¿adulterado? -> cláusula añadida sobre un texto estándar
grep -inE 'shall not be used|trademark of|notwithstanding the foregoing|amend' "$f"
```

### Salida para el cliente

Una tabla de **5 columnas** que **separa el producto del andamio**, porque esa
separación es la que cambia el precio. 🔴 **Corregido en el cycle 19:** el cycle 18
dejó acá el **encabezado sin filas** —el defecto exacto que la regla de la casa
prohíbe, porque un encabezado suelto se compila como entidad— y además decía *"3
columnas"* sobre una tabla de 5. Va como **plantilla en bloque de código**, que es
lo que es, y no como tabla vacía:

```
| Componente | Ruta | Grant | ¿Se embarca? | ¿Bloquea? |
|---|---|---|---|---|
| <nombre>   | <ruta en el árbol> | <SPDX + bytes> | sí/no | sí/no |
```

**Ejemplo real, Matrix-Game (medido 2026-11-22):** 28 archivos → 24 permisivos
embarcables, 3 textos legacy de Eigen que no aplican al uso, **1 `CC BY-NC 4.0`
que no se embarca pero sí se ejecuta** ⇒ la propuesta sale, con una línea de
alcance explícita. Ver Receta 47.

### Lo que esta receta **no** hace

- **No ve la licencia de los pesos.** `huggingface.co` no resuelve en este entorno
  (código 000) y los pesos no están en el árbol de git. En un world model eso es
  **la mitad del entregable sin verificar** — declararlo en la propuesta.
- **No ve el futuro ni el pasado del archivo**: eso es el canal 5
  (`git log --follow -- LICENSE`, Receta 44).
- **No ve dependencias no vendorizadas** (`requirements.txt`, `package.json`,
  `go.mod`): ésas son las Recetas 14 y 17.

---

## 🆕 Receta 47: **Contratar un world model separando el modelo del banco de pruebas**

**Qué resuelve.** El hallazgo del cycle 18: en `SkyworkAI/Matrix-Game` el **modelo**
es MIT/Apache-2.0 y el **benchmark con el que el modelo se valida**
(`GameWorldScore`) contiene un componente `CC BY-NC 4.0`. *Entregar el modelo* y
*reportar la métrica publicada del modelo* son **dos decisiones de licencia
distintas**, y hasta este pass esta KB las trataba como una sola.

**El error que evita:** un PoC pago que entrega un prototipo de world model **y en
el informe final reporta GameWorldScore** ha ejecutado un componente no comercial
para producir un entregable comercial. Es barato de evitar antes y caro de
descubrir en la revisión legal del cliente.

### El mapa, medido

| Capa | Rutas | Grant | ¿Comercial? |
|---|---|---|---|
| 🟢 **Modelo** | `LICENSE` (MIT, 1.118) · `Matrix-Game-1/3/4/LICENSE` (Apache-2.0) · `licenses/MG4CF-LICENSE` · `licenses/TAEHV-LICENSE` · `mediamtx-reader.LICENSE` | MIT + Apache-2.0 | ✅ **sí** |
| 🟢 **Runtime del juego** | `Matrix-Game-4/game/third_party/{JoltPhysics,DirectXMath,stb,recastnavigation}` | MIT ×3 · zlib · dual PD/MIT | ✅ **sí**, con avisos de atribución |
| ⛔ **Benchmark** | `Matrix-Game-1/GameWorldScore/GameWorld/third_party/amt/` | **CC BY-NC 4.0** (18.208 B) | ❌ **no** |
| 🟡 Benchmark (resto) | `DROID-SLAM` · `RAFT` · `lietorch` (BSD-3) · `tartanair_tools` (CMU) · Eigen (MPL-2.0; textos GPL-3.0/LGPL-2.1/GPL-2.0 legacy) | permisivo + copyleft débil por archivo | 🟡 sí, con cuidado |
| ❓ **Pesos** | Hugging Face | **sin verificar** (host no resuelve) | ❓ **declarar como riesgo abierto** |

### Las tres salidas, por orden de costo

1. **Extirpar `amt` y no reportar la métrica.** Se entrega el modelo; la validación
   se hace con métricas propias (FVD/PSNR/LPIPS sobre un set del cliente). **Costo:
   días.** Es la opción por defecto.
2. **Reimplementar la métrica** sin el componente NC, si el cliente exige
   comparabilidad con el paper. **Costo: semanas**, y el número **no** es citable
   como "GameWorldScore".
3. **Correr GameWorldScore tal cual**, sólo en investigación interna no facturada y
   sin que el resultado entre en ningún entregable. **Frágil**: depende de una
   frontera que nadie audita en el momento. No recomendada en engagement pago.

### Cláusula de alcance para la propuesta

> *El modelo base se entrega bajo MIT/Apache-2.0. La validación se realiza con
> métricas propias acordadas con el Cliente; **no** se ejecuta ni se reporta el
> benchmark publicado por el proveedor del modelo, que incorpora componentes de
> terceros con licencia no comercial. **La licencia de los pesos preentrenados no
> ha podido verificarse y se trata como riesgo abierto**: si el Cliente requiere
> certeza, se sustituyen por pesos entrenados sobre datos del Cliente.*

### Generalización — **aplicar a todo world model, no sólo a éste**

La tendencia 34 dice que lo no comercial vive en la periferia del entregable. Antes
de proponer cualquier modelo, correr la **Receta 46** sobre su repo y responder
tres preguntas, **separadas**:

1. ¿Puedo **embarcar** el modelo? → grant de las rutas de producto.
2. ¿Puedo **ejecutar** su evaluación? → grant de `eval/`, `benchmark/`, `*Score/`.
3. ¿Puedo **usar los pesos**? → grant del host de pesos. **Hoy esta KB no puede
   contestar la nº 3 para ningún modelo**, y es la más cara de las tres.

---

## 🆕 Receta 36: **Auditoría de CLAUSURA de licencias** — el gate que ningún gate anterior de esta KB detecta

**Caso de uso**: cualquier pipeline que instale modelos generativos. Es el gate
que hay que correr **antes** de los otros cinco de esta página, porque los cinco
operan dentro del repo y esta clase de restricción **no está dentro del repo**.

**El caso que la motiva, con números**: `microsoft/TRELLIS` (14.370 ★) y
`microsoft/TRELLIS.2` (13.144 ★) pasan **los tres canales** de esta KB —SPDX
`MIT`, `LICENSE` MIT estándar byte a byte, enumeración limpia— y **no son
usables comercialmente tal como se envían**. El dato está en prosa, en la
sección `## ⚖️ License` del `README.md`.

### El procedimiento, 4 pasos y ~1 minuto por repo

```bash
SLUG=microsoft/TRELLIS

# 1. Los tres canales de siempre (siguen siendo obligatorios)
gh api -X GET search/repositories -f q="repo:$SLUG" \
  --jq '.items[] | "\(.stargazers_count)★ \(.license.spdx_id) arch=\(.archived) \(.pushed_at)"'
curl -s "https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE" | wc -c
gh api -X GET search/code -f q="repo:$SLUG filename:LICENSE" --jq '.items[].path'

# 2. 🆕 CANAL 4 — la clausura declarada en prosa
curl -s "https://raw.githubusercontent.com/$SLUG/HEAD/README.md" | grep -n -i "licen" 

# 3. Por cada dependencia que el paso 2 nombre, repetir 1 y 2 sobre ELLA
#    (no sobre el repo original)

# 4. 🆕 Verificar DÓNDE entra: top-level vs lazy decide si se puede evitar
curl -s "https://raw.githubusercontent.com/$SLUG/HEAD/<modulo>.py" | grep -n "^import\|^from\|    from"
```

### Lo que devolvió aplicado a los dos repos de este pass

| Paso | TRELLIS | TRELLIS.2 |
|---|---|---|
| 1. tres canales | ✅ limpio | ✅ limpio (+ `assets/hdri/license.txt` = **CC0**) |
| 2. canal 4 | *"submodules may have different licenses"* → `diffoctreerast` | *"certain dependencies operate under separate license terms"* → `nvdiffrast`, `nvdiffrec` |
| 3. resolución | **Gaussian-Splatting License** (Inria+MPII): *"CANNOT USE, EXPLOIT OR DISTRIBUTE … FOR COMMERCIAL PURPOSES"* | **NVIDIA Source Code License**: *"only may be used … non-commercially"* |
| 4. dónde entra | `mesh_renderer.py:2` **top-level**; `gaussian_render.py:58` **lazy**; `octree_renderer.py` módulo | idem |

### El veredicto operativo, que es lo que hace útil al paso 4

🟢 **Se puede usar la generación.** El README dice *"TRELLIS **models** and the
majority of the code are licensed under the MIT License"* ⇒ **los pesos son
MIT**. `setup.sh` expone `--nvdiffrast`, `--diffoctreerast`, `--kaolin` como
**flags opcionales** (no se instalan por defecto) y `trellis/renderers/__init__.py`
importa con `importlib` dentro de `__getattr__` ⇒ **nada del subárbol de
renderers se carga hasta que se nombra un renderer.**

⛔ **No se puede enviar la visualización.** Los **tres** renderers del repo
importan un paquete no comercial. No hay un cuarto.

🟢 **El sustituto de extracción de malla está medido**: `nv-tlabs/FlexiCubes`,
**Apache-2.0** (`LICENSE.txt`, 11.357 B).

### Gate de CI (copiar a toda la familia de KBs)

```bash
# falla el build si un README de dependencia nombra una licencia que no está
# en la allowlist, o si aparece una frase de prohibición comercial
for slug in $(cat pipeline-repos.txt); do
  curl -s "https://raw.githubusercontent.com/$slug/HEAD/README.md" \
  | grep -i -E "non-commercial|not for commercial|research (purposes )?only|separate license|different licenses" \
  && { echo "REVISAR CLAUSURA: $slug"; exit 1; }
done
```

> **La regla, en una línea: un proyecto no es más libre que la dependencia menos
> libre que te manda a instalar — y esa dependencia casi nunca está en un
> archivo de licencia.**

---

## 🆕 Receta 37: **Fábrica de assets 100% permisiva, con procedencia por artefacto**

**Caso de uso**: estudio que quiere generar mallas, texturas, rigs y audio con
AI y **vender el resultado**, en cualquier región, sin un abogado por asset.

**El criterio de selección es la licencia, no la calidad**, porque en esta capa
la calidad converge rápido y el grant no. Las cuatro piezas, todas verificadas
byte a byte en el cycle 14:

| Etapa | Repo | ★ | Licencia (byte-read) | Por qué ésta y no la grande |
|---|---|---|---|---|
| **Pipeline local completo** | [Bingeljell/image-to-3dlab](https://github.com/Bingeljell/image-to-3dlab) *(AssetFurnace)* | 1.244 | **Apache-2.0** (11.358 B) + `NOTICE` (1.162 B) | ⚠️ ojo al slug: el proyecto se llama *AssetFurnace* y el repo **no**. `matteodante/AssetFurnace` **no existe** (422 + 404) |
| **Orquestación → engine** | [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | 1.344 | **Apache-2.0** (11.338 B) | única con salida ya resuelta a **UE5, Unity, Godot 4, Blender, three.js** |
| **SFX** | [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | 4.358 | **Apache-2.0** (11.375 B) — **y el README extiende el grant a los pesos**: *"Models in MOSS-TTS Family are licensed under the Apache License 2.0"* | ⛔ `audiocraft` (23.943 ★) y ⛔ `YuE` (13.656 ★) tienen **pesos CC BY-NC 4.0** |
| **Música** | [ace-step/ACE-Step](https://github.com/ace-step/ACE-Step) | 5.095 | **Apache-2.0** | idem |
| **Extracción de malla** | [nv-tlabs/FlexiCubes](https://github.com/nv-tlabs/FlexiCubes) | 871 | **Apache-2.0** (11.357 B) | sustituye el camino de render no comercial de TRELLIS |
| **Interfaz de agente** | [HamSanders/soundbox](https://github.com/HamSanders/soundbox) | 239 | **MIT + addendum de pesos** (1.713 B) | **21 herramientas MCP** para Claude Code / Cursor; **no redistribuye pesos**: los baja con la cuenta HF del operador |

### ⚠️ Las dos piezas que NO se pueden cerrar hoy, dicho explícitamente

- **Auto-rigging.** [UniRig](https://github.com/VAST-AI-Research/UniRig) (2.189 ★)
  es MIT en la raíz y lleva **GPL-3.0** en `src/model/michelangelo/` (35.148 B),
  importado **sin condición** por `src/model/parse_encoder.py`, que construye
  los encoders de sus dos modelos. [MDM](https://github.com/GuyTevet/motion-diffusion-model)
  (4.154 ★) es MIT pero exige los body models **SMPL**, bajados de un Google
  Drive **sin autenticación** en lugar del portal de MPI con aceptación de
  licencia.
  ⇒ **Acción**: usar el auto-rig de `image-to-3dlab` y **verificar en el pass
  siguiente qué usa internamente** — si usa UniRig, hereda la GPL-3.0.
- **Los checkpoints de Stability** (`stable-audio-tools`, MIT en el código) van
  por licencia aparte y **no se leyeron**. Gap declarado.

### El entregable que distingue esta receta: **procedencia por asset**

`image-to-3dlab` ya escribe *"la licencia de cada asset"* que produce. Eso se
extiende a un manifiesto por artefacto —modelo, versión de pesos, licencia de
esos pesos, prompt, grado de intervención humana— que sirve **tres veces**:

1. **China**: el etiquetado de contenido generado cae sobre el artefacto final.
2. **UE**: es el insumo del inventario del Art. 50.
3. **Due diligence**: es lo que pregunta un comprador o un publisher.

```json
{
  "asset": "props/barrel_01.glb",
  "generator": {"repo": "Bingeljell/image-to-3dlab", "license": "Apache-2.0"},
  "model": {"name": "<modelo>", "weights_license": "<leída, no inferida>"},
  "human_in_the_loop": "retopo + UV manual",
  "territory_restrictions": "ninguna"
}
```

---

## 🆕 Receta 38: **Elegir generador 3D por jurisdicción de publicación, no por benchmark**

**Caso de uso**: el cliente ya decidió generar assets con AI. La pregunta no es
cuál es mejor — es **cuál tiene grant donde el cliente vende**.

### La tabla de decisión, con la causa medida en cada ⛔

| Opción | Licenciante | NA | EMEA | APAC | LATAM | Causa del bloqueo (byte-read) |
|---|---|---|---|---|---|---|
| `TRELLIS` / `TRELLIS.2` — **generación** | Microsoft | ✅ | ✅ | ✅ | ✅ | MIT, pesos incluidos |
| …sus **renderers** | NVIDIA / Inria+MPII | ⛔ | ⛔ | ⛔ | ⛔ | *"non-commercially … research or evaluation purposes only"* / *"CANNOT USE … FOR COMMERCIAL PURPOSES"* |
| `Hunyuan3D-2.1` | Tencent | ✅ | ⛔ | ⛔ **sólo Corea** | ✅ | *"THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA"* (17.914 B) |
| `stable-fast-3d` | Stability AI | ⚠️ | ⚠️ | ⚠️ | ⚠️ | Stability Community License (11.727 B) + **22 meses sin push** |
| `image-to-3dlab`, `GameFactory-3A` | — | ✅ | ✅ | ✅ | ✅ | Apache-2.0, sin cláusula territorial |

### Las tres reglas que salen de la tabla

1. **El territorio es un eje de partición del grant** (regla nº14 del cycle 10),
   y es el único que **no se puede resolver leyendo el repo**: hay que saber
   dónde publica el cliente. Con `Hunyuan3D-2.1` son ya **4 repos de Tencent /
   2 líneas de producto / 0 contraejemplos** ⇒ **asumir exclusión territorial
   en cualquier release abierto de Tencent-Hunyuan** y verificar la primera
   línea del archivo antes de evaluar nada.
2. **EMEA pierde las dos rutas no-Apache a la vez**, y una de las dos la pierde
   por una licencia **de origen europeo** (Inria + MPII, en registro ante la
   APP). Para un engagement europeo, el stack Apache/MIT de la Receta 37 no es
   una preferencia: es el conjunto completo.
3. **LATAM es la única región sin bloqueo de ningún tipo en este cuadro.** No
   por mérito local —la medición de este pass encontró **un** repo
   hispanohablante de generación de assets, de **1 ★ y GPL-3.0**
   ([facundoAlmon/AssetCrisol](https://github.com/facundoAlmon/AssetCrisol))—
   sino porque ninguna de las cláusulas territoriales la nombra. Es un
   argumento **estructural y verificable**, no de coste.

### Checklist de kickoff (5 preguntas, antes de escribir código)

1. ¿En qué jurisdicciones publica el cliente? → descarta filas enteras.
2. ¿El entregable es el asset o la herramienta? → decide si el gate de la
   Receta 32 (tipo de entregable) también aplica.
3. ¿Se envía código de visualización? → si sí, **Receta 36 obligatoria**.
4. ¿Los pesos se redistribuyen o los baja el operador? → el patrón `soundbox`
   traslada la obligación por escrito.
5. ¿Hay manifiesto de procedencia por asset? → si no, se construye ahora, no
   cuando lo pida el publisher.

---

## 🆕 Receta 33: **El dato de edad como parámetro de runtime** — un solo campo, tres jurisdicciones que piden cosas incompatibles

**Problema.** La Receta 18 clasifica audiencia por **título** (PEGI/ESRB) para
decidir si aplica el Art. 50, y cruza con Connecticut PA 26-15, que usa la edad
del **usuario** para decidir la **cadencia** del recordatorio. Falta el tercer
régimen, que es el que hoy tiene más fuerza ejecutoria: **Texas SB 2420**,
vigente desde el 1-ene-2026 y **exigible desde el 4-jun-2026** (el Quinto
Circuito levantó la cautelar; la Corte Suprema dejó que Texas siga ejecutando).

Y los tres **no se apilan**: uno de ellos obliga a **borrar** lo que otro obliga
a **conservar**.

| Régimen | La edad decide… | Fuente del dato | Retención |
|---------|-----------------|-----------------|-----------|
| **EU — AI Act Art. 50** | **si** hay obligación de etiquetar | clasificación del **título** (PEGI) | no aplica (no es dato de usuario) |
| **Connecticut — PA 26-15** | **con qué frecuencia** recordar que es una AI (≥1/h menores, ≥1/3 h adultos) | el **usuario** | implica conocerla **durante la sesión** |
| **Texas — SB 2420** | **si** se permite descarga y compra in-app | la **tienda**, en 4 categorías (<13 · 13-15 · 16-17 · adulto) | 🔴 **obligación de BORRAR tras verificar** |

🔴 **El conflicto, en una línea: un build que persiste `user.age` para cumplir
Connecticut incumple el deber de borrado de Texas.**

### Implementación

**Paso 1 — no persistir la edad. Persistir dos derivados y un reloj.**

```
// ❌ MAL — viola el deber de borrado de TX y guarda más de lo necesario
player.age = 14;
player.birthdate = "2012-03-01";

// ✅ BIEN — se conserva lo mínimo derivado, se descarta la fuente
session.ageBand       = "13_15";   // categoría de SB 2420, no la edad
session.isMinor       = true;      // único booleano que usa la lógica de producto
session.reminderEvery = 3600;      // segundos — Connecticut como PARÁMETRO
// el dato de edad recibido de la tienda se descarta en el mismo flujo
```

La categoría de SB 2420 es **ya** una generalización: el régimen que exige
borrarla no exige borrar la decisión que se tomó con ella. Lo que no puede
quedar guardado es la **edad o la fecha de nacimiento**.

**Paso 2 — la cadencia es configuración, no constante de build.** Es el mismo
punto de la Receta 18 (paso 2) llevado a su consecuencia: `reminderEvery` y los
flags de gating viajan en configuración por jurisdicción, no compilados. Un
título que publica el mismo día en EU, Texas y Connecticut hace **un build** y
**tres configuraciones**.

**Paso 3 — poner la verificación delante del CANAL SOCIAL, no del producto.**
Es el diseño de referencia que ya validó la plataforma más grande del segmento:
Roblox exige verificación de edad **para acceder al chat**, globalmente, desde
enero de 2026 — el acceso al juego sigue abierto. Traducido a arquitectura:

```
juego           -> abierto
chat / voz      -> requiere ageBand verificada
NPC con LLM     -> requiere ageBand (decide persona, filtros y cadencia de aviso)
compras in-app  -> requiere ageBand + consentimiento parental (SB 2420)
```

**Paso 4 — reclamar el puerto seguro.** SB 2420 prevé **safe harbor** para quien
siga de buena fe estándares de industria ampliamente adoptados de verificación de
edad y consentimiento parental. ⇒ **el entregable incluye el documento que dice
qué estándar se siguió y desde cuándo**, no sólo el código. Es el mismo principio
de la Receta 18, paso 4: lo que protege al cliente es haber decidido con
fundamento en una fecha.

**Paso 5 — dimensionar dónde aplica.** Leyes de age assurance a nivel
tienda/dispositivo: **Texas, Utah, Louisiana, Alabama, California**. Sanción en
TX: **prácticas comerciales engañosas** bajo ley estatal.

**Esfuerzo:** 3-5 días si la edad ya entra al sistema; 2-3 semanas si hay que
abrir el flujo de la tienda. **Encaja con:** va **después** de la Receta 18 y
**antes** de la 13. **Reutiliza** el mismo parámetro que la 18 promovió a entrada.

---

## 🆕 Receta 34: **Capa de moderación de chat y NPC, 100% MIT/Apache** — la que hay que construir porque no existe para comprar

**Caso de uso**: juego con chat entre jugadores y/o NPCs conversacionales que
debe operar en NA y EU después de las fechas de la Receta 33, sin mandar la voz
ni el texto de menores a una API de terceros.

**Por qué se construye y no se integra, con la medición al lado:** la consulta
`toxicity detection chat moderation` ordenada por ★ devuelve, completa, repos de
**0 a 8 ★**. **No hay plataforma open source líder de moderación de chat de
juego.** Hay cuatro primitivas buenas, genéricas de LLM, y el trabajo es
ensamblarlas y agregarles lo específico de juego.

### Las piezas, con licencia leída byte a byte

| Pieza | Repo | ★ | Licencia | Rol en la cadena |
|-------|------|---|----------|------------------|
| Clasificador de toxicidad | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | 1.320 | **Apache-2.0** (11.357 B) | corre **local**, multilingüe, sin API. Primer filtro, barato. |
| Rieles conversacionales | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 7.544 | **Apache-2.0** (SPDX, 654 B) | define de qué habla el NPC y qué hace si lo sacan del riel |
| Validadores de salida | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | 7.635 | **Apache-2.0** (11.357 B) | esquema, PII, política propia sobre lo que devuelve el LLM |
| Guardrail de agente | [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) → **`LlamaFirewall/`** | 4.488 (repo) | 🔴 **MIT** (1.088 B) — **la raíz NO**, ver abajo | prompt injection y acciones inseguras cuando el NPC tiene herramientas |
| STT para moderar voz | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 26.929 | **MIT** (1.064 B) | servidor; o [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (55.409 ★, MIT) **en el cliente** si la voz del menor no debe salir del dispositivo |

🔴 **La trampa de licencia de esta receta, que cuesta el proyecto si se lee mal:**
`meta-llama/PurpleLlama` tiene en la **raíz** un `LICENSE` que es la **Llama 3.2
Community License (7.669 B) — no open source**. Enumerado, el repo tiene **14
archivos de licencia y 5 grants**: `LlamaFirewall/`, `CodeShield/`,
`CybersecurityBenchmarks/` y `SensitiveDocClassification/` son **MIT verbatim**,
y **todos los pesos** (`Llama-Guard*`, `Llama-Prompt-Guard-2*`) son Llama 2 / 3.2
/ 4 Community. ⇒ **se usa el framework MIT con un modelo propio o abierto; no se
usan los pesos de Meta.**

### Cableado

```
          jugador escribe                    jugador habla
                |                                  |
                |                      whisper.cpp (cliente, MIT)
                |                      o faster-whisper (servidor, MIT)
                v                                  v
        +---------------------------------------------------+
        | 1. detoxify (Apache-2.0) — local, ~ms, multilingüe |
        |    toxicidad > umbral  -> cortar aca, no gastar LLM|
        +---------------------------------------------------+
                |  pasa
                v
        +---------------------------------------------------+
        | 2. NeMo Guardrails (Apache-2.0) — rieles Colang    |
        |    tema fuera de alcance -> respuesta de desvio    |
        |    ageBand (Receta 33) -> elige el riel            |
        +---------------------------------------------------+
                |  pasa
                v
             LLM del NPC  (+ LlamaFirewall MIT si el NPC usa herramientas)
                |
                v
        +---------------------------------------------------+
        | 3. guardrails-ai (Apache-2.0) — valida la SALIDA   |
        |    PII, esquema, politica propia del titulo        |
        +---------------------------------------------------+
                |
                v
        texto final -> (Receta 35: voz y localizacion)
```

**Las dos reglas de diseño que hacen que esto sea barato:**

1. **El filtro barato va primero.** detoxify corre local en milisegundos; el LLM
   cuesta. Cortar en el paso 1 ahorra la llamada completa, y en un chat de juego
   la mayoría de lo que hay que cortar es obvio.
2. **`ageBand` de la Receta 33 selecciona el riel**, no se reimplementa acá. Un
   solo parámetro recorre las dos recetas.

### Lo que hay que construir encima (no viene con ninguna pieza)

- **Jerga y ofuscación de juego**: `l33t`, separadores, abreviaturas de partida.
  detoxify no las cubre: hay que normalizar antes de clasificar.
- **Contexto de partida**: *"te voy a matar"* en un shooter no es lo mismo que en
  el lobby. El riel necesita el estado del juego como entrada.
- **Multi-idioma con el perfil real del título**: para LATAM y APAC el inglés es
  minoría; detoxify es multilingüe pero hay que medir por idioma, no asumirlo.

**Esfuerzo:** 2-3 semanas para la cadena funcionando con telemetría; el trabajo
largo es el corpus de jerga por título y por idioma. **Encaja con:** **después**
de la Receta 33 (necesita `ageBand`), **antes** de la 35.

---

## 🆕 Receta 35: **Diálogo → voz → idioma, con la licencia decidida ANTES del motor**

**Caso de uso**: un título con NPCs conversacionales que hay que escribir, decir
en voz alta y entregar en varios idiomas — sin que una licencia aparezca a
mitad del sprint.

**Por qué esta receta existe:** en esta capa, **la elección de motor arrastra la
licencia**. No es una consideración legal posterior: es la primera decisión
técnica.

### Paso 1 — Autoría: el LLM no escribe al juego, escribe a un formato

```
LLM  ->  .ink / .yarn  ->  compilador  ->  runtime en el juego
```

Meter la salida del LLM en un formato de diálogo autorado **antes** del runtime
da tres cosas gratis: es **revisable por un narrative designer**, es
**diffeable en git**, y es **determinista en ejecución** — lo que a su vez
simplifica el registro del Art. 50, porque el contenido queda fijado en build y
no generado en vivo.

| Formato | Repo | ★ | Licencia | Cuándo |
|---------|------|---|----------|--------|
| **ink** | [inkle/ink](https://github.com/inkle/ink) | 5.029 | **MIT** (1.067 B) | narrativa ramificada con estado; compila a JSON ⇒ el LLM genera JSON válido directamente |
| **Yarn** | [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | 2.876 | **MIT** (1.138 B) | diálogo tipo guion con comandos al juego; más legible para escritores |

### Paso 2 — 🔴 El gate de motor: **con Yarn Spinner, el port decide tu licencia**

| Motor | Repo del port | ★ | Licencia | Veredicto |
|-------|---------------|---|----------|-----------|
| Unity | `YarnSpinner-Unity` | 854 | **MIT** | ✅ |
| Godot **C#** | `YarnSpinner-Godot` | 218 | **MIT** (en rama `master`) | ✅ |
| Rust / Bevy | `YarnSpinner-Rust` | 299 | **MIT** (dual con Apache) | ✅ |
| Godot **GDScript** | `YarnSpinner-Godot-GDScript` | 99 | 🔴 **YSPL 1.0** | ⚠️ condicionado |
| Unreal | `YarnSpinner-UnrealEngine` | 52 | 🔴 **YSPL 1.0** | ⚠️ condicionado |

**Qué permite y qué prohíbe la YSPL 1.0, para decidir sin abogado:**

- ✅ **Hacer y vender el juego del cliente: permitido.**
- ✅ **Globant como contratista: permitido y nombrado** — la licencia define
  `"Contractor"` incluyendo *contractor, freelancer, or porting service provider*.
- ⛔ **Construir un acelerador de diálogo reutilizable entre cuentas: prohibido.**
  Define `"Competing Product"` como toda herramienta cuyo propósito primario sea
  habilitar a terceros a crear diálogo ramificado o narrativa no lineal.
  **Excepción escrita:** herramienta **interna de una sola Legal Entity, no
  distribuida** ⇒ un tool interno de un estudio sí se puede.
- 🔴 **Prohíbe alimentar el código a sistemas de entrenamiento de AI.** Permite
  usar herramientas asistidas para construir el juego, pero exige esfuerzo
  razonable para que **no envíen el fuente a entrenamiento**.

> 🔴 **Regla operativa, y es la primera de esta KB sobre el tooling propio:** si
> el proyecto toca un árbol con YSPL, **la configuración de retención de los
> agentes de código es parte del alcance técnico**, y se verifica al inicio
> (settings del proveedor), no al cierre. Si el programa de AI-assisted
> development del cliente no permite desactivar retención, **se elige `ink` (MIT)
> o el port C# de Godot**, y la decisión se registra.

### Paso 3 — Voz, con la lista de descartes explícita

| Rol | Elección | Licencia | Por qué no el más grande |
|-----|----------|----------|--------------------------|
| STT en cliente | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (55.409 ★) | **MIT** | — |
| STT en servidor | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (26.929 ★) | **MIT** | — |
| **TTS** | [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) (15.633 ★) | **MIT** (1.068 B) | `fish-speech` (33.825 ★) **bloquea por facturación del CLIENTE**; `rhasspy/piper` MIT está **archivado**; `piper1-gpl` es **GPL-3.0**; `coqui-ai/TTS` lleva **27 meses sin commits**. |

🔴 **La cláusula de fish-speech que hay que saber de memoria**, porque define el
modelo de entrega y no sólo la licencia: la Fish Audio Community License 1.0
(13-oct-2026) permite uso comercial sólo con `Annual Revenue` < **US$ 500.000**,
y **si operás el software para un tercero como contratista o integrador, el
umbral se mide sobre ESE tercero**. Dos salidas escritas:

- ✅ **entregar sólo el output** (archivos de audio: doblaje, voiceover) **no**
  queda sujeto al umbral del cliente ⇒ **modelo de servicio de producción de voz**;
- ⛔ **entregar el software** a un estudio que factura > US$ 500k ⇒ **sin licencia**.

Y el carve-out útil: *"game or app characters"* está **explícitamente excluido**
de la definición de `Hosted Service` ⇒ para un juego el problema nunca es el
hosting; es la facturación.

### Paso 4 — Idioma, con el límite del binario como criterio

| Pieza | Repo | Licencia | Dónde vive |
|-------|------|----------|------------|
| Runtime de i18n | [i18next](https://github.com/i18next/i18next) (8.666 ★) | **MIT** | **dentro** del juego ⇒ tiene que ser permisiva |
| Plataforma de traducción | [Weblate](https://github.com/WeblateOrg/weblate) (6.178 ★) | **GPL-3.0** | **fuera**: servicio del equipo de loc ⇒ no contamina el entregable |
| Traducción en vivo / análisis | [LunaTranslator](https://github.com/HIllya51/LunaTranslator) (14.258 ★) | **GPL-3.0** | **fuera**: herramienta de escritorio del equipo |

> **📐 La pregunta correcta no es "¿qué licencia tiene?" sino "¿cruza el límite
> del binario que se le entrega al jugador?".** Una GPL del lado del equipo es
> gratis; la misma GPL linkeada en el build es un bloqueo. Es el criterio que
> salva Weblate y LunaTranslator, y el que hunde a `piper1-gpl`.

### El stack completo, 100% permisivo

```
ink (MIT) o YarnSpinner núcleo (MIT)
   + port MIT del motor  [Unity | Godot C# | Rust]     <- Paso 2
   + whisper.cpp / faster-whisper (MIT)                <- STT
   + F5-TTS (MIT)                                      <- TTS
   + detoxify + NeMo Guardrails + guardrails-ai (Apache-2.0)  <- Receta 34
   + LlamaFirewall (MIT, subcarpeta)                   <- Receta 34
   + i18next (MIT) en runtime, Weblate (GPL, aparte)   <- Paso 4
   + ageBand como parámetro                            <- Receta 33
```

**Cero licencias condicionadas, cero copyleft cruzando el límite del binario,
cero pesos bajo licencia bespoke.** Todas las filas leídas byte a byte en este
pass.

**Esfuerzo:** 1 día el gate de licencia (pasos 1-2 y 4), que es lo que evita el
rediseño; 3-4 semanas el pipeline completo. **Encaja con:** **después** de la 33
y la 34.

---

## 🆕 Receta 29: **NPC conversacional sin topología de datos** — SLM on-device que apaga la obligación en vez de documentarla

**El problema que resuelve.** Las Recetas 7 y 13 enseñan a *cumplir*: marcar el
contenido (Art. 50(2) UE) y recordar al jugador que habla con una AI por reloj
de sesión (NA). Las dos asumen el patrón *"el NPC llama a un LLM hosteado"*. El
cycle 10 midió que la obligación que más duele en NA no es de transparencia sino
de **topología de datos** — a dónde va la conversación del jugador. **Esta receta
elimina el hecho en vez de controlarlo: si nada sale del equipo, no hay ruta de
datos que auditar.**

**Piezas, todas verificadas este pass:**

| Pieza | Repo / producto | Licencia (medida) | Rol |
|---|---|---|---|
| SLM on-device | [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) (27.758 ★) | 🟡 **badge `NONE`, enumeración = 0** → Apache-2.0 **declarado en `README.md` §*License Agreement*** | El modelo que corre en la GPU del jugador. **NVIDIA publicó soporte de Qwen3-8B en ACE para despliegue on-device** |
| Runtime de NPC | NVIDIA **ACE** (+ línea Nemotron: 3 Nano 4B; 3.5 Bolt E4B sobre RTX Spark) | Apache-2.0 en el SDK abierto — ⚠️ ver `agents/top.md`, los grants de ACE están partidos por componente | ASR + decisión + TTS + animación |
| Engine | Godot (MIT) / Unreal / Unity | ver tabla de engines | Host |
| Memoria de NPC | SQLite local / `beehave` (MIT, 3.330 ★) | MIT | Estado persistente **sin servidor** |
| Marcado | `contentauth/c2pa-rs` (MIT **o** Apache-2.0) | permisiva | Sólo para el contenido que **se embarca**, no para lo efímero en runtime (ver Receta 27) |

**Cableado:**

```
Jugador ──voz/texto──> [ ASR local (ACE) ]
                              │
                              v
                  [ SLM 4–8B on-device  ]  ← Qwen3-8B o Nemotron Nano
                   (contexto + persona)      ningún byte sale del equipo
                              │
                              v
          [ memoria local SQLite ] ──> [ árbol de comportamiento (beehave) ]
                              │
                              v
                      [ TTS local (ACE) ] ──> animación facial
```

**Qué verificar antes de prometerlo (y esto es la mitad de la receta):**

1. ⚠️ **Leer la *model card* del tamaño exacto que se embarca.** Esta KB ya midió
   que **el grant se parte por variante de modelo**. 8B ≠ 235B ≠ los `-Instruct`.
   ⛔ **Este pass NO pudo leerlas: `huggingface.co` no resuelve en esta sesión**
   (dos sondas). Lo verificado es que el propietario declara Apache-2.0 en su
   propio README.
2. ⚠️ **Diseñar las DOS rutas.** Un jugador con GPU vieja cae a ruta hosteada —
   y para ese segmento **la obligación de topología de datos vuelve entera**. El
   *fallback* no es un detalle de performance: es el 50% del análisis legal.
3. ⚠️ **Dependencia de hardware:** la ruta ACE es NVIDIA. Para consola o móvil,
   esta receta no aplica tal cual.
4. 🟢 **Lo que sí sigue aplicando:** el Art. 50(2) europeo **no** desaparece por
   correr local — la obligación de *informar que se habla con una AI* es de
   transparencia, no de datos. On-device apaga la obligación **de NA**, no la
   **de la UE**. Decir lo contrario en una sala es un error caro.

**Para quién se vende:** cliente con jugadores en EE.UU. + NPC conversacional en
el roadmap. Es la mitigación **más barata** del catálogo, porque no es un control
que haya que operar: es la ausencia del hecho que dispara el control.

---

## 🆕 Receta 30: **Triage de licencia cuando la enumeración devuelve CERO** — el árbol de decisión que faltaba

**Por qué existe.** La Receta 17 enseñó a enumerar en vez de sondear. Este pass
encontró que **la enumeración tiene un resultado ambiguo que la receta no
cubría**: `total_count = 0`. Tres repos lo devolvieron, y los tres veredictos
son distintos. Resolverlo mal, en cualquiera de las dos direcciones, es caro.

**El árbol, con los tres casos medidos:**

```
gh api -X GET search/code -f q='repo:<slug> filename:LICENSE' --jq '.total_count'
│
├─ > 0 ──> leer TODOS los archivos por raw (Receta 17). Ojo: el de la raíz
│          puede ser MÁS restrictivo que los vendorizados.
│          → LumioGames/LGUI: 8 archivos. Raíz PolyForm Shield (condicional),
│            adentro FairyGUI MIT ×3 + puerts BSD-3. LA SALIDA ESTABA ADENTRO.
│
└─ = 0 ──> ⚠️ NO escribir "sin licencia" todavía. Leer el README:
           curl -s https://raw.githubusercontent.com/<slug>/HEAD/README.md \
             | grep -n -i -A3 'license\|licence\|apache\|MIT'
           │
           ├─ el README DECLARA un grant ──> 🟢 el grant existe, alojado afuera.
           │   → QwenLM/Qwen3 (27.758 ★): README §"License Agreement" →
           │     Apache-2.0, archivos en Hugging Face.
           │     ⚠️ Anotar DÓNDE vive y verificarlo ahí antes de producción.
           │
           └─ el README NO dice nada ──> 🔴 sin grant = todos los derechos
               reservados. NO USAR.
               → Yuki001/game-dev-skills (123 ★): README 200 OK, 5.774 B,
                 cero menciones de licencia.
               → TaloDev/hosting (36 ★): el producto es MIT, ESTE repo no.
```

> 📐 **La regla, para copiar a toda la familia de KBs:** *enumeración = 0* es
> **ambiguo, no negativo**. Tiene tres desenlaces —grant alojado afuera / grant
> inexistente / repo auxiliar que nadie licenció— y **sólo el README los
> distingue**. Un falso negativo acá cuesta un fundacional de 27.758 ★; un falso
> positivo otorga lo que nadie otorgó.

**Control de la organización, y por qué es obligatorio.** El mismo pass midió
que **la licencia no se hereda de la organización** (regla del cycle 11, ahora
confirmada en un segundo caso): en `TaloDev`, **cuatro repos son MIT y el quinto
no tiene grant** — y el quinto es justamente el *self-hosting starter pack*.

```bash
# enumerar la ORGANIZACIÓN, no sólo el repo que te pasaron
gh api -X GET search/repositories -f q='user:<org>' -f per_page=30 \
  --jq '.items[]|.full_name+" ★"+(.stargazers_count|tostring)+" "+(.license.spdx_id//"NONE")'
# luego, para cada uno con NONE: el árbol de arriba
```

> 🔴 **El sesgo que esto corrige:** se enumera el repo **que te mandaron**, que
> casi siempre es el producto. El gate suele estar en el **repo auxiliar** —
> el runbook, el instalador, los fixtures — que nadie mira y nadie licenció.

---

## 🆕 Receta 31: **Stack indie 100% MIT con Talo** — y el repo que hay que dejar afuera

**Para quién.** Indie / mid-core que necesita cuentas, saves en la nube,
leaderboards, stats y analytics, quiere **self-hosting real** y no puede aceptar
Apache-2.0 ni un tier cerrado. Es el escalón por debajo de Nakama
(Apache-2.0, 13.763 ★), con menos superficie y **licencia más permisiva**.

| Pieza | Repo | Licencia (bytes, enumerada) | ★ |
|---|---|---|---|
| Servidor | [TaloDev/backend](https://github.com/TaloDev/backend) | 🟢 **MIT** (1.074) — 1 archivo | 105 |
| Cliente Godot | [TaloDev/godot](https://github.com/TaloDev/godot) | 🟢 **MIT** (1.074) — **4 archivos, 4 MIT**: `addons/talo` 1.074, `addons/gdUnit4` 1.069, `addons/GDQuest_GDScript_formatter` 1.072 | **251** |
| Cliente Unity | [TaloDev/unity](https://github.com/TaloDev/unity) | 🟢 **MIT** (1.074) — 2 archivos | 43 |
| Consola | [TaloDev/frontend](https://github.com/TaloDev/frontend) | 🟢 **MIT** (1.074) | 21 |
| ⛔ **Despliegue** | [TaloDev/hosting](https://github.com/TaloDev/hosting) | 🔴 **SIN GRANT — enumeración = 0** | 36 |
| Engine | Godot | 🟢 MIT | — |
| Orquestación (si hace falta escalar) | [agones-dev/agones](https://github.com/agones-dev/agones) | 🟢 Apache-2.0, **gobernanza CNCF desde mar-2026** | 7.1k |

**Cableado:**

```
Godot (MIT) ──addons/talo (MIT)──> TaloDev/backend (MIT, self-hosted)
                                           │
                        ┌──────────────────┼──────────────────┐
                        v                  v                  v
                 auth + players      leaderboards        event tracking
                 cloud saves         stats/live config   → export CSV
                                           │
                                   TaloDev/frontend (MIT): consola
```

> 🔴 **La instrucción operativa que esta receta existe para dar:**
> **NO copiar `TaloDev/hosting` al repo del cliente.** Es el *"self-hosting
> starter pack"* — exactamente lo que un equipo clonaría primero — y **no tiene
> ningún archivo de licencia** (cero por enumeración, no por sonda fallida).
> Desplegar `TaloDev/backend`, que **sí** es MIT, con IaC propia (Compose o
> Helm escritos por el equipo). El producto es MIT; **el runbook no está
> otorgado.**

**Corrección publicada respecto de lo que esta KB decía:** *"Talo: MIT completo,
sin tier cerrado"* es cierto **del producto** y **falso de la organización**. Y
el repo más estrellado de Talo **no es el backend: es el plugin de Godot**
(251 ★ vs 105 ★) — la puerta de entrada real, que esta KB no listaba.

**Cuándo NO usar Talo:** si hace falta matchmaking, realtime authoritative o
chat social a escala, el escalón correcto sigue siendo **Nakama** (Apache-2.0).
Talo cubre *metadata del jugador*, no *simulación multijugador*.

---

## 🆕 Receta 32: **Gate de "tipo de entregable"** — el eje de licencia que ningún gate anterior de esta KB detecta

**Por qué ninguna receta previa lo ve.** Los gates de las Recetas 15 (por
región) y 16 (packs de skills) preguntan *qué licencia tiene* y *a dónde va*.
**PolyForm Shield pregunta algo que ningún gate mira: QUÉ TIPO DE PRODUCTO estás
construyendo.** `LumioGames/LGUI` permite uso comercial dentro de *"tus propios
juegos, aplicaciones, sitios y productos"* y prohíbe que el resultado sea
*"un UI framework, UI toolkit, UI editor, UI asset pipeline **o game development
tool**"*.

> 🔴 **Por qué esto es específicamente peligroso para Globant:** el modelo de un
> estudio de servicios es **convertir el trabajo de cuenta en activo
> reutilizable**. Una licencia que permite lo primero y prohíbe lo segundo **se
> rompe en el momento exacto en que el proyecto sale bien** — cuando alguien
> propone empaquetar lo que funcionó y revenderlo. Y para entonces el código ya
> está adentro.

**Implementación — el campo nuevo es `deliverable_type`:**

```bash
# gate-deliverable.sh — corre en CI junto a los gates de las Recetas 15 y 16
# El repo declara qué ES, no sólo a dónde va.
#   DELIVERABLE_TYPE = client_game | internal_accelerator | product | tool

CONDITIONAL_LICENSES="PolyForm|Shield|Business Source|BUSL|Commons Clause|Elastic License"

hits=$(grep -rilE "$CONDITIONAL_LICENSES" --include='LICENSE*' --include='*.md' . || true)

if [ -n "$hits" ]; then
  case "$DELIVERABLE_TYPE" in
    client_game)
      echo "🟡 AVISO: licencia condicional presente. Permitida en un juego de cliente."
      echo "$hits"
      echo "   → registrar en el BOM del entregable: NO puede migrar a un acelerador."
      ;;
    internal_accelerator|product|tool)
      echo "🔴 BLOQUEO: licencia condicional en un entregable de tipo '$DELIVERABLE_TYPE'."
      echo "$hits"
      echo "   → PolyForm Shield nombra 'game development tool' como producto competidor."
      echo "   → Opción A: pedir licencia separada al titular."
      echo "   → Opción B: sustituir por el PADRE permisivo si está vendorizado (ver abajo)."
      exit 1
      ;;
  esac
fi
```

**Opción B, que es la que casi siempre resuelve — buscar el padre adentro:**

```bash
# enumerar TODOS los archivos de licencia del repo condicional
gh api -X GET search/code -f q='repo:<slug> filename:LICENSE' --jq '.items[].path'
# LumioGames/LGUI → 8 archivos. La raíz es PolyForm Shield.
# Adentro: FairyGUI MIT (1.086 / 1.092 / 1.099 B) y puerts BSD-3 (3.473 B).
```

| Si necesitás | Tomá | Licencia | Costo del cambio |
|---|---|---|---|
| UI de juego **dentro de un acelerador Globant** | [fairygui/FairyGUI-unity](https://github.com/fairygui/FairyGUI-unity) (2.978 ★) | 🟢 **MIT**, sin condiciones | ⚠️ ~9 meses sin push, y el **editor** ([fairygui/FairyGUI-Editor](https://github.com/fairygui/FairyGUI-Editor), 802 ★) **no tiene grant** |
| UI de juego **en un juego de cliente** | [LumioGames/LGUI](https://github.com/LumioGames/LGUI) (148 ★) | 🟡 PolyForm Shield — **permitido acá** | Mantenido (push 2026-11-19), pero queda marcado en el BOM |

> 📐 **Regla general: un grant condicional en la raíz no es un rechazo — es una
> instrucción para enumerar.** El componente permisivo que de verdad se necesita
> puede estar vendorizado adentro. El trade-off es casi siempre el mismo: **más
> libre, menos mantenido.**

---

## 🆕 Receta 27: **Memo de factibilidad del Art. 50(2) para contenido generado en runtime** — la salida que la Receta 7 no tenía

**Problema que resuelve:** la Receta 7 manda a marcar. La Receta 22 tria provider
vs deployer. Ninguna de las dos resuelve el caso **más caro y más común en un
juego con LLM**: ¿cómo se marca de forma legible por máquina **cada línea de
diálogo que un NPC genera en tiempo real y que nadie graba**?

🔵 **La base (secundaria — ver `intel/market.md` cycle 11):** las guías finales
del Art. 50 (adoptadas **5-nov-2026**, `C(2026) 7702 final`) **amplían las
excepciones** al marcado del 50(2). El contenido **efímero generado en tiempo
real** —**videojuegos y VR citados explícitamente**— queda exento **sólo si se
cumplen las dos condiciones**:

| Condición | Quién la demuestra | Forma del entregable |
|---|---|---|
| (a) El marcado **no es técnicamente factible** | **El cliente**, por escrito | **Este memo** |
| (b) El usuario es informado del origen AI **a nivel de experiencia o de sesión** | El cliente, en producto | **Cambio de UI/UX**, no de pipeline |

⚠️ **Es una excepción condicionada: si falla (a) o falla (b), no hay excepción.**
Y (b) **no es gratis** — el aviso al jugador no es lo que se ahorra, es lo que se
paga a cambio del marcado.

### Implementación

**Paso 1 — Separar el catálogo en dos pilas** (una consulta al equipo técnico):

| Pila | Definición operativa | Ruta |
|---|---|---|
| **Pipeline** | El contenido AI **se genera antes del build y se embarca** (arte, voces, textos, variantes) | **Receta 7** (marcado), con el recorte del paso 2 |
| **Runtime efímero** | Se genera **durante la sesión**, **no se persiste** y no se redistribuye | **Esta receta** |

🔴 **El caso borde que decide el proyecto:** si el juego **guarda** lo generado
(log de chat, screenshot compartible, clip, UGC exportable), **deja de ser
efímero** y vuelve a la pila de pipeline. **La pregunta es "¿sale del proceso?",
no "¿se generó en vivo?".**

**Paso 2 — Recortar la pila de pipeline con la excepción de circuito cerrado.**
🔵 Las salidas de **flujos de producción en circuito cerrado** (cine, animación,
**juegos**, publicidad) **no se marcan en etapas intermedias**: sólo **la salida
final** debe ir marcada y ser detectable. ⇒ los *concepts*, las variantes
descartadas y los pasos intermedios **salen del inventario**. En un pipeline de
assets real eso es la mayor parte de los artefactos.

**Paso 3 — Redactar el memo de infactibilidad.** Estructura mínima, una página
por sistema:

```
1. Sistema y salida      NPC conversacional X; texto generado por LLM, por turno
2. Volumen y vida útil   ~N turnos/sesión; no persistido; no exportable
3. Técnicas evaluadas    watermark de texto | metadata C2PA | marca en render
4. Por qué no son factibles
   "dentro de la arquitectura técnica y el entorno operativo específicos"
   (definición de las guías)
5. Evidencia externa     las guías NO resuelven la limitación de las
                         soluciones robustas de marcado, EN PARTICULAR DE TEXTO
6. Medida compensatoria  disclosure de sesión: dónde, con qué texto, desde
                         qué build
7. Fecha, responsable, y revisión al cambiar el motor de generación
```

🟢 **El punto 5 es el que hace que el memo no sea alegato de parte:** la
limitación del marcado de texto está reconocida en el comentario legal sobre las
propias guías, no la alega el proveedor.

⚠️ **Lo que NO puede decir el memo:** *"es caro"*, *"no hay tiempo"* o *"nadie lo
hace"*. La prueba es de **factibilidad técnica dentro de la arquitectura
específica**, no de conveniencia. Un memo con argumentos de costo **debilita** el
caso en vez de sostenerlo.

**Paso 4 — Implementar el disclosure de sesión (condición (b)).** Es trabajo de
producto, no de pipeline, y **es la parte que no se puede saltear**:

| Dónde | Qué |
|---|---|
| Primera sesión / pantalla de inicio | Aviso de que el título usa AI generativa en contenido en vivo |
| Entrada al modo/zona con generación | Aviso de experiencia, persistente y no modal |
| Ajustes | Dónde se explica qué sistema genera qué |

🔗 **Encaja con lo que la KB ya tiene:** la clasificación por edad de la
**Receta 18** decide si además hay deberes reforzados; la **Receta 22** decide si
el cliente es provider (único que mira el reloj del 2-dic) o deployer; la
**Receta 13** cubre la obligación de runtime del Art. 50(1), que **esta receta no
reemplaza**.

**Tiempo estimado:** **2–3 días** por título ya inventariado (1 día de
clasificación de pilas, 1–2 de memo y texto de disclosure). Comparado con las
**3–5 semanas** de un sprint de marcado completo, **y con la ventaja de que
termina en una decisión defendible en vez de en un marcado parcial**.

🔵 **Advertencia que va en el entregable, no en la nota al pie:** toda la base
legal de esta receta es **secundaria**. WebFetch no resuelve
`digital-strategy.ec.europa.eu` desde esta sesión. **Antes de firmar, leer
`C(2026) 7702 final` y el Code of Practice (final 10-jun-2026) directamente.**

---

## 🆕 Receta 28: **Elegir servidor de juego sin heredar un cadáver** — framework vs backend terminado

**Problema que resuelve:** el cliente pide *"backend multijugador con AI"*, el
equipo busca por estrellas, y los dos primeros resultados de la categoría
(`NetEase/pomelo`, 11.855 ★ y `SerpentAI`, 6.987 ★) **están archivados**.
La KB tenía la capa de *backends terminados* y **no** la de *frameworks*.

**Paso 1 — Decidir la clase antes del repo** (es la pregunta que ordena todo):

| Si el cliente... | Clase | Opción | Licencia verificada |
|---|---|---|---|
| Quiere features ya hechas (auth, leaderboards, chat, storage) + capa AI encima | **Backend terminado** | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) · [TaloDev/backend](https://github.com/TaloDev/backend) | Apache-2.0 (11.358) · MIT (1.074) |
| Tiene protocolo propio y necesita control de sharding | **Framework** | [cloudwu/skynet](https://github.com/cloudwu/skynet) (C+Lua) · [topfreegames/pitaya](https://github.com/topfreegames/pitaya) (Go, SDKs Unity/iOS/Android) | MIT (1.085) · MIT (1.067) |
| Es una casa **JVM** | **Framework** | [zfoo-project/zfoo](https://github.com/zfoo-project/zfoo) | Apache-2.0 (11.357) |
| Es web / Node / TypeScript | **Framework o backend** | [colyseus/colyseus](https://github.com/colyseus/colyseus) · [node-pinus/pinus](https://github.com/node-pinus/pinus) | MIT (1.075) · MIT (1.067) |
| Necesita escalar **instancias de partida** en Kubernetes | **Ortogonal — se suma** | [agones-dev/agones](https://github.com/agones-dev/agones) | Apache-2.0 |

**Paso 2 — Filtro de vigencia, antes que el de licencia.** Para cada candidato,
`gh api search/repositories -f q='repo:<slug>'` y mirar **`archived` y
`pushed_at`**, en ese orden. Un MIT impecable sobre un repo archivado es
**peor** que un Apache-2.0 vivo, porque el badge invita a confiar.

```bash
for s in cloudwu/skynet topfreegames/pitaya NetEase/pomelo; do
  gh api -X GET search/repositories -f q="repo:$s" \
    --jq '.items[]|"\(.full_name) arch=\(.archived) push=\(.pushed_at[0:10]) \(.license.spdx_id)"'
done
```

⛔ **Descartes que esta receta hace explícitos:**
[NetEase/pomelo](https://github.com/NetEase/pomelo) (**archivado 2023-08-10** —
su continuación viva es `pinus`) y
[clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB)
(**BSL 1.1**, tope de una instancia en producción — cycle 9).

**Paso 3 — Declarar el linaje antes de comparar.** 🔴
**pomelo (archivado) → nano → pitaya.** El `LICENSE` de pitaya dice
*"© 2018 TFG Co **and nano Authors**"*. **Poner nano y pitaya como dos
alternativas independientes en un cuadro comparativo es un error técnico**: son
tronco y rama. Y nano lleva **9 meses sin push** mientras pitaya commiteó hace
días.

**Paso 4 — Dónde entra la AI.** En las dos clases, la capa de agentes va en el
**borde de lógica de servidor**, no dentro del transporte: handlers/remotes en
pitaya o nano, servicios Lua en skynet, módulos Go/Lua/TS en Nakama. Ahí se
enchufan matchmaking con modelo propio ([open-match](https://github.com/googleforgames/open-match),
Apache-2.0), telemetría de comportamiento ([PostHog](https://github.com/PostHog/posthog)
— ⚠️ MIT Expat **con carve-out `ee/`**) y el NPC server-side de la **Receta 1**.

**Tiempo estimado:** **medio día** la selección documentada; el filtro de vigencia
del paso 2 son **minutos** y es el que evita el error caro.

---

## Patrón base

```
[Engine / Plataforma base (open source)]
          ↓
[Capa de integración AI (LLM / RL / ML)]
          ↓
[Agentes especializados de Gaming]
          ↓
[UI conversacional / API / juego en producción]
```

---

## Receta 1: NPC con LLM en Godot (recomendado — stack MIT/Apache)

**Caso de uso**: NPCs que hablan naturalmente, recuerdan al jugador, tienen personalidad persistente.

**Stack completo**:
```
Godot 4 (MIT)                          ← engine del juego
└── LimboAI (MIT)                       ← behavior tree del NPC
    └── BTState con trigger HTTP         ← dispara llamada al LLM
        └── Claude / GPT-4o / Ollama    ← LLM (cloud o local)
            └── pre-conversation.json   ← personalidad + conocimiento del personaje
                └── ChromaDB / Qdrant   ← vector store para memoria episódica
```

**Repos**:
- [limbonaut/limboai](https://github.com/limbonaut/limboai) — MIT, **3.1k** stars (releído 2026-10-26). BTs + HSMs para Godot.
- [bitbrain/beehave](https://github.com/bitbrain/beehave) — MIT, 3.2k stars. BTs componibles alternativo.
- [AkshitIreddy/Interactive-LLM-Powered-NPCs](https://github.com/AkshitIreddy/Interactive-LLM-Powered-NPCs) — MIT, 716 stars. Referencia de implementación con voz + memoria.
- [undreamai/LLMUnity](https://github.com/undreamai/LLMUnity) — Apache-2.0, 1.7k stars. Para Unity en vez de Godot.

**Cómo conectar**:
1. Instalar LimboAI como plugin en Godot 4.
2. Crear un BTAction `LLMDialogue` que envía POST al endpoint LLM con: `{character: "...", player_input: "...", memory: [...últimos N eventos...]}`.
3. La respuesta del LLM vuelve como texto → animación de lip sync + texto en UI.
4. Guardar el intercambio en el memory store (ChromaDB vía API HTTP o SQLite local).
5. Opción local sin internet: usar Ollama con Llama 3.1 8B o Gemma 3n on-device.

**Tiempo estimado**: 2-3 semanas para MVP funcional con voz.
**Costo cloud**: ~$0.01-0.05 por conversación con Claude Haiku / GPT-4o-mini.
**Costo local**: $0 con Ollama, requiere GPU en el cliente.

---

## Receta 2: Agente RL para QA automatizado

**Caso de uso**: Reemplazar QA manual con agentes que exploran el juego detectando bugs, exploits de nivel, y estrategias dominantes.

**Stack**:
```
Godot 4 (MIT)                           ← juego a testear como entorno RL
└── godot_rl_agents (MIT)               ← bridge Python ↔ Godot (obs/actions/rewards)
    └── Stable-Baselines3 (MIT)         ← algoritmo PPO / SAC
        └── Entrenamiento con reward:    ← maximiza: coverage + crashes encontrados + exploits
            → Agente explorador
        └── Reporter automático          ← logs → GitHub Issues / Slack
```

**Repos**:
- [edbeeching/godot_rl_agents](https://github.com/edbeeching/godot_rl_agents) — MIT, 900+ stars. Wrappers para SB3, Sample Factory, Ray RLLib, CleanRL.
- [DLR-RM/stable-baselines3](https://github.com/DLR-RM/stable-baselines3) — MIT, 13.5k stars. PPO, SAC, A2C, DQN en PyTorch.
- [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) — MIT, 12.1k stars. API estándar del entorno.

**Cómo conectar**:
1. Definir el espacio de observación: posición del jugador, estado del nivel, items disponibles.
2. Definir las acciones: movimiento, interacciones disponibles.
3. Definir la reward function: +reward por área nueva explorada, +reward por encontrar estados inválidos (out-of-bounds, NaN values), -reward por acciones repetitivas.
4. Entrenar durante 1-5M steps con PPO vía SB3.
5. El agente entrenado se convierte en un "explorador" que corre el juego 24/7 detectando regresiones.

**Tiempo estimado**: 1-2 semanas para primer agente; 3-4 semanas para sistema de QA completo.
**ROI**: reducción de 60-70% en QA manual según benchmarks de la industria.

---

## Receta 3: Backend multijugador + AI features

**Caso de uso**: Juego multijugador con matchmaking inteligente, anti-cheat conductual, y analytics de retención.

**Stack**:
```
Godot 4 (MIT) — cliente
└── SDK nakama-godot (Apache-2.0)
    ↕ WebSocket / HTTP
Nakama server (Apache-2.0)              ← backend multiplayer
    ├── Matchmaking hook (TypeScript)
    │   └── Modelo ONNX de matching     ← PyTorch → exportado como ONNX
    ├── Server-side events               ← cada acción del jugador logeada
    │   └── PostHog (MIT)               ← analytics de comportamiento
    ├── Anti-cheat hook (Go)
    │   └── Detección de anomalías      ← velocidad, puntería, recursos anómalos
    └── Open Match (Apache-2.0)         ← matchmaking enchufable de Google
```

**Repos**:
- [heroiclabs/nakama](https://github.com/heroiclabs/nakama) — Apache-2.0, **13.6k** stars (releído 2026-10-26). Backend completo.
- [heroiclabs/nakama-godot](https://github.com/heroiclabs/nakama-godot) — Apache-2.0. SDK oficial Godot.
- [googleforgames/open-match](https://github.com/googleforgames/open-match) — Apache-2.0. Matchmaking framework de Google.
- [PostHog/posthog](https://github.com/PostHog/posthog) — MIT, 23k stars. Product analytics self-hosted.

**Cómo conectar**:
1. Instalar Nakama via Docker. Configurar SDK en Godot.
2. Crear server-side hooks en TypeScript que interceptan eventos: `after_match_create`, `before_authenticate`.
3. En el hook de matchmaking: llamar al modelo ONNX que predice la "calidad" de un partido (skill balance, latencia, historial de jugadores).
4. Anti-cheat: loguear posición + velocidad + kills por segundo. Si supera umbral estadístico (z-score > 3), flag para revisión.
5. PostHog recibe eventos → dashboards de retención, churn prediction, session analysis.

**Tiempo estimado**: 3-4 semanas para stack completo.

---

## Receta 4: Mundo procedural con AI

**Caso de uso**: Generación infinita de contenido: niveles, quests, diálogos, texturas.

**Stack**:
```
Godot 4 (MIT) — runtime del juego
    ├── PCG de niveles:
    │   └── Wave Function Collapse (WFC) en GDScript
    │       └── LLM para describir constraints en lenguaje natural → parámetros WFC
    ├── PCG de narrativa:
    │   └── LLM (Claude / Llama) para generar quests + diálogos dinámicos
    │       └── Lore base en ChromaDB (RAG) → coherencia narrativa
    └── PCG de assets:
        └── Stable Diffusion (API) para texturas procedurales
            └── [o opcional] AI-generated music con MusicGen (MIT)

```

**Repos**:
- [godotengine/godot](https://github.com/godotengine/godot) — MIT. WFC implementable nativamente.
- [YGYOOO/WorldX](https://github.com/YGYOOO/WorldX) — MIT, 1.1k stars. Generación procedural de mundos con AI (TypeScript).
- [joonspk-research/generative_agents](https://github.com/joonspk-research/generative_agents) — Apache-2.0, 21.7k stars. Para quests y narrativa con agentes que recuerdan.
- [google-deepmind/concordia](https://github.com/google-deepmind/concordia) — Apache-2.0, 1.5k stars. Simulación social para worlds persistentes.

**Cómo conectar**:
1. Definir el "grammar" del nivel: tipos de habitaciones, conexiones posibles, reglas de juego.
2. LLM recibe descripción del jugador y contexto del mundo → genera constraints para el generador.
3. WFC aplica constraints → produce layout de nivel que respeta coherencia.
4. Para quests: agente con memoria (generative_agents pattern) genera objetivos basados en historial del jugador.
5. Assets: llamada a Stable Diffusion API con prompt generado por LLM → texturas coherentes con el bioma.

**Tiempo estimado**: 4-6 semanas para sistema básico; 3-4 meses para calidad AAA-like.

---

## Receta 5: Game Support Agent (in-game chatbot)

**Caso de uso**: Agente de soporte conversacional dentro del juego. Responde preguntas sobre mecánicas, ayuda a jugadores atascados, reemplaza FAQ estático.

**Stack**:
```
Godot 4 UI (MIT) — chat overlay en el juego
    ↕ HTTP
FastAPI server (Python)
    ├── LlamaIndex (MIT) — RAG sobre documentación del juego
    │   ├── game_manual.md → chunks embedidos en ChromaDB
    │   ├── patchnotes.md
    │   └── community_faq.md
    └── LLM (Claude Haiku / GPT-4o-mini / Llama local)
        └── System prompt: "Eres el asistente de [nombre del juego]. Solo respondes sobre mecánicas y soporte. No spoilers."
```

**Repos**:
- [run-llama/llama_index](https://github.com/run-llama/llama_index) — MIT, 40k stars. RAG + agentes sobre datos propios.
- [chroma-core/chroma](https://github.com/chroma-core/chroma) — Apache-2.0. Vector database para embeddings.

**Cómo conectar**:
1. Preparar el corpus del juego: manual, patch notes, FAQs, descripciones de ítems → convertir a Markdown.
2. Indexar en ChromaDB con LlamaIndex usando embeddings de OpenAI o Sentence Transformers (MIT).
3. FastAPI expone endpoint POST `/ask` que recibe pregunta del jugador.
4. LlamaIndex recupera chunks relevantes (top-5 por similitud coseno).
5. LLM recibe chunks + pregunta → genera respuesta natural en el tono del juego.
6. Godot muestra respuesta en UI in-game con animación.

**Costo**: ~$0.001-0.003 por pregunta con Claude Haiku. Para volumen alto: Llama 3.1 8B local en servidor.
**Tiempo estimado**: 1-2 semanas para MVP funcional.

---

## Receta 6: AI Dev Tooling — Godot MCP

**Caso de uso**: Estudio que quiere usar AI para acelerar desarrollo en Godot (generación de scenes, scripts, assets).

**Stack**:
```
Claude Code / Cursor / Codex (cualquier cliente MCP)
    ↕ Model Context Protocol
godot-ai (MIT)                          ← MCP server local
    ↕ Godot Editor API
Godot 4 Editor (MIT)                   ← editor abierto
    ├── Scene building desde descripción natural
    ├── Script GDScript generado y editado
    ├── Signals wired automáticamente
    └── Materials, animations, UI configurados
```

**Repos** (★ y `pushed_at` releídos 2026-11-20):
- [hi-godot/godot-ai](https://github.com/hi-godot/godot-ai) — MIT, **3.627★**,
  **commit de hoy**. 46 tools y 120+ operaciones. **Ésta es la recomendación para
  trabajo de cliente**, por mantenimiento activo.
- 🆕 [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) — MIT,
  **6.713★**, el más adoptado del ecosistema Godot (**15×** el `tomyud1/godot-mcp`
  que esta KB listaba como "segunda opción") ⚠️ **pero sin commits desde
  2026-04-16, 7 meses.** Trade-off que hay que declarar al cliente: adopción vs
  mantenimiento. Si pesa el ecosistema y los issues resueltos, éste; si pesa el
  soporte, `godot-ai`.
- [FlamxGames/godot-ai-assistant-hub](https://github.com/FlamxGames/godot-ai-assistant-hub) — MIT. Alternativa con Ollama/Gemini/OpenRouter.

🔴 **Si el engine es Unity, corregido este pass:** usar
**[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)** (**MIT,
16.087★**, ⚠️ rama default `beta`), no `IvanMurzak/Unity-MCP` (Apache-2.0,
4.672★) que esta KB recomendaba como "dominante". El líder era invisible por un
rename (`justinpbarnett/unity-mcp` → `CoplayDev/unity-mcp`). `IvanMurzak` sigue
siendo la opción correcta si el cliente **exige Apache-2.0** por política.
Si el engine es Unreal: `prajwalshettydev/UnrealGenAISupport` (MIT, 686★) es el
único con grant limpio y volumen — **no** `chongdashu/unreal-mcp`, que tiene
2.120★ y **ningún archivo de licencia**.

**Cómo configurar**:
1. Instalar godot-ai desde Godot Asset Library o GitHub.
2. Configurar Claude Code para conectarse al MCP server local (puerto configurable).
3. En Claude Code: `/add-context-window --mcp godot` y empezar a usar lenguaje natural.
4. Ejemplos de prompts: "Crea una escena de un jugador con física de plataformer", "Añade un sistema de inventario al player.gd", "Wire el signal `body_entered` del Area2D al método `on_enemy_hit`".

**Tiempo estimado**: Setup en 1 día. ROI inmediato.

---


---

## 🆕 Receta 7: Sprint de marcado Art. 50(2) del EU AI Act — **vence el 2-dic-2026 (sólo para el catálogo pre-2-ago-2026)**

**Caso de uso**: un publisher con catálogo en la UE que usó AI generativa en arte
promocional, copy de marketing o imágenes de juego, y tiene que emitir marcadores
**visibles y legibles por máquina** sobre contenido ya publicado.

**Por qué ahora**: el Art. 50 del EU AI Act **está vigente desde el 2-ago-2026** (quedó
fuera del aplazamiento general). Para sistemas **ya puestos en el mercado antes de
esa fecha**, el período de gracia del marcado *machine-readable* del
**Art. 50(2) termina el 2 de diciembre de 2026**. El reloj de alto riesgo
(Anexo III) es **otro** y vence el **2-dic-2027**: confundirlos es el error más
común del mercado.

🆕 **Base legal, resuelta el 2026-11-21 (cycle 7):** la transición del 2-dic-2026
se apoya en el **Art. 111(4)**, según 4+ fuentes secundarias independientes y
concordantes. 🔵 **La fuente primaria no se pudo leer** en esta sesión
(`digital-strategy.ec.europa.eu` da ENOTFOUND) ⇒ **citar el Art. 111(4) como lo
que las fuentes dicen y verificarlo contra el texto oficial antes de firmar un
entregable.**

🔴 **Y el alcance es mucho más chico de lo que esta receta sugería. Tres límites
que cambian a quién se le vende qué:**

| Límite | Qué significa |
|--------|---------------|
| **Sólo el Art. 50(2)** | La transición cubre **únicamente el marcado machine-readable**. **No extiende el Art. 50(1)** —el aviso al jugador de que interactúa con un sistema de AI—, que **vence para todos desde el 2-ago-2026**. Un cliente que creía tener hasta diciembre para su NPC conversacional **está mirando el deadline equivocado** |
| **Sólo el catálogo pre-2-ago-2026** | Un título **puesto en el mercado después del 2-ago-2026 NUNCA tuvo gracia**: debía marcado **desde el día de su lanzamiento**. ⇒ para un lanzamiento reciente, "quedan 11 días" **oculta un incumplimiento que ya ocurrió** |
| **Ninguna tecnología obligatoria** | El Acta **no nombra un estándar técnico de marcado**. ⇒ 🔴 **C2PA es una elección de ingeniería defendible, NO un requisito legal.** Se propone por auditabilidad e interoperabilidad y así hay que argumentarlo. Vía formal alternativa: el **Code of Practice on Transparency of AI-Generated Content**; quien no lo suscriba debe demostrar cumplimiento por *"alternative equivalently adequate means"* |

🔴 **La columna que el inventario de la Fase A necesita y no tenía: FECHA DE
PUESTA EN EL MERCADO.** Es la que decide, por SKU, si el cliente tiene 11 días o
una brecha abierta desde agosto. Sin esa columna la priorización de la Fase B
está mal ordenada.

🟢 **Reductor de alcance que ahorra trabajo real:** las guías de la Comisión
(**20-jul-2026**, **no vinculantes**) dan como ejemplo que la interacción con
**NPCs de un juego single-player** puede alcanzar el umbral de **"obviedad"** y
**no requerir disclosure adicional**. Combinado con la clasificación por edad de
audiencia (Receta 18), el alcance del Art. 50(1) se decide por **modo de juego ×
audiencia**, no por título.

🔴 **La cifra que mueve la reunión al comité:** sanción de hasta **15 M€ o 3% de
la facturación mundial anual**, el mayor de los dos.

---

### 🔴 REENCUADRE OBLIGATORIO — actualizado **2026-11-21: quedan 11 DÍAS**

Esta receta se escribió el 2026-10-26 como un **sprint de 3-5 semanas** contra el
2-dic-2026. **Hoy es 2026-11-22, quedan 10 días, y ese entregable ya no cabe.** Proponerlo tal cual
es vender un incumplimiento con fecha de entrega posterior a la obligación. La
receta técnica de abajo **sigue siendo correcta y se conserva íntegra** — es lo que
hay que construir —, pero **el encuadre comercial cambia**:

| Fase | Alcance | Plazo real | Para qué sirve |
|------|---------|-----------|----------------|
| 🆕 **0. Partición por fecha de puesta en el mercado** | Separar el catálogo en **pre-2-ago-2026** (tiene hasta el 2-dic) y **post-2-ago-2026** (**debía marcado desde el lanzamiento**). Una consulta a la propia base de releases del cliente. | **Horas.** | 🔴 **Es ahora el primer paso, antes del inventario de assets.** Decide si la conversación es "sprint contra el 2-dic" o "brecha abierta y plan de remediación". Proponer un sprint a un cliente del segundo grupo es diagnosticar mal. |
| **A. Inventario de exposición** | Qué SKUs del catálogo publicado llevan contenido generado, y qué metadata tienen hoy. Nada de marcado todavía. | **Días, no semanas.** Cabe antes del 2-dic. | Es el entregable que convierte "no sabemos" en "sabemos y está acotado". Sin esto no hay priorización posible. |
| **B. Marcado del subconjunto crítico** | Sólo lo de mayor riesgo y visibilidad: arte promocional y copy de marketing de los títulos activos. | Parcial al 2-dic. | Reduce exposición real donde más pega. |
| **C. Plan fechado post-deadline** | El resto del catálogo, con fechas, responsables y la brecha **documentada**. | Posterior al 2-dic. | **Un plan con brecha declarada es lo que un regulador y un auditor valoran**; un cumplimiento fingido es lo que los hunde. |

**La regla honesta:** decirle al cliente que llega completo al 2-dic es el error,
no la oferta. Y si el cliente llega hoy con el catálogo sin inventariar, la
conversación correcta empieza por A, no por C2PA.

🔴 **Y antes de cualquier marcado, un chequeo que puede cambiar el proyecto
entero:** la Comisión Europea citó como ejemplo de **práctica PROHIBIDA (Art. 5)**
—no de alto riesgo— los **NPCs generados por AI diseñados para empujar al jugador
a gastar más dentro del juego**, y comentario legal extiende el criterio a la
optimización de engagement aplicada a **jugadores menores de edad**. Si el cliente
tiene un NPC conversacional conectado a la tienda o a la economía del juego, **eso
no se marca: se rediseña o se apaga.** Marcar un sistema prohibido no lo legaliza.
Ésa es la primera pregunta de la reunión, antes del inventario.

**Stack**:
```
Inventario de assets (fuente de verdad propia del estudio)
    ↓ clasificación por procedencia
    ├── generado por AI y entregado al jugador ──→ EN ALCANCE
    ├── generado por AI sólo en desarrollo     ──→ fuera de alcance (ver nota Steam)
    └── creado por humano                      ──→ fuera de alcance
    ↓ para lo que está en alcance
c2pa-rs (MIT *o* Apache-2.0)  /  c2pa-python (MIT *o* Apache-2.0)
    ↑ grant DUAL: elegís. Para entregable de cliente -> Apache-2.0 (patente)
    ↓ firma Content Credentials sobre el asset
Manifiesto C2PA embebido  ← la parte "machine-readable"
    +
Disclosure visible en store page / in-game  ← la parte "visible", Art. 50(1)
    ↓ auditoría
Reporte de cobertura: assets en alcance / marcados / pendientes, con fecha
```

**Repos**:
- [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) — 🔧 **MIT *o*
  Apache-2.0, a elección del integrador** (`LICENSE-MIT` 1083 B +
  `LICENSE-APACHE` 11335 B; **re-verificado en bytes el 2026-11-21, cycle 8**).
  SDK de referencia de Content Credentials. **Corregido el 2026-11-21 (cycle 8):**
  esta página decía *"Apache-2.0"* a secas desde el cycle 7, contra el
  *"MIT o Apache-2.0"* que `agents/top.md` ya publicaba — **primera deriva
  interna medida entre páginas de esta KB**.
- [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) —
  🔧 **MIT *o* Apache-2.0** (mismos dos archivos). Binding Python: lo práctico
  para correrlo sobre un pipeline de assets existente.

> 🟢 **Qué elegir, y por qué no es cosmético.** En un grant dual **elige quien
> integra**. Para un entregable de cliente se elige **Apache-2.0 por su grant
> expreso de patente** (MIT no lo tiene) — y es justamente el componente que
> **firma** el marcado legible por máquina del Art. 50(2). Decir sólo
> "Apache-2.0" **pierde la elección**; decir sólo "MIT" **pierde la patente**.

**Cómo conectar**:
1. **Inventariar por procedencia, no por tipo.** La pregunta que define el alcance
   es "¿este asset lo ve el jugador y lo generó un sistema de AI?". La mayoría de
   los estudios no tiene esa columna en ninguna parte: construirla *es* la primera
   semana del trabajo.
2. Clasificar contra las dos obligaciones separadas: **Art. 50(1)** = disclosure al
   jugador cuando interactúa con un sistema de AI, salvo que sea obvio;
   **Art. 50(2)** = marcado machine-readable del contenido generado.
3. Firmar los assets en alcance con `c2pa-python` en el paso de build, no a mano.
4. Emitir el disclosure visible en la store page y, si hay NPCs conversacionales,
   también in-game.
5. Entregar un **reporte de cobertura fechado**: es lo que un regulador o un
   partner contractual va a pedir, y es el entregable que el cliente puede mostrar.

🟢 **Nota que cambia el alcance y ahorra trabajo:** Steam reescribió su política el
**17-ene-2026** y **exime explícitamente las herramientas AI de desarrollo**
(GitHub Copilot citado por nombre), obligando sólo sobre el contenido AI que llega
al jugador. El criterio contractual de la tienda y el criterio legal de la UE
coinciden en la línea "¿lo ve el jugador?", así que un solo inventario sirve para
los dos.

⚠️ **Ambigüedad que se declara, no se resuelve a favor del cliente:** las fuentes
legales **no coinciden** en si la dificultad adaptativa, la reacción al
comportamiento del jugador y las historias personalizadas caen bajo alto riesgo
(Anexo III). Una guía sostiene que las herramientas generales de generación de
assets no caen automáticamente; otra, que los sistemas adaptativos sí. Se vende
como alcance estatutario a monitorear hasta el **2-dic-2027**, no como "no aplica".

**Tiempo estimado**: 3-5 semanas para un catálogo mediano. **Es la única receta de
este archivo con fecha de caducidad externa.**

---

## 🆕 Receta 8: World model encima de un engine existente

**Caso de uso**: prototipado visual de alta fidelidad sin pipeline de arte, o
exploración de dirección visual antes de comprometer presupuesto de assets.

**Por qué ahora**: **Matrix-Game 4.0** salió el **15-oct-2026** y su arquitectura
**no reemplaza el engine**: lo mantiene. El engine ejecutable conserva lógica,
física e input; el modelo causal de video convierte frames low-poly en visuales.
Eso lo hace adoptable de forma incremental — la diferencia entre una demo y un
roadmap. Corre a **67 FPS en una RTX 5080** y 58 FPS en una 5070 Ti a 864×480 con
SageAttention; también hay rutas para A100 y RTX 5090 con FP8, kernels fusionados y
CUDA graphs.

**Stack**:
```
Godot (MIT) o Unity — el engine sigue siendo tuyo
    │   lógica de juego, física, input, estado: NO se delega al modelo
    ↓ frames low-poly RGB + prompt de texto
Matrix-Game 4.0  — Apache-2.0 en Matrix-Game-4/
    ↓ streaming neural rendering, causal, por chunks
Salida visual de alta fidelidad
    ↓ comparación
MineWorld (MIT) — alternativa Microsoft si el dominio es voxel/Minecraft
    checkpoints 300M / 700M / 1200M, 4-7 fps con Diagonal Decoding
```

**Repos**:
- [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) — ⚠️ **grant
  partido**: `LICENSE` raíz = **MIT** (1118 B); `Matrix-Game-4/LICENSE` =
  **Apache-2.0** (11357 B). El sidebar de GitHub muestra sólo MIT. La versión que se
  usa es v4, o sea **Apache-2.0**: hay que preservar `NOTICE` y viene con grant de
  patente. Incluye los tres juegos nativos (Medieval Castle, Ancient Egypt, City
  Racing), inferencia y demo en browser.
- [microsoft/MineWorld](https://github.com/microsoft/MineWorld) — **MIT**
  (`LICENSE`, 1141 B). Transformer autoregresivo visual-acción.

**Cómo conectar**:
1. Construir la escena en el engine con geometría low-poly y materiales planos. El
   presupuesto de arte se mueve de "modelar y texturizar" a "bloquear la escena".
2. Exportar el framebuffer RGB low-poly como entrada del modelo.
3. Definir los prompts de estilo por escena o por bioma. Es el control artístico
   real: el modelo no inventa la geometría, la reviste.
4. Correr la inferencia por la ruta de la GPU disponible (A100 / 5090 / 5080 / 5070 Ti).
5. Mantener **toda** la lógica de juego en el engine: el modelo no es autoridad de
   estado y no se le pide que lo sea.

🔴 **Verificación pendiente, bloqueante para uso comercial:** la licencia de los
**pesos** (publicados en Hugging Face) **no se pudo leer en este pass** —
`huggingface.co` no resuelve DNS en este entorno. Precedente concreto de este mismo
programa: en `automotive-kb`, Alpamayo 1.5 tiene **código Apache-2.0 y pesos
OpenMDW-1.1**. **No asumir que el grant del código cubre los pesos.** Primer paso de
cualquier engagement con esta receta: leer la licencia de los pesos.

⚠️ Para MineWorld, una nota de mayo-2025 en su README dice que los checkpoints de HF
fueron "temporally taken down". Confirmar disponibilidad antes de planificar.

**Tiempo estimado**: 4-6 semanas para prototipo jugable. Requiere GPU dedicada.

---

## 🆕 Receta 9: QA con agentes, **medido** — LMGame Bench + MCP

**Caso de uso**: reemplazar o complementar QA manual con agentes que juegan, y
poder **demostrar** que juegan bien. La Receta 2 entrena un explorador RL; esta
mide a cualquier agente contra un estándar publicado y conecta los hallazgos al
editor.

**Por qué ahora**: en julio este KB recomendaba QA con RL sin ningún instrumento de
medición. **GamingAgent / LMGame Bench** (MIT, 998 ★, **ICLR 2026**) es ese
instrumento: harness de gaming, leaderboard público y despliegue de computer-use
agents sobre PC.

**Stack**:
```
El juego (Godot / Unity, build de QA)
    ↓
GamingAgent (MIT) — harness + computer-use agent
    ├── modo vanilla: VLM solo, sin harness → baseline del modelo
    └── modo harness: GamingAgent workflow → techo alcanzable
    ↓ hallazgos (crash, estado inválido, estrategia dominante)
godot-ai (MIT, 46 tools) o Unity-MCP (Apache-2.0)
    ↓ el agente abre el editor y reproduce el caso
Issue con escena de repro adjunta, no sólo un log
    ↓ regresión
godot_rl_agents (MIT) + Stable-Baselines3 (MIT) — explorador entrenado, 24/7
```

**Repos**:
- [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) — **MIT**
  (`LICENSE`, 1065 B), 998 ★, ICLR 2026.
- [hi-godot/godot-ai](https://github.com/hi-godot/godot-ai) — **MIT**, 3.2k ★,
  46 tools y 120+ operaciones.
- [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) — **Apache-2.0**,
  4.5k ★. Cualquier método C# se convierte en tool con una línea: así se expone el
  estado interno del juego al agente sin escribir un puente.
- [edbeeching/godot_rl_agents](https://github.com/edbeeching/godot_rl_agents) — **MIT**.
- [DLR-RM/stable-baselines3](https://github.com/DLR-RM/stable-baselines3) — **MIT**.

**Cómo conectar**:
1. Medir **primero el baseline**: el modelo jugando sin harness. Sin eso no se sabe
   si la mejora vino del agente o del modelo, y es la métrica que el cliente va a
   cuestionar.
2. Activar el harness de GamingAgent y volver a medir sobre las mismas tareas.
3. Exponer el estado interno del juego como tools MCP (en Unity, un atributo por
   método; en Godot, vía `godot-ai`), para que el agente observe estado y no sólo
   píxeles.
4. Cuando el agente encuentra un fallo, **usar el MCP para reproducirlo en el
   editor** y adjuntar la escena de repro al issue. Un repro cuesta menos de
   triagear que un log.
5. Dejar el explorador RL (Receta 2) corriendo como red de regresión continua.

**Ecosistema de evaluación alrededor** (contexto, no dependencias): **CUA-bench**
(agentes jugando seis juegos comerciales con teclado y mouse), **RuneScape-Bench**,
**GameLogicBench** (aserciones de estado a nivel de tick), **MineExplorer**, y
**Roblox OpenGameEval** (47 escenarios) del lado plataforma.

**Tiempo estimado**: 1-2 semanas para el baseline medido; 3-4 semanas con MCP y
repro automático.

---

## 🆕 Receta 10: Auditoría de licencias de un stack de gaming — **método mecánico**

**Caso de uso**: due diligence antes de adoptar OSS en un proyecto de cliente, o
saneamiento de un inventario heredado. Es el entregable más vendible de esta KB
porque **el error que corrige es el default del mercado** y porque el método es
auditable en vez de opinable.

**Por qué es una receta y no un consejo**: en dos passes, aplicado a repos reales,
este procedimiento encontró 4 licencias mal clasificadas **en las propias tablas de
esta KB**, un repo descartado por una licencia que no tiene, y un repo recomendado
que estaba archivado. Ninguno era un repo oscuro: MonoGame tiene 14.663★, PostHog
40.990★, O3DE 9.894★.

**Stack** (sin dependencias, sólo dos canales y aritmética):
```
Para cada repo del inventario:

CANAL 1 — gh api -X GET search/repositories -f q='repo:<slug>'
    → existencia | SPDX | ★ | archived | pushed_at | default_branch
    en UNA llamada

CANAL 2 — curl -s raw.githubusercontent.com/<slug>/HEAD/<archivo>
    → el texto del grant, con BYTES
    (HEAD resuelve la rama default: NO hardcodear main/master)

CHECKSUM — ¿los bytes caen en la banda canónica de la familia declarada?
    MIT/Expat   ~1.050-1.150      Ms-PL      ~3.900
    Apache-2.0  ~11.300-11.400    MPL-2.0    ~16.700
    CC-BY-4.0   ~18.650           LGPL-2.1   ~26.400
    AGPL-3.0    ~34.500           GPL-3.0    ~35.200

DECISIÓN
    bytes POR ENCIMA de la banda  → licencia compuesta o familia equivocada: LEER
    bytes MUY POR DEBAJO          → archivo PUNTERO: seguir el puntero, NO "sin licencia"
    SPDX = NOASSERTION            → NO es "sin licencia": es "no matcheó un SPDX único"
                                    ⇒ detector de licencia compuesta: LEER SIEMPRE
```

**Los seis modos de fallo que este procedimiento caza, con el caso real de cada uno:**

| Modo de fallo | Caso verificado | Qué canal lo detecta |
|---------------|-----------------|---------------------|
| **Badge sin grant** | `chongdashu/unreal-mcp`: README con badge "License: MIT", **ningún archivo de licencia**, 2.120★ | Canal 2 (404 en todas las rutas) + SPDX `NONE` |
| **Familia equivocada** | `MonoGame`: publicado MIT, es **Ms-PL** (3882 B) | **Checksum** |
| **Carve-out por directorio** | `PostHog`: MIT Expat **+ `ee/` bajo licencia enterprise** (1563 B) | **Checksum** + lectura |
| **Grant que cambia por subdirectorio** | `Matrix-Game`: raíz **MIT** (1118 B), `Matrix-Game-4/` **Apache-2.0** (11357 B); el sidebar de GitHub muestra sólo MIT | Canal 2 sobre **rutas sondeadas**, no sobre la raíz |
| **Archivo puntero / licencia dual** | `o3de`: 1475 B porque es un puntero a "**Apache-2.0 *o* MIT a elección**", y advierte **Qt bajo LGPL-3.0** | **Checksum** (muy por debajo de la banda) |
| **Licencia agregada código+assets** | `love2d/love` (74927 B), `luanti`, `stk-code`, `0ad`: un solo archivo cubre engine y assets con grants distintos | Lectura de **cabecera**, nunca `grep` del cuerpo |

**Pasos**:
1. **Listar el inventario real** — lo que está en `package.json`, `.csproj`,
   `addons/`, submódulos y plugins del editor. No lo que el equipo cree que usa.
2. **Correr los dos canales** por cada slug. Guardar `(slug, SPDX, ★, archived, pushed_at, default_branch, archivo, bytes, primera línea)`.
3. **Aplicar el checksum.** Toda fila marcada se lee a mano. **Anotar los bytes en
   el entregable**: es lo que permite auditar la auditoría el mes siguiente.
4. **Clasificar por consecuencia, no por nombre de licencia**, que es lo que el
   cliente necesita decidir:
   - **Permisivo limpio** (MIT, Apache-2.0, BSD, Zlib) → construible.
   - **Permisivo con obligación** (Apache-2.0 ⇒ `NOTICE`; **Ms-PL ⇒ la fuente
     redistribuida sigue siendo Ms-PL**) → construible **con tarea asignada**.
   - **Copyleft por archivo** (MPL-2.0) → hostear no contamina; modificar el
     archivo sí.
   - **Copyleft de red / fuerte** (AGPL-3.0, GPL, LGPL) → decisión de arquitectura.
   - **Carve-out** (`ee/`) → la feature que el cliente quiere puede estar
     justamente del lado cerrado. **Verificar la feature, no el repo.**
   - **No OSI / sin grant** → fuera, o licencia comercial.
5. **Chequear vida, no sólo licencia:** `archived` es un booleano que ni ★ ni
   `pushed_at` revelan — **`0ad/0ad` tiene 2.827★ y está archivado** desde 2024, y
   el proyecto migró a un Gitea propio: **el repo está muerto y el juego vivo.**
6. **Revalidar los rechazos, no sólo las recomendaciones.** Un descarte mal
   fundado es peor que una recomendación floja: saca al candidato del campo de
   visión y nadie vuelve a mirarlo. `NamazuStudios/elements` estuvo descartado un
   mes por una AGPL-3.0 que no tiene.

**Control negativo obligatorio**: probar un slug inexistente
(`gmilano/this-repo-does-not-exist-control-xyz` → `NOT_FOUND`) y un slug conocido
vivo. Sin los dos, no se sabe si el instrumento distingue algo. ⚠️ **`curl -sI
https://github.com/<slug>` NO sirve como prueba de existencia** en este entorno:
devuelve respuestas del proxy, no del repo.

**Tiempo estimado**: 2-4 días para un stack de 30-50 dependencias, incluyendo la
lectura a mano de lo que marque el checksum. **Entregable**: tabla por consecuencia
+ las filas marcadas con su texto citado + lista de tareas (NOTICE, atribuciones,
decisiones de arquitectura) + las que requieren opinión legal.

**Límite honesto que hay que declarar**: esto es una **auditoría de procedencia
declarada**, no una opinión legal ni un escaneo de código copiado. Dice qué dicen
los archivos de licencia; no dice si el repo respeta las licencias de *sus*
dependencias, ni resuelve la pregunta de los **pesos de modelos**, que esta KB
**nunca ha podido verificar** (`huggingface.co` no resuelve DNS aquí, 3 passes).

---

## 🆕 Receta 11: Pipeline de estudio con agentes por rol

**Caso de uso**: estudio que ya usa un agente en el editor y quiere pasar de
"acelerar tareas" a "cubrir roles del pipeline" — la demanda que el mercado está
expresando con más fuerza que ninguna otra en este ciclo (ver `intel/trends.md` → 10).

**Stack**:
```
Claude Code (u otro cliente de agentes)
    ├── Donchitos/Claude-Code-Game-Studios (MIT, 40.377★)
    │       49 agentes con rol + 72 skills de workflow
    │       ↳ definiciones de agente y workflow: ES PROMPTS, no runtime
    ├── MCP del engine  ← la capa que SÍ toca el proyecto
    │       Unity  → CoplayDev/unity-mcp   (MIT, 16.087★, rama `beta`)
    │       Godot  → hi-godot/godot-ai     (MIT, 3.627★, mantenido)
    │       Unreal → UnrealGenAISupport    (MIT, 686★)
    ├── EL4CTEO/blender-skills (MIT, 2.529★)   ← arte 3D, que el MCP de engine no cubre
    └── godot_rl_agents (MIT) + SB3 (MIT)      ← QA, vía Receta 2
            ↕
      GamingAgent / LMGame Bench (MIT)         ← medición, vía Receta 9
```

**Cómo se arma**:
1. **Empezar por el MCP del engine, no por la flota de agentes.** El MCP es lo que
   da acceso real al proyecto; los 49 agentes son definiciones de rol que sin un
   canal al editor no tocan nada.
2. Instalar `Claude-Code-Game-Studios` y **desactivar todo menos 2-3 roles**
   (p. ej. *level design*, *gameplay scripting*, *QA*). 49 agentes activos a la vez
   es ruido, no pipeline.
3. Añadir `blender-skills` sólo si hay pipeline de arte 3D propio.
4. **Poner la puerta de calidad antes de ampliar:** Receta 9 (LMGame Bench) para
   que "el agente ayuda" sea un número y no una impresión.
5. Recién entonces activar más roles, de a uno, midiendo.

**Lo que hay que decirle al cliente, y es la mitad del valor de esta receta**:
- **40.377★ miden interés, no producción.** Es un repo de **prompts**: barato de
  marcar como favorito, barato de publicar, y **sin evidencia pública de adopción
  en estudios**. No presentarlo como estándar de industria.
- **El cuello de botella no es el agente, es la revisión.** Un pipeline con 49
  roles genera más output del que un equipo chico puede revisar, y output no
  revisado en un proyecto de juego es deuda de arte y de código.
- **El trabajo real es la calibración**, no la instalación: el setup es 1-2 días y
  la calibración semanas. Vender el setup como el proyecto es el error.

**Tiempo estimado**: 1-2 días de setup, **3-6 semanas de calibración** con la
puerta de medición de la Receta 9 puesta desde el día uno.

---

## 🆕 Receta 12: Capacidad elástica de game servers — la capa de ops que faltaba

**Caso de uso**: un juego multijugador de sesión que ya funciona y necesita escalar
sin sobreaprovisionar, o que opera servidores a mano desde un panel.

**Por qué está aquí**: esta KB tenía `Pterodactyl` (panel para hosts) y **nada para
Kubernetes** desde su primer pass. Agones es el estándar del nicho y faltaba.

**Stack**:
```
Nakama (Apache-2.0, 13.757★)  o  Talo (MIT, 105★)     ← backend de juego / meta
        ↕
agones-dev/agones (Apache-2.0, 7.106★)                 ← 🆕 orquestación en K8s
    ├── GameServer       — un proceso de servidor = un recurso de K8s
    ├── Fleet            — pool de servidores listos (warm capacity)
    └── FleetAutoscaler  — escala por GameServers libres, NO por CPU
        ↕
googleforgames/open-match (Apache-2.0, 3.427★)         ← matchmaking enchufable
        ↕
PostHog (MIT Expat + carve-out ee/) + Grafana ⚠️ AGPL-3.0
```

**Pasos**:
1. Empaquetar el binario de servidor con el **SDK de Agones** (`Ready()`,
   `Health()`, `Shutdown()`): sin eso el ciclo de vida no es observable y el
   autoscaler no puede decidir.
2. Definir un `Fleet` con capacidad caliente mínima. **El autoscaler de Agones
   escala por *GameServers libres*, no por CPU** — es la diferencia con un HPA
   genérico y la razón de usarlo: un servidor de partida está ocupado aunque su CPU
   esté baja.
3. Conectar matchmaking: Open Match asigna, Agones provee la instancia.
4. Capa AI, vía Receta 3: hooks de Nakama para scoring de matchmaking, detección
   de botfarm en `after_authenticate`, anti-cheat conductual sobre el stream.
5. Observabilidad: PostHog para producto. ⚠️ **Si el dashboard se expone a
   terceros, Grafana es AGPL-3.0** — usar Apache Superset o mantenerlo interno.

**Trampas verificadas**:
- 🔴 **El slug cambió:** `googleforgames/agones` **ya no es canónico**
  (`NOT_FOUND` en la API; el `raw` viejo responde 200 por redirect). Es
  `agones-dev/agones`. Toda la documentación y los blogs siguen citando el viejo.
- **Agones no reemplaza a Pterodactyl**: panel para operar hosts vs capacidad
  elástica en K8s. Son capas distintas y un cliente con 3 servidores fijos **no
  necesita Agones** — introducir Kubernetes donde no hay elasticidad que gestionar
  es el anti-patrón de esta receta.

**Tiempo estimado**: 2-3 semanas con K8s ya operativo; 5-7 si hay que montar el
cluster y la observabilidad.

---

## 🆕 Receta 13: Capa de disclosure por reloj de sesión para NPCs con LLM (NA, vigente 1-ene-2027)

**Para qué.** Las leyes estatales de *companion chatbots* de EE.UU. obligan a
**recordar periódicamente, dentro de la sesión**, que se está hablando con una
AI. Es la primera obligación que toca el **runtime** de un NPC, y no se resuelve
con un cartel en la store ni con metadata en el build.

**Las fechas, que son el motor del proyecto:**

| Estado | Instrumento | Vigencia | Cadencia exigida |
|--------|-------------|----------|------------------|
| Washington | HB 2225 (24-mar-2026) | **1-ene-2027** | Recordatorios periódicos en sesiones largas, **intervalo más corto para menores**. Trae **acción privada** |
| Connecticut | SB 5 → Public Act 26-15 (27-may-2026) | 🟡 1-oct-2026 *o* 1-ene-2027 (las fuentes discrepan — **verificar en el texto antes de comprometer fecha**) | **≥1×/hora a menores, ≥1×/3 h a adultos** + protocolo de crisis con derivación al **988** |
| Idaho | S 1297 *Conversational AI Safety Act* (31-mar-2026) | **1-jul-2027** | Marco de seguridad de AI conversacional |

**Stack (todo MIT/Apache-2.0, nada nuevo que comprar):**

```
Godot 4.x (MIT)
  └── LimboAI (MIT) o Beehave (MIT, rama godot-4.x)   ← el BT que ya gobierna el NPC
        └── nodo BTCondition "DisclosureDue"           ← lee el reloj de sesión
  └── autoload SessionClock.gd                         ← monotónico, persiste en save
  └── autoload AudienceFlag.gd                         ← menor / adulto / desconocido
  └── canal de presentación (3 opciones, ver abajo)
  └── log append-only de disclosures mostradas         ← la evidencia
NPC: npcpy (MIT) · LLMUnity (Apache-2.0) · NPCTalk (MIT, si hay voz)
```

**Cómo se cablea, en orden:**

1. **`SessionClock`**: tiempo acumulado de *interacción con el NPC*, no de
   partida. Reloj **monotónico** (no `Time.get_unix_time`, que el jugador puede
   mover), persistido en el save para que cerrar y reabrir no reinicie la cuenta.
2. **`AudienceFlag`**: tres estados, no dos. **`desconocido` se trata como
   menor** — es la opción barata y es la que defiende. Fuente: edad de la cuenta
   de plataforma si está disponible, declaración propia si no.
3. **`DisclosureDue`** como **condición del Behavior Tree**, no como timer
   suelto: así el aviso se dispara **entre turnos de diálogo** y no corta una
   línea a mitad. Umbral: 60 min si `menor|desconocido`, 180 min si `adulto`.
4. **Canal de presentación**, de menos a más invasivo —elegir uno y documentar
   por qué:
   - **diegético**: el NPC lo dice en personaje (*"recordá que soy una
     construcción"*). Preserva inmersión; ⚠️ **riesgo**: si el texto lo genera el
     LLM, el aviso puede no salir. **Debe ser texto fijo**, nunca generado.
   - **banner no modal** de 3–5 s. Neutro y auditable. **Default recomendado.**
   - **modal con confirmación**. Sólo si el cliente quiere la defensa más fuerte.
5. **Log append-only** (timestamp, id de sesión, flag de audiencia, canal,
   versión del texto). Es lo único que, llegado el caso, **prueba** el
   cumplimiento. Sin log, no hay defensa.
6. **Protocolo de crisis (Connecticut)**: clasificador de intención sobre la
   entrada del jugador → si hay señal de riesgo de suicidio, autolesión o
   violencia, **cortar el personaje** y mostrar recurso con **988**. Esto **no**
   lo decide el LLM del NPC: es una ruta separada, determinista y registrada.

**Esfuerzo:** 1–2 semanas sobre un NPC que ya existe. 3–5 días si el NPC ya corre
sobre un Behavior Tree (Receta 1).

🟡 **Lo que hay que decirle al cliente, textual, porque es la parte honesta:**
**ninguna de las tres leyes dice que un NPC de videojuego sea un *companion
chatbot*.** El *Harvard Journal of Sports & Entertainment Law* (ago-2026)
plantea la pregunta y la deja abierta. ⇒ esto **no se vende como "cumplimiento"**:
se vende como **preparación de bajo costo frente a una definición que todavía se
está escribiendo**. El reloj, el flag y el log cuestan días; rehacer el sistema
de diálogo de un juego ya lanzado, no.

🟢 **Reutilización:** el `SessionClock` + `AudienceFlag` son exactamente lo que
pide el **disclosure a nivel de sesión** que Bird & Bird describe como
alternativa europea cuando marcar contenido efímero en tiempo real **no es
técnicamente factible**. **La misma pieza sirve en NA y en EMEA**, por razones
legales distintas. Construirla una vez.

---

## 🆕 Receta 14: Auditoría de **alcance** de licencias — los 6 ejes (extiende la Receta 10)

**Para qué.** La Receta 10 responde *"¿esta fila dice la licencia correcta?"*.
Esta responde la pregunta que de verdad decide un entregable: ***"¿qué licencia
tiene esta parte, en este formato, en este territorio, para este uso?"***. Un
inventario con un solo campo `license` por repo **no puede representar 6 de los
16 repos `NOASSERTION` de esta KB**.

**Los 6 ejes, con el repo testigo verificado y la pregunta que hay que hacer:**

| # | Eje | Testigo | Pregunta al cliente |
|---|-----|---------|---------------------|
| 1 | **Directorio** | `PostHog/posthog` (`ee/`), `SkyworkAI/Matrix-Game` (`Matrix-Game-4/` Apache-2.0 vs raíz MIT) | ¿Qué subárbol vamos a usar y a distribuir? |
| 2 | **Tipo de medio** | `luanti-org/luanti`: código LGPL-2.1+, texturas/sonidos CC-BY-SA 3.0, Lua MIT — **en un solo archivo** | ¿Nos llevamos los assets o sólo el código? |
| 3 | **Archivo** | `MinLL/SkyrimNet-GamePlugin`: mod propietario con `SkyrimNetApi.psc` en **MIT** | ¿Integramos contra una API o empaquetamos el producto? |
| 4 | **Territorio** | `Tencent-Hunyuan/HY-World-2.0`: *no aplica en EU, UK ni Corea del Sur* | ¿En qué jurisdicciones se publica el juego? |
| 5 | **Campo de uso** | `AnkleBreaker-Studio/unity-mcp-server`: prohibida la reventa como herramienta/producto/servicio; permitido el consulting alrededor | ¿El software es el valor principal del entregable o un componente? |
| 6 | **Binario vs fuente** | `MonoGame/MonoGame` Ms-PL §3(D): binario libre, **fuente sólo bajo Ms-PL** | ¿Entregamos binario o código fuente al cliente? |

**Procedimiento (medio día sobre un stack ya inventariado):**

```bash
# 1. Badge + metadatos en una llamada (NO es prueba de licencia)
gh api -X GET search/repositories -f q="repo:$SLUG"   --jq '.items[]|"\(.full_name)|\(.stargazers_count)|\(.license.spdx_id)|\(.archived)|\(.pushed_at)|\(.default_branch)"'

# 2. Lectura de bytes con las 11 variantes de nombre (HEAD resuelve la rama default solo)
for f in LICENSE LICENSE.txt LICENSE.md License.txt license.txt LICENCE          COPYING COPYING.txt LICENSE-MIT LICENSE-APACHE NOTICE; do
  curl -s -o /tmp/l -w "$f %{http_code} %{size_download}\n"     "https://raw.githubusercontent.com/$SLUG/HEAD/$f"
  head -c 200 /tmp/l   # ← la cabecera, para identificar la familia
done
```

**Los tres discriminadores que convierten bytes en veredicto:**

1. **Bytes dentro de una banda canónica** (MIT ~1.100 · Ms-PL ~3.900 · Apache
   ~11.350 · MPL ~16.700 · CC-BY ~18.650 · LGPL-2.1 ~26.400 · AGPL ~34.500 ·
   GPL-3.0 ~35.200) ⇒ familia confirmada.
2. **Bytes muy por debajo** de la banda ⇒ **archivo puntero**: seguir el puntero
   (`ml-agents` 572 B, `UnrealMLAgents` 609 B, `o3de` 1475 B — los tres son
   permisivos, ninguno contiene su licencia).
3. 🆕 **Bytes fuera de TODA banda** ⇒ **archivo compuesto**: buscar los
   **encabezados de sección**, no leer la cabecera del archivo
   (`luanti` 8793 B, `love2d` 74.927 B, `0ad` 3049 B, `AnkleBreaker` 3068 B).
   ⚠️ **Éste es el eje que atrapa al lector apurado:** las primeras líneas del
   `LICENSE.txt` de Luanti hablan de **CC-BY-SA** porque la sección de arte va
   primera; el código, LGPL-2.1+, está en la línea 114.

**Salida del ejercicio:** no una columna `license`, sino
`license · scope · formato · territorio · campo_de_uso · notas`. Es la forma
mínima que puede representar el stack real de un juego.

🟢 **Por qué es entregable facturable y no higiene interna:** sobre las tablas de
esta propia KB, el método produjo en dos passes **4 reclasificaciones correctas
sobre 4 alertas**, **1 rechazo revertido** (`elements` era MPL-2.0, no AGPL-3.0),
**3 repos más permisivos de lo publicado** (O3DE, `elements`, C2PA) y **2
licencias propias escondidas detrás de un badge** (AnkleBreaker, HY-World 2.0).
Sin una sola dependencia nueva y sin acceso privilegiado.

---

## 🆕 Receta 15: *Gate* de licencia por región en el pipeline de build

**Para qué.** Descubrimos este pass que **una licencia puede caerse por
jurisdicción**: la de `HY-World 2.0` declara que **no se aplica en la Unión
Europea, el Reino Unido ni Corea del Sur**. Un estudio con un solo build y varias
tiendas **no tiene hoy ninguna forma de notar eso** hasta que lo nota legal.

**Patrón, 2–3 días:**

1. **Manifiesto por componente** (YAML junto al lockfile), un registro por
   dependencia con los 6 campos de la Receta 14. Mínimo viable:
   ```yaml
   - slug: Tencent-Hunyuan/HY-World-2.0
     license: LicenseRef-Tencent-HY-World-2.0-Community
     osi: false
     territory_excluded: [EU, UK, KR]
     scope: weights+code
     deliverable: binary-only
   ```
2. **Gate en CI**: el job de release recibe la lista de **mercados de
   lanzamiento** y falla si algún componente excluye uno de ellos. Es un `for`
   sobre dos listas; no hace falta herramienta.
3. **Sustituto declarado por adelantado**, no buscado en la crisis. Para world
   models: `SkyworkAI/Matrix-Game` (MIT en raíz, **Apache-2.0 en
   `Matrix-Game-4/`**, que es la versión que un estudio usaría) y
   `microsoft/mineworld` (MIT). ⚠️ **la licencia de los *pesos* sigue sin
   verificar** en los dos casos (`huggingface.co` no resuelve en este entorno,
   4º pass): el gate cubre el código, **no los pesos**, y eso hay que escribirlo
   en el manifiesto como riesgo abierto, no omitirlo.
4. **Lo mismo para el campo de uso**: si el entregable al cliente es la
   herramienta misma, `AnkleBreaker Open License` §3 la bloquea; si es consulting
   alrededor, está expresamente permitida. **El gate necesita saber qué se
   factura**, y por eso este paso se decide con el equipo comercial, no con el
   de ingeniería.

🟢 **Dónde encaja en la rotación:** este gate es la pieza que faltaba entre la
Receta 10 (¿la etiqueta es correcta?) y la Receta 14 (¿cuál es el alcance?). La
secuencia completa es **10 → 14 → 15**: verificar, acotar, **y hacer que el
pipeline lo recuerde solo**.

---

## 🆕 Receta 16: *Gate* de licencia para **packs de skills y prompts** — la ruta de contaminación que la Receta 15 no ve

**Problema, y es nuevo.** La Receta 15 pone un gate de licencia en CI sobre el
**árbol de dependencias**: lee lockfiles, manifests y SPDX de paquetes. Es
correcta y no alcanza. El activo que se volvió viral en gaming es el **pack de
skills** — directorios de `.md` con instrucciones de agente — y **entra al repo
del cliente con un `cp -r`**: sin lockfile, sin manifest, sin import, invisible
para todo gate que mire dependencias.

Medido en este pass sobre los packs nuevos de gaming con >400★: **3 de 6 son
copyleft** (`thedivergentai/Game-Dev-Agentic-Skills` LGPL-3.0 983★,
`jaylfc/taOS` AGPL-3.0 609★, `op7418/guizang-game-skill` AGPL-3.0 431★).

**Honestidad sobre el alcance de la afirmación:** que un prompt en markdown sea
"software" a efectos de la AGPL-3.0 **no está resuelto**, y esta receta no lo
asume. El riesgo que mitiga es el **de aceptación del entregable**: un cliente
corporativo con gate de licencias rechaza un archivo AGPL-3.0 en su repo sin
esperar jurisprudencia.

### Implementación

**Paso 1 — inventario de packs, no de paquetes.** Todo directorio que contenga
`SKILL.md`, `skills/`, `.claude/`, `AGENTS.md` o `*.skill.md` es un pack, venga
de donde venga.

```bash
#!/usr/bin/env bash
# gate-skills.sh — corre en CI, junto al gate de la Receta 15
set -euo pipefail
PROHIBIDAS='AGPL-3.0|LGPL-3.0|LGPL-2.1|GPL-2.0|GPL-3.0|CC-BY-NC|SSPL|BUSL'
fail=0
# 1) packs de skills que viven en el repo
while IFS= read -r d; do
  # el grant de un pack es el LICENSE más cercano hacia arriba
  lic=""
  p="$d"
  while [ "$p" != "." ] && [ -n "$p" ]; do
    for f in LICENSE LICENSE.txt LICENSE.md License.txt license.txt LICENCE COPYING; do
      [ -f "$p/$f" ] && { lic="$p/$f"; break 2; }
    done
    p=$(dirname "$p")
  done
  if [ -z "$lic" ]; then
    echo "🔴 SIN GRANT: $d  (ningún LICENSE en la cadena de directorios)"; fail=1; continue
  fi
  # firma por bytes + encabezado (ver agents/top.md)
  b=$(wc -c < "$lic")
  if [ "$b" -lt 50 ]; then
    echo "🔴 ARCHIVO FANTASMA: $lic son $b B — ver el trap de los 14 bytes"; fail=1; continue
  fi
  if head -40 "$lic" | grep -qiE 'AFFERO|LESSER GENERAL PUBLIC|GNU GENERAL PUBLIC'; then
    echo "🔴 COPYLEFT en pack de skills: $d → $lic ($b B)"; fail=1
  fi
done < <(find . -type d \( -name skills -o -name '.claude' \) -not -path './.git/*')

# 2) ningún .md del repo debe declarar una licencia prohibida en su propio header
grep -rlEi "SPDX-License-Identifier: *($PROHIBIDAS)" --include='*.md' . 2>/dev/null \
  | sed 's/^/🔴 SPDX prohibido en markdown: /' | tee /dev/stderr | grep -q . && fail=1

exit $fail
```

**Paso 2 — la regla de los 3 bytes que hace falta conocer.** El gate de arriba
usa dos discriminadores derivados en este pass y en el anterior:

| Señal | Qué significa | Por qué el gate la necesita |
|-------|---------------|----------------------------|
| **bytes < 50** | el cuerpo de un 404 de `raw.githubusercontent.com` son **14 B** (`404: Not Found`) | sin esto, un archivo inexistente pasa como licencia válida |
| **bytes ≈ 7.650 + encabezado "LESSER"** | **LGPL-3.0**, que es un **suplemento** y **no embarca la GPL-3.0** que incorpora | un gate que sólo mire tamaño ve 7.650 B, lo compara con la banda de copyleft (≥26.400) y **lo deja pasar** |
| **bytes idénticos al `LICENSE` de la raíz** | copia de packaging, **no** partición del grant | evita 2 falsas alarmas de cada 4 (tasa medida en este pass) |

**Paso 3 — el pack que se recomienda usar, y por qué.**
[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)
(**Apache-2.0**, `LICENSE` 11.395 B + `NOTICE` 883 B, **9.929★, 1.013 forks**):
79 skills + router para Godot, Unity, Unreal, Roblox, three.js, Phaser y 6
engines más, *"checked on the real engines"*. **Su `NOTICE` es parte del valor
del entregable**, no un costo: declara que todas las skills son obra original
escrita desde documentación primaria y que *"no text or code was copied"* de
otras colecciones, más disclaimer de marcas de los 11 engines. Apache-2.0 §4(d)
obliga a propagarlo ⇒ **se entrega la atestación de procedencia junto con el
código**, que es justo lo que un cliente con ansiedad de IP quiere firmar.

**Paso 4 — alternativa si el cliente exige MIT puro:** `coop-anything` (MIT) y
`bot-crossing` (MIT) para las piezas que cubren; para profundidad de Godot,
`Game-Dev-Agentic-Skills` es técnicamente el mejor (99 skills, 27 blueprints de
género) y está **fuera de la ruta permisiva** por su LGPL-3.0: hay que decirlo y
no usarlo, no usarlo y no decirlo.

**Esfuerzo:** 1-2 días para el gate; 0,5 día por repo de cliente para el barrido
inicial. **Encaja con:** Recetas 10, 14 y 15 — la secuencia completa es
**10 (verificar) → 14 (acotar) → 15 (gate de build) → 16 (gate de prompts)**.

---

## 🆕 Receta 17: Auditoría de grant **por enumeración**, no por sonda — y el inventario de componentes vendorizados

**Problema.** Las Recetas 10 y 14 verifican licencias **sondeando nombres de
archivo**: se pide `LICENSE`, `LICENSE.txt`, `License.txt`… de una lista. Esa
lista tiene un sesgo invisible desde adentro: **es exactamente tan completa como
la imaginación de quien la escribió.** El pass anterior auditó
`SkyworkAI/Matrix-Game` con sondas, encontró 2 archivos de licencia y escribió
que *no podía afirmar* que no hubiera más. Había **7**, y **3 de las rutas no
eran adivinables** (nadie iba a sondear `Matrix-Game-4/licenses/MG4CF-LICENSE`).

> **Una sonda sólo puede confirmar lo que ya sospechabas. Sólo la enumeración te
> dice lo que te faltaba.**

### Implementación

**Paso 1 — enumerar, no adivinar.**

```bash
SLUG=SkyworkAI/Matrix-Game
gh api -X GET search/code -f q="repo:$SLUG filename:LICENSE" --jq '.items[].path'
# Matrix-Game-4/licenses/MG4CF-LICENSE
# Matrix-Game-4/licenses/TAEHV-LICENSE
# Matrix-Game-4/matrix_game/web/mediamtx-reader.LICENSE
# LICENSE
# Matrix-Game-4/LICENSE
# Matrix-Game-3/LICENSE.txt
# Matrix-Game-1/GameWorldScore/LICENSE
```

⚠️ **Dos trampas del canal, medidas:** (a) `filename:LICENSE` **matchea código
también** (`tools/ci_unity_license.py`, `build/extract-licenses.sh`) — filtrar
por ruta/extensión antes de contar; (b) repetir la consulta con
`filename:LICENCE`, `filename:COPYING` y `filename:NOTICE`, porque el índice
matchea el nombre que se le pide.

**Paso 2 — buscar el inventario de terceros, que es el eje que ninguna sonda de
licencia encuentra.**

```bash
for f in THIRD_PARTY_NOTICES.md THIRD_PARTY_NOTICES NOTICE CREDITS.md; do
  curl -sS -w "|%{http_code}" "https://raw.githubusercontent.com/$SLUG/HEAD/$f"
done   # descartar todo lo que no sea 200 (ver el trap de los 14 bytes)
```

Para Matrix-Game-4 ese archivo lista **11 componentes vendorizados** y encabeza
con *"The project-level Apache-2.0 license does not replace the licenses
below"*. Entre ellos: `recastnavigation` (**zlib**), Jolt Physics (MIT),
[madebyollin/taehv](https://github.com/madebyollin/taehv) (MIT), stb
(dual-license) y —el que muerde— **audio de racing bajo CC0 y CC BY 3.0 con
obligación de retener `audio/CREDITS.md`**.

**Paso 3 — resolver cada archivo con el discriminador de byte-identidad.**

```bash
root_bytes=$(curl -sS "https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE" | wc -c)
# para cada ruta enumerada:
#   bytes == root_bytes  -> copia de packaging, NO es partición. No leer.
#   bytes != root_bytes  -> leer el encabezado. Es un grant distinto.
#   bytes < 50           -> 404 fantasma. Descartar.
```

**Tasa medida en este pass** sobre los 12 repos más recomendados de esta KB:
**4 de 12** tenían un grant que la ficha plana no representaba, y **2 de esos 4
hallazgos eran falsas alarmas** que el discriminador de byte-identidad separó sin
una lectura extra. El hallazgo real más caro: **`limbonaut/limboai`, publicado
como "MIT" plano en dos archivos de esta KB, es MIT para el código y
CC BY 4.0 para el logo y para los assets gráficos del proyecto demo** — y el
demo es justamente lo que un estudio forkea como punto de partida.

**Paso 4 — cerrar la licencia de los pesos sin acceder a Hugging Face.** Para
cualquier modelo del entregable:

```bash
curl -sS "https://raw.githubusercontent.com/$SLUG/HEAD/README.md" \
  | grep -iE "pre-trained from|base model|backbone|fine-tuned from|initialized from"
```

Porque **un modelo derivado no puede ser más permisivo que su backbone**.
Aplicado a `THUSI-Lab/GameScaling` devuelve, literal: *"The models are continued
pre-trained from **Qwen3.5**, which is also **Apache 2.0**"* ⇒ **pesos
Apache-2.0, verificado**, el primer grant de pesos cerrado en la historia de
esta KB. Si el README **no** lo declara y el modelo es entrenado desde cero, el
resultado correcto es *"grant de pesos no verificable por este canal"* escrito
en el entregable — y no una inferencia.

**Entregable:** una tabla por repo con `ruta | bytes | grant | ¿se distribuye?`,
más una fila por componente vendorizado y una fila por artefacto de modelo. Es
la Receta 14 (6 ejes, hoy **7** con *por dependencia vendorizada*) pero
**completa en vez de muestreada**.

**Esfuerzo:** 1 día por stack. **Encaja con:** 10 → 14 → **17** → 15/16. La 17
va **antes** de los gates, porque es la que produce la lista contra la que los
gates corren.

---

## 🆕 Receta 18: Clasificación de audiencia por edad **antes** del sprint de disclosure del Art. 50

**Problema.** La Receta 7 trata el deadline del **2-dic-2026** como un sprint de
inventario-y-etiquetado sobre todos los sistemas AI del catálogo. El análisis de
**WH Partners** (*"Same NPC, Different Rules: How a Player's Age Changes Their
Responsibilities Under the AI Act"*) agrega el discriminador que faltaba: **la
obligación depende de la audiencia.** Un juego **single-player dirigido a
adultos** puede **no** necesitar etiquetar el diálogo de un NPC; el **mismo NPC**
en un título con audiencia de menores sí.

⇒ Etiquetar todo no es "ir a lo seguro": es **gastar ingeniería en filas que no
la necesitan** mientras quedan sin resolver las que sí, con 11 días de plazo.

### Implementación

**Paso 1 — agregar una columna al inventario de la Receta 7**, antes de tocar
una línea de código:

| Título | Sistema AI | Audiencia declarada (PEGI/ESRB) | ¿Interacción con el jugador? | Obligación Art. 50 | Trabajo |
|--------|-----------|--------------------------------|------------------------------|--------------------|---------|
| *(ejemplo)* RPG single-player | NPC con LLM | PEGI 18 | sí, sólo texto | **a evaluar** — WH Partners sugiere que puede no requerir etiqueta | registro + decisión fechada y firmada |
| *(ejemplo)* mobile F2P | NPC con LLM | PEGI 7 | sí | **sí** | etiqueta + capa de runtime |
| *(ejemplo)* cualquiera | upscaling de texturas en build | — | **no** | **no** (herramienta de desarrollo) | sólo registro |

**Paso 2 — cruzar con la obligación de NA, que es por reloj y no por edad de
clasificación.** Connecticut (PA 26-15) exige recordatorio de que se habla con
una AI **≥1 vez/hora para menores y ≥1 vez/3 horas para adultos**. ⇒ **las dos
jurisdicciones piden cosas distintas del mismo dato**: EMEA usa la edad para
decidir **si** hay obligación; NA la usa para decidir **con qué frecuencia**
cumplirla. Una sola implementación sirve para las dos **sólo si la edad es un
parámetro de configuración y no una constante de build**. Es exactamente la capa
de la Receta 13, con la edad promovida a entrada.

**Paso 3 — dimensionar la exposición por jurisdicción antes de decidir cuánto
invertir.** Las cifras no son comparables y por eso la decisión es económica:

| Jurisdicción | Techo de sanción | Estado |
|--------------|------------------|--------|
| **EU** (Art. 5, prácticas prohibidas — p. ej. NPC que empuja al gasto) | **€35 M o 7% de facturación global** | vigente |
| **EU** (Art. 50, transparencia) | régimen de multas del Acta | **2-dic-2026** para sistemas ya en mercado |
| **Corea del Sur** (AI Basic Act) | **KRW 30 M** (~US$ 20 mil), sólo 3 tipos de incumplimiento, **gracia ≥1 año** | vigente 22-ene-2026 |
| **China** (CAC) | registro **previo** del servicio de AI generativa | vigente; **>550 servicios registrados** a mediados de 2026 |
| **Japón** | sin penalidades (enfoque por principios) | AI Basic Plan nuevo del **14-jul-2026** |

**Seis órdenes de magnitud entre el techo europeo y el coreano, para un mismo
título que publica el mismo día en los dos mercados.** La conclusión no es
ignorar Corea: es que **el presupuesto de compliance se asigna por exposición
medida**, y China no es una multa sino un **lead time** que hay que meter en el
cronograma de lanzamiento.

**Paso 4 — documentar la decisión, no sólo la implementación.** Para cada fila
donde se concluye "no hay obligación", el entregable es un **registro fechado
con el razonamiento y la fuente**. Si el criterio de la Comisión se endurece, lo
que protege al cliente es haber decidido con fundamento en una fecha, no haber
acertado.

**Esfuerzo:** 2-3 días de clasificación para un catálogo mediano; es lo que
libera semanas de ingeniería. **Encaja con:** va **antes** de la 7 y de la 13.

---

## 🆕 Receta 19: QA autónomo con un agente de playtesting open source — **multi-engine, Apache-2.0**

**Caso de uso**: un estudio con un build jugable que necesita cobertura de
regresión sobre niveles y progresión, y no tiene equipo de QA para repetirlo en
cada build.

**Por qué ahora**: hasta este pass, la Receta 9 (QA medido) dependía de
`lmgame-org/GamingAgent`, **congelado desde 2025-11-16**, y de entornos RL que
hay que entrenar por juego. **Apareció la pieza que faltaba**:
[ramenvr/autopilot](https://github.com/ramenvr/autopilot) — **Apache-2.0**
(`LICENSE`, 11358 B), 881★, commit de hoy — un agente de playtesting que
**aprende el juego y mejora corrida a corrida**, con soporte **UE 5.4–5.8,
Unity 6, Godot 4 y Roblox Studio** en Windows y macOS.

🟢 **Verificado que el grant cubre fuente real, no un envoltorio de descarga:**
651 archivos versionados, `plugin/` de 10 MB, **50 `.cpp` / 24 `.h` / 81 `.cs` /
47 `.gd` / 156 `.py`** y un `.uplugin`.

**Stack**:
```
build jugable del cliente (UE5 / Unity 6 / Godot 4 / Roblox Studio)
    ↓ plugin Autopilot instalado en el proyecto
ramenvr/autopilot (Apache-2.0)
    ├── modo plugin        → exploración autónoma, aprende entre corridas
    └── modo MCP           → el agente de codegen (Claude Code / Codex) PIDE
                              una sesión de playtest y LEE el resultado
    ↓ salida
repro steps + estado al fallo
    ↓
LMGame Bench / escenarios propios   ← la capa de MEDICIÓN de la Receta 9
    ↓
gate en CI: regresión de progresión por build
```

**Cómo conectar**:
1. **Instalar de fuente, no el binario, si el cliente exige auditabilidad.**
   ⚠️ El camino por defecto del README **descarga builds precompilados de
   `tryaura.dev`**; el repo soporta compilar desde fuente para Unreal
   explícitamente. Para un entregable con revisión de seguridad, **compilar**:
   el grant Apache-2.0 cubre la fuente, no las condiciones del sitio de descarga.
2. **Empezar por el MCP, no por el plugin.** El valor inmediato no es "QA
   automático": es que **el agente que escribe el código pueda probar su propio
   cambio** antes de abrir el PR. Eso cierra el loop de las Recetas 6 y 11.
3. **Medir con la Receta 9, no con el vendor.** ⚠️ Las cifras de Ramen (**43%
   más preciso**, **2× más rápido**, **7/7 vs 5/7** en un benchmark de 7 tareas
   de Unreal) **son del vendor y no están verificadas independientemente**. Se
   citan como lo que el proyecto declara; el número que va a la propuesta es el
   medido sobre el juego del cliente.
4. **Definir qué es un fallo antes de correrlo.** Un agente que explora encuentra
   *comportamiento inesperado*, no *bugs*. Sin criterio de aceptación escrito, la
   salida es una lista que nadie tríaga y el proyecto muere en la semana 3.

**Tiempo estimado**: **3-5 días** para el primer loop MCP sobre un build
existente; **2-3 semanas** para el gate de regresión en CI.

**Encaje regional**: 🟢 **Fuerte en APAC y NA.** En APAC conecta directo con la
práctica ya declarada por los estudios japoneses (**prohibido que salidas crudas
de AI lleguen al producto sin revisión**): un agente de QA es AI **que no toca el
contenido del jugador**, así que **no dispara ni disclosure ni backlash**. En NA
cae del lado exento de la política de Steam (herramienta de desarrollo).

---

## 🆕 Receta 20: Auditoría de licencias, **versión corregida** — el checksum tríaga, el íncipit dicta

**Caso de uso**: el mismo de las Recetas 10, 14 y 17 — auditar el grant de un
stack de gaming. **Esta receta no las reemplaza: les corrige tres defectos
medidos** que producen falsos negativos.

**Por qué existe**: el *checksum de bytes* es la técnica estrella de esta KB y
este pass la rompió en tres puntos distintos, todos reproducibles.

### Los tres defectos, con el repo donde se midió cada uno

| Defecto | Medición | Falso resultado que produce |
|---------|----------|-----------------------------|
| **Apache-2.0 tiene DOS valores válidos** | **11358 B** con `APPENDIX: How to apply` (`open_spiel`, `mujoco`, `autopilot`) vs **10173/10174 B** sin apéndice (`bevy`, `libgdx`). **Δ = 1.185 B = el bloque del apéndice** | 🔴 **Falso negativo**: el checksum heredado (`Apache~11350`) marca a **bevy y libgdx** como "no Apache" — dos de los engines más usados del mundo |
| **Un conteo POR ENCIMA del canónico es un hallazgo** | **15057 B** en `NVIDIA/Audio2Face-3D-training-framework` = Apache-2.0 **+** un inventario `PORTIONS LICENSED AS FOLLOWS` con **3 dependencias vendorizadas MIT y su ruta** (`audio2face/deps/charsiu/`, `.../motion_diffusion_model/`) | 🔴 **La enumeración de la Receta 17 no lo caza**: encuentra **UN** archivo de licencia y concluye **un** grant. El inventario vive **dentro** del `LICENSE`, no en archivos separados |
| **El checksum no distingue un grant hecho a medida** | **9977 B** = `Defold License 1.0`, a **196 B** del Apache sin apéndice, y es **Apache verbatim + una restricción de campo de uso** | 🔴 **Falso positivo**: "pesa como Apache" ⇒ se aprueba un grant **que no es open source** |

### El 8º eje de partición: **por rama**

```
Unity-Technologies/ml-agents — el MISMO archivo, el MISMO repo:
  develop (rama DEFAULT) → LICENSE.md =    572 B  (aviso corto de Apache)
  main                   → LICENSE.md = 11.324 B  (texto completo)
```
🔴 Leer sólo `HEAD` (que resuelve la default) y concluir *"cabecera-puntero, no
el texto completo"* es lo que esta KB publicaba. **El texto completo existe, en
otra rama.** Y esos 572 B **no son un grant deficiente**: son el **boilerplate
que Apache-2.0 recomienda en su propio apéndice** — el mismo bloque que `bevy` y
`libgdx` omiten.

### Implementación

```bash
# audit-grant.sh — reemplaza el núcleo de la Receta 10
SLUG="$1"

# 1) CANAL 1: existencia + badge + ★ + archived + pushed_at
gh api -X GET search/repositories -f q="repo:$SLUG"
#    NOASSERTION / null  -> NO es un veredicto: es la AUSENCIA de uno.
#    Resolver SIEMPRE por byte-read, y EN LAS DOS DIRECCIONES.

# 2) CANAL 3 primero (enumerar, no sondear)
gh api -X GET search/code -f q="repo:$SLUG filename:LICENSE"
#    bevy -> 164 archivos (doble grant replicado por crate)
#    defold -> 37 (incl. COMPLYING_WITH_LICENSES.md, TOOLS_LICENSES.md)
#    total_count: 0 -> ver el paso 5

# 3) CANAL 2 por rama, NO sólo HEAD  <-- EL CAMBIO DE ESTA RECETA
for BR in HEAD main master develop; do
  for F in LICENSE LICENSE.md LICENSE.txt LICENCE LICENSE-MIT LICENSE-APACHE \
           COPYING COPYING.txt license.txt LICENSE.rst NOTICE; do
    curl -sL -o /tmp/l -w "$BR/$F %{http_code} " \
      "https://raw.githubusercontent.com/$SLUG/$BR/$F"
    wc -c < /tmp/l; sha256sum /tmp/l    # <-- dedupe POR HASH, no por rama
  done
done
#    < 50 B           -> 404 fantasma (el cuerpo "404: Not Found" son 14 B)
#    tomar el texto MAS LARGO como el operativo

# 4) Los tres discriminadores que el conteo NO resuelve
head -c 200 /tmp/l                      # a) EL INCIPIT MANDA. "Defold License"? "Ms-PL"?
grep -c "APPENDIX: How to apply" /tmp/l # b) explica 11358 vs 10173 en Apache
awk '/END OF TERMS AND CONDITIONS/{f=1} f' /tmp/l   # c) TODO lo que viene despues
                                        #    son CLAUSULAS ANADIDAS. Leerlas.

# 5) Si no hay NINGUN archivo de licencia: NO es permisivo por defecto
#    htdt/godogen_assets -> 69 archivos versionados, 0 licencias, 2 canales de acuerdo
#    SIN GRANT = PROHIBIDO. Exclusion dura, no "a revisar".
```

### ⚠️ Defecto del instrumento que hay que conocer: `raw` aliasea `master` → `main`

`ml-agents` **no tiene** `refs/heads/master` y aun así
`raw/.../master/LICENSE.md` devuelve **200 con los bytes de `main`**; una rama
inventada devuelve **404**. ⇒ el bucle de arriba **cuenta el mismo archivo dos
veces**, y *"lo encontré en master"* **no prueba que `master` exista**. Por eso
el `sha256sum`: **deduplicar por contenido, no por nombre de rama.**

### El resultado que esta receta produce y las anteriores no

| Repo | Badge | Veredicto real por byte-read | Dirección |
|------|-------|------------------------------|-----------|
| `cocos/cocos-engine` | `NOASSERTION` | **MIT** (1164 B = 2 líneas de copyright) | 🟢 permisivo detrás del badge |
| `panda3d/panda3d` | `NOASSERTION` | **BSD-3-Clause** (1569 B, se auto-declara en prosa al final) | 🟢 permisivo detrás del badge |
| `bevyengine/bevy` | `Apache-2.0` | **MIT *o* Apache-2.0** (164 archivos de licencia) | 🟢 **el badge SUB-declara el grant** |
| `defold/defold` | `NOASSERTION` | 🔴 **`Defold License 1.0`**, field-of-use | 🔴 restrictivo |
| `minerllabs/minerl` | `NOASSERTION` | 🔴 **CC-BY-NC-SA 4.0** | 🔴 **NonCommercial** |
| `htdt/godogen_assets` | `null` | 🔴 **ningún grant** | 🔴 prohibido |

> 📐 **La regla de una línea, para copiar a toda la familia de KBs:**
> **el badge no es el grant, el conteo de bytes no es el grant, y la rama default
> no es el repo.** El grant es el texto, y hay que leerlo — en todas las ramas y
> en todos los archivos que la enumeración devuelva.

**Tiempo estimado**: **medio día** sobre un stack ya inventariado; **1 día** si
hay que enumerar por rama en más de 20 repos.

---

## 🆕 Receta 22: **Triaje provider vs deployer** — el paso 0 que le falta a la Receta 7

**Problema que resuelve:** la Receta 7 arranca un sprint de marcado del Art. 50(2) con
el reloj del 2-dic-2026 encima. Las fuentes del cycle 9 muestran que ese plazo es
**mucho más angosto** de lo que el pánico de calendario sugiere, y correr el sprint sin
triar antes puede significar **vender once días de urgencia por un deber que no le
aplica al cliente**.

**Los cuatro hechos que acotan el alcance:**

1. El plazo 2-dic-2026 cubre **sólo el marcado legible por máquina del PROVEEDOR
   (Art. 50(2))**, y **sólo** para sistemas puestos en el mercado **antes del 2-ago-2026**.
2. Sistemas puestos en el mercado **desde el 2-ago-2026: sin gracia**, cumplen al lanzar.
3. Los deberes del **deployer NO se pospusieron**: rigen desde el 2-ago-2026.
4. El **contenido sintético generado antes del 2-ago-2026 NO se marca retroactivamente**.

### Implementación

**Fase 0 — ¿El cliente es provider o deployer?** (una pregunta, cambia todo el proyecto)

| Si el cliente... | Entonces es | Y le aplica |
|---|---|---|
| Entrena/ajusta y **pone en el mercado** un modelo generativo propio | **Provider** | Art. 50(2): marcado legible por máquina. **Es el único que mira el reloj del 2-dic.** |
| Usa un modelo de un tercero (API o pesos) dentro de su juego | **Deployer** | Art. 50(1) avisar que se interactúa con IA; Art. 50(4) etiquetar deepfakes. **No** el 50(2) del proveedor. |
| Ambas cosas en distintos componentes | **Las dos** | Triar **por componente**, no por empresa |

> La mayoría de los estudios de videojuegos cae en la **segunda fila**. Decirlo de
> entrada reduce el alcance del proyecto — y es exactamente por eso que gana el proyecto
> siguiente.

**Fase 1 — Inventario con fecha de puesta en el mercado.** Para cada sistema con IA:
`nombre | provider o deployer | fecha de puesta en el mercado | ¿antes del 2-ago-2026? | artículo aplicable`.
La columna de fecha decide si hay prórroga o si la obligación ya venció al lanzar.

**Fase 2 — Clasificación de riesgo (y la buena noticia).** La Comisión sostiene que
**en principio los videojuegos con IA no tienen obligación** bajo el AI Act: pathfinding,
balanceo y entrenamiento de NPC son **riesgo mínimo**. Marcarlos como tales, por escrito
y con fundamento, **es parte del entregable**.

**Fase 3 — El control que sí es urgente y no es de transparencia:** buscar **NPCs
diseñados para empujar gasto in-game**. Eso no es "alto riesgo", es **prohibido por el
Art. 5**, con multas de hasta **35 M€ o 7%** de facturación global, y **no tiene plazo de
gracia ninguno**. Si aparece algo así en el inventario, **sube de prioridad por encima
de todo el sprint de marcado**.

**Fase 4 — Elegir el mecanismo de marcado mirando a 2027, no a diciembre.** Los
firmantes del Código de Buenas Prácticas de Transparencia (junio 2026, declarado
adecuado por la Comisión; guidelines finales ~30-jul-2026) deben montar un **mecanismo
interoperable después de diciembre**. Un marcado elegido a las apuradas ahora puede
tener que rehacerse: conviene verificarlo contra ese requisito **antes** de implementarlo.

**Qué entregar:** una tabla de una página por sistema — *artículo aplicable, fecha que
manda, qué hay que hacer, qué explícitamente no hay que hacer*. La última columna
(incluido *"los assets generados antes del 2-ago-2026 no se re-marcan"*) suele ser la
que más tiempo ahorra.

---

## 🆕 Receta 23: *Gate* de **Business Source License y Change Date** en la selección de infraestructura

**Problema que resuelve:** las Recetas 10/14/15/20/21 cazan copyleft y ausencia de
licencia. **Ninguna caza una licencia *source-available* con tope de uso**, que es el
modo en que hoy se distribuye la infraestructura de juego más atractiva técnicamente.
El caso medido: `clockworklabs/SpacetimeDB`, **25.570 ★**, que GitHub reporta como
`NOASSERTION` y que en realidad es **BSL 1.1 con tope de UNA instancia en producción**.

**Por qué los gates anteriores no lo ven:** BSL no es copyleft (no obliga a abrir nada),
no es ausencia de licencia (el archivo está completo y es explícito), y su byte-count
(42.562 B) no coincide con ninguna firma conocida. Pasa los tres filtros existentes.

### Implementación

**Paso 1 — Disparadores.** Marcar para lectura manual **cualquier** dependencia de
infraestructura cuyo `spdx_id` sea `NOASSERTION`, o cuyo `LICENSE` contenga alguna de:

```
Business Source License
Change Date
Additional Use Grant
Licensed Work
Change License
Functional Source License
Elastic License
Server Side Public License
```

**Paso 2 — Extraer los tres parámetros que deciden** (no el nombre de la licencia):

| Parámetro | Pregunta | SpacetimeDB (medido 2026-11-21) |
|---|---|---|
| **Additional Use Grant** | ¿Qué uso se permite HOY? | **Máximo 1 instancia en producción**; prohibido ofrecer *Database Service* |
| **Change Date** | ¿Cuándo cambia? | **2031-11-20** |
| **Change License** | ¿A qué cambia? | **AGPL-3.0 con excepción de linking** |

**Paso 3 — La prueba que importa: proyectar el grant contra el ÉXITO del proyecto.**
No preguntar *"¿puedo usarlo?"* sino **"¿sigo adentro del grant cuando esto escale?"**.
SpacetimeDB se usa legítimamente con una instancia; **el día que el juego anda bien y se
levanta la segunda, el proyecto sale del grant**. Un riesgo que se dispara con el éxito
es peor que uno que se dispara con el fracaso: llega cuando ya no hay tiempo de migrar.

**Paso 4 — Chequear partición por subdirectorio.** El `LICENSE.txt` de SpacetimeDB
declara licencias por subdirectorio (§2) **y** que ante conflicto gobierna la base —
**las dos cosas a la vez**, lo cual es contradictorio. Ante una cláusula así, documentar
la lectura **conservadora** (la base gobierna todo) como la única defendible.

**Paso 5 — Sustituir, no negociar.** Alternativas ya verificadas por esta KB:

| En lugar de | Usar | Licencia | Nota |
|---|---|---|---|
| SpacetimeDB | [heroiclabs/nakama](https://github.com/heroiclabs/nakama) | **Apache-2.0** | Default de esta KB |
| idem | [TaloDev/backend](https://github.com/TaloDev/backend) | **MIT** (`LICENSE`, 1.074 B) | Si el cliente no acepta Apache-2.0 |
| idem | [NamazuStudios/elements](https://github.com/NamazuStudios/elements) | **MPL-2.0** (`LICENSE.txt`, 16.726 B) | Copyleft **por archivo**: hostearlo no obliga a abrir el juego |

**Qué entregar:** por cada dependencia marcada, una ficha de cinco líneas — *grant de
hoy, Change Date, Change License, en qué escenario de crecimiento se rompe, con qué se
reemplaza*. La cuarta línea es la que convence a un CTO.

---

## 🆕 Receta 24: QA determinista con `godot-mcp` + inyección de input — la pieza que le faltaba a la Receta 9

**Problema que resuelve:** la Receta 9 mide agentes que juegan con LMGame Bench, pero
su bucle de QA sobre Godot dependía de MCP de edición de escena, **sin una forma
reproducible de inyectar input ni de leer estado de juego en vivo**. Sin determinismo no
hay regresión: una corrida que no se puede repetir no sirve como test.

**La pieza nueva, verificada hoy:**
[satelliteoflove/godot-mcp](https://github.com/satelliteoflove/godot-mcp) — **MIT**
(`LICENSE`, 1.056 B), 188 ★, 23 forks, push 2026-11-16. Aporta tres cosas que el
`godot-mcp` de Coding-Solo que esta KB ya lista no tiene: **inyección de input**,
**playtesting determinista** y **estado de juego en vivo** para el agente.

### Implementación

1. **Engine:** [godotengine/godot](https://github.com/godotengine/godot) (MIT).
2. **Capa MCP de QA:** `satelliteoflove/godot-mcp` (MIT) — inyección de input + estado.
3. **Semilla fija por corrida.** Fijar la semilla del RNG del juego **y** registrarla en
   el artefacto de la corrida. Sin esto, lo demás no es determinista aunque el input lo sea.
4. **Guion de input como dato, no como código:** una lista de `(frame, acción)`. El agente
   produce el guion; el runner lo reproduce. Un fallo se reporta **como guion**, y el
   equipo lo vuelve a correr idéntico.
5. **Aserciones sobre estado de juego en vivo**, no sobre píxeles: posición, vida,
   inventario, estado de máquina. Las aserciones de píxel rompen con cada cambio de arte.
6. **Comportamiento del agente:** behaviour tree (como [bitbrain/beehave](https://github.com/bitbrain/beehave), MIT)
   para la exploración, y el LLM sólo para **proponer guiones nuevos** — nunca dentro del
   bucle determinista, o el determinismo se pierde.
7. **Medición:** LMGame Bench (Receta 9) para puntuar al agente; esta receta para que la
   corrida **se pueda repetir**.

**Entregable:** una suite de guiones de input versionada junto al juego, donde cada bug
reportado trae su guion y su semilla. **El valor que se vende no es "un agente juega":
es "cualquier fallo que el agente encuentre se reproduce en un comando".**

---

## 🆕 Receta 25: **Sustitución de la línea completa de world models de Tencent** — extiende la Receta 15 con el dato que faltaba

**Qué cambió respecto de la Receta 15.** Aquella receta nació con **un** repo
confirmado con exclusión territorial (`HY-World-2.0`) y construyó el gate de CI
alrededor. Este pass verificó byte a byte los **tres** repos de la línea y
encontró, además, que **la exclusión no llega hasta el fondo del árbol**: hay un
subdirectorio Apache-2.0 dentro de uno de ellos. El gate de la Receta 15 falla
el build correctamente, pero **falla de más**: bloquea un subárbol que sí se
puede usar.

**Paso 1 — la matriz, ya medida (no hay que re-verificarla):**

| Componente | Licencia leída | Bytes | ¿EU / UK / KR? | ¿NA / LATAM / APAC-ex-KR? |
|---|---|---|---|---|
| `Tencent-Hunyuan/HY-World-2.0` → `License.txt` | Tencent HY-World 2.0 Community | 16.858 | ⛔ sin grant | ✅ con condiciones |
| `Tencent-Hunyuan/Hunyuan-GameCraft-1.0` → `LICENSE` | Tencent Hunyuan Community | 16.386 | ⛔ sin grant | ✅ con condiciones |
| `Tencent-Hunyuan/HY-WorldPlay` → `License.txt` | Tencent HY-WorldPlay Community | 16.045 | ⛔ sin grant | ✅ con condiciones |
| 🟢 `HY-WorldPlay` → **`worldcompass/LICENSE`** | **Apache-2.0** | 10.757 | ✅ **sin restricción** | ✅ |
| ⛔ `HY-WorldPlay` → `worldcompass/reward_function/HunyuanWorldMirror/License.txt` | Tencent HunyuanWorld-Mirror Community | 17.267 | ⛔ sin grant | ✅ con condiciones |

⚠️ **Leer la tabla de abajo hacia arriba:** dentro del subárbol Apache-2.0
reaparece una licencia Tencent un nivel más abajo. **Un gate que marque
`worldcompass/` como "permisivo" y pare ahí deja entrar la reward function.**

**Paso 2 — el manifiesto de la Receta 15, corregido para admitir rutas:**

```yaml
- slug: Tencent-Hunyuan/HY-WorldPlay
  paths:
    - path: "/"
      license: LicenseRef-Tencent-HY-WorldPlay-Community
      territory_excluded: [EU, UK, KR]
    - path: "worldcompass/"
      license: Apache-2.0
      territory_excluded: []
    - path: "worldcompass/reward_function/HunyuanWorldMirror/"   # re-entra la exclusión
      license: LicenseRef-Tencent-HunyuanWorld-Mirror-Community
      territory_excluded: [EU, UK, KR]
  resolution: longest-prefix-wins
```

`longest-prefix-wins` es la regla que hace falta y la que nadie escribe: **el
grant aplicable a un archivo es el del prefijo más largo que lo cubra**, no el
de la raíz.

**Paso 3 — el sustituto, con grant verificado este pass:**

| Sustituto | Licencia (byte-read) | ★ | Territorio | Nota |
|---|---|---|---|---|
| [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | **MIT** (raíz, 1.118 B) + **Apache-2.0** (`Matrix-Game-4/`, 11.357 B) | 2.951 | ✅ sin cláusula | Mismo caso de uso: mundo jugable generado. **7 archivos de licencia** — aplicar `longest-prefix-wins` |
| [deeplethe/utopia](https://github.com/deeplethe/utopia) | **Apache-2.0** (11.353 B) | 8.745 | ✅ sin cláusula | El más grande; push 2026-11-22 |
| [nv-tlabs/lyra](https://github.com/nv-tlabs/lyra) | **Apache-2.0** (11.356 B) | 2.888 | ✅ sin cláusula | Salida **3D**, no video — equivalente funcional de HY-World 2.0 |
| [microsoft/mineworld](https://github.com/microsoft/mineworld) | MIT | 497 | ✅ sin cláusula | ⚠️ sin push desde 2026-05-08 |

**Paso 4 — decidir con una medición, no con un README.** Antes de comprometer
un sustituto, correr los tres candidatos contra
[galilai-group/stable-worldmodel](https://github.com/galilai-group/stable-worldmodel)
(**MIT**, 2.315 ★), que existe exactamente para eso: evaluación reproducible de
world models. Es la pieza que convierte "elegimos Matrix-Game" en "elegimos
Matrix-Game **porque midió así**".

⚠️ **El límite de esta receta, igual que en la Receta 15: cubre el código, no
los pesos.** `huggingface.co` no resuelve en este entorno (5º pass consecutivo
que se declara). **La licencia de los pesos de los cuatro sustitutos sigue sin
verificar** y va al manifiesto como riesgo abierto, no como casilla tildada.

---

## 🆕 Receta 26: **Auditoría de ruta de datos COPPA** — la receta que decide la topología del NPC antes de que alguien escriba un prompt

**Para qué.** Desde el **22-abr-2026** (COPPA enmendada, 90 FR 16970), un juego
estadounidense dirigido a menores necesita **consentimiento parental verificable
separado y desagrupado** antes de divulgar datos personales de un menor a un
tercero **para entrenar o desarrollar IA**. La FTC fundamenta que esa divulgación
**"no se considera, en general, integral al servicio"** — por eso no puede ir
empaquetada con el consentimiento del juego.

**Por qué rompe el patrón por defecto.** El NPC conversacional estándar manda la
frase del jugador a una API de LLM de un tercero. Si el jugador es un menor y el
tercero puede entrenar con eso, **el patrón entero queda del lado equivocado de
una regla que ya está en vigor.** No es una mejora pendiente: es una exposición
con fecha pasada.

**Paso 1 — clasificar el título, antes que nada.** ¿Es *child-directed*? Si la
respuesta es "no, pero tenemos jugadores menores", esta receta aplica igual a la
porción de la base de usuarios con edad conocida. Encadena con la **Receta 18**
(clasificación de audiencia por edad), que ya existe en este archivo para el
Art. 50 europeo: **la misma clasificación sirve para las dos jurisdicciones y se
hace una sola vez.**

**Paso 2 — inventario de rutas de datos.** Una fila por salida del dispositivo:

| Ruta | Qué sale | Destino | ¿Entrena con ello? | Veredicto |
|---|---|---|---|---|
| NPC conversacional | **texto libre del jugador** | API de LLM de terceros | según contrato | 🔴 **VPC separado** o rediseño |
| Voz → texto | audio del jugador | STT de terceros | según contrato | 🔴 idem |
| Telemetría de gameplay | eventos, sin texto libre | propio | no | 🟢 fuera de alcance |
| Moderación | texto del jugador | clasificador de terceros | según contrato | 🟡 revisar contrato |

**Paso 3 — elegir una de las tres salidas técnicas. Presentarlas juntas, porque
el cliente elige por coste y las tres cuestan distinto:**

1. **Inferencia on-device.** No hay divulgación a terceros ⇒ el requisito de VPC
   por entrenamiento **desaparece** (no se "cumple": deja de aplicar). Es la
   única salida que elimina el problema en vez de gestionarlo. Coste: modelo
   chico, calidad menor, presupuesto de memoria en consola/móvil.
2. **Contrato con opt-out de entrenamiento verificable.** Sigue habiendo
   divulgación, así que sigue habiendo obligaciones COPPA — pero **la rama
   específica de entrenamiento de IA se cierra por contrato**. Coste: negociación
   y una cláusula que alguien tiene que auditar cada renovación.
3. **Rediseño a intents cerrados.** El NPC nunca transmite entrada libre: el
   jugador elige entre opciones y lo que viaja es un identificador, no texto.
   Coste: se pierde la conversación abierta, que suele ser la razón por la que
   el cliente quería el NPC.

**Paso 4 — si queda alguna ruta 🔴, construir el segundo flujo de consentimiento.**
Es trabajo de producto, no de legal: una pantalla **separada**, con la opción de
**aceptar el juego y rechazar el entrenamiento**, telemetría que registre cuál
eligió cada padre, y un *kill switch* que apague la ruta para los que
rechazaron. **Si el juego deja de funcionar cuando el padre dice que no, el
consentimiento estaba empaquetado** — y ése es exactamente el supuesto que la
regla prohíbe.

**Composición concreta con lo que ya lista esta KB.** Para la salida nº1
(on-device), el camino más corto es
[undreamai/LLMUnity](https://github.com/undreamai/LLMUnity) (inferencia local
dentro de Unity, ya en `agents/top.md`) para el modelo, más
[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) (**MIT**, 16.104 ★)
o [hatayama/unity-cli-loop](https://github.com/hatayama/unity-cli-loop)
(**MIT**, 602 ★) para que el agente de desarrollo pueda **correr el juego y
verificar en Play Mode que ninguna ruta roja quedó viva** — que es la parte que
normalmente se verifica leyendo código y por eso se escapa.

⚠️ **Procedencia y límite.** Toda la base normativa de esta receta viene de
**fuentes secundarias** (blogs legales y de compliance): `WebFetch` no resuelve
hosts generales en esta sesión y **90 FR 16970 no pudo leerse**. Las fuentes
además discrepan sobre si el 22-abr-2026 es fecha de cumplimiento de una regla
efectiva desde jun-2025 o fecha de entrada en vigor. **En sustancia no cambia
nada —hoy aplica— pero esta receta no sustituye a un abogado estadounidense, y
decirlo forma parte del entregable.**

---
## Tabla resumen

| Patrón | Stack principal | Esfuerzo | ROI esperado |
|--------|----------------|---------|--------------|
| 1 · NPC con LLM | Godot + LimboAI (MIT) + Ollama/Claude | 2-3 semanas | +40% immersion (dato de industria, no medido aquí) |
| 2 · QA automatizado con RL | Godot + godot_rl_agents + SB3 | 3-4 semanas | -60% QA manual (benchmark de industria) |
| 3 · Multiplayer backend inteligente | Nakama (13.757★) o **Talo (MIT)** + Open Match + PostHog | 3-4 semanas | Mejor matchmaking → retención |
| 4 · Mundo procedural | Godot + WFC + LLM + Concordia | 4-8 semanas | Contenido infinito, replayability |
| 5 · Game Support Agent | LlamaIndex (MIT) + FastAPI + Godot UI | 1-2 semanas | -70% tickets de soporte |
| 6 · AI dev tooling | 🔴 **corregido:** godot-ai (3.627★) / **CoplayDev/unity-mcp (MIT, 16.087★)** + Claude Code | 1 día de setup | 2-3x velocidad de desarrollo |
| 7 · **Marcado Art. 50(2) EU AI Act** | c2pa-python (**MIT *o* Apache-2.0** — elegir Apache-2.0 por la patente) + inventario de procedencia | 🔴 **reencuadrada: inventario en días, marcado parcial, plan fechado** | 🔴 **Deadline externo a 10 DÍAS: 2-dic-2026.** 🆕 **Y el inventario se recorta dos veces antes de empezar: la R27 saca el contenido efímero de runtime y las etapas intermedias de pipeline cerrado** |
| 🆕 8 · World model sobre engine | Godot/Unity + Matrix-Game 4.0 (Apache-2.0 en v4) | 4-6 semanas | Prototipo visual sin pipeline de arte |
| 9 · **QA con agentes, medido** | GamingAgent/LMGame Bench (MIT, ⚠️ congelado hace 1 año) + MCP | 1-4 semanas | QA con número defendible, no anécdota |
| 🆕 43 · **Fábrica de build permisiva** | git-lfs (MIT) + game-ci (MIT) + sccache (Apache-2.0) + autopilot (Apache-2.0) | 1-2 sem (Unity) · 3-5 sem (Unreal) | Cadencia nocturna build→test→playtest; **y el costo de pipeline de Unreal en la estimación, no en el mes 3** |
| 🆕 44 · **Gate de canal 5 (historia de la licencia)** | `git log --follow -- LICENSE` + tags por fecha | **2 min por repo** | Detecta relicenciamientos que las Recetas 10/14/17/20/21 **no pueden ver**. Copiar a toda la familia de KBs |
| 🆕 45 · **Plataforma con grant partido** | AYON: servidor FSL-1.1 + clientes Apache-2.0 | 1 día de diseño | El entregable queda del lado permisivo y se puede prometer por escrito |
| 🆕 10 · **Auditoría de licencias** | 2 canales + checksum de bytes (sin dependencias) | **2-4 días** | 🟢 **4/4 de acierto sobre las tablas de esta KB.** Entregable propio y auditable |
| 🆕 11 · **Pipeline de estudio con agentes** | Claude-Code-Game-Studios (MIT, 40.377★) + MCP de engine + blender-skills | 1-2 días setup, **3-6 sem de calibración** | Cubrir roles, no acelerar tareas |
| 🆕 12 · **Capacidad elástica de game servers** | Agones (Apache-2.0, 7.107★) + Nakama/Talo + Open Match | 2-3 semanas (K8s listo) | Escalar sin sobreaprovisionar |
| 🆕 13 · **Disclosure por reloj de sesión (NPC con LLM)** | Godot + LimboAI/Beehave (MIT) + `SessionClock` + log append-only + NPCTalk (MIT) | **1-2 semanas** (3-5 días si ya hay BT) | 🔴 **Vigencia externa 1-ene-2027 (WA) · cadencia 1 h/3 h (CT)**. Preparación, no cumplimiento: la definición de "companion chatbot" para NPCs sigue abierta |
| 🆕 14 · **Auditoría de ALCANCE de licencias (6 ejes)** | 2 canales + 11 nombres de archivo + 3 discriminadores de bytes | **medio día** sobre stack inventariado | 🟢 Sobre esta KB: 4/4 reclasificaciones, 1 rechazo revertido, 3 repos **más** permisivos, 2 licencias propias destapadas |
| 🆕 15 · **Gate de licencia por región en CI** | Manifiesto YAML de 6 campos + job de release + sustitutos predeclarados | **2-3 días** | 🟢 Evita descubrir en el lanzamiento que un componente **no se licencia** en el mercado de destino |
| 🆕 16 · **Gate de licencia para packs de skills y prompts** | `gate-skills.sh` + 3 discriminadores de bytes + awesome-gamedev-agent-skills (Apache-2.0 + `NOTICE`, 9.929★) | **1-2 días** + 0,5 día/repo | 🔴 **3 de 6 packs de gaming nuevos >400★ son copyleft** y entran con un `cp -r`: ningún gate de dependencias los ve |
| 🆕 17 · **Auditoría de grant por ENUMERACIÓN** | `gh api search/code filename:LICENSE` + `THIRD_PARTY_NOTICES` + discriminador de byte-identidad + regla del modelo base | **1 día/stack** | 🟢 **4 de 12** repos recomendados tenían grant no representado (LimboAI = MIT + **CC BY 4.0**); Matrix-Game: **7** archivos, no 2; **1er grant de pesos verificado** de la KB |
| 🆕 18 · **Clasificación de audiencia por edad antes del Art. 50** | Columna PEGI/ESRB en el inventario de la R7 + edad como parámetro de runtime (no constante de build) | **2-3 días** | 🟢 Libera semanas de ingeniería: la obligación europea **depende de la audiencia**, no de tener un NPC |
| 🆕 19 · **QA autónomo con agente de playtesting OSS** | [ramenvr/autopilot](https://github.com/ramenvr/autopilot) (Apache-2.0, 881★, UE 5.4–5.8 / Unity 6 / Godot 4 / Roblox) + MCP + LMGame Bench | **3-5 días** (loop MCP) · 2-3 semanas (gate CI) | 🟢 Reemplaza la dependencia de `GamingAgent`, **congelado desde 2025-11-16**. Cierra el loop de las R6/R11: el agente que escribe el código **prueba su propio cambio**. ⚠️ Compilar de fuente si hay revisión de seguridad; las cifras del vendor no están verificadas |
| 🆕 20 · **Auditoría de licencias CORREGIDA** | Canal 3 → canal 2 **por rama** + dedupe por `sha256` + 3 discriminadores (íncipit / apéndice / texto post-`END OF TERMS`) | **medio día** por stack | 🔴 **Corrige 3 defectos medidos del checksum**: Apache tiene **dos** valores válidos (falso negativo en `bevy` y `libgdx`), un conteo **por encima** del canónico son cláusulas añadidas (NVIDIA 15057 B), y **9977 B ≠ Apache** (`Defold License`, field-of-use). 8º eje: **partición por rama** (`ml-agents` 572 B vs 11.324 B) |
| 🆕 25 · **Sustitución de world models bloqueados por TERRITORIO** | Matriz de 5 grants medidos + manifiesto YAML con rutas y `longest-prefix-wins` + sustitutos Apache/MIT + [stable-worldmodel](https://github.com/galilai-group/stable-worldmodel) (MIT) para decidir con medición | **1-2 días** por stack | 🔴 **Las TRES releases abiertas de world models de Tencent (≈5.300★) no otorgan licencia en EU, UK ni Corea.** Extiende la R15 con el caso que ésta no cubría: dentro de `HY-WorldPlay` hay un subárbol **Apache-2.0** (`worldcompass/`) y, un nivel más abajo, **reaparece** la licencia Tencent |
| 🆕 26 · **Auditoría de ruta de datos COPPA (NPC infantil)** | Clasificación de audiencia (reusa la R18) + inventario de rutas de salida + 1 de 3 salidas: on-device ([LLMUnity](https://github.com/undreamai/LLMUnity)) / opt-out contractual / intents cerrados + verificación en Play Mode con [unity-cli-loop](https://github.com/hatayama/unity-cli-loop) (MIT) | **1-2 semanas** | 🔴 **Obligación con fecha YA VENCIDA: 22-abr-2026** (COPPA enmendada, 90 FR 16970). Exige **VPC separado y desagrupado** antes de divulgar datos de un menor a terceros **para entrenar IA** ⇒ el patrón "NPC contra LLM hosteado" **no es implementable tal cual** en un juego infantil de EE.UU. Comprador: legal+privacy, con presupuesto propio |
| 🆕 27 · **Memo de factibilidad Art. 50(2) para runtime** | Partición pipeline/runtime-efímero + memo de infactibilidad (6 puntos) + disclosure de sesión en producto | **2-3 días** por título ya inventariado | 🟢 **El recorte de alcance más grande del pass.** 🔵 Las guías adoptadas el **5-nov-2026** (`C(2026) 7702 final`) eximen del marcado al contenido **efímero generado en tiempo real** (videojuegos y VR citados) **si** se demuestra infactibilidad técnica **y** se da disclosure de sesión. Convierte un sprint de 3-5 semanas en una **decisión documentada**. ⚠️ Base **secundaria**: leer el original antes de firmar |
| 🆕 28 · **Elegir servidor de juego sin heredar un cadáver** | Decisión framework vs backend terminado + filtro `archived`/`pushed_at` **antes** que el de licencia: [skynet](https://github.com/cloudwu/skynet) · [pitaya](https://github.com/topfreegames/pitaya) · [zfoo](https://github.com/zfoo-project/zfoo) · [pinus](https://github.com/node-pinus/pinus) vs [nakama](https://github.com/heroiclabs/nakama) · [Talo](https://github.com/TaloDev/backend) | **medio día** la selección documentada | 🟢 Capa nueva en la KB (5 frameworks, 24.000 ★, todos permisivos). ⛔ Evita el error caro: los dos primeros resultados por estrellas de la categoría (`NetEase/pomelo` 11.855 ★, `SerpentAI` 6.987 ★) **están archivados**. 🔴 Declarar el linaje **pomelo→nano→pitaya** antes de comparar |

### Cuál proponer según la región del engagement

| Región | Receta de entrada | Por qué |
|--------|-------------------|---------|
| **EMEA** | 🔴 **primero el chequeo Art. 5, luego 🆕 FASE 0 de la R7 (partir el catálogo por fecha de puesta en el mercado), luego 18 (clasificar audiencia), luego 7 reencuadrada, luego 20, 17 y 15** · 🆕 **quedan 10 días** | Fecha legal dura **a 10 días** (2-dic-2026) y un segundo reloj en 2-dic-2027. 🆕 **Y el alcance es más chico de lo que vendíamos: el 2-dic cubre SÓLO el Art. 50(2) y SÓLO el catálogo puesto en el mercado antes del 2-ago-2026** (base legal citada: **Art. 111(4)**). Un título lanzado después **nunca tuvo gracia** y el Art. 50(1) **vence para todos desde agosto** ⇒ la Fase 0 decide si es un sprint o una remediación. 🆕 **C2PA no es obligatorio: el Acta no nombra tecnología de marcado.** 🆕 Sanción **15 M€ / 3%**. **Y antes del marcado: si hay NPC conversacional conectado a la tienda, puede ser práctica PROHIBIDA (Art. 5) — eso no se marca, se rediseña.** 🆕 **Y el sprint se recorta ANTES de empezar, con la R27: las guías adoptadas el 5-nov-2026 (`C(2026) 7702 final`) eximen del marcado al contenido efímero de runtime —videojuegos citados explícitamente— y sacan las etapas intermedias de un pipeline cerrado. El trabajo pasa de marcar a DEMOSTRAR, y la condición es disclosure de sesión.** 🆕 **Dato de venta: Europa integra MÁS PROFUNDO que Norteamérica (4,2 vs 3,5 /10, Vivrato VAIA 20-oct-2026) ⇒ en EMEA no se vende adoptar, se vende profundizar.** |
| **North America** | 🆕 **13** primero si hay NPC conversacional, luego **6** y **9**, luego 2, **17** y **10** · 🆕 **16 obligatoria** si el entregable incluye packs de skills | Steam exime las herramientas de desarrollo: la AI interna no dispara disclosure ni backlash, y 🆕 **55%** de los devs ve la gen AI como daño (GDC nov-2026; era 52%) y ~85% de los jugadores la rechaza. 🆕 **Adopción estadounidense estancada: 36%→38%, dentro del margen de error** ⇒ acá se vende *primer paso*, no escala. 🆕 **Y ya hay obligación de runtime: Receta 13.** **Dato nuevo: sólo 3% de las declaraciones de AI en Steam son generación en gameplay** — el pipeline interno es el 97% del mercado real. La Receta 10 vende bien donde los reguladores declaran "visibilidad limitada". 🆕 **Añadir 19** (QA con agente OSS): cae del lado **exento** de Steam. 🆕 **Y el dato de rechazo del jugador está en conflicto y hay que llevar las dos cifras:** ~85% de rechazo en abstracto (Quantic Foundry) **pero 43% de ~3.800 usuarios de Steam no tiene problema en comprar un juego con disclosure** (GameDiscoverCo) ⇒ **la fricción de compra medida es mucho menor que el rechazo declarado**, y ésa es la objeción nº1 que frena la R7. 🆕 Censo de **53.597 releases**: 10,9% (2024) → 19,9% (2025) → 30,8% (2026 a julio); **47% de los títulos con <10 reviews declaran AI vs 14% de los de ≥1.000** ⇒ para un AAA, declarar lo pone en el 14%: conversación de **riesgo de marca**. 🆕 **NA mide MENOS profundidad de integración que Europa: 3,5 vs 4,2 /10** (Vivrato VAIA, 20-oct-2026, n=101 líderes) ⇒ el pitch no es adopción —ya ocurrió, ancha y fina— es **integración de pipeline**. 🆕 **Y hay un competidor-socio nuevo con nombre: Ubisoft Motherbrain declara que va a servir a creadores *fuera* de su ecosistema** (NPC con memoria, AI game masters). Sin producto ni fecha anunciados. ⚠️ Despidos: esta KB publica 166, otras fuentes de la misma semana dicen 116 ⇒ **llevar las dos o ninguna**. |
| **APAC** | **8** y **11**, luego 7 adaptada, **17**, **10** y 🆕 **15** | Los world models abiertos punteros son de APAC (Skywork, Tencent) y Corea/China ya obligan etiquetado (Corea **extraterritorial** desde 22-ene-2026). **Y es la única región con NPCs con AI a escala de producción probada: Tencent reporta 110M de usuarios acumulados y 17,7M de DAU pico en *Game for Peace*** — acá la conversación no es "si funciona", es integración. La Receta 10 es obligatoria si se construye sobre I+D china (Hunyuan no es OSI; 🔴 **HY-World 2.0 sí publica licencia — `License.txt` — y excluye EU, UK y Corea**). 🆕 **Adopción japonesa 85,8% con 63% de uso diario (CESA 2026, 1.349 respuestas)** ⇒ acá no se vende adopción: se vende **gobernanza, escala y evaluación de calidad de salidas** (la preocupación nº1 declarada es precisión/calidad, 51,9%). 🆕 **Corea entra con cifra propia: 77,5% de 120 empresas** (KOCCA Q2-2026) y *"AI skills"* como **prioridad nº1 de contratación**; **JOGA: 100%** de las empresas japonesas de juego online. 🆕 **Y la práctica declarada del cliente YA coincide con nuestro entregable:** los estudios japoneses **restringen qué herramientas usa el personal** y **prohíben que salidas crudas lleguen al producto** ⇒ **15 y 16 no hay que justificarlas, hay que implementarlas**, y **19** es AI que no toca contenido de jugador. 🆕 **El embudo chino se está ABRIENDO, no cerrando: ~1.571 aprobaciones NPPA hasta sept-2026, +23% interanual** (🔵 fuentes secundarias que **no coinciden** en el agregado) ⇒ el cuello de botella dejó de ser la licencia. 🆕 **Segunda prueba de generación embarcada de cara al jugador: NetEase anuncia un "sistema de narrativa infinita" en *Justice Online Mobile*** (se suma a Tencent). 🆕 **Y la infraestructura de servidor de la R28 es mayormente de APAC y ENTERAMENTE permisiva** (skynet, zfoo, pinus) — a diferencia de los world models de la región, que traen exclusión territorial: **son dos capas distintas, no se juzgan juntas**. |
| **LATAM** | **1**, **3**, **5** y **12** (y **13** sólo si se publica en EE.UU.; **16** si el entregable lleva packs de skills) | No hay AI Act que vender; sí hay **48,8% de jugadores que compraría juegos hechos con AI** —contra ~85% de rechazo global— lo que hace de LATAM **el mercado de primer lanzamiento racional para AI de cara al jugador**, no el último. Más 86,9% de mobile en México y operadores iGaming con supervisión creciente. ⚠️ Cuidar la narrativa laboral: 40,6% de preocupación por precariedad (PGB Latam 2026), y Ubisoft acaba de ponerle titular. 🆕 **El único compliance con fecha en LATAM es publicitario, no de producto: guía CONAR de Brasil en vigor desde el 1-jun-2026** (el PL 2338/2023 sigue trabado en la Cámara ⇒ **no hay ley general de AI en vigor**). 🆕 **El constraint está nombrado por la industria y no es tecnológico: es FINANCIAMIENTO** ⇒ **el entregable tiene que pagarse solo dentro del trimestre**; un programa a 12 meses no tiene de dónde financiarse, una R1/R3 acotada sí. 🆕 **Estructura: Brasil ~13.225 devs / ~1.042 estudios activos** (el talento), **México 72,6 M de jugadores = 61% de la población 6+** (el jugador) — **son dos conversaciones distintas**. ⚫ **Cero medido con TRES instrumentos: no existe encuesta de adopción de gen AI por estudios LATAM** (🆕 tercera confirmación en el cycle 11, buscando en inglés y acotando a Brasil y México) ⇒ la cifra vendible de la región sigue siendo de **jugadores**, no de estudios. 🆕 **Lo cualitativo que sí hay, y sirve de contexto: >1.000 estudios en Brasil explorando AI para prototipado y localización (ABRAGAMES), y el informe GamesBeat LATAM 2026 — ninguno con porcentaje.** ⚠️ **Y un candidato a verificar, no a publicar: [pitaya](https://github.com/topfreegames/pitaya) (MIT, 2.847 ★) suele asociarse a un estudio brasileño y esta sesión NO pudo confirmarlo** (`gh api users/<org>` bloqueado) ⇒ la casilla *repos de infra de origen LATAM* sigue en **cero medido**. |

---
*Pass **2026-11-21 (cycle 6)**: recetas nuevas **16** (gate de licencia para
packs de skills y prompts: 3 de 6 packs nuevos de gaming con >400★ son
LGPL-3.0/AGPL-3.0 y la ruta de contaminación es un `cp -r` invisible para
cualquier gate de dependencias; incluye el script, los 3 discriminadores de
bytes y la honestidad sobre que "un prompt es software" no está resuelto —el
riesgo real es de **aceptación del entregable**), **17** (auditoría de grant
**por enumeración** con `gh api search/code`, el inventario de componentes
vendorizados de `THIRD_PARTY_NOTICES.md` que abre el **7º eje** de partición, el
**discriminador de byte-identidad** que separó 2 falsas alarmas de 2 hallazgos
reales, y la **regla del modelo base** que cerró el primer grant de pesos de la
historia de esta KB sin acceder a Hugging Face) y **18** (clasificar audiencia
**por edad** antes del sprint del Art. 50, porque según WH Partners un
single-player para adultos puede no necesitar etiqueta: etiquetar todo no es ir
a lo seguro, es gastar ingeniería en filas que no la necesitan con 11 días de
plazo; incluye la tabla de exposición por jurisdicción con **6 órdenes de
magnitud** entre el techo europeo y el coreano). Receta **10** gana el trap de
los **14 bytes**; **14** pasa de 6 a **7 ejes**; **15** queda explícitamente
incompleta sin la **16**. Secuencia recomendada: **18 → 7 → 10 → 14 → 17 → 15 →
16**.*

---
## 🆕 Receta 21: Verificación de **integridad** del archivo de licencia — el control que las Recetas 10, 14, 17 y 20 no tienen

**Problema que resuelve.** Las cuatro recetas de auditoría de licencias de esta
página responden *"¿qué dice el grant?"* (R10 checksum, R14 alcance, R17
enumeración, R20 íncipit). **Ninguna responde antes: "¿es este archivo un
documento completo y bien formado?"** — y si no lo es, las cuatro producen un
veredicto con cara de válido. Caso real que lo motiva:
`Farama-Foundation/Minigrid`, 2.543 ★, benchmark RL estándar (cycle 8).

**Síntomas que el control existente NO caza:**

- Un `LICENSE` de **2.507 B** cuyo íncipit es *"Apache License, Version 2.0"* ⇒
  el **íncipit dicta Apache-2.0** (R20, correcto) y el **checksum lo ubica en
  *"Apache sin apéndice"*** (R10, categoría real: `libgdx` tiene 10.174 B).
  **Ambos controles pasan.** Pero el archivo contiene **sólo las §§ 1 y 9**:
  faltan **§ 2 (Grant of Copyright License), § 3 (Grant of Patent License) y § 4
  (Redistribution)** — es decir, **falta el grant**.
- En la línea 18 hay **`@@ -154,49 +194,23 @@`**: un **hunk de diff** commiteado
  dentro del archivo. El `LICENSE` es un **parche a medio aplicar**.

### Fase 0 — Integridad (nueva; corre ANTES de cualquier interpretación)

```bash
S=owner/repo
curl -sS -f "https://raw.githubusercontent.com/$S/HEAD/LICENSE" -o L.txt || echo "NO EXISTE"

# 1. Artefactos de control de versiones dentro del archivo  →  debe dar 0
grep -cE '^\s*(@@|<<<<<<<|=======|>>>>>>>|\+\+\+ |--- )' L.txt

# 2. Cláusulas operativas presentes  →  Apache-2.0 debe dar 9
grep -cE '^ *[0-9]+\. ' L.txt

# 3. Para Apache-2.0, las tres que de verdad importan  →  deben estar las 3
grep -cE '^ *(2|3|4)\. (Grant of Copyright|Grant of Patent|Redistribution)' L.txt

# 4. Para MIT: los tres párrafos operativos
grep -ciE 'Permission is hereby granted|above copyright notice.*shall be included|AS IS.*WITHOUT WARRANTY' L.txt
```

**Criterio de parada.** Si (1) ≠ 0 **o** (2) < 9 en un archivo que se
auto-declara Apache-2.0 ⇒ **el archivo NO es el grant**. **No se interpreta: se
enumera** (R17) y se busca el documento real:

```bash
gh api -X GET search/code -f q="repo:$S filename:LICENSE" --jq '.items[].path'
# Minigrid → LICENSE  +  docs/LICENSE   ← el segundo es el verdadero (12.201 B)
```

### Fase 1 — Desempate manifiesto vs `LICENSE`

Si el manifiesto (`pyproject.toml`, `package.json`, `Cargo.toml`, `*.csproj`,
`pom.xml`) y el `LICENSE` **discrepan en la familia de licencia**, la T63
(*"leé el manifiesto, no el anuncio"*) **no desempata**: ninguno de los dos es un
anuncio, los dos están versionados.

```bash
curl -sS "https://raw.githubusercontent.com/$S/HEAD/pyproject.toml" | grep -iE '^license|License ::'
# Minigrid → license = { text = "MIT License" }   vs   LICENSE → "Apache License 2.0"
```

⇒ **Regla: discrepancia de familia = ambigüedad abierta, NO veredicto.** Se
resuelve con el tercer documento. En `Minigrid`, `docs/LICENSE` (12.201 B) dice
que el repo es **composición MIT + Apache-2.0** y **explica** la discrepancia:
hay código tomado de proyectos bajo ambas licencias, con los dos textos
incluidos. 🟢 **Veredicto final: permisivo y usable, citando `docs/LICENSE`.**

### Fase 2 — Control de vecindario (evita propagar la sospecha)

Un repo dañado **no implica un org dañado**. Correr Fase 0 sobre 2-3 hermanos:

```bash
for S in Farama-Foundation/Gymnasium Farama-Foundation/PettingZoo; do
  echo -n "$S: "; curl -sS "https://raw.githubusercontent.com/$S/HEAD/LICENSE" | wc -c
done
# Gymnasium 1104 B MIT, PettingZoo 1073 B MIT, 0 artefactos  →  org sano
```

### Qué entregar al cliente

Una línea por dependencia: **`slug | archivo citado | bytes | familia | integridad
(OK / DAÑADO→ruta real) | fuente del desempate`**. La columna de integridad es la
que no existía, y es la que evita las dos fallas opuestas de este caso:
**rechazar `Minigrid` por "le falta el grant"** (falso negativo: el grant existe
en otra ruta) y **declararlo "Apache-2.0"** (falso positivo: es MIT + Apache-2.0
compuesto, y el archivo citado estaría roto).

**Costo real:** 4 comandos por dependencia, ~1 s cada uno. **Se corre sobre todo
el `requirements.txt`, no sobre una muestra.**

*Pass **2026-11-21 (cycle 5)**: recetas nuevas **13** (capa de disclosure por reloj de
sesión para NPCs con LLM — la primera obligación de NA que toca el runtime),
**14** (auditoría de **alcance** de licencias por 6 ejes, con repo testigo
verificado por eje) y **15** (gate de licencia **por región** en CI, nacido del
hallazgo de que la licencia de HY-World 2.0 no se aplica en EU/UK/Corea). Receta
**7** actualizada a **11 días**. Receta **10** extendida con el tercer
discriminador de bytes (*fuera de toda banda ⇒ archivo compuesto*). Tabla por
región actualizada con los cortes de adopción de GDC nov-2026 y CESA 2026.*

---
*Repos y licencias verificados el **2026-11-20 en dos canales**
(`gh api search/repositories` con qualifier `repo:` exacto → existencia + SPDX + ★
+ `archived` + `pushed_at` + rama default; `raw.../HEAD/<archivo>` → texto del
grant con bytes), con control negativo en ambos sentidos. **Todas las ★ de este
archivo son del 2026-11-20**: no queda ninguna heredada sin verificar. Recetas
nuevas de este pass: **10** (auditoría de licencias con checksum de bytes),
**11** (pipeline de estudio con agentes por rol), **12** (capacidad elástica con
Agones). Receta **7 reencuadrada** porque su deadline pasó de 5 semanas a 12 días.
Receta **6 corregida** en la elección de MCP para Unity y Godot.*

---
*Pass **2026-11-21 (cycle 7)**: recetas nuevas **19** (QA autónomo con
[ramenvr/autopilot](https://github.com/ramenvr/autopilot), Apache-2.0 verificado
sobre fuente real — 651 archivos, 50 cpp/81 cs/47 gd/156 py —, multi-engine
UE 5.4–5.8 / Unity 6 / Godot 4 / Roblox Studio y con MCP, que **reemplaza la
dependencia de `GamingAgent` congelado desde 2025-11-16**) y **20** (auditoría de
licencias **corregida**: el checksum de bytes tiene **tres defectos medidos** —
Apache-2.0 con **dos** valores legítimos 11358/10173 que producen **falso
negativo en `bevy` y `libgdx`**; un conteo **por encima** del canónico = cláusulas
añadidas, con el inventario de dependencias vendorizadas **dentro** del
`LICENSE` de NVIDIA, 15057 B, que la enumeración de la R17 no caza; y la
`Defold License 1.0` a **196 bytes** del Apache sin apéndice, que el conteo no
puede distinguir — más el **8º eje de partición del grant: por RAMA**,
`ml-agents` con el mismo `LICENSE.md` en **572 B en `develop`** y **11.324 B en
`main`**, y el defecto de instrumento **`raw` aliasea `master`→`main`** que
obliga a deduplicar por hash). **Receta 7 reencuadrada por TERCERA vez**, ahora
con base legal (**Art. 111(4)**) y una **Fase 0** nueva y previa al inventario:
partir el catálogo por **fecha de puesta en el mercado**, porque el 2-dic-2026
cubre **sólo el Art. 50(2)** y **sólo lo anterior al 2-ago-2026** — un título
lanzado después **nunca tuvo período de gracia**, y el Art. 50(1) vence para
todos desde agosto. **C2PA queda explícitamente como elección de ingeniería, no
como requisito legal** (el Acta no nombra tecnología de marcado). 2026-11-21.*

---

# 🆕 Pass cycle 31 (2026-11-30) — Recetas del **plano del dictamen**

> **El plano.** Quién autoriza a **vender** un juego terminado en un territorio.
> Tres tiers con oferta decreciente: **envío** (9 repos, MIT, resuelto),
> **declaración** (4 repos MIT, sólo donde una plataforma publicó la API) y
> **certificación de consola** (imposible: el requisito está bajo NDA).

## 🆕 Receta 87 · **El inventario de dictamen por SKU** (Global; obligatorio en NA)

**Problema.** El rating dejó de ser una etiqueta del título y pasó a ser **un
campo por SKU y por territorio que bloquea el envío** (T115). Texas SB 2420 exige
clasificación **por cada compra in-app**; Apple **calcula** la nota por país desde
el cuestionario y **no deja enviar actualizaciones** si está incompleto; y una
sola casilla mal marcada **reclasifica un país entero** (el caso brasileño del
loot box → 18+ automático en la vitrina de Brasil).

**Entregable.** Un archivo versionado en el repo —**no una planilla**— que es la
única fuente de verdad del dictamen, más un paso de CI que falla si falta una
respuesta.

| Columna | De dónde sale | Herramienta |
|---|---|---|
| `title` · `sku` | catálogo propio (incluye **cada compra in-app**) | el inventario de la R7 |
| `store` | App Store / Play / Steam / itch | — |
| `declared_answers` | el cuestionario tal como está hoy en la tienda | [`zelentsov-dev/asc-mcp`](https://github.com/zelentsov-dev/asc-mcp) → `app_versions_get_age_rating_declaration` |
| `calculated_rating[territory]` | lo que la tienda **calculó** por país | `asc-mcp` → `app_versions_list_territory_age_ratings` |
| `override[territory]` | las excepciones manuales | [`mikusnuz/app-publish-mcp`](https://github.com/mikusnuz/app-publish-mcp) (**Korea**: `ALL`, `TWELVE_PLUS`) |
| `ai_disclosure` | la encuesta de IA de Steam | manual (sin API; y **casi inmutable** tras el lanzamiento) |

**Cableado.** `fastlane` (`deliver`/`supply`) y
[`Triple-T/gradle-play-publisher`](https://github.com/Triple-T/gradle-play-publisher)
mueven **binario y metadatos**; `asc-mcp` y
[`tunaarikaya/magaza-mcp`](https://github.com/tunaarikaya/magaza-mcp) (dos tiendas,
un servidor, **push de hoy**) leen y rellenan **el cuestionario**. ⛔ **No usar**
`JoshuaRileyDev/app-store-connect-mcp-server` (332 ★) ni `antoniolg/play-store-mcp`
(168 ★): **los dos están `archived`** (T121).

**Por qué se vende.** En NA el deber es **estatutario y por compra in-app**, y
**no existe producto que lo produzca**. Lo que se entrega no es el *age gate* —ése
lo da la tienda— sino el **expediente de confianza razonable** que habilita el
*safe harbor* de Utah y la protección de Texas (que **no tiene período de cura**).
⚠️ Y el dato de edad que entrega la tienda **hay que borrarlo** (Texas) y **no se
puede usar con fin comercial** (Utah): es tóxico y de vida corta, al revés de lo
que hace un pipeline de analítica por defecto.

**Esfuerzo.** 1-2 semanas para el inventario + el paso de CI. 🟢 Desbloquea el
envío, que es la definición de crítico.

## 🆕 Receta 88 · **El gate de PEGI por modelo de negocio** (EMEA)

**Problema.** Desde **junio de 2026** (⚠️ una fuente dice julio; anuncio en marzo)
PEGI clasifica por **cuatro categorías que no son de contenido**: *in-app
purchases*, **paid random items**, *play by appointment* y *online community*
(T118). **Una decisión de live-ops mueve la nota, y la nota mueve el mercado
direccionable.** Cuando el *paid random item* ya está embarcado, el **16** ya está
puesto.

**Entregable.** Un chequeo que corre **en el diseño, no en la certificación**, y
que calcula la **nota piso** a partir de la configuración de monetización:

| Mecánica detectada | Nota piso | Palanca que la baja |
|---|---|---|
| **Paid random items** (loot box, gacha, sobre de cartas) | **PEGI 16** | quitar el azar pago, o aceptar el 16 |
| **Social casino** | **PEGI 18** | — |
| **Battle pass** / compra limitada por tiempo o cantidad | **PEGI 12** | 🟢 **gasto DESACTIVADO por defecto** con control parental ⇒ posible **PEGI 7** |
| **NFT / blockchain** | **PEGI 18** | — |

**Cableado.** Un archivo de reglas en el repo + un paso en
[`game-ci/unity-builder`](https://github.com/game-ci/unity-builder) que lee la
configuración de monetización (la misma que la Receta del camino del dinero ya
inventaría) y **falla el build de la rama de diseño** cuando la nota piso sube sin
decisión firmada. La regla de PEGI es **pública**, así que esto es **construible
entero** y no hay producto que lo haga.

**Y el tramo retroactivo, que es trabajo aparte.** PEGI está re-clasificando
títulos **sólo-digitales** ya publicados (reportado hasta octubre de 2026),
mientras **la caja física ya impresa conserva su nota** ⇒ **el mismo juego con dos
notas según el soporte**: el inventario de la Receta 87 necesita la columna
`soporte`, o el dato se contradice solo.

**Esfuerzo.** 3-5 días para las reglas + el gate. 🟢 Evita descubrir un PEGI 16 en
certificación, cuando el rediseño ya no es opción.

## 🆕 Receta 89 · **El adaptador de portal estatal** (LATAM + APAC)

**Problema.** Cuatro regímenes exigen declaración y **ninguno publicó una API**
(T116): **ClassInd/MJSP** (Brasil, autoclassificação, vigente **2026-03-17**),
**IGRS** (Indonesia, autoevaluación web, exigible **2026-01-24**), **GCRB/GRAC**
(Corea, privatización del rating móvil desde **2026-11-02**) y **NPPA 版号**
(China). **Cero repositorios, en cualquier licencia.**

**Patrón.** Es la forma de la **Receta 61** (N adaptadores detrás de una
interfaz), con una diferencia que hay que decirle al cliente en la primera
reunión: **acá los adaptadores son humano + documento, no código.**

```
  declaración canónica (1 sola, la de la Receta 87)
        │
        ├─→ adaptador ClassInd  → PDF/portal MJSP      (BR)
        ├─→ adaptador IGRS      → autoevaluación web   (ID)
        ├─→ adaptador GCRB      → portal privado       (KR)  ⚠️ override de Apple
        └─→ adaptador NPPA      → vía publisher local  (CN)  ⚠️ ~5% son importados
```

**Reglas que hay que cablear, no sólo documentar.**
- **Corea NO es traducible desde el cuestionario global** y la prueba está en el
  código: existe un **campo de override territorial** (`ALL`, `TWELVE_PLUS`) y
  Apple **fuerza 12+** por lenguaje soez infrecuente. **Cuando un territorio
  necesita un campo propio, su régimen es un adaptador aparte.**
- **China:** los importados corren a **~5%** de las aprobaciones (**~46** de enero
  a septiembre de 2026 **+12** en octubre). **El cuello no es la cuota, es ser
  extranjero** ⇒ el adaptador es **un publisher local**, no un formulario.
- **Brasil:** un **18+** puede conservar loot boxes **sólo para adultos
  verificados** ⇒ este adaptador **depende del age gate del cycle 22**: son la
  misma entrega.
- **Indonesia:** el rollout fue **inconsistente** (críticas en abril de 2026) ⇒
  presupuestar **re-trabajo de nota**, no sólo envío.

**Esfuerzo.** 2-3 semanas por región la primera vez; luego es el mismo paquete
renderizado. 🟢 **Es el único trabajo de este plano que no se puede comprar en
ninguna región.**

## 🆕 Receta 90 · **Automatizar la certificación sin publicar el requisito** (Global)

**Problema.** El requisito de **Sony TRC** y **Nintendo Lotcheck** está **bajo
NDA** (T117). No hay repo que adoptar ni plataforma que alojar, y **la causa no
caduca**. Pero **el chequeo sí se puede automatizar** — lo que no se puede es
**publicar el enunciado**.

**La regla de oro.** **Se versiona el CHEQUEO, nunca el REQUISITO.**

| Se puede | No se puede |
|---|---|
| un test que verifique *suspend/resume*, desconexión de mando, overflow de localización, cuentas, almacenamiento, red y comercio | **citar** o parafrasear el texto del requisito |
| referenciar el requisito por **identificador interno** (`CERT-017`) | pegar el ID, el título o la redacción oficial de la plataforma |
| publicar el **resultado** (pasa / no pasa) en CI | publicar el documento, ni en un repo privado del cliente que luego se abra |

**Cableado.** [`buildalon/unity-xcode-builder`](https://github.com/buildalon/unity-xcode-builder)
y [`buildalon/unity-uwp-builder`](https://github.com/buildalon/unity-uwp-builder)
(MIT, **1.082 B los dos**, byte-idénticos) producen los builds de plataforma;
el mapa requisito→test vive en **un repo privado del cliente** con los enunciados
**por referencia**, nunca por contenido. El *checklist* se deriva de la
documentación licenciada **por el cliente**, y el estudio **no la redistribuye**.

**Lo que existe y no es open source** (decirlo en la propuesta, para no venderlo
como novedad): **CertGate MCP**, comercial, evalúa *19 gates* de PS5 TRC / Xbox XR
/ Lotcheck / App Store / Steam Deck Verified **contra evidencia en Jira y firmas
en Confluence** — **audita el expediente, no el build**, que es precisamente el
hueco que esta receta llena desde el otro lado.

⚠️ **Y lo que NO se escribe como dato:** las fuentes **no coinciden** en si `XR`
es el documento de Nintendo o el de Microsoft, ni en si `TCR` es de Microsoft.
**El mapeo sigla→plataforma se confirma con el cliente**, que sí tiene los
documentos.

**Esfuerzo.** 1-2 semanas para el andamio + 2-4 días por área. 🟡 No acelera la
certificación: **reduce el número de vueltas**, que es donde está el costo.

---
*Pass cycle 31 (2026-11-30): 4 recetas nuevas (87-90) sobre el plano del dictamen.
Hipótesis de entrada refutada con evidencia (**el dictamen SÍ se automatiza, pero
sólo del lado de las plataformas**). 1 tier declarado **imposible para open source
por NDA sobre el requisito** — primera vez en 31 passes — con la regla operativa
derivada (**versionar el chequeo, nunca el enunciado**). 2 repos marcados como
**no usar** por `archived` pese a ser los más estrellados del tier. Receta 89
reconocida como **la forma de la Receta 61 con adaptadores humanos**, y 87
declarada dependencia de 88 y 89. 2026-11-30.*

---

## 🆕 Receta 91 · **El torneo compuesto: motor MIT embutido, plataforma AGPL por RPC** (Global)

**El problema.** Un cliente pide "una plataforma de torneos". La respuesta
ingenua es tomar el líder open source (`evroon/bracket`, **1.763 ★**) y
vendorizarlo — y eso **contamina el entregable**, porque es **AGPL-3.0**
(byte-leído, 34.523 B · `8486a10c4393`).

**La composición, y la frontera de licencia es la frontera de proceso:**

1. **El motor va EMBUTIDO y es MIT.** `Drarig29/brackets-manager.js` (**332 ★**,
   MIT 1.072 B) para la lógica —round robin, simple y doble eliminación— y
   `Drarig29/brackets-viewer.js` (231 ★, MIT 1.072 B) para la vista. Si el
   cliente necesita **suizo, grupos, ladder, stepladder o page playoff**, el
   motor es `maxgfr/bracketeer` (MIT 1.063 B), que trae las 8 estructuras —
   ⚠️ **pero se instala como `bracketeer-cli`, NO como `bracketeer`**: el
   paquete raíz es `private: true` y la versión es **0.1.0**, así que se fija la
   versión y se cubre con tests propios.
2. **El rating va EMBUTIDO y es `openskill`, nunca `trueskill`.**
   `vivekjoshy/openskill.py` (378 ★, MIT) o `philihp/openskill.js` (262 ★, MIT).
   🔴 **`sublee/trueskill` queda PROHIBIDO en el entregable** por el veto de
   marca de su propio `LICENSE` (ver Receta 95 y T123), aunque tenga 803 ★ y
   aunque el badge diga `NOASSERTION`.
3. **La vista React: `MohOulabi/react-brackets`** (158 ★, MIT 1.082 B), **no**
   `g-loot/react-tournament-brackets` — tiene más estrellas (**304**) pero es
   **LGPL-2.1**, y el bundler **enlaza estáticamente**, así que la comodidad de
   la LGPL en un `.so` **no se traslada a un bundle JS**.
4. **La plataforma completa, si el cliente la quiere, va POR RPC DESDE UN
   SERVICIO SEPARADO.** `evroon/bracket` se despliega **tal cual, en su propio
   contenedor**, y el entregable propietario le habla por HTTP. **No se
   vendoriza fuente AGPL en el repo del cliente.** Y se presupuesta lo que le
   falta y el cliente va a pedir: **OAuth/SSO y integración de stream**.
5. **Si el entregable TIENE que ser propietario de punta a punta**, la única
   plataforma permisiva del tier es `kilobyteno/LANMS` (Apache-2.0, 11.357 B) —
   ⚠️ **pero es gestión de LAN party, no de competencia**: gestiona el evento y
   **no** la llave, así que se compone con el motor del punto 1 y se cuenta como
   "evento + motor", nunca como "plataforma".

**El control de entrada (Receta 20).** Las 5 licencias de esta receta se
byte-leen antes de escribir una línea: MIT 1.072/1.063/1.082/1.068, Apache-2.0
11.357. **`g-loot` y `trueskill` se rechazan por lectura, no por badge.**

---

## 🆕 Receta 92 · **El expediente de autorización del evento** (EMEA; Francia primero)

**El deber es francés, tiene plazo y tiene retención** — y por eso es software,
no asesoría. Bajo el **Décret 2017-871** (vigente al 2026-09-09):

1. **Clasificar el evento** por país, presencial/online, monto de la bolsa y
   edades admitidas. ⚠️ **El umbral está EN DISPUTA en las fuentes** (una guía
   de organizador habla de competición **física con premios > 10.000 €**, otra lo
   plantea como deber general) y **el plazo también** ("entre 1 año y 30 días
   antes" vs "al menos 30 días antes"). 🔴 **El sistema NO elige una**: emite
   **la lectura más conservadora** —declarar, y declarar con 30 días de
   margen— y **registra la discrepancia en el expediente** para que el abogado
   local la resuelva con el texto de Légifrance.
2. **Bloquear la inscripción, no avisarla.** Menor de **12 años** + premio en
   efectivo ⇒ **inscripción rechazada**. Entre **12 y 16** ⇒ inscripción
   **suspendida** hasta cargar la autorización del representante legal.
3. **Custodiar la evidencia con reloj.** Copia de la autorización parental y los
   datos de identidad, **retenidos 1 año**, con **borrado programado** al
   vencimiento. 🟢 Es el mismo patrón de *libro mayor de evidencia* que esta
   flota ya construyó para el `.DDD` del tacógrafo: **un deber de retención con
   fecha es un cron, no una política**.
4. **No prometer el andamiaje deportivo.** El esports **no es disciplina
   reconocida** por el CNOSF ni el Ministerio de Deportes francés en 2026: no
   hay licencia federativa ni régimen antidopaje que heredar, y **decirlo por
   escrito en el SOW** evita la expectativa.
5. **El Art. 50 del AI Act entra si el torneo usa IA de cara al espectador.**
   Comentarista sintético, resúmenes generados o arbitraje asistido ⇒ deber de
   transparencia, y el **marcado legible por máquina para sistemas ya en mercado
   vence el 2026-12-02**. Se declara en el mismo expediente.

**Entregable:** no un dashboard, sino **un expediente por evento** con estado
(declarado / pendiente / vencido), el acuse, las autorizaciones parentales y su
fecha de borrado. **El agente arma y recuerda; el organizador firma y declara.**

---

## 🆕 Receta 93 · **El pre-chequeo de elegibilidad del participante** (NA primero, APAC por sede)

**Es la silla de Norteamérica justamente porque allí NO hay estatuto de
esports.** El deber vive en tres cuerpos ajenos, y los tres consumen datos
estructurados que la plataforma ya tiene.

1. **Entrada:** residencia, nacionalidad, edad, estado/ciudad del evento, tipo
   de bolsa (efectivo / especie / convertible), y si el jugador compite por
   contrato o sólo por premio.
2. **Las tres puertas de NA:**
   - **Inmigración:** jugador internacional ⇒ típicamente **P-1A**; si compite
     **sólo por premio**, existe la vía **B-1**, que es **decisión de diseño del
     evento**. El sistema marca **qué expediente corresponde y cuánto tarda**;
     no lo presenta.
   - **Fiscal:** premio a no residente ⇒ **retención del 30%** salvo tratado
     aplicable. El sistema **calcula el neto y emite el aviso al jugador antes
     de que compita**, que es donde se evita la disputa.
   - **Concursos:** si el formato mezcla **premio + azar + consideración**, el
     torneo es **lotería ilegal**: el sistema **rechaza el formato en diseño**,
     no en producción.
3. **El menor:** contrato firmado por menor es **anulable** en muchos estados ⇒
   exigir firma de padre/tutor **como condición de inscripción**. 🔴 **Hueco
   declarado:** no se ubicó fuente de **derecho laboral de menores** aplicado a
   esports (permisos, horas), que es estatal; **se marca como pendiente y no se
   simula**.
4. **El conmutador APAC, porque el alcance es POR SEDE y no por país:** en China
   la aprobación es **municipal** —Shanghái exige aprobar el evento **como
   evento deportivo**; Chengdu y Xi'an, presentación según distrito; Pekín,
   Hangzhou, Suzhou y Wuhan **sin aprobación especial**— así que un circuito
   nacional tiene **tantos regímenes como ciudades**. En Japón, la bolsa dispara
   el régimen de **primas** (ver Receta 94). En India, la inscripción del juego
   dispara **dos puertas en serie**.
5. **La frontera, escrita en el SOW:** el agente **calcula, arma y advierte**;
   **el abogado migratorio y el contador firman**. Igual que en el pase 19 de
   education: *el agente calcula, el humano responsable emite*.

---

## 🆕 Receta 94 · **El encuadre del premio y el expediente de integridad** (APAC/Japón + LATAM/Brasil + Global)

**Dos modos de falla independientes que nadie unió, y los dos matan el mismo
torneo.**

**(A) El encuadre del premio — Japón y Brasil, por caminos opuestos.**

- **Japón:** la bolsa financiada por el editor se lee como **prima promocional**
  bajo la **Ley de Primas** (tope reportado **JPY 100.000**), salvo que el premio
  se caracterice como **contraprestación por servicios profesionales**. El
  paquete que JeSU recomienda es **tres cosas juntas**: licencia pro +
  participación **por invitación** + **contrato individual** con cada
  competidor. Desde **jun-2023** la licencia **junior** admite premio "en rango
  razonable". Y la cuota de inscripción **no debe exceder el costo operativo
  real** para no caer en "negocio de entretenimiento" regulado. ⚠️ **La
  discrepancia se imprime:** la **Consumer Affairs Agency** habría indicado que
  **la licencia nunca fue requisito**. 🔴 **El entregable no apuesta a una
  lectura: produce el expediente de las TRES patas**, que es válido en ambas.
- **Brasil:** el problema es **inverso y es una contradicción de texto**. El
  **Decreto 13.138/2026** (14-oct-2026) reconoce en su **art. 18** los torneos
  como manifestación deportiva, mientras la **Lei 14.852/2024, art. 5º,
  parágrafo único**, **excluye** de la definición de juego electrónico aquellos
  con **premios en activos reales o virtuales**. **Si la bolsa es convertible a
  dinero, el objeto se cae de la definición que lo reconoce.** ⇒ **Documentar
  por escrito el encuadre de la bolsa, versionarlo, y tenerlo listo el día que
  salga el acto complementario** — que el propio decreto anuncia, y que Conjur
  (**2026-11-29**) advierte que concentra lo esencial.

**(B) El expediente de integridad — el tier con CERO oferta open source.**

**ESIC** —asociación privada, **no** federación; recordar que **no existe
autoridad internacional** desde que el COI y Arabia Saudí terminaron su
cooperación en **oct-2025**— resolvió en 2026 casos con nombre y fecha: baneo
**de por vida** a *Vintage* y **5 años** a *DarkMago* (Dota 2 del EWC, registro
efectivo **2026-07-14**), **4 años** a *nifee* (ESL Pro League S22, abr-2026),
**5 jugadores** de NOMERCY (**2026-10-15**), **5 años** por bajo rendimiento
deliberado en eBasketball H2HGGL, y **6 participantes** de Team SENZA con
órdenes de 12 meses + **USD 20.000** al equipo — éstas últimas **por no
cooperación y SIN hallazgo de amaño**, distinción que el expediente debe poder
expresar.

**Lo que se construye, y es el hueco del plano:**

1. **Cola y clasificación** del reporte (jugador, espectador, casa de apuestas,
   detección automática), reusando la forma del **cycle 26**: cola → revisor →
   motivos → apelación → rastro.
2. **Instantáneas inmutables y fechadas**, porque el hecho que se discute es
   *"este jugador estaba inelegible EN ESTA FECHA"* — igual que el
   reconciliador del registro de dispositivos del pase 19 de automotive.
3. **Tres veredictos distinguibles**, no dos: *hallazgo de amaño*, *sanción por
   no cooperación* y *sin hallazgo*. 🔴 **Confundir los dos primeros es
   difamación**, y ESIC se cuida explícitamente de distinguirlos.
4. **Reporte de excepciones, no dashboard.**
5. **La frontera:** el sistema **ordena el expediente y propone**; **el panel
   disciplinario resuelve**. Ningún agente emite una sanción.

**Por qué (A) y (B) van en la misma receta:** las dos son **la defensa del
resultado**. Un torneo cuyo premio está mal encuadrado pierde dinero; uno cuyo
expediente de integridad no se sostiene **pierde el resultado**, que es lo único
que un torneo produce.

---

## 🆕 Receta 95 · **Leer el archivo de licencia HASTA EL FINAL — el canal 16, para obligaciones que no son de copyright**

**Por qué hace falta un canal más.** Los 15 canales de esta KB responden
**dónde** está el grant y **qué** dice. Ninguno responde: *¿el archivo contiene,
además del grant, una prohibición que no proviene del derecho de autor?*
`sublee/trueskill` demostró que sí puede (ver T123): **BSD-3 válido** + una
sección `Caution` que limita el uso de la **marca** a **Xbox Live o proyectos no
comerciales**, con el autor recomendando buscar otro sistema si el proyecto es
comercial. **Badge `NOASSERTION`.**

**El procedimiento, 6 pasos:**

1. **Leer el archivo COMPLETO**, no las primeras 40 líneas ni la línea de
   título. El veto de `trueskill` está **antes** del grant; el carve-out de
   `Spatial_Audio_Framework` (cycle 28) estaba **dentro**; el de
   `FidelityFX-SDK`, en una **lista de 943 archivos**.
2. **Buscar vocabulario que no sea de copyright:** `trademark`, `brand`,
   `permits only`, `Caution`, `All rights reserved` junto a un grant permisivo,
   `endorse`, nombres de **titulares que no son el autor del repo** (en
   `trueskill`, **Microsoft** aparece en el LICENSE de un repo de Heungsub Lee).
3. **Separar las tres preguntas** y responderlas por separado: *(i)* ¿puedo
   copiar y modificar? (copyright), *(ii)* ¿puedo llamarlo así? (marca),
   *(iii)* ¿el titular permite mi caso de uso? (permiso). **Un permisivo puede
   dar sí, no, no.**
4. **Anclar sin `^`.** La línea de título de **Apache-2.0 va indentada con 33
   espacios** y el canónico de `apache.org` **empieza con una línea en blanco**:
   `grep -E '^Apache'` **nunca matchea** y produce un falso *UNKNOWN*. Usar
   `grep -oE '(Apache License|GNU [A-Z ]+PUBLIC LICENSE|MIT License)'` sin
   ancla.
5. **Verificar la identidad del repo antes de tabular la URL.** `ls-remote`
   puede responder por una dirección que el search API no indexa, y dos repos
   homónimos pueden ser **repos distintos**: comparar **`HEAD`**
   (`Bug38/oozturn` `519de04b` ≠ `Oozturn/oozturn` `0441540c`). **La hipótesis
   "es una transferencia" era falsa y se descartó midiendo.**
6. **Medir bytes sobre FICHERO y no concluir por tamaño ni por hash.** Este pass
   midió **0 B de diferencia con hash distinto** (AGPL 34.523 B, dos variantes)
   y **1 B de diferencia por una línea en blanco inicial** (Apache 11.357 vs
   11.358). **El tamaño es filtro; el hash detecta cambio, no licencia; sólo la
   lectura decide.**
---

## 🆕 Receta 100 · **El gate del glifo: decidir el deber de renombrado ANTES de hornear el atlas** (Global)

**El problema, en una frase:** el pipeline estándar de fuentes de un juego
—subsetear y convertir a atlas— **es jurídicamente una modificación de la
fuente**, y si la fuente declara un *Reserved Font Name*, el resultado **debe
renombrarse**. El defecto no vive en el repo del juego: vive en el build, y no
lo ve ningún auditor que mire sólo el `LICENSE` de la raíz.

**Piezas concretas (todas verificadas por bytes en el cycle 34):**

- [fonttools/fonttools](https://github.com/fonttools/fonttools) — MIT, 1.072 B `6787208f83f6` — `pyftsubset`
- [Chlumsky/msdf-atlas-gen](https://github.com/Chlumsky/msdf-atlas-gen) — MIT, 1.079 B `1414ad296825` — horneado
- [googlefonts/fontbakery](https://github.com/googlefonts/fontbakery) — Apache-2.0, 10.851 B `b04c8850fdf6` — **checks de RFN, leídos al revés**

**El cableado, y el paso 2 es el que nadie hace:**

```
  TTF/OTF de origen
        │
        ├─► 1. ESCALERA DE GRANT a cualquier profundidad, no sólo la raíz:
        │      LICENSE, LICENSE.txt, OFL.txt, LICENSE-OFL (SIN extensión),
        │      <Familia>/LICENSE, ee/LICENSE, docs/LICENSE.md
        │      → y COMPARAR sha entre subdirectorios: si Sans/ y Serif/
        │        traen el MISMO sha, es un grant, no dos
        │
        ├─► 2. ¿DECLARA Reserved Font Name?  ◄── EL PASO QUE FALTA
        │      grep -i "Reserved Font Name" sobre el FICHERO COMPLETO,
        │      nunca sobre la primera línea (en Plex y Source Han Sans
        │      está en la línea 1; en Noto CJK NO)
        │      │
        │      ├── SÍ ─► el subset DEBE renombrarse. Fijar el nombre
        │      │         de familia derivado AQUÍ, antes del atlas,
        │      │         porque luego está en los binarios
        │      └── NO ─► subset libre, pero el AVISO DE COPYRIGHT
        │                sigue siendo obligatorio
        │
        ├─► 3. pyftsubset  (= MODIFICACIÓN a efectos de licencia)
        ├─► 4. msdf-atlas-gen  (= CAMBIO DE FORMATO, también modificación)
        │
        └─► 5. fontbakery EN SENTIDO INVERSO: sus checks de RFN marcan
               "problema" lo que para el estudio es "deber de renombrar
               cumplido". Se usa como DETECTOR, y se INVIERTE el veredicto
               en el informe. No se acepta su semántica tal cual.
```

**Lo que NO se promete:** que esto sustituya un dictamen. La FAQ canónica de SIL
**no se pudo leer de primera mano en este pass** (`openfontlicense.org` no
resuelve en la sesión): la doctrina de *subsetting = modificación* viene de
fuentes secundarias concordantes. **La receta produce el expediente y la
pregunta bien planteada; el dictamen lo firma un abogado.**

---

## 🆕 Receta 101 · **La matriz de deber lingüístico por SKU y por región** (NA primero; Quebec es el caso duro)

**El problema:** cuatro regiones regulan el idioma sobre **cuatro objetos
jurídicos distintos**, y ningún estudio tiene una tabla que los cruce con su
inventario de SKUs.

| Región | Objeto regulado | Disparador | Fuente |
|---|---|---|---|
| **NA / Quebec** | **La INTERFAZ del software** | Art. 52.1 de la Charte: software **incl. juegos y SO** debe estar **disponible en francés** salvo que **no exista versión francesa**. Loi 96 plena desde **1-jun-2025**; stock con marca no conforme vendible **hasta 1-jun-2027** | secundaria ⚠️ |
| **EMEA / Francia** | La **información al consumidor** | Loi Toubon (4-ago-1994); el concepto cubre **presencia** del francés, no calidad. **Alcance a la interfaz de un videojuego: NO CONFIRMADO** | secundaria, **hueco** |
| **APAC / China** | El **EXPEDIENTE de aprobación** | La localización completa a chino simplificado es **parte integral de la solicitud del ISBN** de la NPPA ⇒ **bloquea el lanzamiento**, sin plazo publicado | secundaria |
| **APAC / Corea** | La lengua **del CONTRATO** y el **canal** | ToS con **coreano como lengua de control**; **representante doméstico** obligatorio desde **23-oct-2025** (>~700 k USD o >100 k usuarios) | secundaria |
| **LATAM / Brasil** | La **información y la ADVERTENCIA** | Art. 31 del CDC (Lei 8.078/1990): información **en lengua portuguesa**; doctrina lo aplica a la advertencia de seguridad del videojuego, con posible **defecto de comercialización** del importador | secundaria + STJ (caso ajeno) |
| **LATAM / México** | — | **NORMA APLICABLE EN DUDA.** NOM-024-SCFI-2013 exige español pero su alcance declarado son electrónicos/electrodomésticos; **cobertura de software no confirmada**; PROY-NOM-024-SE-2022 la cancelaría, **estado sin confirmar** | **hueco** |

**El algoritmo, y su entrada ya existe en el estudio:**

```
  para cada SKU × cada región de venta:
     1. ¿en qué idiomas EXISTE hoy esta SKU?      (inventario propio)
     2. ¿la región exige alguno que falte?        (tabla de arriba)
     3. Quebec, caso especial e INVERTIDO:
        el deber nace de que EXISTA una versión francesa EN CUALQUIER
        MERCADO. Localizar para Francia CREA la obligación en Quebec.
        ⇒ la columna "FR existe" es un disparador, no una exención
     4. salida: lista de SKUs en falta + fecha límite por región
        (1-jun-2027 para el stock de marca no conforme en Quebec)
```

**Por qué es vendible y acotado:** no hay nada que predecir. El derecho está
determinado por la norma y los idiomas están determinados por el inventario:
**es un cruce de dos tablas que el estudio ya posee.** El error de alcance que
hay que evitar es vender un "motor de decisión regulatoria": lo que falta es
**la tabla cruzada y el expediente que la justifica**.

---

## 🆕 Receta 102 · **Rig de pseudolocalización y cobertura de glifos en CI** (EMEA por el reloj de EN 301 549; APAC por CJK)

**El problema:** dos fallos distintos que se detectan en el mismo sitio y hoy no
se detectan en ninguno — **truncamiento** (el texto traducido no cabe) y
**carácter ausente del atlas** (el jugador ve `?`). Un AAA tiene documentado en
foro público un charset CJK incompleto sustituyendo caracteres por `?`.

**Piezas:**

- [martincostello/Pseudolocalizer](https://github.com/martincostello/Pseudolocalizer) — **MIT**, 1.081 B `e0497cb1266a` — `.resx`/XLIFF/PO → `qps-Ploc`, **+30 % de longitud**, corchetes, espejo RTL
- [tryggvigy/pseudo-localization](https://github.com/tryggvigy/pseudo-localization) — MIT, 1.073 B — para UI web/Electron
- [fonttools/fonttools](https://github.com/fonttools/fonttools) — MIT — `pyftsubset` y lectura de `cmap`
- [harfbuzz/harfbuzz](https://github.com/harfbuzz/harfbuzz) — "Old MIT" — shaping real, no aproximado
- [fribidi/fribidi](https://github.com/fribidi/fribidi) — **LGPL-2.1+, enlazar** — bidi para árabe/hebreo

**El cableado:**

```
  strings traducidos (XLIFF/PO)
        │
        ├─► A. PSEUDOLOCALE qps-Ploc (+30 %, corchetes, acentos)
        │      → render de la UI → ¿truncamiento? ¿solape? ¿clipping?
        │      Los corchetes delatan además CONCATENACIÓN y texto HARDCODEADO
        │
        ├─► B. COBERTURA DE GLIFOS, el gate que falta:
        │      conjunto de code points USADOS por las traducciones reales
        │        ∖ conjunto de code points PRESENTES en el cmap del subset
        │      = lista de caracteres que saldrán como "?"
        │      ⇒ FALLA EL BUILD. No es un warning: es texto ilegible
        │
        ├─► C. BIDI: espejo RTL con fribidi enlazado + shaping con harfbuzz
        │
        └─► D. reflow/contraste contra WCAG 2.2 A/AA
               ◄── EN 301 549 V4.1.1, publicada 2-sep-2026, subió el nivel.
                   Lo ya certificado contra la versión anterior hay que
                   VOLVER A MEDIR
```

**El hueco que esta receta ocupa, dicho con precisión:** no existe rig de
pseudolocalización específico de motor de juego en GitHub. Los cuatro
disponibles son .NET, JS, Dart y Ruby, y el único integrado en un motor (Unity
Localization) **no es open source**. **El paso B no existe en ninguno de los
cuatro** — es la pieza propia.

---

## 🆕 Receta 103 · **El stack de localización que Globant SÍ puede embarcar** (Global)

**Por qué hace falta esta receta:** la herramienta más capaz del eslabón,
[rouges78/gamestringer](https://github.com/rouges78/gamestringer) (146 ★, 20+
motores, 12 parsers), **define `Commercial Use` incluyendo `use by any company
or commercial entity`**. Globant está excluida **por naturaleza, no por
propósito**: no hay forma de usarla, ni internamente. Esta receta es la
**reconstrucción permisiva** de lo que esa herramienta hace.

| Función que gamestringer cubre | Sustituto permisivo | Licencia | Hueco real |
|---|---|---|---|
| Bucle de traducción con crítica | [andrewyng/translation-agent](https://github.com/andrewyng/translation-agent) | **MIT** 1.066 B `7d5351e06f58` | **No sabe de juegos**: hay que añadir placeholders y límites de UI |
| Extracción/reinyección por motor | **nada permisivo y genérico** | — | 🔴 **Pieza propia por motor.** Es el trabajo real: `.locres` de Unreal, recursos de Godot, `.rpy` de Ren'Py |
| Memoria de traducción y revisión humana | [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3** 1.525 B | Resuelto, y **es la única opción enteramente permisiva** (Weblate es GPL; Tolgee trae subárbol no comercial) |
| Conversión de formatos | [translate/translate](https://github.com/translate/translate) | **GPL** | **Fuera del juego**, herramienta de equipo |
| Gramática plural/género | [Fluent](https://github.com/projectfluent/fluent) / [ICU](https://github.com/unicode-org/icu) | **Apache-2.0** / **Unicode-3.0** | Resuelto |
| Runtime en el juego | [i18next](https://github.com/i18next/i18next) | **MIT** 1.082 B | Resuelto (ya catalogado) |
| Render del idioma | Receta 100 | **MIT** en todo el pipeline | **El RFN hay que resolverlo** |
| QA de UI y glifos | Receta 102 | **MIT** | **El gate de cobertura es pieza propia** |

**Las tres reglas de licencia de este stack, cada una con su motivo medido:**

1. **Dentro del juego, sólo permisivo.** `i18next` (MIT), `harfbuzz` ("Old MIT"), `msdf-atlas-gen` (MIT), `stb_truetype` (dominio público). **`fribidi` es LGPL: se enlaza dinámicamente, no se vendoriza.**
2. **Fuera del juego puede ir copyleft.** Weblate (GPL-3.0) y `translate/translate` (GPL) son servicios del equipo: el reparto por función que esta KB ya midió.
3. **Nunca vendorizar un monorepo sin mirar sus subárboles.** `tolgee/tolgee-platform` es Apache-2.0 **excepto `ee/` y `webapp/src/ee`**, que son **uso no comercial** (T142). Y **nunca clasificar por el badge**: `ark-pixel-font` muestra "MIT" y **la fuente que se embarca es OFL-1.1** (T141).

**Y la regla de integridad, por el caso de este pass:** antes de aceptar una
etiqueta, **contar los bytes y sondear las cláusulas de cierre**.
`lord0fturk/RenLocalizer` declara GPL-3.0-or-later por SPDX sobre un fichero de
**4.237 B en 91 líneas sin `END OF TERMS AND CONDITIONS`** y con el titular de la
FSF sustituido (T144). **Etiqueta, SPDX e íncipit coinciden en decir GPL; sólo el
recuento de bytes revela que el texto no está.**

## 🆕 Receta 104: **El emisor de cue sheet AVR+ para la banda sonora de un juego** (Global) — el hueco más limpio que ha encontrado esta KB, y lo que NO se puede prometer

**Para quién:** estudio o publisher que quiere que la música de su juego genere
regalías identificables para sus compositores, y que hoy no declara nada porque nadie
le ha dado un formulario.

**Por qué es el hueco más limpio:** CISAC publicó el **18-jun-2026** el esquema
**AVR+** (JSON Schema con documentación y ejemplos de implementación, en
`formats.cisac.org/avr`) y **no existe NI UNA implementación abierta**: cuatro
consultas independientes a `search/repositories` dan `total=0`. **Formato fijado por
un tercero + documentado + sin incumbente OSS.**

⚠️ **LO QUE HAY QUE DECIRLE AL CLIENTE EN LA PRIMERA REUNIÓN, Y VA ANTES DE LA
ARQUITECTURA:** AVR+ y el *Global Cue Sheet Standard 2.0* están **redactados para el
sector audiovisual (cine y TV)**. **No se localizó ninguna fuente que acredite que los
videojuegos estén en su ámbito**, y se buscó a propósito. ⇒ **esto se vende como
"adoptar el formato de la industria para que tus datos sean legibles por las
sociedades", NO como cumplimiento de un deber del estudio.** Vender lo segundo sería
falso. El deber acreditado, cuando existe, es regional (Receta 105).

**Piezas, todas con licencia verificada el 2026-12-04:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Identidad de la obra | [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** (`COPYING.md`) | Resuelve obra/grabación/intérprete e **ISRC/ISWC**. Se **aloja**, no se empotra. |
| Catálogo y orquestación | [beetbox/beets](https://github.com/beetbox/beets) | **MIT** | ⭐ El permisivo vivo más fuerte: vendorizable. Lleva el inventario de pistas del juego. |
| Formato de intercambio | [miqwit/dedex](https://github.com/miqwit/dedex) | **MIT** | Parser DDEX ERN para ingerir lo que ya mandan sellos y distribuidores. |
| Validación del envío | [wavbee/ddex-ern-validate](https://github.com/wavbee/ddex-ern-validate) | **MIT** | Cierra el par *parse/validate*. |
| Precedente a portar | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | **AGPL-3.0** | 🔴 **Se LEE, no se copia.** `backend/src/Controller/Api/Stations/Reports/SoundExchangeAction.php` es la única implementación abierta de un informe de uso estatutario: **es el modelo de la mecánica, y su AGPL contamina si se copia.** |

**Cómo se cablea, y el orden importa:**

1. **La identidad primero, el informe después.** Sin `ISRC` (grabación) e `ISWC` (obra)
   resueltos, el AVR+ sale con huecos y la sociedad no puede casar: es exactamente el
   fallo que CISAC dice que el formato viene a corregir. ⇒ **alojar
   `musicbrainz-server` y resolver identificadores en el ALTA de cada pista**, no al
   emitir.
2. **`beets` como registro de verdad del juego**, con un campo propio por pista:
   origen (encargo / librería / generada), contrato, y **licencia de los pesos si es
   generada** (ver Receta 107).
3. **El emisor AVR+ se escribe desde cero y es el entregable propietario.** Es
   legítimo: el esquema es público y **no hay OSS que reutilizar**. Leer
   `SoundExchangeAction.php` para la **mecánica** (catálogo → ventana de conteo →
   agregación → fichero), **no para el código**.
4. **Validar contra el JSON Schema publicado, y versionarlo.** El formato es de
   jun-2026 y su dueño no es el cliente ni Globant: **vigilancia del esquema como
   servicio**, que es como se dislodga este tipo de gate.

🔴 **Gate de licencia del entregable:** `musicbrainz-server` (GPL) y `AzuraCast`
(AGPL) **se alojan o se leen**; lo que se embarca es `beets` + `dedex` +
`ddex-ern-validate` (**los tres MIT**) + código propio. **Si alguien enlaza
`chromaprint`, el entregable se vuelve LGPL: ver Receta 106.**

## 🆕 Receta 105: **El gate de ejecución pública de ECAD para una plataforma de juegos con UGC** (LATAM / Brasil) — el único régimen localizado que nombra *games* de forma explícita, y la obligación recae en LA PLATAFORMA

**Para quién:** operador de una plataforma de juegos, o de un juego con contenido
subido por usuarios, con jugadores en Brasil. **Aplica aunque el estudio no sea
brasileño**: el hecho imponible es la ejecución pública en Brasil.

**Por qué este sí es un deber y no una analogía — y por qué LATAM va DELANTE aquí:**
el **Regulamento de Arrecadação** de ECAD, en su revisión de **17-abr-2026**, tiene
**una categoría propia de "Games / Plataformas de jogos online"**. Y la doctrina de
ECAD, tal como la publica, tiene tres filos que cambian el diseño del software:

1. **El uso de obras musicales en sitios, apps o plataformas es ejecución pública
   *independientemente de que haya ingreso o lucro*.** ⇒ un juego gratuito, una demo
   o una beta **no quedan fuera**.
2. **ECAD es la única entidad que concede la licencia de ejecución pública musical en
   Brasil.** ⇒ no hay ruta de "negociar directo con el titular" que evite el trámite.
3. 🔴 **En contenido publicado por terceros, la obligación recae sobre LA PLATAFORMA
   QUE TRANSMITE, no sobre quien lo subió.** ⇒ **el riesgo del UGC musical es del
   operador.** Esto conecta directamente con el plano del invitado (cycle 29) y con el
   del pago al creador (cycle 33): **la misma pista subida por un jugador es
   responsabilidad de quien la sirve.**

⚠️ **Procedencia, dicha con precisión: NO se pudo leer el texto primario.**
`www4.ecad.org.br` da **`ENOTFOUND`** por WebFetch y **000** por `curl` desde este
entorno (mismo defecto de red que arrastra la flota). Lo anterior viene de fuentes
secundarias concordantes más las propias páginas de ECAD citadas por ellas. **Las
tarifas exactas de la categoría de games NO se obtuvieron** (los fragmentos salen
truncados); el valor de la **UDA** se reporta en **R$ 107,31** vigente hasta dic-2026 y
las bandas se calculan sobre **receita bruta** con mínimos en UDAs. 🔴 **VERIFICAR LA
TABLA VIGENTE Y LA REVISIÓN APLICABLE ANTES DE COTIZAR** — las fuentes discrepan entre
una revisión de 17-abr-2026 y otra de 10-ago-2026.

**Cómo se cablea:**

| Paso | Pieza | Licencia | Qué hace |
|---|---|---|---|
| 1. Identificar en la PUERTA | [acoustid/acoustid-server](https://github.com/acoustid/acoustid-server) autoalojado | **MIT** | Huella de toda pista subida **antes de publicarla**, no en un job nocturno. |
| 2. Resolver la obra | [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | GPL-2.0+ (alojado) | De huella a obra/ISRC/ISWC/titular. |
| 3. Contar la ejecución | [metabrainz/listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) | GPL-2.0 (alojado) | **Qué sonó, cuántas veces, en qué ventana** — la base de cualquier liquidación. |
| 4. Declarar y liquidar | código propio | — | Informe por categoría ECAD sobre receita bruta. **No hay OSS que lo haga.** |

**Las dos decisiones de diseño que la regla 3 obliga:**

- **El gate va en el ALTA del contenido, no en el reporte.** Si se identifica al
  liquidar, la plataforma ya transmitió material no licenciado y el deber ya se
  incumplió. Es el mismo error que la Receta 96 evita en DAC7 (diligencia como puerta
  de alta, no como job nocturno).
- **Bloquear la publicación cuando la huella no resuelve** es una decisión de producto,
  no técnica: hay que decidirlo con el cliente, porque convierte "subir una pista" en
  un flujo que puede fallar. **La alternativa —publicar y declarar después— deja el
  riesgo en el operador, que es justo donde la regla 3 lo pone.**

🟡 **Hueco de producto, y es el más concreto del plano: ninguna de las cinco
plataformas abiertas medidas declara ámbito LATAM ni soporte de ECAD.** El informe que
`AzuraCast` sí emite es el de **SoundExchange (EE.UU.)**. **La mecánica se porta, el
formulario no existe en abierto.**

## 🆕 Receta 106: **Identificar música SIN contaminar el entregable** (Global) — el aislamiento por PROCESO, porque el enlace estático no es negociable

**Para quién:** cualquier equipo de las Recetas 104/105 que tenga que embarcar algo
propietario y necesite huella acústica.

**El problema, medido:** `acoustid/chromaprint` es **LGPL-2.1 de hecho** — su propio
`LICENSE.md` (1.800 B · `489f6821aef5`) dice *"As a whole, Chromaprint should be
therefore considered to be licensed under the LGPL 2.1 license"* **aunque su primera
línea diga MIT** — y, peor, **su licencia en binario depende del FFT con que se
compile** (T146). No hay alternativa permisiva viva: `dejavu` (MIT, 6.791★) **murió en
2024-04-22** y el resto del tier es AGPL/GPL (T147).

**La solución es de arquitectura, no de licencia, y es la parte vendible:**

1. 🔴 **NO enlazar `chromaprint` (ni `pyacoustid`, que lo envuelve) dentro del binario
   propietario.** Con LGPL, el enlace estático arrastra obligaciones sobre el
   resultado.
2. ✅ **Ejecutarlo como PROCESO SEPARADO detrás de una frontera de red o de CLI**: el
   servicio de huella es un contenedor propio que expone HTTP; el entregable
   propietario habla con él. La LGPL se cumple sobre **ese** componente, que se
   entrega aparte y sin modificar.
3. ✅ **El servidor de casamiento sí es MIT**: `acoustid/acoustid-server` (93★,
   2026-12-02) se aloja y se adapta sin arrastre. **Es la única pieza permisiva viva
   del tier y por eso es el centro del diseño.**
4. 🔴 **Pero el MIT del código NO compra los DATOS.** El corpus de huellas y metadatos
   de AcoustID es **CC BY-SA 3.0**. ⇒ **se puede consultar y alojar; redistribuir el
   corpus (o un derivado) arrastra ShareAlike.** Si el cliente quiere un corpus
   propio, hay que **construirlo con su propio catálogo**, que para un estudio es
   factible: su banda sonora es suya.
5. ⚠️ **Fijar el FFT y documentarlo en el SBOM.** Es la única forma de que la licencia
   del binario sea una afirmación y no una conjetura, y **es un dato que no está en el
   repositorio**.

**Qué queda en cada lado de la frontera:**

| Lado propietario (embarcable) | Lado alojado/separado (copyleft) |
|---|---|
| [beets](https://github.com/beetbox/beets) **MIT**, [dedex](https://github.com/miqwit/dedex) **MIT**, [ddex-ern-validate](https://github.com/wavbee/ddex-ern-validate) **MIT**, [musictag-cli](https://github.com/yujiangqaq/musictag-cli) **MIT**, emisor AVR+/ECAD propio | [chromaprint](https://github.com/acoustid/chromaprint) **LGPL-2.1**, [musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) **GPL-2.0+**, [listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) **GPL-2.0**, [essentia](https://github.com/MTG/essentia) **AGPL-3.0** |

🔵 **Y la advertencia de AGPL para la propuesta, no para la integración:** si se opera
`AzuraCast` o `essentia` **como servicio** para el cliente, la AGPL activa la
obligación de fuente **frente al usuario del servicio**. Eso se decide y se cotiza
antes, no después.

## 🆕 Receta 107: **El gate de procedencia de la música generada por IA** (Global, con reloj en EMEA) — porque el repo más estrellado del nicho tiene los PESOS no comerciales

**Para quién:** cualquier estudio que esté generando música o ambiente con IA y piense
embarcarlo.

**El hecho que detiene el envío, medido en bytes:**
`facebookresearch/audiocraft` (**24.001★**) tiene **código MIT** (1.088 B) y **pesos
CC BY-NC 4.0** (`LICENSE_weights`, **19.332 B · `1d8ca66080a2`**). **El badge del repo
dice `MIT` a secas y el segundo fichero sólo aparece si listas el árbol.** ⇒ **la
música generada con los pesos publicados de audiocraft NO se puede embarcar en un
juego comercial.** Es el *grant partido por artefacto* del cycle 33, en su forma más
caro de descubrir tarde.

**El reloj regulatorio que lo vuelve urgente, y es de EMEA:** el **Tribunal Regional
de Múnich falló el 31-jul-2026 a favor de GEMA contra Suno**, resolviendo que entrenar
con obras protegidas y reproducirlas en la salida infringe derechos, con **cese,
derecho de información y daños**, y rechazando el argumento de *fair use*; se reporta
que el conjunto de entrenamiento contenía **seis obras del repertorio de GEMA**.
⚠️ **No es firme** (Suno declaró evaluar recurso) y **el texto de la sentencia no se
leyó**: `eur-lex` y los hosts de las sociedades no son alcanzables desde este entorno.
🔵 **Lo que sí se puede afirmar: el riesgo de la música generada dejó de ser
reputacional y pasó a tener una resolución judicial europea detrás.**

**El gate, que es de BUILD y no de política:**

| Paso | Pieza | Licencia | Qué hace |
|---|---|---|---|
| 1. Campo obligatorio de procedencia | [beets](https://github.com/beetbox/beets) | **MIT** | Cada pista lleva: origen, modelo, **licencia de los PESOS**, y contrato si es encargo. Sin el campo, no entra al catálogo. |
| 2. Etiqueta legible por máquina | [musictag-cli](https://github.com/yujiangqaq/musictag-cli) | **MIT** | Escribe la procedencia **en el fichero**, no sólo en una base de datos que se queda atrás. |
| 3. Rechazo en CI | código propio | — | **El build de release falla si alguna pista tiene pesos NC o licencia no resuelta.** |
| 4. Verificación acústica | [Panako](https://github.com/JorenSix/Panako) **AGPL**, alojado aparte | AGPL-3.0 | Huella **robusta a cambios de tono y tempo**: detecta la pista de terceros reproducida alterada, que es como llega el material no licenciado. |

**Por qué el paso 3 va en CI y no en una política escrita:** la licencia de los pesos
**no está en el badge del repo** y a menudo **no está en GitHub en absoluto** (los de
`Stability-AI/stable-audio-tools` viven en Hugging Face, **que este entorno no puede
leer** ⇒ gap declarado). Una política pide que alguien se acuerde; **un gate de build
lo impide.** Mismo razonamiento que el cycle 6 registró para el `cp -r` de packs de
skills copyleft que ningún gate de build veía.

🔴 **Regla corta para el estudio: la licencia del MODELO no es la licencia de la
MÚSICA que produce, y la del repo no es la de los PESOS. Son tres grants y hay que
leer los tres.**

---

## 🆕 Receta 108: **El dossier de posición GCVA/ESPR** (EMEA) — el entregable es un AVISO DE RIESGO con fecha, no un certificado

**Para quién:** editor o estudio que vende consola o título en la UE y pregunta
*"¿a qué me tengo que certificar?"*. **La respuesta honesta hoy es "a un acuerdo
que se está re-fundando", y eso es el producto.**

**Lo que se entrega, cuatro folios:**

1. **Estado del instrumento.** GCVA **v5.1 de mar-2025**, SRI reconocida por la
   Comisión el **22-abr-2015** bajo la Directiva 2009/125. Deber material:
   **auto-power-down** y límites de potencia en navegación y reproducción.
2. **El riesgo con fecha, y es el núcleo.** Minutas del 16º Comité Directivo
   (21-ene-2025), verbatim: *"The official process, as foreseen under the new
   Ecodesign Regulation (ESPR), is not taking place yet, and it will be done in
   the next review v.6.0. Under the ESPR, the European Commission will have to
   adopt an implementing act listing the recognised SRIs."* ⇒ **el
   re-reconocimiento está diferido a una v6.0 que las minutas sitúan en 2026 y
   que no consta publicada**, y **ningún acto delegado de producto bajo ESPR
   constaba adoptado a 26-sep-2026**.
3. **La corrección de ámbito que el cliente probablemente tiene mal.** Si su
   equipo cree que **por debajo de 20 W está fuera**, está usando el ámbito
   **original**: el *Report on the 2023 Review of the GCVA* registra las consolas
   `<20 W` como **incorporadas, "Implemented as of 2021"**.
4. **Lo que no se promete.** Firmar el GCVA **no es una opción** para quien no
   fabrica consolas. El entregable es de **vigilancia y posicionamiento**, no de
   conformidad.

⚠️ **Advertencia de procedencia obligatoria en la portada del dossier:** todo lo
anterior es de **grado secundario**. `energy-efficient-products.ec.europa.eu` y
`efficientgaming.info` dan **`curl` 000 y `WebFetch` ENOTFOUND**. **Antes de
facturar esto hay que leer el GCVA 5.1 y el Review Report en primaria.**

**Trabajo recurrente vendible:** comprobar trimestralmente (a) si se publicó la
v6.0, (b) si salió el acto de ejecución que lista las SRI reconocidas, (c) si el
acto delegado de electrónica de consumo alcanza a las consolas.

---

## 🆕 Receta 109: **El banco de calibración del vatio** (Global) — cómo convertir una estimación del ±20–40 % en un número defendible, y qué sigue sin poderse publicar

**El problema, medido:** el único instrumento que da vatios **desde dentro de un
juego** es [`MattiaWasFound/watts`](https://github.com/MattiaWasFound/watts)
(MIT, 0★) y **su propio README lo descalifica**: *"an estimate, not a meter"*,
desvío *"10–15 % on an Apple Silicon Mac"* y *"20–40 % on a Windows or Linux
desktop"*, *"not been checked against a wall meter yet"*, y la frase que cierra:
*"**If you need watts you can bill or publish, put a meter at the socket.**"*

**El cableado, tres piezas y todas permisivas:**

| Pieza | Licencia | Dónde corre | Función exacta |
|---|---|---|---|
| [`MattiaWasFound/watts`](https://github.com/MattiaWasFound/watts) | `MIT` 1.063 B | **dentro del juego** (Unity/.NET), `WattsMeter.Watts` | Serie temporal **relativa** por escena/efecto |
| [`tdurieux/EnergiBridge`](https://github.com/tdurieux/EnergiBridge) | `MIT` 1.071 B | banco de pruebas, envuelve el ejecutable | **Verdad de referencia** en CSV, con GPU |
| [`hubblo-org/scaphandre`](https://github.com/hubblo-org/scaphandre) | `Apache-2.0` | banco, por proceso | Segunda opinión y atribución por proceso |

**Procedimiento:**

1. En un **rig de referencia fijo** (CPU/GPU/SO anotados), correr el título bajo
   `EnergiBridge` y, en paralelo, registrar `WattsMeter.Watts`.
2. Ajustar el **factor de corrección por plataforma** — y mantenerlo separado
   para Apple Silicon y para Windows/Linux, **porque el autor da dos desvíos
   distintos**.
3. Publicar **sólo deltas** ("el preset bajo consume un 22 % menos que el alto en
   este rig"), **nunca un absoluto**.
4. ⛔ **Lo que no se hace jamás:** meter la cifra de `watts` en un expediente
   GCVA, en la hoja del SGA Standard ni en un reporte CSRD. **Para un absoluto
   publicable hace falta medidor físico en el enchufe**, y eso es hardware, no
   repo.

🔴 **Si el cliente exige GPL cero, `powerjoular` (GPL-3.0, 128★, vivo
2026-12-03) queda FUERA** aunque sea el mejor mantenido: se usa en banco interno,
nunca en el entregable.

---

## 🆕 Receta 110: **Aislar el dataset ODbL del build** (Global) — la cláusula de DRM de `co2.js` apunta exactamente a un videojuego

**El hallazgo que la fuerza:** el `LICENSE` de
[`thegreenwebfoundation/co2.js`](https://github.com/thegreenwebfoundation/co2.js)
mide **12.678 B** frente a **11.357 B** del Apache-2.0 canónico, y el excedente
**no es el `APPENDIX`**: es una sección propia, **`Data Licences` en la línea
185**, que somete los datos de intensidad de red de **Electricity Maps** a la
**ODbL** con *"Share-Alike: Keep derivative works under the same license"* y
⛔ *"**Keep open: Provide unrestricted versions if using DRM**"*.

**La frontera, en una frase: el CÓDIGO es Apache-2.0 y se puede embarcar; los
DATOS son ODbL y un juego con DRM activaría la obligación de ofrecer una versión
sin restricciones.**

**El cableado:**

1. **El build NO contiene el dataset.** Nada de `npm install co2` dentro del
   cliente del juego.
2. El cliente envía **bytes/kWh en bruto** a un **servicio propio**; ese servicio
   —fuera del paquete con DRM— usa `co2.js` y devuelve **gramos de CO₂**.
3. En el servicio se conserva el `NOTICE` (562 B `336bb89525dd`) y **se acredita
   Electricity Maps** por nombre, que es la obligación de atribución.
4. Si el producto **necesita** la cifra offline, se usa **otro** factor de red
   cuya licencia permita el empotrado, **documentando la sustitución**; no se
   copia el de `co2.js`.

**Sondas de licencia obligatorias antes de firmar, y las dos primeras son las que
esta KB ha visto fallar:**

| Sonda | Por qué |
|---|---|
| `wc -c LICENSE` contra **11.357 B** (Apache) y **1.057 + len(titular)** (MIT) | Un excedente **es** contenido añadido, no ruido |
| Leer el `LICENSE` **hasta el final** | La sección de datos estaba en la **línea 185 de 225** |
| `NOTICE` siempre | Puede **sumar** obligación (retail nº 11) o **restar** ámbito (enterprise nº 13) |
| Matcher `^(licen[cs]e\|copying\|unlicense\|notice)[^/]*$` con **C británica** | Es lo que cazó el `LICENCE.md` de la spec SCI |

---

## 🆕 Receta 111: **El alimentador de la hoja "dispositivo del usuario final" del SGA Standard** (Global) — el hueco más limpio de este plano, y lo que NO se puede prometer

**El hueco, medido:** el **SGA Standard** pide por componente una **hoja de
entrada de datos**, y uno de sus ejes es el **consumo energético del dispositivo
del usuario final**. **No existe —ni abierto ni propietario localizado— ningún
componente que alimente ese eje desde telemetría real de un juego embarcado.** Y
**cero repos implementan el estándar** (`sustainable games alliance` → 1
resultado, de criptomonedas).

**Lo que se construye, con piezas que ya están medidas y son MIT:**

1. **Captura en cliente:** [`watts`](https://github.com/MattiaWasFound/watts)
   (MIT) para la serie de potencia estimada + horas de sesión por SKU y por
   plataforma.
2. **Reducción activa, y es la pieza que además mejora el producto:**
   [`wtfoliver/UnityEnergySaver`](https://github.com/wtfoliver/UnityEnergySaver)
   (**MIT, 36★, 2026-08-14**) conmuta perfiles de energía **cuando no hay input
   del jugador** — es, literalmente, el mecanismo de **auto-power-down que el
   GCVA exige al fabricante**, implementado en el motor.
3. **Calibración:** Receta 109, en rig de referencia con `EnergiBridge`.
4. **Agregación:** [`Green-Software-Foundation/if`](https://github.com/Green-Software-Foundation/if)
   (MIT, 184★) como motor declarativo de cálculo, y factor de red vía servicio
   (Receta 110, **nunca empotrado**).
5. **Salida:** la hoja del componente correspondiente del SGA Standard, con
   **margen de error declarado por plataforma** junto a cada cifra.

🔴 **Lo que NO se promete, y va por escrito en la propuesta:**

- **No es conformidad.** El SGA Standard es *"open-access"* **sin licencia
  nombrada**: su texto y sus hojas **no se redistribuyen** dentro del entregable
  sin autorización, y **nadie certifica** contra él.
- **No se publica un absoluto** salido de `watts` (Receta 109).
- **No se empotra el texto de la especificación SCI** aunque el cliente la cite:
  su `LICENCE.md` dice **"All rights reserved"** para todo lo que no es código
  fuente (**T151**). Se implementa el método; se compra la norma a ISO.
- **El `UnityEnergySaver` es de autor individual y 36 ★**: se forkea y se asume
  mantenimiento propio, no se trata como dependencia viva.
## 🆕 Recetas del pass cycle 37 (2026-12-05) — el plano de la partida guardada

**Qué habilitan.** Las tres salen de un hecho medido: **ninguna de las cinco
plataformas de backend abiertas implementa un flujo de solicitud de
portabilidad** (`verticals/solutions.md`), y **ninguna de las 13 piezas del plano
aplica IA a nada** (`agents/top.md`). El hueco es de producto, no de software.

## 🆕 Receta 112: **El exportador de partida que responde a una solicitud** (Global) — la cadena MIT completa, montada contra el único estándar del mundo que fija formato y plazo

**El problema del cliente.** Un publisher recibe una solicitud de portabilidad.
Tiene que entregar el progreso del jugador **en formato legible por máquina**, en
plazo, y poder demostrar que lo hizo. Hoy nadie tiene esa tubería.

**Contra qué se especifica.** Se construye contra **GB/T 46901-2025** (China, en
vigor 1-jul-2026) **no porque el cliente sea chino, sino porque es el único
instrumento del mundo que pone números**: cinco pasos, **15 días hábiles**,
**CSV/JSON/XML obligatorio**, régimen para **menores de 14**. Cumplir ese techo
cubre por arriba a CPRA ("legible por máquina si es técnicamente factible"),
GDPR art. 20 y LGPD art. 18 V.

**El cableado, pieza a pieza — las cinco son MIT:**

```
[1] mtkennerly/ludusavi-manifest  (MIT) ──► catálogo de rutas de ~19.000 juegos
         │  se consume como DATO (YAML), no se enlaza el binario
         ▼
[2] mtkennerly/ludusavi           (MIT) ──► localiza y copia la partida
         │  `ludusavi backup --api` devuelve JSON: ese es el contrato
         ▼
[3] Z1ni/XGP-save-extractor       (MIT) ──► SOLO si hay SKU de Game Pass:
         │  abre el contenedor WGS y lo deja en ficheros planos
         ▼
[4] normalizador propio  ◄── ESTO ES LO QUE NO EXISTE Y HAY QUE ESCRIBIR
         │  mapea {ruta, blob} ──► {jugador, juego, timestamp, artefacto}
         │  emite CSV + JSON + XML (los tres: el estándar no deja elegir)
         ▼
[5] TaloDev/backend               (MIT) ──► almacén por cuenta (rama `develop`)
         │  o heroiclabs/nakama (Apache-2.0) si hay escala
         ▼
    paquete firmado + registro de entrega (fecha, alcance, solicitante)
```

**Las cuatro decisiones que hacen que esto sea entregable y no una demo:**

1. **El paso [4] es el producto.** Los pasos 1-3 y 5 son software de terceros ya
   escrito. **Lo que se vende es el normalizador de esquema y el registro de
   entrega.** No prometer los otros cuatro como trabajo propio.
2. **El manifiesto se consume como dato, no como dependencia de código.** Es MIT
   y es un YAML: se *vendoriza con atribución* y se fija versión. Así el
   entregable no hereda el ciclo de release de `ludusavi`.
3. 🔴 **NO se usa `hoard` ni `mcthesw/game-save-manager`, por buenos que sean:
   son AGPL-3.0** y este componente corre como servicio alojado (**T160**). Si
   hace falta transporte entre dispositivos, **`OpenSave` (MIT)**.
4. **Los tres formatos, no uno.** GB/T 46901-2025 no ofrece elección de formato;
   emitir sólo JSON es incumplir con trabajo hecho.

**Lo que NO se promete:**

- **No se promete conformidad con GB/T 46901-2025.** La norma **no se compró ni se
  leyó**: todo su contenido en esta KB es **fragmento de búsqueda con fuente
  nombrada**. Se implementa *el método que las fuentes describen*; la conformidad
  la dictamina quien tenga el texto.
- **No se promete que el Data Act aplique.** Si un *cloud-save* de consumo es un
  "servicio de tratamiento de datos" del art. 2 **está sin resolver**
  (`intel/market.md`, EMEA).
- **No se promete cobertura de Game Pass sin SKU a mano:** el paso [3] depende del
  contenedor WGS y **no se probó** contra títulos de Microsoft Store distintos de
  los que su README declara.

## 🆕 Receta 113: **Cross-progression autoalojada sin contaminación AGPL** (Global) — el reparto por función, aplicado al eje de este plano

**El problema.** El cliente quiere que el jugador siga su partida entre PC, Deck y
móvil, alojándolo él. **La pieza que mejor lo hace, `hoard`, es AGPL-3.0: si se
despliega como servicio, el backend se abre.**

**El reparto que lo resuelve** — misma mecánica que esta KB usó en el cycle 34
para `fribidi`/`Weblate`, con el eje cambiado:

| Función | Pieza | Licencia | Dónde vive |
|---|---|---|---|
| Identidad y cuenta | `heroiclabs/nakama` | **Apache-2.0** | **Dentro** del servicio |
| Almacén de saves por jugador | `TaloDev/backend` | **MIT** | **Dentro** |
| Transporte dispositivo↔dispositivo | `Liquid-co/OpenSave` | **MIT** | **Dentro** (P2P, sin servidor central) |
| Detección de rutas | `ludusavi-manifest` | **MIT** (dato) | Vendorizado |
| **Historial/diff por fichero** | `rleeon/hoard` | **AGPL-3.0** | 🔴 **FUERA: herramienta del equipo de soporte, en su máquina. Nunca en el servicio.** |

🔴 **La línea que compra la permisividad: `hoard` se usa como *herramienta
interna de diagnóstico*, ejecutada por una persona, no como componente de la
ruta de datos del producto.** Si entra en la ruta, AGPL muerde.

**Lo que se escribe en propio:** el *merge* de conflictos (dos dispositivos, dos
partidas, un jugador). **Ninguna pieza del tier lo resuelve** — `hoard` guarda
historial y `OpenSave` sincroniza, pero **la política de qué partida gana es del
juego, y no hay implementación abierta de ella.**

## 🆕 Receta 114: **El gate de CI que rechaza un repo-cebo** (Global) — 20 líneas, y es lo que impidió que este pase publicase seis filas falsas

**Por qué existe.** Este plano produjo **seis repos con licencia MIT, 33-55 ★ y
CERO ficheros de fuente**, entregando un `.exe` por *Releases* con instrucciones
para saltarse SmartScreen (**T161**). **Los filtros heredados (`size==0`,
estrellas a 0) no los atrapan.** Un entregable que acepte dependencias por
estrellas, las acepta.

```bash
#!/usr/bin/env bash
# gate-bait.sh — corre en CI antes de aceptar cualquier dependencia de GitHub
# Único criterio decisivo: CERO fuente + entrega por binario de release.
set -uo pipefail
R="$1"                        # "owner/repo"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT

# 1) rama real: NUNCA asumir main (este plano tiene main, master, dev y develop)
B=$(git ls-remote --symref "https://github.com/$R" HEAD 2>/dev/null \
    | sed -n 's|^ref: refs/heads/\([^\t]*\).*|\1|p')
[ -z "$B" ] && { echo "SIN COMMITS o irresoluble: reintenta antes de declarar muerto"; exit 2; }

git clone --depth 1 -q "https://github.com/$R" "$D/c" || exit 2

# 2) el test que discrimina
SRC=$(find "$D/c" -type f -not -path '*/.git/*' \
      \( -name '*.rs' -o -name '*.py' -o -name '*.go' -o -name '*.js' -o -name '*.ts' \
         -o -name '*.cs' -o -name '*.c' -o -name '*.cpp' -o -name '*.java' -o -name '*.sh' \) | wc -l)
REL=$(grep -rlE 'releases/latest/download' "$D/c" --include='*.md' 2>/dev/null | wc -l)

if [ "$SRC" -eq 0 ] && [ "$REL" -gt 0 ]; then
  echo "RECHAZADO $R — cebo: 0 ficheros de fuente + entrega por binario de release"; exit 1
fi
[ "$SRC" -eq 0 ] && { echo "RECHAZADO $R — 0 ficheros de fuente"; exit 1; }

# 3) licencia por BYTES, nunca por el badge de la API
curl -fsS "https://raw.githubusercontent.com/$R/$B/LICENSE" -o "$D/L" \
  || { echo "AVISO $R — sin LICENSE en la raíz: trátalo como SIN LICENCIA"; exit 1; }
echo "OK $R — rama=$B fuente=$SRC licencia=$(wc -c <"$D/L")B"
```

**Las tres piernas que este gate NO usa, y por qué** (las probé y son malas):

1. ❌ **Estrellas.** `SyncCrate` tiene **33 ★, las mismas que la granja, y es
   real** (284 ficheros, 116 de fuente).
2. ❌ **Texto de SmartScreen en el README.** Aparece en **`ludusavi`,
   `Ludonimbus` y `carryover`**, legítimos: un binario OSS sin certificado EV la
   dispara de verdad.
3. ❌ **`size` del API.** La granja da 5-12 KB, no 0.

**El coste de equivocarse en esta dirección es asimétrico y por eso el gate falla
hacia rechazar:** publicar un cebo entrega a un cliente la instrucción de
ejecutar un binario sin firma; rechazar un repo bueno cuesta una revisión manual.


## 🆕 Receta 115: **El expediente de build que sobrevive diez años** (EMEA) — porque el Art. 17 reinicia el plazo con cada modificación sustancial, y un *live-service* nunca sale de la ventana

**Problema.** Desde la transposición del **PLD (UE) 2024/2853** el software es un
producto; el derecho **caduca a los 10 años** de la puesta en el mercado, **se
reinicia con la modificación sustancial** y llega a **25 años** si la lesión es
latente (Art. 17, fuente nombrada). **No hay exención** cuando el defecto viene
del software, de las actualizaciones **o de la falta de actualizaciones de
seguridad**. ⇒ El estudio tiene que poder demostrar, **una década después**,
**qué build envió** y **que entregó el parche**. Un repositorio de Git no lo
demuestra: se puede reescribir.

**Montaje — cinco piezas, cinco permisivas, byte-leídas (cycle 38):**

1. **Firmar** cada artefacto de release con [`sigstore/cosign`](https://github.com/sigstore/cosign)
   (**Apache-2.0**, 11.357 B · `c71d239df917`).
2. **Atestar el origen** en el propio CI con
   [`actions/attest-build-provenance`](https://github.com/actions/attest-build-provenance)
   (**MIT**, 1.053 B → constante 1.020 B `fe2a9817987f`), o con
   [`kubernetes-sigs/tejolote`](https://github.com/kubernetes-sigs/tejolote)
   (**Apache-2.0**, plantilla limpia exacta) si el build no vive en GitHub Actions.
3. **Inventariar** lo que lleva dentro con [`anchore/syft`](https://github.com/anchore/syft)
   (**Apache-2.0**) → SBOM por *build*, no por repo.
4. **Anclar** firma + atestación + SBOM en un log de transparencia **autoalojado**:
   [`sigstore/rekor`](https://github.com/sigstore/rekor) (**Apache-2.0**), y
   [`google/trillian`](https://github.com/google/trillian) (**Apache-2.0**) si el
   cliente exige custodia propia.
   🔴 **NO usar [`codenotary/immudb`](https://github.com/codenotary/immudb) aquí**:
   9.058 ★ y **BSL 1.1** (4.787 B · `0997cd51dbe7`), con el *Additional Use Grant*
   condicionando el uso **«hosted or embedded»** — y un entregable instalado en
   casa del cliente ES uso *embedded*.
5. **Consultar** el conjunto con [`guacsec/guac`](https://github.com/guacsec/guac)
   (**Apache-2.0**, 11.346 B · `ef9b46b601ea`), que es lo que convierte el archivo
   en respuesta: *«¿qué builds enviados llevaban este componente?»*
6. **Verificar años después** con
   [`slsa-framework/slsa-verifier`](https://github.com/slsa-framework/slsa-verifier)
   (**Apache-2.0**) — el lado que se ejercita en el litigio, no en el CI.

**Entregable.** Un `release-dossier/` por versión publicada: artefacto + firma +
atestación de *provenance* + SBOM + índice en el log + **el `.jsonl` del
`slsa-verifier` demostrando que se verificó en su día**. Retención **10 años**,
**25** si el título es apto para menores.

⚠️ **Lo que esta receta NO resuelve y hay que decirlo al cliente:** **qué cuenta
como «modificación sustancial»** para un parche de contenido frente a uno de
motor. No está medido contra el texto (`eur-lex` no abre desde este entorno).
**La recomendación conservadora es tratar CADA release firmada como una puesta en
el mercado nueva** y dejar que el reloj se reinicie por diseño, en vez de apostar
a que no se reinicia.

## 🆕 Receta 116: **El gate del CDC brasileño sobre el tope de EULA** (LATAM) — el tope sigue vivo hacia arriba y muerto hacia abajo, y hay que saber cuál es cuál antes de firmar

**Problema.** Esta KB tiene **byte-leído** desde el cycle 29/31 que el EULA de
`GPUOpen-LibrariesAndSDKs/FidelityFX-SDK` trae un **tope de responsabilidad de
US$10**. Nadie preguntó contra quién vale. Medido en el cycle 38: **CDC brasileño
art. 51, I** → las cláusulas que exoneran o atenúan la responsabilidad del
proveedor son **nulas de pleno derecho**; **art. 12** → responsabilidad
**objetiva** por «produto defeituoso», con **toda la cadena** respondiendo. Y
**PLD Art. 15** → la responsabilidad frente al perjudicado **no se puede limitar
por contrato**, aunque el reparto **entre empresas sí**.

**Procedimiento, tres pasos y el segundo es el que nadie hace:**

1. 🟢 **Inventariar los topes.** Por cada dependencia embarcada, extraer la
   cláusula de limitación **de los bytes del fichero de licencia/EULA**, no del
   badge. Es exactamente el barrido que esta KB ya hizo para AMD, NVIDIA e Intel
   en el cycle 29.
2. 🔴 **Clasificar cada tope por DIRECCIÓN, no por validez.** Un tope tiene dos
   vidas: *hacia el jugador* (**nulo** en Brasil por el 51-I y **inoperante** en la
   UE por el Art. 15) y *hacia el proveedor* (**válido** en los dos). **La tabla
   que hay que entregar tiene dos columnas, no una.**
3. 🟢 **Cuantificar el hueco.** Para cada dependencia: `responsabilidad hacia el
   jugador = ILIMITADA y objetiva` vs `recurso hacia el proveedor = el tope
   leído`. **Para FidelityFX eso es «ilimitada contra US$10».** Eso es el número
   que va al registro de riesgo, y es el que justifica seguro o renegociación.

**Entregable.** Una matriz `dependencia × (exposición aguas abajo, recurso aguas
arriba, delta)` con la cláusula citada por bytes. ⇒ **El estudio es el único
eslabón sin tope en ninguna dirección; esta receta pone cifra a eso.**
⚠️ **No afirmado:** que el tope sea inválido **entre AMD y el estudio** — las
fuentes dicen que ahí sigue valiendo. Y **no leí el Art. 15 ni el CDC en bytes**:
son fragmentos con fuente nombrada.

## 🆕 Receta 117: **El corte entre el repositorio y el binario** (Global) — la única mitigación REAL que da el PLD al open source, y no es la exención que todo el mundo cita

**Problema.** Todo el mundo cita el **Art. 2(2)** («el FOSS desarrollado o
suministrado fuera de una actividad comercial queda fuera del ámbito») como si
protegiese a quien publica un juego. **No lo hace:** el recital ata «actividad
comercial» al **pago o a los datos**, y **quien INTEGRA responde** — que una
parte sea abierta **no exime al conjunto**. ⇒ **Para un videojuego comercial la
exención NUNCA aplica. Citarla como mitigación en un entregable es un error.**

**Lo que sí da mitigación es el Recital 13: el código fuente puro es
INFORMACIÓN, no producto.**

**Montaje.** Separar, por diseño y por artefacto, lo que se publica como **fuente**
de lo que se entrega como **producto**:

1. El motor, las herramientas y los *SDK* internos del estudio se publican **como
   repositorio fuente**, con licencia permisiva y **sin binarios de release**.
   Bajo el Recital 13 eso es información.
2. El **binario firmado** que llega al jugador es el **producto**, y es el único
   artefacto que entra en el expediente de la **Receta 115**.
3. 🔴 **El gate que hace que esto no sea un truco:** si el repositorio «fuente»
   publica *releases* compiladas, atrae la calificación de producto. **Un job de
   CI que falle cuando un tag del repo-fuente adjunta un binario** es la
   implementación entera de la frontera.
4. Y la decisión de alcanzabilidad por componente se escribe en **OpenVEX**
   ([`openvex/spec`](https://github.com/openvex/spec), **CC0-1.0**, 7.048 B ·
   `a2010f343487`), con [`ByteRay-AI/Xpsd`](https://github.com/ByteRay-AI/Xpsd)
   (**Apache-2.0**, 17 ★) proponiendo el borrador y **una persona firmando**.
   ⇒ **El mismo documento sirve al CRA (Receta P89, cycle 36) y al PLD.** Es el
   único artefacto de este pase que vale para dos instrumentos a la vez.

⚠️ **Límite declarado:** el Recital 13 es un recital y llega por **fuente
nombrada, no por bytes**. No se construye sobre él una defensa única; se construye
una **separación de artefactos** que, además, es buena ingeniería.

## 🆕 Receta 118: **El dossier de *design defect* para una plataforma con UGC** (North America) — porque aquí no hay estatuto y lo que decide es qué considera el juez «diseño» y qué «expresión»

**Problema.** En Norteamérica **ningún estatuto** convierte el software en
producto: se litiga caso a caso y **los tribunales se están partiendo** (cycle 38,
fuente nombrada). Lo medido: el tribunal de distrito de **Polk County (Iowa)**
**desestimó la moción de Roblox** y dejó vivas *strict products liability design
defect*, *failure to warn* y *negligent design defect*; **Travis County (Texas,
6-mar-2026)** tiró el *common nuisance* y dejó vivo el **DTPA**; **Luisiana** tiró
negligencia y enriquecimiento injusto y dejó vivo el **LUTPA** (con *writ*
pendiente en el 1er Circuito); y un juez federal de **Illinois** **desestimó** las
demandas por adicción **rechazando tratar rasgos EXPRESIVOS como diseño de
producto**. **Al 18-nov-2026 no hay acuerdo ni veredicto público** en un caso de
adicción a videojuegos.

⇒ **La línea que decide no es «es software»: es «¿este rasgo es DISEÑO o es
EXPRESIÓN?».** Y eso se gana o se pierde con documentación interna.

**Procedimiento.**

1. 🟢 **Clasificar cada rasgo del producto en dos cubos, por escrito y con
   fecha**: *mecánica* (verificación de edad, matchmaking, moderación,
   notificaciones, bucles de recompensa, controles parentales) vs *expresión*
   (narrativa, arte, diálogo, mundo).
2. 🔴 **Para cada rasgo del cubo «mecánica», un registro de decisión de diseño**:
   qué alternativa se consideró, qué daño previsible se evaluó, qué se eligió y
   **por qué**. Es el documento que responde a *design defect* y a *failure to
   warn* a la vez.
3. 🟢 **Atar cada registro a la build en la que entró** — y eso ya está montado:
   es el log de la **Receta 115** con el campo `feature-decision-id`.
4. 🟢 **Para la advertencia**, versionar el texto mostrado al jugador y al tutor
   **como artefacto firmado**, no como string en el cliente: *failure to warn* se
   gana demostrando **qué** se mostró y **cuándo**.

**Entregable.** `design-decision-record/` por rasgo mecánico, firmado y anclado,
más el mapa rasgo→build. ⚠️ **Lo que NO se afirma:** que este dossier gane el
caso. Lo que se afirma es que **las tres teorías que sobrevivieron en Iowa son
precisamente las que se discuten con documentación de diseño**, y que esa
documentación hoy no existe en la mayoría de los estudios. ⚠️ **Todo lo procesal
viene de fuente nombrada: `courthousenews.com` y `www.sec.gov` dan HTTP 000 desde
este entorno y NO se leyó ningún auto.**

## 🆕 Receta 119: **El gate de «producto que incorpora software» para APAC** (APAC / Japón) — la región excluye el software puro, y por eso el riesgo se muda al hardware que lo lleva

**Problema.** APAC es la **única** de las cuatro regiones donde la ley dice **no**:
la *PL Act* japonesa deja el software —**incluida la IA**— **fuera** de su ámbito,
de modo que el desarrollador de software autónomo **no responde** por esa vía
(queda el agravio del Código Civil, y **Japón no admite daños punitivos**). Corea
define «producto» como bien **mueble**, lo que hace discutible el software puro.
**Pero la misma guía dice la otra mitad, y es la que paga:** cuando el defecto del
software provoca un fallo en **el producto que lo incorpora**, el fabricante de
ese producto **responde claramente** bajo la *PL Act*.

⇒ **En APAC el riesgo no desaparece: se MUDA al artefacto físico.** Para gaming
eso es concreto: el título que se embarca **en** una consola, un *handheld*, un
visor o un mueble de arcade; el *firmware*; el periférico con *driver* propio.

**Procedimiento.**

1. 🟢 **Separar el catálogo en «software entregado como software» (descarga,
   *store*, *cloud*) y «software incorporado a un bien mueble»** (consola,
   cartucho, visor, arcade, periférico). **La frontera jurídica de APAC es
   exactamente ésa.**
2. 🔴 **Para el segundo grupo, el deber es del FABRICANTE DEL BIEN, y el estudio
   suele ser su proveedor** ⇒ el contrato de *publishing* o de *co-dev* traslada
   el riesgo por indemnidad, y **ahí el tope contractual SÍ es válido** (no hay
   un Art. 15 ni un 51-I que lo anule entre empresas). **Negociar ese tope es la
   acción con más valor por hora en esta región.**
3. 🟢 **Reutilizar el expediente de la Receta 115 sin cambios**: el fabricante del
   bien va a pedir precisamente *provenance* y SBOM del *firmware* embarcado.
   **Un expediente montado para la UE sirve de evidencia comercial en APAC.**

⚠️ **Fuente nombrada, no bytes** (`practiceguides.chambers.com` da HTTP 000 desde
este entorno). **No medido:** China más allá de que tiene responsabilidad objetiva
del productor sin estatuto específico de IA y admite daños punitivos en algunos
casos; **ni India, ni ASEAN, ni Australia.**

## 🆕 Receta 120: **El CBOM atado al build, con su propia cobertura dentro** (Global) — porque un inventario criptográfico sin su límite declarado es peor que ninguno

**El problema.** Un juego moderno lleva TLS, firma de parches, cifrado de
`save`, DRM y SDK de terceros. Para cualquier pregunta de aduana —clasificar
bajo `5D002`, responder un cuestionario de cliente, o preparar la guía de CBOM
que CISA/NIST deben publicar hacia **~19-mar-2027**— hace falta saber **qué
algoritmos lleva el binario que se embarcó**, no el repo.

**El cableado, todo Apache-2.0 y verificado hoy:**

| Paso | Pieza | Licencia (byte-leída) | Qué aporta |
|---|---|---|---|
| 1. Detectar en fuente | [cbomkit/sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | Encuentra `RSA`/`ECDSA`/`DH` en el código del juego y de los SDK con fuente. |
| 2. Detectar en el artefacto | [cbomkit/cbomkit-theia](https://github.com/cbomkit/cbomkit-theia) | **Apache-2.0** (11.357 B · `b40930bbcf80`) | Escanea la **imagen/contenedor ya construido**: es el único paso que ve los binarios de terceros sin fuente. |
| 3. Emitir y guardar | [cbomkit/cbomkit](https://github.com/cbomkit/cbomkit) | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | Consolida y persiste el CBOM. |
| 4. Atar al pipeline | [cbomkit/cbomkit-action](https://github.com/cbomkit/cbomkit-action) | **Apache-2.0** (11.365 B · `8b2d8f7f93bf`) | Un CBOM por build, no un CBOM por auditoría. |
| 5. Fusionar con el SBOM | [CycloneDX/cyclonedx-cli](https://github.com/CycloneDX/cyclonedx-cli) | **Apache-2.0** (11.341 B · `6c29f22a4a73`) | Une el CBOM con el SBOM del cycle 38 en **un** expediente CycloneDX/ECMA-424. |

**El paso que casi todos se saltan, y es el que da valor:** copiar lo que hace
[StanimirTenev/qrp-mcp](https://github.com/StanimirTenev/qrp-mcp) (Apache-2.0,
11.358 B · `cfc7749b96f6`) — **que el CBOM lleve dentro su propia cobertura y
sus propios límites**. Un CBOM que no dice «no pude mirar dentro de estos 14
binarios sin fuente» se leerá como «aquí no hay criptografía», y esa lectura es
exactamente la que un revisor convertirá en una afirmación falsa del estudio.
⚠️ **Receta NO EJECUTADA:** no levanté `cbomkit` sobre un build real. Es
pendiente abierto de este pass.

## 🆕 Receta 121: **El log de denegación que distingue embargo de segmentación de precio** (EMEA) — la misma rama de código es infracción de competencia o deber legal según el motivo, y sólo el registro lo prueba

**El problema (T174).** La Comisión multó a **Valve y cinco editoras** por
geo-bloquear juegos con claves de Steam, y el Tribunal General **confirmó 1,6 M
EUR** a Valve, razonando que el bloqueo buscaba **eliminar importaciones
paralelas**, no proteger derechos de autor. Al mismo tiempo, el régimen de doble
uso y el de sanciones **obligan** a denegar por destino, y **poner el software a
disposición electrónica de alguien fuera de la Unión es una exportación**.
**La rama de código es la misma; el veredicto es opuesto.**

**El entregable.** No el bloqueo: **el registro que prueba cuál de los dos es.**
Por cada denegación, una fila inmutable con: `timestamp`, país/IP resuelta, la
**regla** que disparó, su **base jurídica nombrada** (régimen de sanciones o de
doble uso — nunca «política comercial»), el **autor y la fecha de alta de esa
regla**, y la decisión.

**El cableado:**

1. **La resolución de destino** con [sapics/ip-location-db](https://github.com/sapics/ip-location-db) — **sólo las subcarpetas PDDL** (`user-country`, `server-country`, `origin-asn`, `iptoasn-*`), que son dominio público. **NO `geolite2-*`, que arrastra el EULA de MaxMind** (T173). Si se prefiere cliente mantenido, [maxmind/GeoIP2-python](https://github.com/maxmind/GeoIP2-python) es Apache-2.0 **pero su base no lo es**.
2. **La identidad de la persona**, cuando hay cuenta o pago, con [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) (MIT) sobre [opensanctions/yente](https://github.com/opensanctions/yente) (MIT, cycle 33). ⚠️ **Y la licencia del DATO se decide ANTES de escribir código: las listas son `CC-BY-NC-4.0` y un engagement comercial necesita licencia de pago.**
3. **La inmutabilidad** reusando el log de build de la **Receta 115** (cycle 38): el mismo almacén, un tipo de evento distinto.

⇒ **La prueba de que la receta está bien montada es que se pueda responder, para
una denegación de hace nueve meses, POR QUÉ se denegó — y que la respuesta cite
una norma y no una decisión comercial.**

## 🆕 Receta 122: **El gate que sólo pregunta por el dato que puede comprar** (Global) — cómo usar el eje de sanciones sin heredar `CC-BY-NC`

**El problema (T171).** `opensanctions/opensanctions` tiene insignia `MIT` a
894 ★, y su README declara **tres concesiones**: código MIT, **datos
`CC-BY-NC-4.0`**, y parte de `datasets/` «que no podemos licenciar en absoluto».
Un equipo que lea la insignia y clone el repo se lleva una obligación no
comercial dentro de un entregable de cliente **sin haber tomado nunca esa
decisión**.

**El gate, 15 líneas en CI, y es la pieza más barata de todo este plano:**

1. Por cada dependencia de datos del repo (no de código), **resolver su
   concesión y escribirla en un fichero versionado** `DATA-GRANTS.md`: ruta,
   concesión, y si permite uso comercial.
2. **Fallar el build** si una ruta de datos no tiene fila, o si su fila dice
   `NC` y el perfil del proyecto es comercial.
3. Para las sanciones en un engagement comercial, las dos salidas honestas son:
   **(a)** licencia de pago del proveedor de listas, o **(b)** consumir las
   listas **oficiales** de cada autoridad directamente y asumir el coste de
   normalizarlas — que es exactamente el trabajo que `nomenklatura` (MIT) sirve
   para hacer. **`nomenklatura` es el camino (b) y es permisivo de verdad.**

⚠️ **El gate comprueba la concesión declarada, no su validez jurídica.** Y no
sustituye asesoría: decide **qué pregunta hay que hacerle al abogado**.

## 🆕 Receta 123: **El `sha256` obligatorio en el gate de licencia** (Global) — porque la longitud del fichero ya no distingue un Apache canónico

**El problema (T172).** Varios pases de esta flota usaron **la longitud en
bytes** como huella de un cuerpo de licencia. Está roto en los dos sentidos, y
este pass lo demuestra en forma cerrada: **cinco cuerpos Apache-2.0, cinco
longitudes (11.341 · 11.357 · 11.358 · 11.360 · 11.365), los cinco con
`APPENDIX`=1**, y la diferencia la explica enteramente **la longitud del nombre
del concedente** más ruido de newline y `http`→`https`. **Y lo decisivo:
`cbomkit-theia` mide 11.357 B —la longitud exacta del canónico— con `sha256`
distinto, porque la sustitución `[]`→`{}` del *boilerplate* es neutra en bytes.**

**El gate correcto, tres comprobaciones y ninguna de longitud:**

1. **`wc -c` > 0** y **`sha256` ≠ `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`** (la cadena vacía) — un `LICENSE` de 0 bytes simula cumplimiento ante la automatización.
2. **`grep -c APPENDIX` ≥ 1** para todo cuerpo que se afirme Apache-2.0 — prueba de contenido, no de tamaño; detecta el truncado a cualquier longitud.
3. **`sha256` contra una lista de hashes conocidos**, y *pinned*. **La igualdad de longitud con el canónico NO implica identidad.**
4. Y el control que distingue «no hay fichero» de «no resuelve la ruta»: probar
   **varios nombres** de fichero **y además `README.md`** en la misma rama, con
   `HEAD` y nunca `main` a mano.

## 🆕 Receta 124: **El mapa de concesión por subdirectorio** (Global) — cuando un repo con 2.278 ★ y sin `LICENSE` sí está licenciado, pero por carpeta

**El problema (T173).** `sapics/ip-location-db` no tiene fichero `LICENSE` (seis
nombres probados, todos no-200) y la API dice `license: null`. **No está sin
licenciar: su README tabula la concesión POR BASE DE DATOS** — PDDL (dominio
público) para `user-country`/`server-country`/`origin-asn`/`iptoasn-*`,
CC-BY-4.0 para `dbip-*`, **y el EULA de MaxMind para `geolite2-*`**. Dos
carpetas hermanas, el mismo `git clone`, el mismo formato `.mmdb`, y una te mete
en un contrato comercial.

**La receta:** antes de usar un repo de **datos** sin `LICENSE`, no concluir
«sin licencia» ni «permisivo». **Construir el mapa:**

1. Leer el `README.md` **por bytes** y extraer la tabla de concesión si existe.
2. Escribir un `vendor/<repo>/GRANTS.tsv` con `subdirectorio → concesión → uso
   comercial`, versionado.
3. **Hacer que el `fetch` sólo pueda traer rutas de la lista permitida**, por
   *allowlist* explícita de subcarpetas. Lo contrario —clonar entero y elegir
   luego— es precisamente cómo entra el EULA sin que nadie lo decida.
4. Y si el README delega («comprueba el sitio de origen de cada lista», como
   hace `firehol/blocklist-ipsets` a 4.020 ★ para centenares de listas),
   **tratar el repo como NO asentable** hasta haber resuelto lista por lista.

⚠️ **Y una regla de higiene que este pass encontró por accidente: ese tipo de
README puede llevar credenciales de terceros en texto plano.** Si aparece una
clave, **no se reutiliza y no se republica**: se pide la propia.


## 🆕 Receta 125: **El gate de códec antes de firmar** (Global) — del contenedor de vídeo al pool que lo reclama, en cinco pasos y con piezas permisivas

**Para quién:** estudio o publisher que embarca vídeo (cinemáticas, captura de
repetición, vídeo en juego, *streaming* del cliente) y **no sabe qué códec lleva
el build que firma**. Aplica también al audio.

**Por qué no se puede comprar hecho:** medido en este pass, **cero** plataformas
alojables y **cero** módulos de Odoo/ERPNext para esta pregunta (ver
`verticals/solutions.md`), y el tier propietario no es alcanzable desde esta red.

**El cableado concreto:**

1. **Identificar el códec en el ARTEFACTO, no en la biblioteca.**
   [`MediaArea/MediaInfoLib`](https://github.com/MediaArea/MediaInfoLib) (BSD-2,
   `LICENSE` 1.328 B `a8f0db97f62d`) sobre cada `.mp4`/`.webm`/`.mkv` del paquete.
   ⚠️ **Un SBOM te dice qué enlazaste; esto te dice qué EMBARCAS. Son preguntas
   distintas y el pool cobra por la segunda.**
2. **Inventariar la biblioteca.**
   [`anchore/syft`](https://github.com/anchore/syft) (Apache-2.0, 11.357 B
   `c71d239df917`) → SBOM CycloneDX/SPDX; normaliza con
   [`CycloneDX/cyclonedx-cli`](https://github.com/CycloneDX/cyclonedx-cli).
3. ***!!! **Resolver DÓNDE VIVE LA CONCESIÓN DE PATENTE, que es el paso que nadie
   hace.** Para cada componente de códec, sondea en la raíz del repo
   `PATENTS`, `PATENTS.md`, `PATENTS.txt`, `AOM_PATENT_LICENSE`, y **usa
   `README.md` como control de que la rama resuelve**. Clasifica en tres cubos:
   **SILENCIO** (`dav1d`: BSD-2, `patent`=0) · **NEGADA SIN REMEDIO**
   (`vvenc`/`vvdec`: `Clear` y sin segundo fichero) · **NEGADA Y CONCEDIDA APARTE**
   (`SVT-AV1`: `Clear` + `PATENTS.md` 5.767 B). **Corre
   [`scancode-toolkit`](https://github.com/aboutcode-org/scancode-toolkit) para
   detectar la CLÁUSULA, no sólo el identificador** !!!***
4. **Mapear al acreedor, con el papel y el país en la clave.** La clave es
   `(códec × codificador|descodificador × país de venta × categoría de producto)`.
   **`Game Console` es categoría propia en el tarifario de VVC Advance.** Resuelve
   titularidad y vigencia con
   [`navisbio/OPS-patent-search-mcp`](https://github.com/navisbio/OPS-patent-search-mcp)
   (MIT, familia + estado legal) y
   [`riemannzeta/patent_mcp_server`](https://github.com/riemannzeta/patent_mcp_server)
   (MIT, búsqueda por cesionario).
5. **Registrar la decisión** con base nombrada, fecha e inmutabilidad. **Esto hay
   que construirlo: es el hueco de los cycles 38, 39 y 40.**

🔴 **Criterio de parada:** si el paso 3 devuelve «NEGADA SIN REMEDIO» para un
códec con pool activo, **no es un hallazgo de licencia, es una línea de coste** y
sube a la decisión comercial, no al *backlog* de ingeniería.

## 🆕 Receta 126: **El aviso legal que la AOM Patent License exige en binario y en SILICIO** (Global) — el entregable más barato de este plano y el que falta siempre

**Para quién:** cualquiera que embarque AV1 vía `SVT-AV1`, `dav1d` o un motor que
los incluya.

**El deber, citado del texto primario** (`PATENTS.md`, 5.767 B, `20678ab10402`):
la licencia debe reproducirse **(a)** en distribución de código fuente, **en el
directorio raíz**; y **(b)** en cualquier otra forma —**«binary, object form,
and/or hardware description code (e.g., HDL, RTL, Gate Level Netlist,
GDSII)»**— **en la documentación, avisos legales u otros materiales escritos**.

**El cableado:**

1. Del SBOM del paso 2 de la Receta 125, extrae los componentes cuyo repo tiene
   `PATENTS` ⇒ lista de textos de licencia de patente a reproducir.
2. **Genera la pantalla de avisos legales del juego a partir de esa lista**, no a
   mano. En un pipeline de Unity/Unreal es un paso de build, no un documento.
3. ***Si hay descodificador en HARDWARE en el producto (consola, mando con
   pantalla, *handheld* propio), el mismo texto va en la documentación del
   silicio.*** **Es el caso que ningún generador de avisos de OSS contempla,
   porque los generadores piensan en bibliotecas y esta cláusula piensa en
   netlists.**

🟢 **Coste: horas. Riesgo que cubre: el incumplimiento de una CONDICIÓN de la
concesión — y en esta licencia las condiciones no son avisos, son el precio.**

## 🆕 Receta 127: **El expediente de reciprocidad del estudio con cartera de patentes** (North America) — la obligación DE SALIDA que crea un códec «gratis»

**Para quién:** publisher o grupo con **cartera de patentes propia** que embarca
AV1. En Norteamérica es el caso normal, no el raro.

**El deber, citado:** «**As a condition** to the grant of rights … **Licensee
must make its Necessary Claims available under this License**». ⇒ **Embarcar el
códec obliga a licenciar las reivindicaciones necesarias PROPIAS, gratis y bajo
los mismos términos.**

**El cableado:**

1. **Censa la cartera propia contra el estándar.** `patent_mcp_server` (MIT)
   búsqueda **por cesionario** = tu propia entidad y sus *Affiliates*; cruza con
   las clases CPC de codificación de vídeo. `Claude-Patent-Creator` (MIT, 224 ★)
   para el análisis de reivindicación contra la especificación.
2. **Determina qué reivindicaciones serían *Necessary Claims*** para una
   Implementación — y **hazlo por separado para codificador y descodificador**,
   porque **la licencia define los dos papeles aparte**.
3. **Documenta la puesta a disposición** antes de embarcar, no después.
4. **Escala a decisión de negocio si la cartera tiene valor de licenciamiento:**
   la pregunta real es si embarcar AV1 **devalúa un activo de la casa**. Es una
   decisión de dirección, y hoy se toma sin que nadie la plantee.

⚠️ **Nadie está mirando esto: es una obligación de salida creada por un fichero
de un repositorio, y los equipos la leen como «royalty-free, luego gratis».**

## 🆕 Receta 128: **El gate de terminación defensiva a nivel de GRUPO** (EMEA) — cuando el riesgo no lo crea el estudio que embarca el códec

**Para quién:** grupo editor con **varias sociedades** y litigio de patentes
activo en alguna de ellas. En EMEA el riesgo es cautelar del UPC con efecto
multi-estado, no una factura.

**El deber, citado:** la concesión se extingue **inmediatamente** si «any
Licensee, **its Affiliates, or its agents**» inicia, mantiene o **participa
voluntariamente** en un pleito alegando que una Implementación infringe
*Necessary Claims*, salvo respuesta a demanda previa o para hacer valer la propia
licencia. **«Affiliate» = más del 50 % del poder de voto.**

**El cableado:**

1. **Dibuja el perímetro de *Affiliates* por el criterio de la licencia (>50 %
   del voto), no por el organigrama de marca.** Suele ser más amplio.
2. **Cruza ese perímetro con el registro de litigios del grupo**, incluidas
   **intervenciones voluntarias** y actuaciones de **agentes** (despachos,
   entidades de licenciamiento contratadas).
3. **Pon un gate en el proceso de litigio, no en el de ingeniería:** antes de
   presentar una demanda de patentes en cualquier sociedad del grupo, comprobar
   si alguna otra embarca AV1. **Hoy esos dos procesos no se hablan en ninguna
   empresa.**
4. **Registra el resultado con fecha** y conserva la base.

🔴 **Es el único riesgo de este plano que se dispara por una acción de OTRA
sociedad y apaga la licencia de la que embarca. Y el UPC de Düsseldorf ya
demostró el 23-jul-2026 que una cautelar por un códec es real.**

## 🆕 Receta 129: **El dossier FRAND pericial para una cautelar en Río** (LATAM) — escrito para un perito, no para un abogado

**Para quién:** estudio o fabricante con exposición en Brasil. **Brasil es una de
las cinco jurisdicciones a las que la industria mundial escribió en nov-2026**, y
la 7.ª Vara Empresarial de Río **nombra un perito SÓLO para FRAND**.

**Por qué el entregable es distinto al de cualquier otra región:** el tribunal
**no fija una cifra FRAND**; determina **si la oferta lo es o no**, con **dos
peritos (técnico y FRAND)**. ⇒ **El expediente tiene que ser legible y
contrastable por un perito económico, con las dos preguntas separadas.**

**El cableado:**

1. **Parte técnica (perito 1):** códec identificado por `MediaInfoLib` en el
   artefacto, inventario por `syft`, y **la clasificación del paso 3 de la Receta
   125** (silencio / negada / concedida aparte) con `sha256` de cada cuerpo de
   licencia. **Reproducible por un tercero: es lo que un perito puede verificar.**
2. **Parte FRAND (perito 2):** familia y **estado legal por jurisdicción** de cada
   reivindicación (`OPS-patent-search-mcp`, MIT); titularidad y cesiones
   (`patent_mcp_server`, MIT); **invalidaciones PTAB** (`mcp-uspto`, MIT, núcleo
   sin clave).
3. ***!!! **Registro fechado e inmutable de oferta y CONTRAOFERTA.** Y la
   advertencia que viene de India y vale aquí: en `InterDigital v. Transsion` el
   Tribunal Superior de Delhi **calculó el depósito a partir de la contraoferta
   del propio demandado**. ⇒ **TODA CIFRA QUE SE PONGA POR ESCRITO EN UNA
   NEGOCIACIÓN DE CÓDEC PUEDE VOLVER COMO OBLIGACIÓN PROPIA. Que la ponga quien
   pueda defenderla** !!!***
4. **No alinees el dossier con un único criterio brasileño:** el informe de la
   **CCIA de abr-2026** concluye que el criterio **está fragmentado**, y la 7.ª
   Vara ya sostuvo en `Sun Patent Trust v. Great Wall Motor` que **el compromiso
   FRAND no impide la cautelar**. **Prepara el expediente para las dos lecturas.**

🟢 **Ventaja de Globant, concreta: los estudios de la región están en el mismo
huso horario que el foro, y este dossier es trabajo de ingeniería reproducible
—`sha256`, SBOM, estado legal— no de opinión jurídica.**

## 🆕 Receta 130: **El *pipeline* de voz SIN PLANTILLA, y el entregable es la PRUEBA DE AUSENCIA** (North America) — porque el deber no se dispara al oír, se dispara al IDENTIFICAR

**El problema.** La COPPA enmendada (90 FR 16918, publicada 2025-04-22, efectiva
2025-06-23, **cumplimiento pleno vencido el 2026-04-22**) mete las **huellas
vocales** en «información personal», y BIPA las enumera desde siempre. **Pero el
texto final de COPPA NO incluye «datos DERIVADOS de datos de voz» — esa
redacción se propuso en el NPRM de 2024 y no quedó.** ⇒ **el deber se dispara en
el paso de ATRIBUCIÓN, no en el de escucha.**

**El cableado, pieza por pieza (todo permisivo, todo byte-verificado):**

1. **Canal:** [`livekit/livekit`](https://github.com/livekit/livekit) (Apache-2.0,
   11.358 B `cfc7749b96f6`), autoalojado.
2. **🔴 LA DECISIÓN QUE ES TODA LA RECETA — la atribución sale del TRANSPORTE, no
   de la VOZ:** usa el `participant_id` / identidad de sesión que ya emite el SFU.
   **Misma función (saber quién habló), sin fabricar una plantilla biométrica.**
3. **Puerta de voz:** [`snakers4/silero-vad`](https://github.com/snakers4/silero-vad)
   (MIT, 1.075 B `2e63e9a38b6e`) — recorta silencio antes de transcribir.
4. **Transcripción *on-device*:**
   [`k2-fsa/sherpa-onnx`](https://github.com/k2-fsa/sherpa-onnx) (Apache-2.0,
   11.358 B `cfc7749b96f6`, rama `master`) **o** `whisper.cpp` (MIT, ya tabulado
   en `repos/foundations.md:1630`). On-device ⇒ **el audio no sale de la máquina.**
5. **Clasificación:** [`unitaryai/detoxify`](https://github.com/unitaryai/detoxify)
   (Apache-2.0, ya tabulado) sobre el TEXTO, nunca sobre la forma de onda.
6. ⛔ **LO QUE NO SE DESPLIEGA EN TRÁFICO DE EE. UU.: `pyannote`, `diart`,
   `whisper-diarization` ni ningún verificador de hablante.** Su CÓDIGO es
   MIT/BSD y eso no es el problema: el problema es que su FUNCIÓN fabrica el dato
   regulado. (Y sus **pesos** se reportan CC-BY-4.0 **con puerta** — no
   verificado: ver hueco nº 1.)

**EL ENTREGABLE, y es lo que se factura: una *atestación de ausencia de
plantilla*.** No es un documento de opinión, es ingeniería reproducible:
- el **SBOM** del servicio (`syft`, Apache-2.0, ya tabulado en esta KB),
- un **test automatizado que falla si se carga cualquier modelo de *embedding* de
  hablante** (lista de denegación por nombre de artefacto + hash),
- el **diagrama de flujo del dato** mostrando que la identidad viene del canal,
- y la **fecha de corte**: 2026-04-22 ya pasó ⇒ **esto no es una ventana de
  preparación, es exposición de cumplimiento viva.**

⚠️ **Límite declarado, y hay que decírselo al cliente: es una inferencia de
arquitectura legal sobre el texto del reglamento, NO un dictamen y NO una
medición.** *Delgado v. Meta* (resolución 2026-06-25, deniega el *summary
judgment*) mantiene **viva** la cuestión voz/huella vocal ⇒ **el expediente se
prepara para las DOS lecturas.**

## 🆕 Receta 131: **El productor de *statement of reasons* para una decisión tomada sobre AUDIO** (EMEA) — el único paso del plano que la ley exige y la capa abierta no tiene

**El problema.** El DSA Art. 17 obliga a entregar una motivación clara por cada
acción de moderación. `statement of reasons DSA in:name,description` = **5 repos
en el mundo, el más estrellado con 1 ★.** Y cuando la decisión se tomó sobre
**audio**, la motivación tiene que explicar algo que el jugador no puede releer.

**El cableado:**

1. **Lee el ESQUEMA del regulador, no su código.**
   [`digital-services-act/transparency-database`](https://github.com/digital-services-act/transparency-database)
   (55 ★, insignia **GPL-2.0**, push 2026-12-03) es la base de datos de
   transparencia de la propia Comisión. 🔴 **Es COPYLEFT ⇒ se LEE el modelo de
   datos y los campos obligatorios; NO se vendoriza en el entregable.**
2. **Prueba de ida y vuelta con el descargador permisivo:**
   [`eu-dsa-transparency-db-sor-data-downloader`](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader)
   (**Apache-2.0**) ⇒ genera, envía, descarga y compara. **Permisivo, así que
   este sí entra en el producto.**
3. **Campos que el expediente DEBE llevar y que ninguna herramienta abierta
   produce hoy:** la **ventana de audio** exacta (inicio/fin, no el clip), el
   **modelo y su versión** que puntuó, el **umbral** aplicado, si hubo
   **revisor humano** y quién, el **fundamento** de la decisión, la **vía de
   apelación** y **el reloj de retención con su borrado efectivo**.
4. **Y el campo que nadie pone:** *¿se conservó audio, o sólo la transcripción y
   la puntuación?* **Esa única casilla es la que decide si el expediente es
   también un expediente biométrico.**

⚠️ **Fechas EMEA, todas SECUNDARIAS (`eur-lex` devuelve 403/000 desde este
entorno):** deberes de transparencia del Art. 50 del Reglamento de IA aplicables
desde **2026-08-02**; prohibición del Art. 5(1)(ba),(bb) desde **2026-12-02**
—**cinco días antes de este pass**—; alto riesgo **diferido a 2027/2028** por la
enmienda Ómnibus. **Verifícalas antes de ponerlas en una propuesta.**

## 🆕 Receta 132: **El conmutador de POSTURA DE VOZ, con las cuatro posturas medidas en políticas reales** (APAC) — una bandera de configuración en vez de cuatro *builds*

**El hallazgo que la hace posible, y sólo apareció consultando en coreano:**
cuatro operadores, la misma tecnología, **cuatro posturas distintas** declaradas
en sus propias políticas:

| Postura | Operador medido | Qué dice la política |
|---|---|---|
| **A. Recoger + transcribir + ejecutar** | **Riot Games KR** (rev. **2026-07-20**) | recoge el contenido del chat de voz **y su transcripción** («음성을 텍스트 형태로 변환한 전사문을 포함함») con fines de cumplimiento, y se reserva un **derecho, no un deber**, de monitorizar («모니터링할 수 있는 권리(의무는 아님)») |
| **B. Sólo por denuncia** | **Valorant** (publicación antigua, vigencia **no confirmada**) | **no monitoriza en tiempo real**; revisa el registro de voz **sólo si hay denuncia** |
| **C. Con consentimiento + proveedor** | **Among Us 3D** (efectiva **2026-04-07**) | graba **sólo con consentimiento** y declara que parte de las grabaciones **puede enviarse a Modulate, Inc.** |
| **D. Sin retención** | **Monstar Game** (efectiva **2026-07-27**) | la voz se transmite en tiempo real y **no se graba ni se conserva** en servidores |

**El entregable:** **una sola bandera de configuración, cuatro posturas, un solo
*build*.** El mismo binario sale a KR, JP y AU sin tocar código; lo que cambia es
(i) si se persiste audio, (ii) si se persiste transcripción, (iii) si hay salida
a un tercero y cuál, (iv) el disparador (continuo vs denuncia). **Y cada postura
lleva adjunta su propia atestación de retención.**

**La ventana:** la **Ley Marco de IA de Corea entró en vigor el 2026-01-22** y el
MSIT ha señalado 2026 como periodo piloto con **un año de gracia en las
sanciones**; la **Ley de IA de Vietnam es efectiva desde el 2026-03-01**.
⚠️ **Hueco declarado: NO se localizó instrumento coreano ni japonés que trate la
voz como dato biométrico. Esto es una receta de PRODUCTO sostenida en políticas
de operador, no en derecho medido.**

## 🆕 Receta 133: **El *default-off* del Art. 21 con PRUEBA de que estaba apagado** (LATAM / Brasil) — y el reloj vence en 24 días

**El problema.** El **ECA Digital (Lei 15.211/2025) está en vigor desde el
2026-03-17**. Según el análisis consultado, su **Art. 21** obliga a que los
juegos con mensajería de texto, voz o vídeo **limiten las interacciones POR
DEFECTO hasta que el responsable legal consienta**, con moderación activa y
barreras frente al contacto abusivo. **La fase 2 de aferición de edad vence el
2026-12-31 — 24 días después de este pass — y cubre plataformas de juegos
en línea.**

**El cableado:**

1. **El canal nace CERRADO.** En `livekit` eso es una política de *token*: el
   participante menor recibe un *grant* **sin permiso de publicar audio** hasta
   que el consentimiento del responsable esté registrado. **Apagado por omisión,
   no por configuración del usuario.**
2. **EL ENTREGABLE ES LA PRUEBA, NO LA FUNCIÓN:** un registro inmutable que
   demuestre, para cada sesión, que **el canal estaba cerrado ANTES del
   consentimiento** — sello de tiempo, sujeto del consentimiento, alcance y
   versión del texto consentido. **La función la implementa cualquiera; la
   prueba es lo que se audita.**
3. ⛔ **NO uses estimación de edad biométrica como primera opción.** La ANPD
   prefiere soluciones minimizadoras (**credenciales verificables, pruebas de
   conocimiento cero**) y exige justificación robusta para biometría en
   servicios de bajo riesgo; el reconocimiento facial o **de voz** se admite con
   **RIPD + consentimiento explícito del responsable**, y se cita un **tope de
   retención de 30 días** para imágenes biométricas.
4. 🔴 **NO afines un clasificador sobre
   [`joaoaleite/ToLD-Br`](https://github.com/joaoaleite/ToLD-Br) para un
   entregable propietario sin dictamen:** es el **único corpus de toxicidad en
   portugués** del plano y su dataset es **CC BY-SA 4.0** (13.982 B
   `53b9f9a85342`), con el código aparte en MIT (1.076 B `8e8e5d11e639`).
   **ShareAlike ⇒ argumento de copyleft sobre el modelo derivado.**

**La exposición:** sanciones de advertencia y multa de **hasta el 10% de la
facturación en Brasil, con tope de R$ 50 millones por infracción** (la ANPD
aplica las dos primeras; el resto, la vía judicial).

🟢 **Ventaja de Globant, concreta: Brasil es la ÚNICA región medida en este pass
donde el chat de voz tiene un deber de APAGADO POR DEFECTO. Eso es un requisito
de producto, no una preferencia de política — y el estudio que lo implemente con
prueba auditable llega antes del 31 de diciembre con un entregable que las otras
tres regiones todavía no piden.**
⚠️ **Todas las fuentes brasileñas de esta receta son despachos y prensa; NO se
localizó el Decreto nº 12.880/2026 ni la guía final de la ANPD.**

## 🆕 Recetas del pass cycle 42 (2026-12-08) — el plano del actor sintético

**Numeración:** la serie llana de este fichero llegaba a **133** (ver la
advertencia de numeración de la cabecera: las `P87`-`P95` son otra serie y
colisionan en 87-95). **Estas recetas son `134`-`138` y no colisionan con
nada.** Todas las piezas citadas están **verificadas en el cycle 42** con
`search/repositories` (★/push) y con el grant **leído por bytes** en
`raw.../HEAD/`.

🔵 **El sustrato común de las cinco recetas, y es el hallazgo del pass:** la
capa abierta cubre **capturar, fabricar, marcar, declarar y detectar** con grant
permisivo, y **NO cubre registrar el permiso** (`voice cloning agent` **373** vs
`likeness rights management` **0**). ⇒ **En las cinco recetas, el componente que
hay que CONSTRUIR es el mismo: el expediente de consentimiento. Lo que cambia
por región es QUÉ tiene que probar ese expediente.**

### 🧩 Receta 134: **El expediente de consentimiento del intérprete, permisivo de punta a punta** (Global) — el componente que las otras cuatro recetas reutilizan

**El problema.** Las cuatro regiones exigen prueba de consentimiento y no existe
software abierto que la guarde (medido en el pass 42: el censo entero son repos
de ★0-★2, uno de 2 KB, y dos que son el mismo proyecto duplicado en dos
cuentas).

**El cableado, con piezas verificadas:**

1. **Captura del intérprete** — [`google-ai-edge/mediapipe`](https://github.com/google-ai-edge/mediapipe)
   (★38.065, **Apache-2.0**, 12.331 B · `0e03e3911e0a`) para cara y pose.
   🔴 **NO uses [`freemocap/freemocap`](https://github.com/freemocap/freemocap)
   en un entregable propietario sin dictamen: es AGPL-3.0** (34.523 B ·
   `0ad25db4bd1d`), copyleft de red.
2. **Fabricación de la réplica** — [`resemble-ai/chatterbox`](https://github.com/resemble-ai/chatterbox)
   (★28.560, **MIT**, 1.067 B · `c1e82fe06523`). Si el entregable embarca
   binario y quieres concesión de patente expresa, usa
   [`QwenLM/Qwen3-TTS`](https://github.com/QwenLM/Qwen3-TTS) (★14.963,
   **Apache-2.0**).
3. 🔴 **El expediente — ESTO SE CONSTRUYE.** Un registro con un asiento por
   `(intérprete, uso autorizado, alcance temporal, contraprestación, estado de
   revocación)`, firmado y con sellado de tiempo. Campos mínimos que salen de
   medir las cuatro regiones: **descripción específica del uso** (NA), **fecha
   de obtención anterior al uso** (China, México), **prueba de que no se recogió
   en el alta inicial** (NA), **canal de revocación** (Dinamarca). Encaja como
   módulo sobre [`pimcore/pimcore`](https://github.com/pimcore/pimcore) o
   [`resourcespace/resourcespace`](https://github.com/resourcespace/resourcespace)
   ⚠️ **con los dos avisos del pass: POCL cláusula 3.4 en Pimcore es puerta de
   un solo sentido, y el `license.txt` de ResourceSpace no concede nada.**
4. **Marcado de la salida** — [`facebookresearch/audioseal`](https://github.com/facebookresearch/audioseal)
   (★814, **MIT**, 1.088 B · `b93be90515cc`) para audio;
   [`facebookresearch/videoseal`](https://github.com/facebookresearch/videoseal)
   (★834, **MIT**) para vídeo. 🟢 **Truco de proveedor único:**
   [`resemble-ai/Perth`](https://github.com/resemble-ai/Perth) (★550, **MIT**)
   es del mismo autor que Chatterbox ⇒ fabricar y marcar con un solo origen de
   licencia.
5. **Declaración de procedencia** — [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs)
   (★464, push de hoy) firma un manifiesto C2PA que **apunta al asiento del
   expediente**. ⚠️ **Es doble grant MIT *OR* Apache-2.0**, aunque la API diga
   `Other`: los blobs son idénticos a los de `c2patool`, que la API sí badgea
   `Apache-2.0`. **Elige el grant tú, no la insignia.**
6. **Vigilancia** — [`laiyingxin2/DADF`](https://github.com/laiyingxin2/DADF)
   (★462, **MIT**, 1.069 B · `5eabac9ffae4`) es **la única pieza de detección
   permisiva y con push de 2026** del censo.

🔴 **Dos piezas que NO entran en esta receta aunque tengan más estrellas que
todas las de arriba:** [`myshell-ai/OpenVoice`](https://github.com/myshell-ai/OpenVoice)
(★38.399) está **parada desde 2025-04-19**, y
[`fishaudio/fish-speech`](https://github.com/fishaudio/fish-speech) (★34.068)
lleva una **community license v1.0 fechada el 2026-10-13**, no OSI.
🟡 Y [`SWivid/F5-TTS`](https://github.com/SWivid/F5-TTS): código MIT, **pesos
`cc-by-nc-4.0`** ⇒ sólo con pesos propios.

### 🧩 Receta 135: **El consentimiento que sobrevive a un arbitraje** (North America) — porque aquí el instrumento que obliga es un CONVENIO, no una ley

**El disparador.** El **SAG-AFTRA Interactive Media Agreement** (ratificado
**julio de 2025**, el que cerró la huelga de videojuegos de 2024-2025) exige
consentimiento **escrito, «clear and conspicuous»**, en **documento separado o
anexo firmado específicamente**, con **descripción específica del uso**, y —lo
que rompe la mayoría de los flujos de alta— **prohíbe recogerlo en la
contratación inicial para juegos futuros** en la mayoría de los usos. Tarifa
**7,5× scale** para *Real Time Generation* (chatbot con la voz de la réplica
dentro del juego). El intérprete puede **suspender el consentimiento durante una
huelga**. La «IA tradicional» (reducción de ruido) está **excluida**.

**El cableado.** Receta 134 + tres cosas específicas:

1. **El asiento del expediente debe ser un DOCUMENTO SEPARADO exportable**, no
   una fila en una tabla: lo que se discute en un arbitraje es un papel firmado.
   Genera el PDF firmado y guarda su hash en el asiento.
2. **Bandera de suspensión por huelga** en el modelo de datos, con efecto
   inmediato sobre el *pipeline* de inferencia: si está activa, el
   `chatterbox` no sirve esa voz. **Es una regla de producto, no de política.**
3. **Contador de uso en tiempo real** separado del uso pregrabado, porque la
   tarifa es 7,5× y la diferencia hay que poder probarla.

⚠️ **EL ERROR QUE HAY QUE NO COMETER, y es el más fácil de este plano:** el
convenio ratificado en **junio de 2026** (91,42% de los votos) es el de
**TV/Theatrical**, **NO** el de videojuegos. El de videojuegos sigue siendo el
de **julio de 2025**. Las dos noticias dicen «SAG-AFTRA aprueba IA».

🔵 **Y el `NO FAKES Act` no es ley:** S.4591/H.R.8915 (2026-05-20) salió de
Senate Judiciary por unanimidad, está en el calendario del Senado, y **Ted Cruz
bloqueó el consentimiento unánime**. El **119º Congreso acaba el 2027-01-03**.
⇒ **No construyas para el NO FAKES Act. Construye para el convenio, que ya
obliga, y para el derecho estatal (Illinois metió las réplicas digitales en su
Right of Publicity Act en 2024).**

🟢 **Ventaja de Globant: NA es la única región medida donde el deber es
contractual ⇒ el entregable no es un informe de cumplimiento, es un ARTEFACTO
PROBATORIO. Eso se vende al *legal* del estudio, no al de compliance.**

### 🧩 Receta 136: **El marcado del Art. 50 con la excepción artística declarada** (EMEA) — y el reloj ya venció

**El disparador.** **EU AI Act Art. 50**, aplicable desde **2026-08-02** (el
*Digital Omnibus* aplazó el Anexo III, **no** el Art. 50). Quien despliegue
*deepfakes* debe **revelar** que el contenido es generado o manipulado; los
proveedores deben incrustar **marcado legible por máquina**. 🔴 **La gracia para
marcar lo que ya estaba en el mercado venció el 2026-12-02 — hace seis días.**
Multas hasta **15 M€ o 3%** de la facturación mundial.

**El cableado.** Receta 134, con el eslabón 4 y 5 como entregable principal:

1. `audioseal` incrusta la marca **legible por máquina** en cada línea de voz
   generada (payload de 16 bits).
2. `c2pa-rs` emite el **manifiesto firmado** que declara la generación
   artificial y apunta al asiento de consentimiento.
3. 🔴 **El transcodificador del motor se come el manifiesto C2PA.** El
   manifiesto es metadato y la marca de agua va en la señal ⇒ **hay que llevar
   las dos**, y verificar después del *build*, no antes. Esta es la razón
   técnica por la que el eslabón 4 y el 5 no son redundantes.
4. **Declara la excepción artística POR ESCRITO en el expediente, caso por
   caso.** Para obras «manifiestamente artísticas, creativas, satíricas o de
   ficción» el deber se **reduce** a revelar la existencia del contenido sin
   estorbar el disfrute. 🟡 **Es un régimen más ligero, NO una exención.**

🔴 **El hueco de doctrina, y conviene decírselo al cliente antes de que lo
pregunte: NADIE ha escrito cómo se aplica la excepción artística a un NPC
GENERATIVO EN TIEMPO REAL.** Un *cinematic* es obra de ficción; un NPC que
improvisa con una voz clonada y responde al jugador es obra de ficción **y**
sistema interactivo a la vez. ⇒ **Trátalo como el caso más exigente (revelar) y
documenta el razonamiento: es más barato que defenderlo después.**

**Dinamarca, aparte.** El nuevo **§ 73a** del Copyright Act protege
**apariencia, voz y movimientos** de toda persona física **sea cual sea su
nacionalidad**, lo ilícito es **publicar** y se ejecuta por *takedown* de
copyright/DSA. ⚠️ **Estado contradictorio en las fuentes** (¿aprobado el
2026-12-03 con efecto 2027-01-01, o proyecto L 49 del 2026-10-08 pendiente?) y
**`retsinformation.dk` da HTTP 000 desde este entorno.** 🔵 **Implicación de
arquitectura que no depende del estado: el § 73a protege a extranjeros ⇒ un
actor estadounidense puede accionar en Dinamarca. El canal de REVOCACIÓN del
expediente (eslabón 7, que no existe en abierto) deja de ser opcional.**
Irlanda ha dicho que piensa seguir el modelo.

### 🧩 Receta 137: **La doble etiqueta china, y el aviso de consentimiento en la propia herramienta** (APAC)

**El disparador.** **Deep Synthesis Provisions** (2023): **consentimiento previo
y explícito** de la persona cuya imagen, voz o biometría se use, y —esto es lo
que casi nadie implementa— **la herramienta que edita una cara o una voz debe
AVISAR al usuario de que necesita el consentimiento separado de esa persona**.
**Medidas de Etiquetado** (**2025-09-01**, norma **GB 45438-2025**): etiqueta
**explícita** visible/audible **Y** etiqueta **implícita** en metadatos con
**identificador de proveedor y de contenido**. 🔴 **Alcanza a proveedores de
fuera que sirvan a usuarios en China.** Y una respuesta del **Tribunal Supremo
Popular de mayo de 2025** considera infracción usar una voz procesada con IA sin
permiso.

**El cableado.** Receta 134, con dos componentes que ninguna otra región pide:

1. **Doble etiqueta, no una.** La **implícita** la da `audioseal` + `c2pa-rs`
   (metadato con proveedor e ID de contenido). La **explícita** es de PRODUCTO:
   un aviso audible o visible en el propio juego. **No hay repo que te la dé: es
   diseño de UI.**
2. 🔴 **El aviso DENTRO de la herramienta de autoría.** Si el estudio expone a
   sus artistas una herramienta interna que clona voces, esa herramienta debe
   **pedir al usuario que acredite el consentimiento del titular**. ⇒ **Es un
   gate en el editor, antes de la inferencia, y se conecta al expediente de la
   Receta 134.** La mayoría de las arquitecturas ponen ese control en el
   *pipeline* de publicación; aquí va en la **herramienta**.
3. **Clasificación de lo no etiquetado** en los tres niveles de la norma
   (metadato verificado / declaración del usuario / rastros detectados) para el
   UGC del juego, si lo hay.

**Japón, por la vía judicial.** El **Tribunal de Distrito de Tokio**
(**2026-09-30**) desestimó la demanda de **Kenjiro Tsuda** contra una cuenta de
TikTok que clonó su voz —la cuenta ya estaba cerrada— pero **reconoció
expresamente que la voz puede estar protegida por derechos de publicidad**. El
panel del **Ministerio de Justicia** aprobó directrices en borrador (julio 2026):
usar IA para hacer una canción con la voz de alguien **puede infringir incluso
si se indica el uso de IA y aunque no haya ánimo de lucro**. **Japan Actors
Union**, directrices del **2026-10-15**: autorización, control del dato de voz,
remuneración. 🔵 **Lectura para arquitectura: en Japón, DECLARAR que es IA no te
exime. ⇒ el eslabón que vale aquí es el 3 (permiso), no el 4 (marca).** Es la
región que más claramente invalida la estrategia de «etiqueto y listo».

⚠️ **COREA: no se localizó nada.** Se buscó protección de voz/imagen de
intérpretes en Corea y no apareció ni ley, ni sentencia, ni directriz sectorial.
**No se concluye que no exista; se declara que no es localizable con términos en
inglés desde este entorno.** Antes de una propuesta en Corea, búsqueda en
coreano.

### 🧩 Receta 138: **El entregable para la ÚNICA ley del mundo que nombra al actor de doblaje** (LATAM / México)

**El disparador.** Reformas a la **Ley Federal del Derecho de Autor** (art.
**87**) y a la **Ley Federal del Trabajo**: aprobadas por la Cámara de Diputados
en **abril de 2026**, **publicadas en el DOF en mayo de 2026**, en vigor al día
siguiente. El uso de voz o imagen mediante IA exige **autorización expresa,
previa e informada** y genera **remuneración**. Alcance reportado:
**locutores comerciales, actores de doblaje, narradores, cantantes, músicos y
bailarines**. Multas reportadas de **hasta 40.000 días de salario**.

**El cableado.** Receta 134, con dos campos que sólo México obliga a probar:

1. **«Previa e informada» es una marca de TIEMPO y de CONTENIDO**: el asiento
   tiene que probar que la autorización es **anterior** al uso y que el titular
   **supo para qué**. ⇒ sellado de tiempo con tercero, no `created_at` de tu
   base de datos.
2. 🔴 **«Genera remuneración» convierte el expediente en un hecho CONTABLE.** El
   asiento debe enlazar con el pago. **Es el único sitio de las cuatro regiones
   donde el registro de consentimiento toca el libro mayor** ⇒ reutiliza el
   camino del dinero del **cycle 20** y el payout al creador del **cycle 33**
   en vez de construir otro.
3. **Localización del doblaje como caso de primera clase**: México es el centro
   del doblaje al español de la industria. Un juego que se dobla en México con
   voces sintéticas cae en esta ley **aunque el estudio esté en otra región**.

⚠️ **LA AMBIGÜEDAD QUE HAY QUE RESOLVER ANTES DE COMPROMETER ARQUITECTURA, y no
se pudo cerrar en este pass:** *Heraldo de México* y *Los40* describen una
**PROHIBICIÓN** del uso de IA en el doblaje (ligada al art. 29 de la Ley Federal
de Cine y Audiovisual); las fuentes oficiales y legislativas describen un
**régimen de autorización expresa y pago**. **`dof.gob.mx` da HTTP 000 desde
este entorno y el texto publicado no se pudo leer.** 🔴 **La diferencia decide
el proyecto: un régimen de consentimiento se cumple con el expediente de la
Receta 134; una prohibición no se cumple con ningún software.** **Verificar en
el DOF antes de prometer.**

**Brasil, para encuadrar.** El **PL 2338/2023** lo aprobó el **Senado el
2024-12-10** y a **2026-10-17** seguía sin dictamen del relator en la Comissão
Especial de la Câmara; el relator **Aguinaldo Ribeiro** dijo el **2026-08-24**
que la votación quedaba para después de las elecciones. **No es ley**, y el
capítulo de derechos de autor está en disputa (**50+ entidades** del sector
creativo reaccionaron en mayo de 2026). ⚠️ No se localizó nada específico sobre
voz ni doblaje en el texto; `camara.leg.br` HTTP 000.

🟢 **Ventaja de Globant, concreta: LATAM es la región donde este plano ya es
DERECHO VIGENTE y no previsión — México tiene ley publicada mientras el NO FAKES
Act sigue bloqueado en el Senado y el PL 2338 sigue parado. Un estudio que dobla
al español en México necesita el expediente HOY, y el mismo artefacto sirve
después para el convenio de SAG-AFTRA en NA y para el Art. 50 en EMEA. Se
construye una vez por el mercado más obligado y se reutiliza en los otros
tres.**

🔵 **Y el argumento que cierra cualquiera de las cinco recetas, medido en el
pass:** en este plano **el daño reputacional llega antes que la multa**. Aspyr
retiró las voces de IA de Tomb Raider **en semanas** por un *cease and desist*
de la propia actriz, no por una sanción; Embark empezó en **marzo de 2026** a
sustituir las voces de IA de *Arc Raiders* por humanas y en **noviembre de 2026**
reconoció que la crítica era justa. Reed Smith documenta *review-bombing* y
**peor recomendación en los juegos que DECLARAN uso de IA generativa**. ⇒ **El
expediente de consentimiento no se vende como cumplimiento: se vende como la
única forma de poder DECLARAR sin que la declaración te cueste el lanzamiento.**

## 🆕 Recetas del pass cycle 43 (2026-12-09) — el plano del anuncio

**Numeración:** la serie llana de este fichero llegaba a **138** (ver la
advertencia de numeración de la cabecera: las `P87`-`P95` son otra serie y
colisionan en 87-95). **Estas recetas son `139`-`143` y no colisionan con nada.**
Todas las piezas citadas están **verificadas en el cycle 43** con
`search/repositories` (★/forks/push) y con el grant **leído por bytes** en
`raw.../<default_branch>/`.

🔵 **El sustrato común de las cinco, y es el hallazgo del pass:** la capa abierta
cubre **pedir el anuncio, subastarlo y transportar el consentimiento** con grant
permisivo (`prebid` **497** repos, `openrtb` **382**, `consent management
platform` **277**), y **NO cubre enseñar el precio real, revelar la probabilidad
ni probar que se reveló** (`virtual currency ledger game` **2**, `loot box odds`
**6** con techo de **1 ★**, `playwright dark pattern audit` **2**,
`parental consent sdk` **🔴 0**). **1.228 repos del lado de quien cobra, 16 del
lado del deber.**

🔴 **Y la restricción que condiciona las cinco: en este plano NO HAY PLATAFORMA
PERMISIVA.** Las cuatro zonas de aterrizaje son `matomo` (GPL-3.0), `plausible`
(AGPL-3.0), `revive-adserver` (GPL-2.0) y `prebid-server` (Apache-2.0, pero es
sustrato sin interfaz). **Decidir copyleft-alojado-por-el-cliente contra
construir-encima-del-sustrato es una decisión de la SEMANA 1.**

### 🧩 Receta 139: **El manifiesto de probabilidad firmado, permisivo de punta a punta** (Global) — el componente que las otras cuatro reutilizan

**Por qué no se puede comprar hecho:** `loot box probability disclosure` devuelve
**2 repos** y `loot box odds` **6, con techo de 1 ★**. **Las tres piezas del
mundo alineadas con el deber tienen CERO estrellas las tres.** No hay producto.

**Las piezas, y las tres son permisivas:**

| Rol | Pieza | ★ | Licencia (bytes · sha) |
|---|---|---|---|
| Prueba de que la tirada fue justa | [SuryaXyz-art/Lootseal](https://github.com/SuryaXyz-art/Lootseal) | 0 | **Apache-2.0** (11.357 B · `c71d239df917`) |
| Metodología de auditoría de la revelación | [ndroger1/loot-box-odds-audit](https://github.com/ndroger1/loot-box-odds-audit) | 0 | **MIT** (1.068 B · `c1192291abb3`) |
| Coste de *pity*, tasas y fragmentos | [stonedhawk/gacha-odds-pity-auditor](https://github.com/stonedhawk/gacha-odds-pity-auditor) | 0 | **MIT** (1.069 B · `a4e2f98ad4c3`) |

**Cómo se cablea:**

1. **La tabla de *drops* del juego deja de ser configuración y pasa a ser un
   ARTEFACTO VERSIONADO.** Un YAML/JSON por versión de juego, con la tasa por
   ítem, el *pity* y el techo duro. **Esto es trabajo de ingeniería de economía,
   no de cumplimiento, y es el 70 % del esfuerzo.**
2. **Se firma y se sella.** `sha256` del manifiesto + firma + fecha. El patrón
   del expediente del cycle 42 vale tal cual: **documento separado, exportable,
   hash guardado.**
3. **Se publica en el formato que cada región pide** (ver recetas 140 y 141:
   Corea y Japón piden la probabilidad; el DFA pide además el PRECIO REAL).
4. **Se demuestra con `Lootseal`** que la tirada servida corresponde al
   manifiesto publicado —prueba de conocimiento cero— **para no tener que abrir
   el RNG.**
5. 🥇 **Y el paso que ninguna otra receta de esta KB había tenido: se corre
   CONTRA UNO MISMO el arsenal del adversario.** `gacha probability` son **108
   repos públicos de simuladores de lado jugador** (`sr229/gacha-prng`,
   `baqrfrhn/zzz-gacha-simulator`, `allemandi/gacha-engine`). **Se usan como
   banco de pruebas: si un simulador público mide una tasa distinta a la
   publicada, eso saldrá a la luz lo haga el estudio o lo haga un jugador.**

**Entregable:** el manifiesto firmado + el arnés de re-medición + el informe de
desviación. 🟢 **Se construye UNA vez y lo reutilizan las cuatro regiones.**

### 🧩 Receta 140: **El auditor de un deber que lleva DOS AÑOS corriendo** (APAC) — y la cifra de incumplimiento ya está publicada

**El encuadre, y es lo que la hace vendible mañana:** el deber coreano de revelar
probabilidades es **LEY desde marzo de 2024** (enmienda de 2023 a la Ley de
Promoción de la Industria del Juego). Japón lleva **más de una década** de
autorregulación y **prohibió el *compu gacha* en 2012**. Y la única medición
revisada por pares que existe —actas de **GachaCon 2026 (DiGRA)**— encuentra que
**sólo el 41,8 % de los juegos con cajas revelaba las probabilidades de TODAS
las cajas**, y detecta **cuatro juegos con *compu gacha* presuntamente
prohibido**.

⇒ **No se vende «preparación para una norma futura». Se vende AUDITORÍA DE UN
INCUMPLIMIENTO PRESENTE Y MEDIDO.** Un estudio con catálogo en KR/JP tiene,
según esa cifra, **~58 % de probabilidad de estar fallando ya.**

**Cómo se cablea:** se toma la metodología de
[`ndroger1/loot-box-odds-audit`](https://github.com/ndroger1/loot-box-odds-audit)
(MIT, **push del 2026-12-09**, y su piloto es precisamente sobre **KR y GB**) →
se aplica al catálogo propio título por título → **se clasifica cada caja en
«revela todas / revela algunas / no revela»**, que es exactamente la partición
del estudio de DiGRA → se cierra el hueco con el manifiesto de la Receta 139.

**Entregable:** la matriz título × caja × estado de revelación, con la referencia
del estudio como vara de medir, y el plan de cierre priorizado por ingreso.
⚠️ **El informe del GRAC del 2026-07-10 (~40 % de fallo parcial, 14 % sin
revelar) es FUENTE ÚNICA de baja autoridad: NO entra en el SOW como cifra.**
🔴 **Y la pata china NO se puede escribir: las fuentes se contradicen sobre
horarios y los topes de gasto por tramo de edad vienen de resúmenes
secundarios.**

### 🧩 Receta 141: **El mostrador de PRECIO REAL de la moneda virtual, con la moneda APAGADA por defecto** (EMEA) — el artículo del DFA que no tiene implementación abierta

**El encuadre honesto, y hay que decirlo en la primera línea de la propuesta:**
el **Digital Fairness Act** es **SÓLO UNA PROPUESTA** —la Comisión la adoptó el
**2026-11-11** (COM(2026) 1100)— y su aplicación está prevista **12 meses
después de una entrada en vigor que aún no existe**. **No se vende como
obligación. Se vende como la ventana de 12-24 meses en que el cambio es barato.**

**Lo que el borrador pediría, según los comentarios disponibles:** mostrar **el
valor en dinero real** de lo que se compra con moneda de pago; **probabilidades**
de las cajas y **opción de desactivarlas**; **prohibición de cajas de pago,
pay-to-win y pay-to-progress para menores**; **moneda de pago APAGADA POR
DEFECTO hasta que un tutor la active**; prohibición de patrones oscuros (art. 10)
y etiquetado de contenido comercial de *influencers* (art. 11). **Multas de
hasta el 6 % del volumen de negocio mundial.**

**Cómo se cablea, y las dos piezas de consentimiento SÍ son permisivas:**

| Rol | Pieza | ★ | Licencia |
|---|---|---|---|
| Puerta de consentimiento embarcable | [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **5.802** | **MIT** (1.072 B · `e3cf4e09e007`) |
| Cadena de consentimiento TCF | [IAB…/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | 156 | **Apache-2.0** (11.361 B · `bdd1d336d8c3`) |
| Libro de moneda virtual | 🔴 **NO EXISTE** (`virtual currency ledger game` = **2**) | — | **hay que construirlo** |

1. **El libro de moneda se construye, y es el núcleo del entregable.** Cada
   unidad de moneda de pago guarda **su base en dinero real** (precio del lote ÷
   unidades), para poder imprimir «1.200 gemas = 9,99 €» **en el punto de
   compra**, no en una página de ayuda.
2. **La bandera de *default-off*** se cablea con `cookieconsent` como puerta y se
   **persiste con la decisión del tutor**, no con la del jugador.
3. **La cadena TCF se emite con `iabtcf-es`, NO con el esquema.** 🔴 **Y esto es
   la 24ª lección del pass: `openrtb`, el TCF y el GPP llevan **CC-BY-3.0
   declarada SÓLO en prosa del README**, que es licencia de CONTENIDO, **sin
   concesión de patente** — mientras `iabtcf-es` lleva Apache-2.0 de verdad.
   **Se implementa contra la librería, no contra el documento.**
4. **El art. 10 (patrones oscuros) se verifica con un arnés propio:**
   `playwright dark pattern audit` devuelve **2 repos** ⇒ no hay herramienta;
   se escribe el arnés sobre Playwright y se versiona con el manifiesto.

### 🧩 Receta 142: **La PRUEBA de que el anuncio era contextual** (North America) — porque aquí el deber ya es exigible y lo que se audita es una NEGATIVA

**El encuadre:** la **regla COPPA enmendada** está **vigente desde 2025-06-23 y
es exigible desde el 2026-04-22**. Exige **consentimiento parental SEPARADO**
para publicidad dirigida y para compartir datos del menor con terceros. Google
Play Families añade que **los anuncios deben venir sólo de SDK auto-certificados
para familias**.

⇒ **El entregable no es «servimos anuncios bien»: es la PRUEBA DE AUSENCIA de
publicidad dirigida sin consentimiento separado.** Es la misma forma que la
Receta 130 (plano de la voz): **el deber se cumple demostrando que algo NO
ocurrió.**

**Cómo se cablea:**

1. **`prebid/prebid-server`** (596 ★, **Apache-2.0**, 10.760 B · `9d130cc11efd`)
   **alojado por uno mismo** y configurado en **modo contextual puro**: sin
   identificadores de usuario, sin segmentos, sin *cookie matching*. **Es la
   única pieza permisiva del tier de plataforma y por eso es la base.**
2. **La analítica va sin cookies con `plausible/analytics`** (30.064 ★) —
   ⚠️ **AGPL-3.0: la cláusula de red alcanza al servicio, hay que alojarla del
   lado del cliente y decirlo en el SOW**— o con `matomo` (GPL-3.0) si hace falta
   extensibilidad por *plugins*.
3. **Cada petición de anuncio se registra con la bandera de modo y el estado de
   consentimiento**, y el registro es el artefacto probatorio.
4. **Se declara la cadena de SDK** y se comprueba la auto-certificación Families.

⚠️ **Y el riesgo que hay que escribir en la propuesta, no esconder: la supuesta
exención de la publicidad CONTEXTUAL bajo COPPA —el eje de esta receta— la
afirma un análisis secundario QUE LA MARCA COMO INFERENCIA PROPIA.** **Es el
detalle que más dinero mueve de la pata NA y el peor sostenido del pass.** 🔴 **Se
entrega con verificación legal local; no se afirma.** 🔵 **La `GAME Act of 2026`
(S.4555, presentada el 2026-05-18, anuncios de apuestas deportivas a menores)
**sigue siendo sólo un proyecto**: no es base de nada.

### 🧩 Receta 143: **El conmutador Brasil / México, porque LATAM NO es un bloque** (LATAM) — una bandera de configuración en vez de dos *builds*

**La corrección que esta receta materializa:** esta KB trató LATAM como una
unidad en 42 passes. **En este plano se parte por la mitad, y por el PUNTO DE
CONTROL:**

| | **Brasil** | **México** |
|---|---|---|
| Instrumento | **Lei 15.211/2025 (ECA Digital)**, Decreto **12.880/2026** | **Decreto de entornos digitales seguros** |
| Estado | 🟢 **VIGENTE desde 2026-03-17** | 🟢 **Publicado en DOF 2026-10-14** |
| Caja de recompensa | 🔴 **PROHIBIDA** (art. 20) en juegos dirigidos a menores **o de probable acceso por ellos** | ⚪ no regulada |
| Perfilado para publicidad a menores | 🔴 **PROHIBIDO**, y también el **análisis emocional** y la **AR/XR/VR** con ese fin | ⚪ **NO regulado — y organizaciones civiles lo señalaron expresamente** |
| Verificación de edad | sí | 🟢 **sí, es el eje del decreto** |
| Fiscaliza | **ANPD** (orientaciones preliminares 2026-03-20; 2ª etapa agosto 2026) | — |

**Cómo se cablea, y es UNA bandera, no dos juegos:**

1. **`region_profile = BR | MX`**, resuelto por jurisdicción de la cuenta.
2. **En `BR`: la caja se APAGA** —y el patrón que el propio gobierno brasileño
   avaló es clave para el *pitch*: **«la restricción recae sobre el RECURSO, no
   sobre el juego, que puede existir en versión sin cajas»** ⇒ **no hay que
   retirar el título, hay que poder desactivar la mecánica por región.** Eso es
   exactamente la capacidad que construye la Receta 139.
3. **En `BR`: el perfilado publicitario de menores se apaga**, y con él el
   análisis emocional y cualquier pieza AR/XR/VR con fin publicitario.
   **`prebid-server` en modo contextual (Receta 142) ya sirve para esto: la misma
   configuración cubre COPPA y el ECA Digital.** 🥇 **Es la sinergia del pass.**
4. **En `MX`: se monta la puerta de edad y la clasificación**, y **el perfilado
   queda LEGALMENTE PERMITIDO hoy** — ⚠️ **pero la reforma de la LFPDPPP que lo
   prohibiría la aprobó el Senado el 2026-10-20 y pasó a Diputados. Se construye
   la bandera `MX` CON el apagado ya cableado y desactivado**, para que la
   entrada en vigor sea un cambio de configuración y no un proyecto.

🟢 **Ventaja de Globant, concreta:** **LATAM es la región donde este plano ya es
DERECHO VIGENTE y no previsión** —Brasil lleva **267 días** de ley en vigor
mientras el DFA europeo no tiene texto aprobado—, y es **el deber más duro de
los cuatro**, porque los otros tres obligan a *informar* o a *pedir permiso* y
Brasil **prohíbe la mecánica**. **Un estudio que monetiza en Brasil necesita el
conmutador HOY, y el mismo artefacto sirve después para COPPA en NA, para el
deber coreano en APAC y para el DFA en EMEA. Se construye una vez por el mercado
más obligado y se reutiliza en los otros tres.** 🔵 **Es el mismo argumento que
cerró el cycle 42, y es la segunda vez consecutiva que LATAM es la puerta de
entrada en vez de la última parada.**

### 🧭 Lo que **NO** hay que proponer en este plano (medido en el cycle 43)

1. ⛔ **NO proponer [`pipeboard-co/meta-ads-mcp`](https://github.com/pipeboard-co/meta-ads-mcp)
   (1.406 ★) para un servicio gestionado.** Es **BUSL-1.1** —insignia
   `NOASSERTION`— y su *Additional Use Grant* excluye expresamente «offering the
   Licensed Work to third parties on a hosted or embedded basis which competes
   with the Licensor's commercial offerings», que es **literalmente** lo que hace
   una consultoría que lo despliega para un cliente. **Apache-2.0 sólo a partir
   del 2029-01-01.**
2. ⛔ **NO implementar contra `openrtb`, el TCF ni el GPP como si fueran código
   permisivo.** Los tres llevan **CC-BY-3.0 declarada sólo en prosa del README**
   —licencia de CONTENIDO, **sin concesión de patente**— y una cláusula por la
   que **la IPR Policy del IAB Tech Lab PREVALECE** sobre ella para miembros.
   **Se implementa contra `iabtcf-es` (Apache-2.0).**
3. ⚠️ **NO entregar un `NOTICE` que contenga `kiprotect/klaro` sin fijar el
   commit.** Su BSD-3-Clause delega los titulares a `git shortlog -nse`:
   «various authors» **no es un aviso de copyright**. Y lleva **20 meses sin
   push**.
4. ⚠️ **NO meter [`irinabuht12-oss/google-ads-meta-ads-mcp`](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp)
   (9.040 ★) en un entregable sin diligencia de procedencia:** creado el
   2026-04-06 y su MIT es **la más corta del censo (1.056 B) porque la línea de
   copyright dice `(c) 2026` SIN TITULAR**.
5. ⛔ **NO prometer «una configuración LATAM».** Brasil prohíbe el perfilado y la
   caja; México los deja fuera a propósito. **Son dos perfiles.**
6. ⛔ **NO citar el DFA como obligación vigente.** Es propuesta del 2026-11-11;
   artículos y el 6 % salen de comentarios de despachos y **parte de la prensa
   trabajaba sobre un borrador filtrado. El texto no está leído.**
7. ⛔ **NO presupuestar Prebid como «instalación».** Ratio forks/estrellas
   **1,50-2,40**: su modelo exige que cada red aporte su adaptador **como PR
   aguas arriba**. **Es riesgo de calendario, y se presupuesta como trabajo de
   comunidad.**

## 🆕 Recetas del pass cycle 44 (2026-12-09) — el plano de la cuenta robada

**Las cinco comparten el componente de la Receta 144.** Todas las piezas tienen
licencia **leída en bytes** el 2026-12-09 con la receta
`col = sha256(tr -d '[:space:]')` — ver `agents/top.md` → cycle 44.
⚠️ **Regla transversal a las cinco: NO alojar el backend de
[`teamhanko/hanko`](https://github.com/teamhanko/hanko).** Su widget es MIT pero
**el servidor que valida la aserción es AGPL-3.0** con §13 de interacción en red.
Donde haga falta un servidor de passkeys, las cinco recetas usan
[`keycloak/keycloak`](https://github.com/keycloak/keycloak) (**Apache-2.0**,
38.296 ★) o una librería permisiva empotrada.

### 🧩 Receta 144: **El expediente de la cuenta comprometida, permisivo de punta a punta** (Global) — el componente que las otras cuatro reutilizan

**Problema.** Cuando a un jugador le vacían el inventario hay que poder
responder cuatro preguntas con pruebas, y los relojes regulatorios empiezan a
correr entre **1 hora y 3 días hábiles** según la región: *¿cuándo entró?*,
*¿con qué factor?*, *¿la credencial ya estaba filtrada?*, *¿quién autorizó el
reinicio?*

**Montaje, todo permisivo:**

1. **Puerta de autenticación** — [`keycloak/keycloak`](https://github.com/keycloak/keycloak)
   (**Apache-2.0**, 38.296 ★) con WebAuthn nativo, **o**
   [`authelia/authelia`](https://github.com/authelia/authelia) (**Apache-2.0**,
   11.338 B / 1.578 pal., 29.871 ★) si el juego ya está construido y no se
   quiere tocar: Authelia se pone **delante**.
2. **Librería de passkeys en el lenguaje del backend** —
   [`go-webauthn/webauthn`](https://github.com/go-webauthn/webauthn) (**BSD-3**,
   1.501 B) en Go · [`MasterKale/SimpleWebAuthn`](https://github.com/MasterKale/SimpleWebAuthn)
   (**MIT**, 1.071 B) en TS · [`webauthn4j/webauthn4j`](https://github.com/webauthn4j/webauthn4j)
   (**Apache-2.0**, 11.358 B) en Java · [`duo-labs/py_webauthn`](https://github.com/duo-labs/py_webauthn)
   (**BSD-3**, 1.506 B) en Python.
3. **Comprobación de credencial filtrada EN LOCAL** —
   [`HaveIBeenPwned/PwnedPasswordsDownloader`](https://github.com/HaveIBeenPwned/PwnedPasswordsDownloader)
   (**BSD-3**, 1.522 B). **Se baja el corpus y se consulta dentro del
   perímetro**: nunca sale la credencial del jugador hacia un tercero. Es la
   pieza que convierte un control de seguridad en un control **de privacidad**.
4. **Resistencia al relleno** — [`crowdsecurity/crowdsec`](https://github.com/crowdsecurity/crowdsec)
   (**MIT**, 1.070 B) para la decisión, con
   [`owasp-modsecurity/ModSecurity`](https://github.com/owasp-modsecurity/ModSecurity)
   + [`coreruleset/coreruleset`](https://github.com/coreruleset/coreruleset)
   (**Apache-2.0** los dos) en el borde HTTP. ⚠️ **La rama por defecto de
   ModSecurity es `v3/master`, no `main`: fija la referencia en el `Dockerfile`
   o la reconstrucción te cambia de versión mayor.**
5. **Encarecer el intento sin terceros** — [`TecharoHQ/anubis`](https://github.com/TecharoHQ/anubis)
   (**MIT**, 1.067 B, 24.712 ★) o [`altcha-org/altcha`](https://github.com/altcha-org/altcha)
   (**MIT**, 1.095 B) delante del formulario de acceso y **del de recuperación**.
6. **Custodia de la clave de firma de sesión** —
   [`openbao/openbao`](https://github.com/openbao/openbao) (**MPL-2.0**,
   15.958 B). MPL es copyleft **por fichero**: integrable sin contaminar el
   juego si no se modifican sus fuentes.

**Entregable.** Un expediente por incidente con: sello de tiempo de detección
(**el que arranca los relojes**), factor usado en cada sesión, veredicto de
credencial filtrada, decisiones de CrowdSec aplicadas, **y la pista de auditoría
de cualquier reinicio de factor con quién lo autorizó**. ⚠️ **Ese último campo
hay que construirlo: ninguna de las ocho plataformas del tier lo trae** (ver
`verticals/solutions.md` → cycle 44).

### 🧩 Receta 145: **El MFA universal del 500.12, y la parte que la gente olvida es «cualquier individuo»** (North America) — el deber ya venció

**Disparador.** **NY DFS 23 NYCRR 500.12** exige MFA para **cualquier individuo
que acceda a cualquier sistema de información** de la entidad cubierta,
**vigente desde el 1-nov-2025** — es decir, **el plazo ya pasó**. Y **PCI DSS
v4.0.1** tiene sus requisitos futuros **obligatorios desde el 31-mar-2025**
(8.4.2 MFA a todo acceso al entorno de datos de tarjeta; 6.4.3 scripts de
página de pago).

**Por qué es una receta y no una casilla.** El error de alcance que se repite:
se despliega MFA **para el jugador** y se deja fuera **al operador de soporte, al
administrador de la herramienta de live-ops y al becario de QA con acceso a la
consola de cuentas** — que es exactamente «cualquier individuo». La norma
**no distingue por tipo de usuario, ubicación ni tipo de información**.

**Montaje.** La Receta 144, más: inventario de *toda* ruta de acceso humana
(consola de administración, panel de soporte, túnel de base de datos, SSH de
producción), cada una detrás de Keycloak o Authelia; **y descartar SMS y push
como factor primario**, que la guía del propio NYDFS (jul-2025) señala como más
débiles. **Para el interno, llave de hardware; para el jugador, passkey.**

**Entregable.** Matriz «ruta de acceso × individuo × factor», con la excepción
por umbral documentada si la entidad la invoca (existe exención limitada por
plantilla/ingresos/activos). ⚠️ **El NYDFS publicó FAQs de MFA (18-23) el
10-dic-2025 y las REVISÓ en feb-2026: el texto de esas FAQs NO está leído en
este pass** (`2044-G4`). **Verificar antes de firmar.**

### 🧩 Receta 146: **La cascada de 24/72 horas de NIS2, y lo que hay que tener ANTES de la hora 0** (EMEA)

**Disparador.** **NIS2** exige una cascada de tres etapas: **aviso temprano a
las 24 h → notificación a las 72 h → informe final a ~1 mes**, más las **72 h**
del GDPR a la autoridad de protección de datos. **Dos relojes, dos
destinatarios, un mismo suceso.**

**La trampa de calendario.** El aviso de 24 h no pide el alcance confirmado: pide
**que avises**. Lo que mata el plazo no es la investigación, es **no tener el
sello de tiempo de detección ni a quién llamar**. **Se prepara antes, no
durante.**

**Montaje.** La Receta 144, más: un **campo de «primera detección» inmutable**
(escrito por CrowdSec/ModSecurity, no por una persona), una **plantilla de aviso
temprano pre-rellenada** con los datos que no cambian (entidad, sector,
contacto, sistemas), y un **árbol de decisión de doble destinatario** que
distinga incidente de seguridad de red (NIS2) de brecha de datos personales
(GDPR) — **la mayoría de robos de cuenta son los dos a la vez**.

**Entregable.** Carpeta de respuesta con los tres documentos de la cascada en
borrador y un ensayo cronometrado. 🔵 **El valor de venta no es el software: es
que el cliente haya hecho el ensayo antes del incidente.**

### 🧩 Receta 147: **El conmutador de reloj APAC, porque son TRES relojes distintos y el más corto es de 1 hora** (APAC)

**Disparador.** Un estudio que publica en China, India y Corea tiene **tres
obligaciones de notificación distintas sobre el mismo suceso**:

| Jurisdicción | Reloj | Desde |
|---|---|---|
| **China** (Medidas de la CAC) | **1 h** si es infraestructura crítica · **4 h** el resto de operadores de red desde «relativamente grave» | **1-nov-2025** |
| **India** (CERT-In) | **6 h** desde que se advierte | **27-jun-2022** |
| **Corea** (Ley de Redes art. 48-3) | **24 h** desde el conocimiento, a MSIT/KISA | vigente |

**Montaje.** La Receta 144, más **una bandera de configuración por
jurisdicción** —no tres *builds*— que fije: ventana de notificación, autoridad
destinataria, idioma del aviso y **retención de registros** (India exige **180
días en jurisdicción india**). El disparador es el mismo evento de detección; lo
que cambia es el temporizador y el destinatario.

**Entregable.** Un servicio de notificación con el reloj como dato de
configuración y un registro de envíos. ⚠️ **Dos cosas NO están verificadas y van
en el documento como supuestos: el umbral exacto que mete a un operador de juego
en las 4 h chinas** (las fuentes traducen «relativamente grave» de formas
distintas) **y si el destinatario coreano es MSIT, KISA o ambos**. 🔵 **Corea
tiene precedente de ejecución: la brecha de KT en 2025 se reportó tres días
después de detectarla y la prensa lo citó como incumplimiento del plazo de 24 h.**

### 🧩 Receta 148: **La reautenticación en el COBRO, que es el único deber del mundo puesto donde el valor sale** (LATAM / Brasil)

**Disparador.** **Portaria SPA/MF 722/2024** (publicada **3-may-2024**) exige
**reautenticación multifactor y biométrica** del apostador **a intervalos
definidos**, **tras inactividad prolongada**, **al cambiar datos de registro** y
**en el cobro por encima de umbrales de riesgo**. Más **ANPD Res. 15/2024: 3
días hábiles** para notificar. Y los **sistemas y centros de datos deben estar
en Brasil**, con certificación por **laboratorio acreditado por la SPA**.

**Por qué es la receta más valiosa del pass.** Es el **único** instrumento
medido que pone el deber **en el momento en que el valor sale de la cuenta** —
no en el acceso, no en el después. **Para cualquier juego con economía real, ese
es el punto donde la pérdida se consuma.**

**Montaje.** La Receta 144, más: un **punto de control de reautenticación en el
cobro y en el cambio de datos de registro**, con el umbral **en configuración**
(no en código, porque lo fija el perfil de riesgo); **temporizador de inactividad**
que fuerce reautenticación; y despliegue **dentro de Brasil** para la residencia
de datos. La biometría obliga a un proveedor externo: **no hay pieza abierta de
verificación biométrica en el censo de este plano, y se presupuesta como
licencia de tercero.**

**Entregable.** El punto de control, el registro de reautenticaciones por evento
de cobro y el expediente para el laboratorio acreditado.
⚠️ **El texto exacto de los intervalos y umbrales sale de resúmenes de
despachos: el Anexo IV de la Portaria NO está leído (`2044-G1`). Es la
afirmación más valiosa de este pass y la menos verificada — se entrega como
supuesto declarado, y se verifica en el Diário Oficial antes de firmar.**
⛔ **Y NO prometer «una configuración LATAM»: México va por otro camino** (nueva
LFPDPPP desde el 21-mar-2025, **INAI suprimido**, y **el deber de notificar
brechas sin confirmar**). **Son dos perfiles, no un bloque.**

### 🧭 Lo que **NO** hay que proponer en este plano (medido en el cycle 44)

1. ⛔ **NO alojar el backend de [`teamhanko/hanko`](https://github.com/teamhanko/hanko)
   (9.092 ★) creyendo que es MIT.** Medido fichero por fichero: `frontend/elements`
   y `frontend/frontend-sdk` son **MIT** (1.067 B cada uno, `raw` idénticos) y
   **todo lo demás, el backend incluido, es AGPL-3.0** (34.523 B). **El widget que
   empotras es permisivo; el servidor que valida la firma activa copyleft de red.**
   La licencia no-copyleft existe **«a petición»**, es decir, de precio no publicado.
2. ⛔ **NO usar `authentik/enterprise/` ni el `ee/` de SuperTokens en un
   entregable.** Los dos ficheros, leídos (**2.803 B** y **2.240 B**), abren con la
   misma frase palabra por palabra: *«may only be used in production, if you …
   have agreed to … the Subscription Terms of Service»*. **Es una puerta de pago
   que la insignia del repositorio NO muestra** (las dos dan `NOASSERTION`).
3. ⚠️ **NO declarar la licencia de [`Yubico/java-webauthn-server`](https://github.com/Yubico/java-webauthn-server)
   desde una insignia.** Su `COPYING` (2.795 B) contiene **DOS avisos BSD de dos
   titulares**: Yubico con **2 condiciones** y Google con **3**, incluida la
   cláusula de no-respaldo que nombra a Google. Hay **permisivas** usables en
   cuatro lenguajes: úsalas y ahórrate el dictamen.
4. ⚠️ **NO empotrar [`fail2ban/fail2ban`](https://github.com/fail2ban/fail2ban)
   (19.211 ★) sin leer su `COPYING`.** Son **19.296 B** con un preámbulo de 148 B
   que carve-outea por fichero, cuerpo **GPL-2.0** y **un bloque MIT de un
   tercero en la línea 349**. Además **banea por LOG, no por sesión**: no es un
   control de robo de cuenta, es un control de fuerza bruta.
5. 🟡 **NO presupuestar [`mCaptcha/mCaptcha`](https://github.com/mCaptcha/mCaptcha)
   como alternativa viva:** **AGPL-3.0** y **14 meses sin push** (último
   2025-10-07, medido el 2026-12-09). Para la misma función hay **dos MIT vivas**
   (`anubis`, `altcha`).
6. 🟡 **NO dar [`googleforgames/open-match`](https://github.com/googleforgames/open-match)
   por mantenido:** Apache-2.0 y no archivado, pero **5 meses sin push**
   (2026-07-12, medido el 2026-12-09). Igual
   [`ory/kratos`](https://github.com/ory/kratos): **4 meses** (2026-07-29).
7. ⛔ **NO prometer una herramienta abierta de recuperación asistida de cuenta.**
   Medido: `account recovery` da **1.712** repos y **ninguno es un producto** —
   son monederos cripto, prototipos autodeclarados y **estudios de caso
   ficticios**. **Las ocho plataformas del tier ofrecen reinicio por correo y
   códigos de respaldo, que es justo lo que la ingeniería social ataca.** Si el
   cliente lo pide, **es trabajo a medida y se presupuesta como tal.**
8. ⛔ **NO vender «passkeys y ya está».** La pérdida medida de este plano **no
   pasó por la autenticación**: en PSN se consiguió **persuadiendo al soporte**
   de reiniciar las protecciones. **El passkey aguantó.** Un proyecto que
   despliegue passkeys y deje la mesa de recuperación como estaba **no mueve el
   riesgo, lo desplaza**.
9. ⚠️ **NO citar como vigente el deber mexicano de notificar brechas** ni **el
   texto exacto del Anexo IV de la Portaria 722** (`2044-G1`, `2044-G2`), ni las
   cifras de volumen de relleno de credenciales contra gaming: la mejor
   secundaria mezcla **9 incidentes del ITRC en el 1S-2026** con un **«casi
   10.000 millones de intentos» de Akamai que cubre jul-2018–jun-2020**.

## 🆕 Recetas del pass cycle 45 (2026-12-10) — el plano del reloj de la sesión

> **Numeración:** estas cuatro continúan la serie llana (`Receta 149`-`152`); el
> máximo llano previo medido en este fichero era **148**. No tocan la serie
> prefijada `Receta P87`-`P95`.

### 🆕 Receta 149: **El contador agregado por proveedor que exige Vietnam, montado sobre Nakama** (APAC / Vietnam — Decreto 147/2024/ND-CP)

**El deber, literal:** **60 min por juego y día** y **180 min/día agregados
entre TODOS los juegos del mismo proveedor**. **Ese «agregado entre títulos» es
lo que ningún cliente puede llevar** y lo que convierte el reloj en servicio.

**Cómo se arma, pieza por pieza y verificada:**

1. **Estado y cuenta:** [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama)
   (**Apache-2.0**, 13.847 ★, push 2026-12-04). El contador va en el
   *storage engine* por usuario, **no en el cliente del juego**: una colección
   `playclock` con un documento por `(usuario, día legal)` y un campo por
   `title_id`. Nakama ya trae cuenta, sesión y *authoritative multiplayer*, así
   que el mismo `user_id` vale para los N títulos del proveedor — **que es
   exactamente la unidad que el Decreto obliga.**
2. **El tope por título y el tope agregado:** dos umbrales en el mismo RPC de
   Nakama (TypeScript/Go/Lua): `min(60, 180 − Σ otros títulos)`. **El segundo
   argumento es el que no existe en ningún repo abierto.**
3. **El corte:** [`colyseus/colyseus`](https://github.com/colyseus/colyseus)
   (**MIT**, 7.638 ★) si la sala es Node, o la propia *match handler*
   autoritativa de Nakama: el servidor **expulsa**, no «avisa». El plugin
   [`Ajneb97/PlayerTimeLimit`](https://github.com/Ajneb97/PlayerTimeLimit)
   (**MIT**, 1.064 B de licencia) sirve de **referencia de implementación del
   corte** —tiene diario/semanal/por mundo y MySQL para sincronizar entre
   servidores de una red— pero es de Minecraft: **cópiale el diseño, no el
   código.**
4. **La prueba de que se cortó:**
   [`open-telemetry/opentelemetry-collector`](https://github.com/open-telemetry/opentelemetry-collector)
   (**Apache-2.0**, 7.855 ★) con un *span* por corte y por umbral alcanzado.
5. 🔴 **El día legal:** el tope es diario, así que hay que fijar **qué es
   medianoche** y en qué zona. **No lo resuelve ninguna pieza: es código
   propio.**

⚠️ **No ejecuté esto.** Es una receta de composición sobre piezas verificadas
hoy, no un despliegue medido (`2045-G6`).

### 🆕 Receta 150: **La herramienta del tutor que exige el ECA Digital, con prueba de que venía activada** (LATAM / Brasil — Lei 15.211/2025 + Decreto 12.880/2026)

**El deber es distinto en especie al de Vietnam:** Brasil **no fija horas**;
obliga a **poner la herramienta en manos del tutor**, **vinculada** a la cuenta
del menor y **por defecto en el nivel más protector**, con verificación de edad
por un medio **distinto de la autodeclaración**. Vigente desde **17-03-2026**;
sanciones de hasta **R$ 50 M**.

1. **Vínculo tutor↔menor:** [`keycloak/keycloak`](https://github.com/keycloak/keycloak)
   (**Apache-2.0**, 38.312 ★). Modela al tutor como *usuario* y al menor como
   cuenta con atributo `guardian_id`; el consentimiento del tutor es un *claim*
   firmado, no una casilla.
2. **La consola del tutor:** una UI propia sobre los *storage objects* de
   Nakama (Receta 149). 🔴 **No hay zona de aterrizaje abierta de videojuego que
   la traiga**; las que la traen —`adambie/screenguard` (**AGPL-3.0**),
   `childscreentime/cst` (**sin licencia**)— **no son integrables** (`2045-R4`,
   `2045-R5`).
3. 🥇 **La prueba del *default*, que es lo que se sanciona:** el patrón ya
   existe en esta KB —**Receta 133**, el *default-off* del Art. 21 con prueba de
   que estaba apagado— y aquí se reutiliza **invertido**: hay que poder
   demostrar que el ajuste estaba **ACTIVADO** antes de que el tutor lo tocara.
   Registro inmutable del **estado inicial** + `opentelemetry-collector`.
   **Emitir el *default* sin registrarlo es cumplir sin poder probarlo.**
4. **Recomendación personalizada desactivable** (Art. 17 §4 V): bandera por
   cuenta leída **en el servidor**, nunca en cliente.

### 🆕 Receta 151: **El eslabón 4, que no existe: la tabla de umbrales por jurisdicción como artefacto versionado**

🔴 **Censo:** `"time limit" game minors in:name,description` → **1 repo** en
GitHub. **No hay ni una tabla abierta de umbrales de tiempo de juego por país.**
Es la nominación de producto del pass, y es la gemela exacta de la que el cycle
44 dejó sin pagar (el generador de avisos con el reloj por jurisdicción de
1 h / 4 h / 6 h / 24 h / 72 h / 3 días hábiles).

**Qué es, concretamente:** un paquete versionado —YAML o JSON— con una entrada
por jurisdicción y, por entrada: tope diario, tope agregado y su **unidad de
agregación** (por título / por proveedor / por dispositivo), ventana horaria,
franja de edad, zona horaria legal, sujeto obligado, instrumento y fecha de
vigencia. Las filas que este pass deja medidas y listas para sembrarlo:

| Jurisdicción | Tope | Unidad de agregación | Ventana | Sujeto obligado | Instrumento |
|---|---|---|---|---|---|
| China | 3 h/semana | por plataforma, nombre real | vie/sáb/dom y festivos **20:00-21:00** | operador | NPPA 2021 |
| Vietnam | **60 min/día** y **180 min/día** | **por juego** y **por proveedor** | sin ventana | proveedor del juego | Decreto 147/2024/ND-CP |
| Brasil | **sin tope** — herramienta obligatoria | cuenta del tutor | sin ventana | plataforma | Lei 15.211/2025 + Decreto 12.880/2026 |
| UE | **sin tope** — derecho a desactivar la función | por servicio | sin ventana | comerciante | **propuesta** DFA COM(2026) 1100 final + EU KIDS Act |
| EE. UU. (federal) | **ninguno** | — | — | **nadie** | — (proyecto de ley de temporizador parental) |
| Corea del Sur | **derogado** | — | — | — | *«ley Cenicienta»* 2011, **abolida** |

⚠️ **Dos filas son volátiles y se marcan como tales:** la de la **UE** es una
**propuesta de noviembre de 2026**, no derecho vigente; y Vietnam tiene un
**borrador de septiembre de 2026** que bajaría a 60 min/día totales para menores
de 16. 📌 **Por eso el artefacto necesita campo de vigencia y versión: la mitad
de sus filas cambiará en 2027.**

### 🆕 Receta 152: **El puente plataforma-de-juego ↔ control-parental-de-dispositivo, y por qué hay que construirlo en vez de integrarlo**

**El hallazgo de `verticals/solutions.md` de este pass dicho como receta:** el
software que **corta de verdad** (control parental de dispositivo) y el que
**sabe qué partida es** (plataforma de juego) son dos industrias distintas.

- **Lado juego:** `heroiclabs/nakama` (Apache-2.0) o `colyseus/colyseus` (MIT)
  → sabe `user_id`, `title_id`, sesión viva. **Puede expulsar.**
- **Lado dispositivo:** `jsconu/OpenScreenTime` (**MIT**, 1.084 B) en Android y
  `namba06530/OpenParental` (**MIT**, 1.064 B) en Ubuntu → saben **tiempo de
  pantalla total del menor**, que es lo que al tutor le importa.
- 🔴 **El que los uniría ya existe y no se puede usar:**
  `adambie/screenguard` (27 ★) es el único con servidor central + API REST + UI
  + agente que bloquea la sesión — **y es AGPL-3.0, con un README que dice
  `GPL-3.0`**. ⇒ ***Servirlo por red activa el §13 y obliga a publicar el
  código del servicio.*** **Leer el README y creerlo es el error de 34.523
  bytes de este pass.**

📌 **Decisión de arquitectura, en una línea:** **pon el contador en Nakama
(permisivo, agnóstico de motor, ya tiene la cuenta) y deja el dispositivo
fuera del perímetro de licencia**; si hace falta corte a nivel de sistema
operativo, **re-implementa** el agente —el diseño de `screenguard` es público y
leerlo es legal— en vez de empotrarlo.

### ⚠️ Lo que NO se puede citar de estas cuatro recetas

1. **No hay texto regulatorio primario leído en este pass.** Los hosts
   `commission.europa.eu`, `filings.xbrl.org` y `www.igiairhub.com` **no
   resuelven DNS** en este entorno (`2045-G1`). **Vigesimonovena pasada sin
   primaria.**
2. **El Decreto 147/2024 y la Lei 15.211/2025 se citan por secundarias**
   (despachos y prensa especializada), y las secundarias **discrepan** en el
   umbral de edad del consentimiento de descarga en Brasil (**<16** según una,
   «sin corte explícito» según otra) y en las fechas de plena exigibilidad
   (**17-03-2026** fin del período de gracia vs. **enero de 2027** plena
   aplicación). **Van las dos lecturas** (`2045-G2`).
3. **No ejecuté nada:** ni desplegué Nakama, ni corrí un corte, ni probé un
   contador agregado (`2045-G6`).
4. ⚠️ **No usar el índice de madurez 45/100 del informe UNLV/KPMG como cifra de
   videojuego:** es un benchmark de **gambling** (83 empresas de apuestas y 113
   reguladores, parte de reguladores compilada por **Vixio**). Esta KB ya lo
   marcaba; este pass confirma la causa.

## 🆕 Recetas del pass cycle 46 (2026-12-10) — el plano de la llave

> **Numeración:** estas siete continúan la serie llana (`Receta 153`-`159`); el
> máximo llano previo medido en este fichero era **152**. No tocan la serie
> prefijada `Receta P87`-`P95`.

### 🆕 Receta 153: **El emisor de claves propio del cliente, sobre `keygen-api`, con la salida a Apache-2.0 escrita en el contrato** (Global) — la única receta del plano que cubre el canje único y la revocación con software existente

**El problema:** un estudio que vende claves necesita acuñar lotes, asignarlos
por canal, canjear **una sola vez** y **revocar** el fraudulento. Los eslabones
4 y 5 no tienen oferta abierta permisiva (ver `repos/foundations.md` de este
pass): `voucher code redemption single use` = **1 repo, 0 ★**.

**Cómo se arma, con la licencia leída en bytes:**

1. **El núcleo:** [`keygen-sh/keygen-api`](https://github.com/keygen-sh/keygen-api)
   (**FCL-1.0-ALv2**, 4.217 B leídos, 1.654 ★, push 2026-12-09). Cubre los
   eslabones **1-5**: política de licencia, lotes, activaciones por máquina,
   caducidad y **revocación**.
2. **La habilitación jurídica, textual:** los fines permitidos **incluyen
   expresamente** *«for your internal use and access»*. ⇒ **El cliente lo
   despliega para SU propio licenciamiento. Eso es uso interno y está
   permitido.**
3. **La cláusula que hay que poner en el SOW, y es el valor que aporta
   Globant:** *«We hereby irrevocably grant you an additional license … under
   the Apache License, Version 2.0, that is effective on the **second
   anniversary** of the date we make the Software available.»* ⇒ **Fija en el
   contrato la versión desplegada y su fecha: a los 24 meses esa versión es
   Apache-2.0 irrevocable y el cliente queda libre de términos.** Es una
   cláusula de salida real, no una promesa.
4. **El cobro, si hace falta:** [`polarsource/polar`](https://github.com/polarsource/polar)
   (**Apache-2.0**, 10.764 B, 10.554 ★) delante, como *merchant of record*.
5. **La procedencia del lote:** [`in-toto/in-toto`](https://github.com/in-toto/in-toto)
   (**Apache-2.0 por referencia**, 560 B, 1.064 ★) para atestar quién generó el
   lote y con qué política.

🔴 **Cuándo NO usar esta receta:** si Globant va a **operar** la plataforma para
varios clientes. Eso es *Competing Use* (*«funcionalidad igual o
sustancialmente similar»*) ⇒ **`Receta 154`.**

### 🆕 Receta 154: **La plataforma de claves multi-cliente que sí se puede operar: `polar` + los dos eslabones escritos a mano** (Global)

**El problema:** la misma función que la 153, pero con Globant como operador.
`keygen-api` queda excluido por términos y **ninguna zona permisiva trae el
canje único ni la revocación.**

**Cómo se arma:**

1. **Base:** [`polarsource/polar`](https://github.com/polarsource/polar)
   (**Apache-2.0**, 10.554 ★, push 2026-12-10) — ya emite claves de licencia,
   lleva cliente, pedido y cobro.
2. **Eslabón 4 — canje único.** Hay que escribirlo: una tabla
   `key(id, batch_id, state, redeemed_at, redeemed_by)` con **`state` bajo
   restricción única por `key_id` y transición `issued → redeemed` en una sola
   transacción `SELECT … FOR UPDATE`**. 📌 **Es diez líneas de SQL y es el
   eslabón que no existe en abierto: el repo único del mundo que lo hace tiene
   0 ★.** No lo busques: escríbelo.
3. **Eslabón 5 — revocación disparada por contracargo.**
   [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch)
   (**Apache-2.0**, 11.358 B, 46.421 ★) orquesta la disputa y emite el evento;
   el enlace `dispute.opened → key.revoke(batch, key_id)` **hay que
   escribirlo**, porque `hyperswitch` no sabe qué es una clave de juego.
   Alternativa de facturación: [`killbill/killbill`](https://github.com/killbill/killbill)
   (**Apache-2.0**, 11.357 B, 5.886 ★).
4. **Comercio, si el cliente ya tiene uno:**
   [`saleor/saleor`](https://github.com/saleor/saleor) (**BSD-3-Clause**,
   23.650 ★) es el único de los tres grandes **permisivo sin reservas**;
   [`medusajs/medusa`](https://github.com/medusajs/medusa) es **MIT con reserva
   *Enterprise*** y [`vendurehq/vendure`](https://github.com/vendurehq/vendure)
   es **GPLv3 o licencia comercial**. ⚠️ **La insignia de GitHub dice
   `NOASSERTION` en los dos últimos: leer bytes antes de elegir.**
5. **Atestación:** [`sigstore/cosign`](https://github.com/sigstore/cosign)
   (**Apache-2.0**, 11.357 B, 6.515 ★) firma el lote; `in-toto` encadena la
   custodia.

### 🆕 Receta 155: **El libro mayor de claves quemadas como BIEN COMÚN 🥇🥇🥇 — el hueco de producto más limpio del pass** (Global)

**El hecho, y es un fallo de acción colectiva, no de tecnología.** El único
instrumento sectorial que se propuso jamás para el eslabón 5 —la herramienta de
bloqueo de claves que ofreció G2A, en la que un estudio subiría la lista de
claves que no quiere ver revendidas— **exigía 100 estudios adheridos y
consiguió menos de 20.** ⚠️ **Fuente: prensa especializada de 2016-2019; el
estado 2026 no está medido** (`2046-G5`). **La cifra que uso no es la pérdida:
es la adhesión, y ésa es verificable y es la que explica el hueco.**

**Qué construir, pieza por pieza:**

1. **El formato:** una lista firmada de **hashes** de clave (nunca la clave en
   claro), con `batch_id`, motivo (`chargeback` / `fraud` / `leak`), fecha y
   emisor. **Firmada con** [`sigstore/cosign`](https://github.com/sigstore/cosign)
   (**Apache-2.0**) ⇒ cualquiera verifica el origen sin confiar en el
   repositorio.
2. **La cadena de custodia:** [`in-toto/in-toto`](https://github.com/in-toto/in-toto)
   (**Apache-2.0 por referencia**) ata «quién acuñó el lote» → «quién lo
   asignó» → «quién lo quemó». **Los dos eslabones de procedencia son el único
   tier sobrado del plano: úsalos.**
3. **El disparador:** `hyperswitch` (**Apache-2.0**) publica
   `dispute.opened`; un consumidor añade el hash a la lista.
4. **El consumo:** cada tienda o lanzador consulta la lista antes de activar.
   [`LANCommander/LANCommander`](https://github.com/LANCommander/LANCommander)
   (**MIT**, 507 ★) es el candidato natural de integración **si su esquema
   maneja claves, que es justo lo que no verifiqué** (`2046-G4`).
5. **El gobierno, que es la parte difícil y hay que decirlo:** el valor crece
   con los adherentes y **el intento anterior murió en 20 de 100.** ⇒ **No lo
   propongas como plataforma de Globant: propónlo como especificación abierta +
   implementación de referencia MIT, donde el primer cliente no pierde nada por
   ser el primero.** 📌 **Es la única forma en que un bien común con ese
   historial arranca.**

### 🆕 Receta 156: **El expediente de no-reventa y de prueba de asignación para EMEA, tras la `Cass. 23-10-2024 n.º 23-13.738`** (EMEA)

**El deber, y por qué el entregable es un expediente y no software.** La Cour de
cassation francesa cerró el **23 de octubre de 2024** (n.º **23-13.738**) que
**sólo se aplica la Directiva 2001/29 al videojuego, el agotamiento no opera y
los juegos digitales no se pueden ceder ni revender, ni dentro de la UE**,
**sin plantear cuestión prejudicial.** La cadena doctrinal: `UsedSoft`
(C-128/11, 2012) creó el agotamiento **para programas**; `Nintendo v. PC Box`
(C-355/12, 2014) clasificó el juego como **obra compleja**; `Tom Kabinet`
(C-263/18, 2019) se negó a extenderlo. ⚠️ **Toda esta cadena es de grado
SECUNDARIO en este pass** (`2046-G1`).

**El artefacto, en cuatro piezas:**

1. **Mapa de cláusulas de la EULA** contra los tres actos del art. 3 y 4 de la
   2001/29, con el texto de cada cláusula y la cita de respaldo.
2. **Prueba de asignación por clave**: para cada clave emitida, a qué canal fue
   y con qué autorización. **Se genera de los eslabones 1-2 de la `Receta 153`
   o `154` — es un subproducto, no un desarrollo.**
3. **Registro de `in-toto`** del lote, para que la asignación sea verificable
   por un tercero.
4. ⚠️ **Advertencia que debe ir EN el expediente:** el **26 de febrero de
   2025** UFC-Que Choisir pidió a la **Comisión Europea** abrir procedimiento de
   infracción contra Francia. **La posición es firme en el foro francés y
   políticamente abierta en el europeo: el expediente tiene que poder
   re-emitirse si la clase de obra se discute en Bruselas.**

🔵 **Lo que SÍ se agota en la UE es la copia FÍSICA.** Si el cliente vende caja,
la receta cambia por completo.

### 🆕 Receta 157: **El registro de AUTORIZACIÓN de transferencia por lote, que es lo que Japón exige y nadie tiene** (APAC / Japón)

**El deber, con la corrección de prensa incorporada.** La reforma de **2018**
de la Ley de Prevención de la Competencia Desleal japonesa tipifica la reventa
de claves **NO AUTORIZADA por el desarrollador o editor** (penas citadas en
fuentes secundarias: hasta **5 M ¥** o **5 años**). ⚠️ **Los titulares de 2018
dijeron «prohibida la reventa» y las fuentes consultadas lo atribuyen a un
error de traducción.** 📌 **La diferencia decide el producto: el deber no es
IMPEDIR la transferencia, es poder PROBAR la autorización.**

**Cómo se arma — y es el artefacto que no existe en abierto en ninguna de las
doce industrias:**

1. **Un `authorization record` por lote**: `batch_id`, canal autorizado,
   territorio, ventana temporal, y la firma del titular de derechos.
2. **Firmado con** [`sigstore/cosign`](https://github.com/sigstore/cosign)
   (**Apache-2.0**) **y encadenado con** [`in-toto/in-toto`](https://github.com/in-toto/in-toto)
   (**Apache-2.0 por referencia**) ⇒ un revendedor puede demostrar
   autorización **sin** que el editor tenga que responder en línea.
3. **Emisión** desde `keygen-api` (uso interno, `Receta 153`) o desde `polar`
   (`Receta 154`).
4. 🔵 **Por qué vende:** convierte una exposición penal en un fichero firmado, y
   **el mismo artefacto sirve de prueba de asignación para el expediente de
   EMEA** (`Receta 156`). **Un entregable, dos regiones.**

⚠️ **La misma reforma alcanza los editores de partidas guardadas**, lo que la
conecta con el cycle 37.

### 🆕 Receta 158: **El expediente contractual brasileño, donde el juego ES un programa de ordenador por ley y aun así no hay agotamiento** (LATAM / Brasil)

**La situación jurídica, que es la inversa de la europea.** El **art. 9 de la
Lei 9.609/98** establece que el uso de programa de ordenador en el país es
**objeto de contrato de licencia**; y la **Lei 14.852/2024** (marco legal de los
juegos) define el juego electrónico como **obra audiovisual interactiva
desarrollada como programa de ordenador, conforme la Lei 9.609/98**. ⇒
**Brasil le da al videojuego la clase que la UE le NEGÓ en `Tom Kabinet` — y no
tiene doctrina de agotamiento que heredar:** las fuentes consultadas señalan
que **el principio no está expresamente contemplado en la legislación
brasileña**. 🔴 **Y hay una palanca viva: un proyecto de iniciativa popular
propone introducir la exhaustión digital modificando la 9.609 y el CDC.**

**El entregable, por eso, es contractual y no técnico:**

1. **El contrato de licencia** como pieza central (art. 9), con la cláusula de
   transferencia explícita, **redactada sabiendo que no hay agotamiento legal
   que la supla ni que la derogue.**
2. **Mapa de riesgo del CDC** sobre las cláusulas de intransferibilidad: las
   fuentes recuerdan que **la cláusula que retira un derecho del CDC es nula
   (art. 51)**, lo que acota hasta dónde puede llegar la EULA.
3. **Prueba de asignación** reutilizada de la `Receta 157` — el mismo fichero
   firmado.
4. 🔵 **La recomendación de seguimiento, que es lo que un estudio paga:** **si
   la 9.609 se modifica, LATAM se vuelca sin que EMEA se mueva**, porque las dos
   regiones llegan al mismo resultado por mecanismos distintos
   (`Tendencia 43`). ⇒ **Poner la vigilancia legislativa brasileña en el
   expediente, no la europea.**

⚠️ **`2046-G6`: no hay jurisprudencia brasileña leída. Doctrina y proyecto de
ley, nada más.**

### 🆕 Receta 159: **El dossier de diseño para North America, donde la reventa NO ES OFERTABLE y el deber se construye en la EULA** (North America)

**La doctrina:** *Vernor v. Autodesk*, **621 F.3d 1102 (9.º Cir., 2010)** — el
licenciatario **no es dueño de la copia**, así que **no hay primera venta** que
agotar. **No hay estatuto federal sobre claves de juego.**

⇒ 🔴 **Lo primero de esta receta es lo que NO se puede vender: cualquier
servicio de reventa, recolocación o mercado secundario de llaves digitales. Si
el cliente lo pide porque «en Europa se hace», la respuesta correcta es que en
Europa TAMPOCO se hace para videojuegos** (`Tendencia 42`) **— y en EE. UU. ni
siquiera para software.**

**El dossier que SÍ se entrega:**

1. **Los tres factores de *Vernor*** aplicados cláusula por cláusula a la EULA
   del cliente (el acuerdo especifica una licencia; restringe la transferencia;
   impone restricciones notables de uso), documentando que la EULA los cumple.
2. **Prueba de asignación por clave** (subproducto de los eslabones 1-2).
3. **Política de revocación escrita**, con el disparador de contracargo de la
   `Receta 154` y el libro mayor de claves quemadas de la `Receta 155`.
4. 🔵 **El argumento comercial:** en North America el riesgo no es regulatorio,
   es de **afirmación** — lo que el estudio dice en su tienda sobre lo que el
   jugador «compra». **Ése es el entregable: coherencia entre la EULA, la
   página de tienda y el comportamiento del canje.**

## 🧭 Qué **no** proponer en este plano (medido en el pass cycle 46)

1. 🔴 **Un mercado secundario de llaves digitales, en NINGUNA de las cuatro
   regiones.** EMEA lo cerró por jurisprudencia (`23-13.738`), North America por
   doctrina de propiedad (*Vernor*), Japón lo tipificó cuando no está
   autorizado, y Brasil lo deja al contrato sin agotamiento que lo respalde.
   **Cuatro regiones, cuatro instrumentos, un solo resultado comercial.**
2. 🔴 **`keygen-api` como servicio gestionado multi-cliente.** Es *Competing
   Use* por el texto de su propia licencia. **Para uso interno del cliente, sí**
   (`Receta 153`).
3. 🔴 **`tabloy/keygate` (AGPL-3.0, 298 ★) o `MatthieuTinnes/SteamKeyVault`
   (AGPL-3.0, 2 ★) empotrados en un producto de cliente.** Son el tier vivo y
   son contagiosos.
4. ⚠️ **`DevLeoko/license-gate` (145 ★) sin leer sus bytes:** insignia
   `NOASSERTION`, licencia no medida en este pass.
5. ⚠️ **No prometer que `LANCommander` gestiona claves.** Su README no lo
   evidencia (`2046-G4`); es la verificación más barata que dejo pendiente.
6. 🔴 **No usar las cifras de pérdida del mercado gris (2016-2019) como dato de
   2026** (`2046-G5`). **Lo citable es la adhesión fallida: 20 de 100 estudios.**
7. 🔴 **No citar el número de `版号` chinos de 2026:** dos fuentes dan el mismo
   «séptimo lote» como **215 con 6 importados** y como **197 con 4**
   (`2046-G3`).

## 🆕 Recetas del pass cycle 47 (2026-12-11) — el plano de lo que el jugador no puede verificar

> **Numeración:** el máximo LLANO de ids de receta en este fichero antes de este
> pass era **159** (cycle 46). Escribo **160-166**, contiguas. **La siguiente
> libre es la 167.** ⚠️ Recuerda que hay ids de receta a nivel `##` **y** a nivel
> `###`: contando sólo `^### Receta` sale 59 y **colisionas**. No toco la serie
> prefijada `Receta P87`-`P95`.

### 🆕 Receta 160: **Recuperar un texto legal primario que el entorno no puede alcanzar, de forma VERIFICABLE y con DOS transportes** (Global)

**El problema.** 7 de 7 hosts legales que probé están rechazados en el CONNECT
del proxy (`law.go.kr`, `grac.or.kr`, `mcst.go.kr`, `gesetze-im-internet.de`,
`eur-lex.europa.eu`, `usk.de`, más el control), con `raw.githubusercontent.com` a
**200 / 5.847 B en el MISMO comando**. Llevamos 30 cycles declarándolo hueco.

**El montaje, tal cual lo corrí:**
1. **Censa espejos, no rutas.** `gh api search/repositories -f q='gesetze-im-internet'`
   → 50; `q='law.go.kr'` → 23. **Lo que buscas es la palabra «archive»/«Archiv»
   en la descripción, no un cliente de API.**
2. **Distingue ARCHIVO de CLIENTE, que es donde se decide todo.**
   `QuantLaw/gesetze-im-internet` *archiva la XML*; `finalchild/law-mcp`
   *llama al host*. **Un cliente de API no sirve de nada cuando el host es
   justamente el que no se alcanza** — y los 23 repos coreanos de `law.go.kr`
   son clientes, salvo el corpus de `lexifina`.
3. **Localiza el fichero sin la API de contenidos** (que está limitada a los
   repos de la sesión y devuelve 403): `git clone --depth 1 --branch data
   --filter=blob:none --sparse`, y luego `git ls-tree -r --name-only HEAD | grep`.
4. **Bájalo por los DOS transportes y compara bytes:** `git sparse-checkout set`
   y `curl` sobre `raw.githubusercontent.com`, después `cmp`. **Coincidencia =
   descarta corrupción en el camino.**
5. **Fija el resultado:** `sha256sum`, tamaño, commit, y los metadatos internos
   del publicador (`builddate`, `jurabk`, `ausfertigung-datum`).

**Resultado real:** `JuSchG`, 94.951 B, `sha256 ef60ad8d9466…`, commit `ce788fb`
del 2026-12-11, `builddate 20261009215511`, idéntico por los dos transportes.

⚠️ **Lo que esta receta NO prueba, y hay que decirlo al cliente:** que el espejo
bajara lo que dice. Prueba integridad **desde** el espejo. 🔴 **Y NO uses el
`git log` del clon superficial para fechar nada** (`2047-R6`).
**APLICABLE HOY a `financial` (DORA), `healthcare`, `energy` y `legal`.**

### 🆕 Receta 161: **Vigilancia legislativa EMEA por `diff` diario, con prueba de integridad y coste cero** (EMEA)

**Montaje:** `QuantLaw/gesetze-im-internet` (BSD-3) publica un *release* por día
y mantiene `data/log.md`. Clona la rama `data` con `--filter=blob:none --sparse`,
limita el *sparse* a los `data/items/<abbr>/` que importen al cliente (`juschg`,
`juschgdv`, y los que su vertical requiera), y corre a diario:
`git fetch --depth=2 && git diff HEAD@{1} HEAD -- data/items/juschg/`.
**Una línea cambiada es una alerta de reforma con el fichero oficial al lado.**

🔵 **El refinamiento que da el README y que evita el falso positivo que te
haría perder la confianza del cliente:** el propio proyecto advierte que una
versión nueva suele venir de una **corrección de errata** o de un cambio del
atributo **`builddate`**, no de un cambio de la ley. ⇒ **Filtra `builddate`
antes de alertar, y no concluyas cambio normativo sin leer el `diff`.**
Si hace falta montarlo propio: `daniel-j-h/bundesrecht-scraper` (MIT) es la
receta en una GitHub Action.

### 🆕 Receta 162: **El registro de declaración: el único eslabón de los siete que no tiene NADA abierto, y se construye en una semana** (Global)

**Por qué ahora.** El art. 33의2① coreano hace responsable al operador salvo
que **pruebe** ausencia de dolo o culpa, con la carga **invertida**. Probar eso
exige saber **qué número se publicó, en qué canal y cuándo** — y el censo da
`drop rate disclosure` = **1** repo en todo GitHub.

**El montaje concreto:**
- **El dato:** una tabla de probabilidades por *banner*/lote con `valid_from` y
  `valid_to`, versionada en git (el patrón de `lexifina`: un commit = un cambio
  con fecha de vigencia).
- **La firma:** `contentauth/c2pa-rs` (MIT+Apache) para sellar el artefacto
  publicado —la captura de la ficha, el JSON del *endpoint*, la creatividad del
  anuncio— con procedencia verificable.
- **El libro:** un *append-only log* con encadenado por hash. **No inventes
  formato:** el patrón de `sources/verification.json` que `enterprise` documentó
  en su `2049-R5` (URL + fecha + HTTP + sha256 **por fichero**) es suficiente y
  ya está probado en la flota.
- **La cobertura de los tres canales** del art. 33② (`마다`): el mismo origen
  alimenta juego, web y anuncio, y el log guarda **un asiento por canal**.
- **El lector:** `chrisryugj/korean-law-mcp` (MIT) al lado, para que el agente
  cite el artículo vigente contra el que se está comprobando.

🎯 **Entregable:** «para cualquier día del año pasado, qué probabilidad estaba
publicada y en qué canal, con firma». 🔴 **Nadie lo vende y la ley lo exige.**

### 🆕 Receta 163: **El expediente de reparación, que es el único de los seis factores legales que el proveedor puede mover DESPUÉS del incidente** (APAC)

El art. 33의2④ lista seis factores que el tribunal **debe** considerar al fijar
el multiplicador de hasta 3x. Cinco son historia (dolo, escala del daño,
beneficio obtenido, duración, multas ya impuestas). **El sexto es
«피해구제 노력의 정도», el grado de esfuerzo en reparar.**

**Montaje:** sobre el log de la Receta 162, un flujo que ante una divulgación
incorrecta detectada (a) congele la versión afectada, (b) calcule la población
de usuarios expuesta por intersección de ventana de vigencia y telemetría de
tiradas, (c) emita la compensación y (d) **deje el asiento firmado**. El
expediente resultante es la prueba del factor ④.6.

⚠️ **Dicho con honestidad jurídica:** es **mitigación del multiplicador**, no
defensa de fondo; la exoneración del ① exige probar ausencia de dolo **o
culpa**, que es otra cosa. **No lo vendas como escudo.** Y el MCST puede operar
un centro de denuncia y reparación (art. 33의2⑤): el expediente debe poder
exportarse hacia ese centro, no sólo hacia el cliente.

### 🆕 Receta 164: **Un solo origen del número para los TRES canales que exige `마다`** (APAC)

**El error que esta receta evita** es de arquitectura, no de derecho: tratar la
probabilidad como un campo de la ficha de tienda. El art. 33② la exige **en el
juego Y en la web Y en cada anuncio o material promocional**, y el reglamento
`art. 19의2①.1` añade **el total o el período** cuando el ítem es limitado.
⇒ **Tres superficies que se despliegan con cadencias distintas y por equipos
distintos, con un dato que tiene que ser el mismo.**

**Montaje:** la tabla de la Receta 162 como **única fuente**; generadores por
canal (cliente de juego, web, *creative* de marketing) que la consuman en
compilación; y una **prueba de coherencia en CI** que falle el *build* si
cualquiera de los tres difiere. `allemandi/gacha-engine` (MIT) sirve de modelo
tipado de tasas y *rate-ups* para alimentar la generación;
`sr229/gacha-prng` (MIT) sirve de **validador empírico**: mapea la distribución
real del RNG y la compara con la tabla declarada.

🥇 **Y ese último par es el producto de verdad: declarar un número y DEMOSTRAR
que el RNG lo cumple son dos cosas distintas, y el art. 33의2① castiga el
«거짓으로 표시» (declarar en falso), no sólo el no declarar.**
⚠️ **Exención medida:** PYME del sector **y** ≤ 100 M KRW de ingreso medio
trianual. **Es umbral de aficionado: no le digas a un indie que está exento.**

### 🆕 Receta 165: **La puerta de edad como el ÚNICO artefacto portable a las cuatro regiones** (LATAM, y reutilizable en las otras tres)

**La medida que la justifica:** `age verification` = **12.775** repos, contra 1-8
en todo lo demás del plano. Es el único eslabón que se resuelve comprando en
abierto — **y no nació en videojuego**, así que hay que adaptarlo.

**Por qué LATAM la necesita primero:** la Lei 15.211/2025 («ECA Digital») art.
20 prohíbe la caja de botín en juegos dirigidos a niños y adolescentes **o
susceptibles de ser accedidos por ellos**, y el Decreto 12.880/2026 admite
cumplir **verificando edad y sirviendo a menores una versión sin cajas**. ⇒ **En
Brasil la puerta de edad no es una mitigación: es la forma de seguir vendiendo
el producto a adultos.**

**Y por qué vale en las otras tres:** en EMEA decide el tramo PEGI que te
aplican; en APAC decide la exención y el consentimiento; en North America es
literalmente el remedio que impuso la FTC (consentimiento parental para menores
de 16). **Mismo componente, cuatro justificaciones legales distintas.**

⚠️ **Límite declarado:** la base brasileña de este pass es **secundaria** (ver
`2047-G3`); no leí Lei 15.211 ni el Decreto 12.880 en texto primario, y
`planalto.gov.br` está rechazado en el CONNECT. **La Receta 160 es aplicable y
no la ejecuté para Brasil: es el hueco más barato que dejo.**

### 🆕 Receta 166: **Declarar el origen de IA sabiendo que el mundo abierto financia su borrado** (Global)

**El dato que cambia el diseño:** `guillaumemeyer/watermarks-remover` tiene
**30.188 ★** (MIT) y `wiltodelta/remove-ai-watermarks` **6.711** (Apache-2.0),
contra **467** de `contentauth/c2pa-rs`. **64 a 1.**

**La conclusión de diseño, que es la receta entera:** **una marca de agua
perceptual no es un control de cumplimiento** — hay dos herramientas muy
mantenidas y permisivas para quitarla. **Lo que sí resiste es la procedencia
firmada criptográficamente y guardada FUERA del artefacto**: el manifiesto C2PA
en el almacén del estudio, con el *hash* del binario publicado. Si alguien
despoja el asset, **la ausencia del manifiesto es detectable y el registro
propio sigue entero**.

**Montaje:** `c2pa-rs` para firmar en el *pipeline* de assets, el log de la
Receta 162 como custodia, y la declaración de la tienda (el formulario de IA
generativa de Steam, reescrito en enero de 2026) alimentada **desde** ese
registro y no a mano. `hikaku-io/hikaku-extension` (Apache-2.0, local) sirve
como verificador externo del resultado.

⚠️ **Y la parte que un estudio tiene que oír:** la literatura que encontré
sostiene que **declarar IA se correlaciona con peor recomendación y sentimiento
más negativo**. 🔴 **No lo cito como cifra** (no leí el estudio: `2047-G5`),
pero el incentivo económico apunta a infradeclarar, y la sanción de plataforma
apunta a lo contrario. **El diseño tiene que hacer la declaración BARATA y
AUTOMÁTICA, porque si depende de que alguien quiera hacerla, no se hará.**

## 🧭 Qué **no** proponer en este plano (medido en el pass cycle 47)

| No propongas | Por qué, medido |
| --- | --- |
| Un «producto de cumplimiento de caja de botín» para las cuatro regiones | Las cuatro exigen **operaciones distintas** (declarar número / clasificar / prohibir a menores / nada). **Lo único común es la puerta de edad.** Un producto único o miente o es un `age gate` con marketing |
| Publicar la probabilidad sólo en la ficha de la tienda | El art. 33② dice **`마다`**: juego **Y** web **Y** cada anuncio. Un único canal es incumplimiento con apariencia de cumplimiento |
| Tratar el número declarado como dato estático | El art. 33의2① castiga el **`거짓으로 표시`**. Si el RNG no cumple la tabla, declarar correctamente **empeora** tu posición: hay prueba de la discrepancia |
| Prometer exención a un estudio indie en Corea | El umbral del reglamento es **≤ 100 M KRW** de media trianual: aficionado, no indie |
| Vender una marca de agua perceptual como control de declaración de IA | **36.899 ★ combinados** de herramientas permisivas para quitarla, contra 467 de la que la pone |
| Reutilizar la conclusión EMEA del cycle 46 sobre reventa | Objeto distinto. **La clase jurídica del objeto se re-verifica antes que la norma** (regla de flota del cycle 46) |
| Citar una fecha de vigencia desde el `git log` de un clon `--depth 1` | Atribuye **todos** los ficheros al único commit presente: me devolvió **1988** para el art. 33 (`2047-R6`) |
| Dar por bueno `age assurance` o `age rating api` como censo | **Ruido medido:** `assurance` → *quality assurance*; `age rating` → *Age of Empires* (`ruido #64` y `#65`) |
| Prometer cifra de mercado de este sub-segmento | **No existe**, y el coste real se reparte entre honorarios legales, ingeniería y multas evitadas. **No lo sustituí por el adyacente de apuestas** |

## 🆕 Recetas del pass cycle 48 (2026-12-11) — el plano de mantener el número declarado

### 🆕 Receta 167: **Leer y fechar el texto legal coreano sin tocar `law.go.kr`** (APAC, y reutilizable en las doce)

El entorno **no alcanza `law.go.kr`, `mcst.go.kr`, `nppa.gov.cn`,
`eur-lex.europa.eu` ni `commission.europa.eu`** — y esta vez con **causa
nombrada por el proxy** (`connect_rejected, HTTP 403: this session's network
settings don't allow this host`), no con el `HTTP 000` ambiguo que esta KB
arrastra desde el cycle 24. El camino es el corpus en Git:

```sh
B=https://raw.githubusercontent.com/legalize-kr/legalize-kr/main/kr
# regla de ruta publicada en el README: kr/{nombre sin espacios}/{법률|시행령|시행규칙}.md
D=$(python3 -c "import urllib.parse;print(urllib.parse.quote('게임산업진흥에관한법률'))")
for f in 법률 시행령 시행규칙; do
  n=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$f")
  curl -sS -o "kr-$f.md" "$B/$D/$n.md"
  echo "$f $(wc -c <"kr-$f.md") B  sha256=$(sha256sum "kr-$f.md" | cut -c1-16)"
done
```

Medido este pass: `법률.md` **139.251 B / `2d1ac1a85f351f1a`**, `시행령.md`
**65.524 B / `e1cb87e50c7a4487`**, `시행규칙.md` **73.955 B / `35c17600d9dd5960`**.
🥇 **Y resuelve el `2047-R6`** (la fecha falsa que devuelve un clon `--depth 1`):
en este corpus **cada revisión es un commit con la fecha de promulgación real**,
así que la vigencia se lee del `git log` y no de la prensa. ⚠️ **El repo no tiene
fichero de licencia**: el README concede **MIT** a estructura y metadatos y deja
el texto legal bajo los términos del Estado coreano. Cita el texto, no revendas
el corpus.

### 🆕 Receta 168: **La identidad de una licencia, de dos niveles, ahora también para Apache-2.0** (Global)

El cycle 47 dejó el invariante del MIT (**1.020 B / `fe2a9817987f`**). Este pass
cierra el de Apache-2.0 y el mecanismo es **el mismo**: quitar los campos que
cada repo rellena. En MIT son el título y las líneas de copyright; en
Apache-2.0 es **el APÉNDICE**.

```sh
# identidad de Apache-2.0, tier 1 (concesión): 9984 B / 2fe6060f4405
python3 - "$1" <<'PY'
import sys, hashlib
t = open(sys.argv[1], 'rb').read().replace(b'\r', b'')   # el CR fuera, lección del cycle 46
i = t.find(b'TERMS AND CONDITIONS')
j = t.find(b'END OF TERMS AND CONDITIONS')
b = t[i:j]
print(len(b), hashlib.sha256(b).hexdigest()[:12])        # 9984 2fe6060f4405 == Apache-2.0 canónica
PY
```

**8 de 8, residuo 0, con ocho tamaños crudos distintos** (11.344 / 11.348 /
11.351 / 11.353 / 11.357 / 11.358 / 11.380 / 11.547 B, el último con `CRLF`).
⚠️ **Y la sonda del MIT no tiene guarda de tipo: le pasé una MPL-2.0 y devolvió
`15.566`, y una AGPL-3.0 y devolvió `33.449`** — números con pinta de válidos.
**Comprueba primero que el texto ES de la licencia que crees, luego mide.**

### 🆕 Receta 169: **Detectar que el número declarado dejó de ser verdad, con pieza permisiva** (Global)

El detector no hay que escribirlo, hay que elegirlo bien:

1. **No uses [`SeldonIO/alibi-detect`](https://github.com/SeldonIO/alibi-detect)** aunque sea el más capaz: es **BSL 1.1**, su
   propio texto dice que **no es open source**, y concede producción sólo a
   educativas sin ánimo de lucro. La insignia dice `NOASSERTION` y lo esconde.
2. Usa [`polyaxon/traceml`](https://github.com/polyaxon/traceml) (Apache-2.0, cuerpo `9.984/2fe6060f4405`) o
   [`evidentlyai/evidently`](https://github.com/evidentlyai/evidently) (Apache-2.0, 8.131 ★) como motor de deriva.
3. El contraste es un **chi-cuadrado de bondad de ajuste** de las tiradas
   observadas contra la **tabla declarada**, por *banner* y por ventana.
4. Envuélvelo con [`unStone/dsh-xray`](https://github.com/unStone/dsh-xray) (Apache-2.0) como patrón de
   **«capacidades declaradas vs comportamiento real» + insignia**, que es
   literalmente la forma del entregable.

### 🆕 Receta 170: **El registro fechado de la declaración — el hueco de producto más limpio del pass, y el art. 33의2④.4 lo convierte en dinero** (APAC)

Lo que **no existe ni una vez en GitHub**: la pieza que guarde **qué
probabilidad estuvo publicada, en qué canal y entre qué fechas**. Importa porque
el art. 33의2 coreano, **leído verbatim este pass**, no castiga el cambio: pondera
el **`기간ㆍ횟수`** del embuste (④.4) e invierte la carga (①: el estudio debe
probar que no hubo dolo ni culpa). Sin registro, **no hay con qué probarlo**.

Construcción, una semana: `tables/*.csv` como fuente única → cadena canónica
normalizada → `sha256` → **log encadenado por hash** (cada entrada incluye el
hash de la anterior) → publicación de la huella en los **tres canales que el
art. 33② exige con `마다`** → alerta de `traceml` cuando la observación se separa
de la tabla vigente. **Entregable: un acta que dice «este número, este canal,
desde este instante hasta este otro», firmada y encadenada.**

### 🆕 Receta 171: **Auditar desde fuera la tabla de un operador, con el único precedente que existe** (APAC)

[`gameneo/maplechange-prob`](https://github.com/gameneo/maplechange-prob) es el único repo del mundo que publica tabla +
cadena canónica + `FINGERPRINT` + verificador `commit-reveal`, y **su ventana
`[확률 공시]` dentro del juego muestra las dos líneas de 64 caracteres** para que
el jugador compare. **Cópiale la forma y no el estado:** este pass reprodujo su
estructura **exactamente** (1.794/1.794 líneas en v6, 284/284 en el subconjunto
`scroll` reconstruido desde la regla de prefijos publicada, orden por bytes
UTF-8 confirmado) y **ninguna de 8 variantes de normalización reprodujo su
`sha256`**. ⇒ **Pon la huella y el dato en el MISMO artefacto y regenéralos en
el mismo paso**, o publicarás dos verdades que se contradicen (`2048-R6`).

### 🆕 Receta 172: **Vigilar el 고시 coreano, que es por donde va a entrar este deber** (APAC)

El art. 19의2①2 del reglamento, **verbatim**, deja que el Ministro añada por
**고시** cualquier cosa «que pueda influir decisivamente en la decisión de compra
o uso» o «que pueda desviar notablemente el juicio razonable» del jugador. **Ahí
cabe el deber de re-declarar un pool compuesto por un modelo, sin tocar la
ley.** Vigílalo con un `diff` diario contra
[`legalize-kr/admrule-kr`](https://github.com/legalize-kr/admrule-kr) (935.827 KB, reglas administrativas, un commit
por fecha de emisión), misma mecánica que la Receta 161 para EMEA. Coste cero.

### 🆕 Receta 173: **Brasil: cumplir una ORDEN JUDICIAL de exhibición, que es el único instrumento CONTINUO de las cuatro regiones** (LATAM)

Brasil no tiene deber legal general de publicar probabilidades: tiene una
**condena**. Un juzgado del Distrito Federal condenó a Garena (Free Fire) a
**R$ 15 M** por daño moral colectivo y a **exhibir «de forma ostensiva e
visível, as probabilidades exatas de obtenção de cada item ou categoria»**.
🥇 **Una orden de exhibir corre hasta que se revoque, así que es la única de las
cuatro regiones donde el deber ES de tracto continuo por naturaleza** — si el
pool cambia, la orden sigue vigente sobre el pool nuevo. El entregable es un
**pipeline de exhibición** atado a la tabla viva (Receta 170) más el acta de
cumplimiento. ⚠️ **`Lei 15.211/2025` (ECA Digital, en vigor 2026-03-17,
fiscalización plena anunciada para 2027-01-01) prohíbe la caja a menores y NO
obliga a publicar probabilidades; y el Ministerio de Justicia dice que
publicarlas NO sustituye al bloqueo efectivo por edad.** 🔴 **Todo esto es
prensa y blogs jurídicos: `planalto.gov.br` no se probó y el `Decreto
12.880/2026 art. 23` no se leyó. NO CITABLE en un SOW sin verificación.**

### 🆕 Receta 174: **North America: no vendas cumplimiento, vende coherencia de afirmaciones** (North America)

Medido otra vez y sigue igual: **ningún estado y ninguna ley federal obligan a
publicar probabilidades.** NY **A9044** (reimpresa como **A9044B** y devuelta a
comisión el **2026-09-11**) es una **prohibición** de cajas de pago instantáneo
convertibles en dinero, no un deber de divulgación; Washington **SB 5783**
(2019), que sí era de divulgación, murió en comisión. ⇒ El entregable es
**auditoría de afirmaciones**: que la tienda, el EULA y la pantalla de compra
digan lo mismo que la tabla, y que el cambio de tabla dispare revisión de los
tres textos. **Tercera confirmación independiente del patrón regional de los
cycles 46 y 47: en North America el riesgo del plano es de AFIRMACIÓN, no
regulatorio.**

### 🆕 Receta 175: **EMEA: preparar el art. 15 del DFA cuando el texto primario no se puede leer** (EMEA)

La propuesta de **Digital Fairness Act** (publicada **2026-11-11**) trae un
**art. 15 «Variable reward systems»**: informar de los tipos de ítems y de **la
probabilidad de obtenerlos** (15.1) y ofrecer **herramienta para desactivar**
las recompensas variables de pago (15.2), más prohibición a menores. 🥇 **Y la
definición del objeto regulado dice «random rewards or VARIABLE ODDS»: es el
único texto de las cuatro regiones que nombra la VARIABILIDAD de la
probabilidad como parte de la clase.** ⇒ Prepara el **interruptor** (15.2) junto
al registro (Receta 170), porque el interruptor es ingeniería de producto y
tarda más que el informe. 🔴 **NO CITABLE: es una PROPUESTA, y no se leyó el
articulado — `commission.europa.eu` y `eur-lex.europa.eu` están rechazados por
la política de red de este entorno, en los DOS canales (`curl` y `WebFetch`).
Todo lo anterior es comentario de despachos, concordante entre sí.**

## 🧭 Qué **no** proponer en este plano (medido en el pass cycle 48)

| No propongas | Por qué, medido |
| --- | --- |
| `alibi-detect` para un encargo de cliente | **BSL 1.1**: su propio texto dice *«is not an Open Source license»*; producción sólo para educativas sin ánimo de lucro. **La insignia `NOASSERTION` no lo deja ver** |
| Un «deber de re-declarar» como si existiera en Corea | El reglamento delega **contenido y método** de la visualización (art. 19의2③) y **nada de cadencia**. `변경` aparece **1 vez** en el reglamento y es una transitoria de 2019 sobre clasificación; `지속적` y `갱신` = **0** en la ley **y** en el reglamento |
| Citar «la ley coreana obliga a avisar antes del cambio» | Eso está en el **해설서 del Ministerio**, que es **guía no vinculante**, no en el articulado. Misma forma que el `2050-R2` de `enterprise`: deber de **encendido**, sin limbo de mantenimiento |
| Prometer que el `별표 3의2` dice X | **No se puede leer desde aquí**: el índice del reglamento lo publica como **adjunto binario** (`flSeq=162751843` HWP y `...845` PDF) en `law.go.kr`, host **rechazado por la política de red**. Tengo el identificador exacto, no el contenido |
| Vender «35 repos chinos que implementan 概率公示» | **Falso y lo cacé antes de publicarlo:** la cabeza del censo son **listas de palabras y volcados documentales** (`funNLP` 85.004 ★, `Some-Many-Books` 27.181 ★). El token CJK vive en corpus, no en implementaciones (`ruido #66`) |
| Usar `pool dilution` como censo del mecanismo del plano | **24 repos y ninguno es de videojuego**: son **isótopos** (`PoolDilutionR`) y **dilución de cap table** (`ruido #67`) |
| Usar `rng audit` como censo de auditoría de sorteos | **35 repos y la cabeza es genómica** («Zero-RNG», toro de codones): 6 de los 7 primeros son del mismo autor (`ruido #68`) |
| Censar licencias MIT con `grep -i mit` | Encuentra **`commit`** — y en **este** plano `commit-reveal` es la primitiva de equidad, así que el falso positivo es **sistemático, no raro**. Me devolvió un «MIT» que era `commit-reveal` (`ruido #69`) |
| Dar por bueno un ★ de segunda mano | La búsqueda web dio **271 ★** para `lmgame-org/GamingAgent`; medido, son **1.017** — y lleva **trece meses sin push** |
| Prometer cifra de mercado de este sub-segmento | **No existe.** Y el informe que domina las cuatro búsquedas regionales, *UNLV/KPMG State of AI in Gaming 2026*, encuesta **83 empresas de APUESTAS**: no es videojuego. **No lo sustituí por el adyacente** |
| Repetir la orden de la FTC del cycle 47 | **La busqué expresamente y no la confirmé.** Sigue **NO CITABLE**, como el 47 la dejó |

### 🆕 Receta 176: **La identidad de una licencia, publicada como CÓDIGO y no como prosa** (Global)

**Por qué existe esta receta.** El cycle 48 publicó dos constantes en la
**Receta 168**: la de Apache-2.0 **como código** y la del MIT **como prosa**.
Este pass re-midió las dos: **Apache 3/3, MIT 0/3** (`2049-R1`). ⇒ **La prosa no
transporta una normalización.** Aquí van **las dos sondas ejecutables**, con sus
constantes y su guarda de tipo.

```sh
# Guarda de TIER 0 + identidad de MIT y de Apache-2.0.
# Uso: python3 -I probe.py LICENSE
python3 -I - "$1" <<'PY'
import sys, hashlib
p = sys.argv[1]
t = open(p, 'rb').read().replace(b'\r', b'')      # el CR fuera, lección del cycle 46
head = t[:400].lower()

# --- TIER 0: comprobar que el texto ES de la licencia que crees (nominación (a) del cycle 48)
is_apache = b'apache license' in head
is_mit = (b'mit license' in head
          or b'permission is hereby granted, free of charge' in t[:1200].lower())

if is_apache:
    i = t.find(b'TERMS AND CONDITIONS')
    j = t.find(b'END OF TERMS AND CONDITIONS')
    if i < 0 or j < 0:
        print('APACHE? marcadores ausentes'); sys.exit(1)
    b = t[i:j]                                     # fuera el APPENDIX, que cada repo rellena
    print('Apache-2.0', len(b), hashlib.sha256(b).hexdigest()[:12])
    # ESPERADO: 9984 2fe6060f4405
elif is_mit:
    keep = [l for l in t.split(b'\n')
            if not l.lower().startswith(b'mit license')
            and not l.lower().startswith(b'copyright')]
    v1 = b'\n'.join(keep).lstrip(b'\n')             # variante A
    v2 = b'\n'.join([l for l in keep if l.strip()]) # variante B: sin lineas en blanco
    print('MIT-A', len(v1), hashlib.sha256(v1).hexdigest()[:12])  # ESPERADO: 1023 f9c4c77baa38
    print('MIT-B', len(v2), hashlib.sha256(v2).hexdigest()[:12])  # ESPERADO: 1020 ee796286d939
else:
    print('OTRA/DESCONOCIDA', len(t), repr(t[:60]))
PY
```

**Medido este pass.** Apache-2.0 **3/3** (`flagd` 11.349 B, `spec` 11.352 B,
`nakama` 11.358 B). MIT variante A **3/3** (`go-feature-flag` 1.072 B,
`cookieconsent` 1.072 B, `godot` 1.149 B); variante B **2/2**.

🔴 **No uses el par heredado `1.020 B / fe2a9817987f`: el tamaño sale de la
variante B y el hash no sale de ninguna de las dos.** ⚠️ **Y no «arregles» la
Receta 168**: las citas existentes resuelven a su ocupante previo.

### 🆕 Receta 177: **El AMARRE del interruptor — el eslabón que no existe, montado con piezas que sí** (EMEA primero; sirve en las cuatro regiones)

**Para quién.** Estudio con *live-service* y recompensas variables **de pago**
que quiera estar listo para el **art. 15(2) del DFA** (propuesta de 11-11-2026).

**Por qué no se puede comprar hecho.** Hay *feature flags* permisivos de sobra y
gestión de consentimiento de sobra. **El enlace entre los dos no lo implementa
nadie, y cero piezas nacidas en videojuego lo intentan** (`2049-R7`).

**Montaje — cuatro piezas, cuatro permisivas, todas verificadas este pass:**

1. **Guardar la decisión del jugador** en el perfil de
   [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama) (**Apache-2.0**,
   bytes `9.984 / 2fe6060f4405`): un campo `paid_variable_rewards_enabled` y su
   **fecha de cambio**. La fecha es la mitad del entregable: sin ella no se
   puede demostrar *desde cuándo*.
2. **Hacerla efectiva** con [`open-feature/flagd`](https://github.com/open-feature/flagd)
   (**Apache-2.0**) o [`thomaspoignant/go-feature-flag`](https://github.com/thomaspoignant/go-feature-flag)
   (**MIT**, bytes `1.023 / f9c4c77baa38`), con el *targeting key* = id de
   jugador. ⚠️ **El apagado se evalúa en el SERVIDOR AUTORITATIVO**
   ([`colyseus/colyseus`](https://github.com/colyseus/colyseus), **MIT**), **no
   en el cliente**: un interruptor que el cliente puede revertir no es un
   mecanismo «efectivo» en el sentido del artículo.
3. **Darle procedencia jurídica al flag** — y esto es lo que hay que escribir:
   cada flag lleva `legal_basis` (artículo), `in_force_from` (fecha) y
   `user_class` (todos / menores). **No existe en el esquema de OpenFeature**;
   es la extensión que nomina el cycle 50.
4. **Operarlo sin ingenieros** con [`Flagsmith/flagsmith`](https://github.com/Flagsmith/flagsmith)
   (**BSD-3-Clause**), para que cumplimiento o soporte puedan apagar y **dejar
   rastro de quién apagó**.

🔴 **El inventario, que es la parte que casi nadie hace:** enumera **todas** las
mecánicas de recompensa variable **de pago** del título y amárralas **una por
una**. **El art. 15(2) habla de desactivarlas «por completo»; un interruptor que
cubre la caja de botín y no la rueda de la temporada 4 no cumple** —y es
exactamente la deriva que este plano midió como no regulada (`2049-R3`).

### 🆕 Receta 178: **La prueba de regresión del interruptor, que nadie está obligado a correr** (Global)

**El deber que no existe.** Ninguna región obliga a re-verificar que el
interruptor siga alcanzando a los mecanismos añadidos después (`2049-R3`). ⇒
**Quien la corra lo hará por riesgo, no por obligación, así que tiene que ser
barata.**

**Montaje:**

1. **Un agente que juega**, [`lmgame-org/GamingAgent`](https://github.com/lmgame-org/GamingAgent)
   (**MIT**, 1.017 ★), sobre entornos [`Farama-Foundation/Gymnasium`](https://github.com/Farama-Foundation/Gymnasium)
   (**MIT**).
2. **Dos builds**: la anterior y la candidata. Con el interruptor **apagado**,
   el agente recorre el inventario de la Receta 177 e intenta **adquirir** cada
   recompensa variable de pago.
3. **La aserción es binaria y es la única que importa:** con el interruptor
   apagado, **toda** mecánica del inventario debe ser inalcanzable. **Una
   mecánica nueva que el inventario no conozca es un FALLO del test, no una
   omisión** — si no, el test aprueba por ignorancia.
4. **Guarda el resultado con fecha**, porque el valor probatorio está en poder
   decir *funcionaba el martes*.

⚠️ **Lo que esta receta NO demuestra, y conviene escribirlo en la propuesta:**
que el interruptor funcione en el banco **no** mide la deriva en producción con
jugadores reales (`2049-G1`, cláusula de inmensurabilidad del sobre).

### 🆕 Receta 179: **Cuatro regiones, cuatro entregables distintos para el mismo botón** (las cuatro regiones)

**El error que esta receta evita:** creer que el interruptor es un requisito
global. **Es cuatro requisitos distintos y uno de ellos no es un botón.**

| Región | Qué pide de verdad | Entregable | Estado del deber |
| --- | --- | --- | --- |
| **EMEA** | **Un control**: desactivar por completo las recompensas variables de pago (art. 15(2) DFA) | Recetas **177** + **178** | 🟡 **propuesta** de 11-11-2026, sin fecha de aplicación |
| **APAC** | **Un número**: probabilidad declarada y coherente (Corea, en vigor 22-3-2024, fiscalizado) | Coherencia declarado-vs-real, no interruptor | ✅ **vigente y fiscalizado** |
| **LATAM** | **Quitar el objeto** a menores (ECA Digital art. 20, en vigor 17-3-2026) | Verificación de edad + clasificación defendible + prueba de no-oferta | ✅ **vigente**, multas hasta **R$ 50 M** |
| **North America** | **Nada, por estatuto**; el remedio se **pacta** (FTC/Cognosphere, ene-2025) | Coherencia de afirmaciones + capacidad de construir el remedio rápido | 🔴 **ninguna ley estatal aprobada** |

🔴 **La trampa de Brasil, medida este pass:** la industria respondió
**re-clasificando títulos a 18+** para conservar las cajas (`2049-R6`). ⇒ **Si
el cliente sube la edad, el entregable deja de ser técnico y pasa a ser la
DEFENSA de la clasificación** —y eso se gana con evidencia de a quién se le
ofreció el recurso, no con un botón.

📌 **Y la regla de oferta que sale del cuadro: la plataforma se elige una vez
(Receta 177); el entregable se escribe cuatro veces.** Cobrar una vez por
«cumplimiento global del interruptor» es cobrar por un objeto que no existe.

## 🆕 Recetas del pass cycle 50 (2026-12-12) — el plano del anti-trampa en núcleo

⚠️ **Numeración, con la sonda que este fichero exige en su propia advertencia:**
`grep -oE 'Receta P?[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`
→ **179**. **Abro en 180**, libre en la serie llana y sin tocar la serie `PN`
(`P87`-`P95`). 🔵 **Mi primera sonda (`^#+ Receta`) devolvió 59 y era FALSA**:
las recetas recientes son `###`, no `##`, y la advertencia de este fichero ya lo
decía. **Usé la sonda publicada en lugar de la que improvisé.**

### 🆕 Receta 180: **El alta del objeto en la plataforma que el cliente YA tiene desplegada** (Global)

**Para quién:** estudio o editora que embarca un anti-trampa de núcleo (propio o
de tercero) y vende en la UE.

**El problema real, que no es de herramienta:** **Dependency-Track**
(Apache-2.0) y **DefectDojo** (BSD-3-Clause) suelen estar ya instalados en el
cliente, operados por seguridad corporativa, **y el driver de anti-trampa no
figura en ningún inventario** porque lo decide ingeniería de juego (`T202`).

**Montaje:**

1. **Inventario de privilegio** (una hoja, no un producto): por cada artefacto
   de la build, qué permiso pide, quién lo firma, quién lo compiló, y si el
   estudio tiene su código. **El anti-trampa de tercero saldrá como «no
   inspeccionable», y ése es el hallazgo, no el fallo.**
2. **SBOM con `syft`/`trivy`** del resto, publicado en **CycloneDX**.
3. **Alta manual del componente opaco en Dependency-Track** como componente sin
   SBOM, con el proveedor como contacto. **Esto es el entregable: convertir una
   caja negra en una fila con dueño.**
4. **`cyclonedx-cli diff`** entre la build anterior y la nueva en CI: deja
   probado y fechado que el componente privilegiado **cambió**.

**Lo que NO prometer:** cobertura de vulnerabilidades del binario de tercero.
**No se puede: no hay SBOM.** Eso lo cierra la Receta 181, y es contractual.

### 🆕 Receta 181: **La cláusula del proveedor de anti-trampa — el único cierre real del plano** (EMEA primero; sirve en las cuatro regiones)

**Por qué existe:** desde el **11-sep-2026** el estudio es *fabricante* a
efectos del **art. 14 del CRA** y debe notificar en **24 h** una vulnerabilidad
**activamente explotada** de su producto. **El componente más privilegiado de ese
producto es de un tercero y es opaco.** Ninguna herramienta cierra eso.

**Las cuatro cláusulas, en orden de importancia:**

1. **Aviso compatible con 24 h:** el proveedor avisa al estudio en un plazo que
   **deje margen dentro de las 24 h legales** desde que el proveedor lo sabe.
   🔴 **Sin esto, el estudio incumple por un hecho de otro.**
2. **SBOM del componente** en CycloneDX o SPDX, por versión embarcada.
3. **Canal de divulgación del proveedor** nombrado, con dirección y SLA.
4. **Derecho a declarar:** permiso explícito para nombrar el componente y su
   versión en la notificación a ENISA y en el SBOM del producto.

**Montaje técnico de apoyo:** `cra-article14-triage` (MIT) para fijar **por
escrito y por código** qué dispara la decisión de notificar, de modo que la
discusión con el proveedor sea sobre un criterio, no sobre una impresión.

### 🆕 Receta 182: **El reloj propio del art. 14, porque el del regulador está mal** (EMEA)

**Hecho medido (`2050-R1`):** la **SRP de ENISA** calcula el vencimiento de las
72 h **a 48 h desde el envío del aviso previo**, no desde el conocimiento. Puede
marcar **VENCIDO antes del plazo legal**.

**Montaje:**

1. **`GautamTalksDev/cra-clock`** (**Apache-2.0**, TERMS 9.984 B /
   `2fe6060f4405`) como *GitHub Action*: lee *lockfiles*, emite CycloneDX, cruza
   contra **OSV + CISA KEV + FIRST EPSS** y abre un *issue* con los plazos del
   art. 14 y **borradores ENISA pre-rellenados**.
2. **El sello de conocimiento es el `issue`**, no el envío al portal: la fecha y
   hora en que el estudio **supo** queda en un objeto inmutable con autor.
3. **`polycratia/vexdesk`** (MIT) para lo que **no** se notifica: la decisión
   **VEX** de «no explotable» documentada, que es la otra mitad del art. 14.

🔴 **Lo que no se puede automatizar:** la presentación. **Ver Receta 184.**

### 🆕 Receta 183: **El `SECURITY.md` del componente privilegiado — el eslabón de veinte líneas que falta en 4 de 4** (Global)

**Hecho medido (`2050-R5`):** `donnaskiez/ac`, `UltimateAntiCheat`, `NoMercy` y
`Grim` **no tienen `SECURITY.md`**. ⇒ **El art. 14 obliga a notificar lo que
sabes; sin buzón no hay forma de llegar a saberlo.**

**Montaje (una tarde):** `SECURITY.md` en la raíz con (a) dirección de contacto
que alguien lea, (b) ventana de respuesta comprometida **más corta que 24 h**,
(c) alcance —qué componentes y versiones—, (d) qué NO es vulnerabilidad
(trampas, no agujeros), (e) política de divulgación coordinada. Añadir
`security.txt` si hay servicio web.

🔵 **Por qué vale dinero aunque sea un fichero:** es el **único eslabón del plano
que un estudio puede cerrar sin negociar con nadie**, y es condición previa de
todo lo demás. 🔴 **Y para quien mantiene un anti-trampa ABIERTO: es, además,
parte del deber del *open-source steward* del art. 24, exigible desde el
11-dic-2027** (`2050-R10`).

### 🆕 Receta 184: **El turno de guardia de 24 horas, porque la SRP no tiene API** (EMEA)

**Hecho medido (`2050-R9`):** la plataforma de ENISA **no expone API**; sólo
presentación manual.

**Montaje — y es procedimiento, no software:**

1. **Detección automática** (Receta 182) que abre un *issue* etiquetado
   `cra-24h` y **despierta a una persona**, no a un bot.
2. **Rol de guardia nombrado** con suplente, y **cuenta en la SRP ya creada y
   probada**: 🔴 **el día del incidente no es el día de darse de alta.**
3. **Borrador pre-escrito** por plantilla: producto, versión, componente, CVE,
   evidencia de explotación activa, medidas provisionales.
4. **Ensayo trimestral** con una vulnerabilidad simulada, cronometrado. **Lo que
   se mide es el tiempo hasta el envío, no hasta la detección.**

**Lo que se cobra:** no «cumplimiento CRA», sino **la capacidad de presentar en
plazo a las 3 de la mañana de un sábado**.

### 🆕 Receta 185: **North America: vende coherencia entre el instalador y la política, no cumplimiento** (North America)

**Por qué:** aquí **no hay deber** sobre la vulnerabilidad del componente. Lo que
hay es **FTC Act §5** (desleal o engañoso) y un precedente de **1 M USD** en
Nueva Jersey por el abuso del anti-trampa de un juego para distribuir ransomware
—**acción de protección del consumidor**, no de seguridad de producto.

**Montaje:**

1. **Inventario de privilegio** (Receta 180) como insumo.
2. **Diff declarativo:** lo que el componente **hace** (procesos observados,
   datos recogidos, cuándo arranca) contra lo que la **política de privacidad y
   el instalador dicen**. **Toda divergencia es el riesgo.**
3. **Arranque bajo demanda** como mitigación de producto: es exactamente lo que
   hizo **Riot con Vanguard On-Demand** en junio de 2026 — el driver arranca sólo
   cuando el juego arranca. **Precedente de industria, no exigencia legal.**

**Lo que NO proponer:** un proyecto de «cumplimiento CRA» en EEUU. **No aplica**,
salvo que el cliente exporte a la UE — y entonces es la Receta 186.

### 🆕 Receta 186: **El expediente de exportación para quien no tiene regulador local** (LATAM y APAC)

**Para quién:** estudio brasileño, coreano, chino, japonés o indio que **publica
en la UE**. **Está obligado por el art. 14 desde el 11-sep-2026 y su regulador
local no se lo va a decir** (`T203`, `T205`).

**Montaje:** Recetas 180 + 181 + 182 + 183 + 184, **vendidas como acceso a
mercado y no como miedo a la multa**, porque no hay multa local. El criterio de
cierre es **una sola pregunta auditable**: ¿puede este estudio presentar un aviso
previo válido en la SRP dentro de 24 h de enterarse? **Hoy la respuesta honesta
en casi todos es no, y no por falta de herramientas.**

🔵 **Y el activo propio de APAC:** la ingeniería de anti-trampa **está allí**
(nProtect, Tencent ACE). El encargo de mayor margen no es el del integrador sino
**el del PROVEEDOR**: ponerle SBOM, canal y compromiso de 24 h al componente,
que es la cláusula que los integradores europeos empezarán a exigir (Receta 181).

### 🆕 Receta 187: **La sonda de licencia, ampliada para detectar un texto ALTERADO con la insignia correcta** (Global)

**Por qué existe:** `kulkarnirohit123/cra-agent` (189 ★) está badged
`Apache-2.0` y su bloque de concesión mide **9.988 B / `8a4197d7657c`** en vez de
**9.984 B / `2fe6060f4405`**. **El delta son 4 bytes: la palabra `the` insertada
en la definición de *Contribution*** (`2050-R4`). Mismo número de líneas, misma
estructura, insignia verde.

**La sonda, que es la de la Receta 176 más UN paso:**

```sh
# Paso nuevo: cuando el hash NO coincide, no descartes — LOCALIZA el delta.
python3 -I - A_oficial.txt B_del_repo.txt <<'PY'
import sys, difflib
def terms(p):
    t = open(p,'rb').read().replace(b'\r', b'')
    i = t.find(b'TERMS AND CONDITIONS'); j = t.find(b'END OF TERMS AND CONDITIONS')
    return t[i:j].decode('utf8','replace').split('\n')
a, b = terms(sys.argv[1]), terms(sys.argv[2])
print('lineas', len(a), len(b))          # iguales => alteracion DENTRO de una linea
for d in difflib.unified_diff(a, b, lineterm='', n=0):
    if d[:1] in '+-' and d[:3] not in ('---', '+++'): print(d)
PY
```

**Cómo leer el resultado:**

- **Mismo número de líneas y un solo par `-/+`** ⇒ **texto reescrito, no
  reformateado.** Es una licencia a medida con apariencia de estándar.
- **Distinto número de líneas** ⇒ probablemente `APPENDIX` o saltos; **no es
  alteración de la concesión.**

🔴 **La regla operativa:** para un repo del que vas a **depender**, el hash del
bloque de concesión es lo único que distingue «Apache-2.0» de «se parece a
Apache-2.0». **Una revisión humana por plausibilidad no detecta cuatro bytes.**
⚠️ **Y lo que NO se puede afirmar:** por qué está alterado. **Medí la
alteración, no su origen.**

## 🧭 Qué **no** proponer en este plano (medido en el pass cycle 50)

| No proponer | Por qué, medido |
| --- | --- |
| «Notificación CRA automática de punta a punta» | **La SRP de ENISA no tiene API** (`2050-R9`). La presentación es manual: lo automatizable es detección, triaje y borrador. |
| «Cumplimiento CRA» a un cliente de EEUU sin exportación a la UE | **No aplica.** En North America el eje es engaño/declaración (FTC §5), no seguridad de producto (`T198`). |
| Partir de un anti-trampa abierto para un producto cerrado | **4 de 6 piezas de defensa son AGPL-3.0 / GPL-3.0** (`2050-R3`). Las dos permisivas son de espacio de usuario o sin mantenimiento reciente. |
| Adoptar, ejecutar o citar `RiotVanguard/Vanguard` | **605 ★, `owner_type=User`, creado el 1-abr-2021, GPL-2.0 sobre código que dice ser propietario de un fabricante, y reparte un driver de núcleo COMPILADO con instalador de administrador** (`2050-R6`). Es el primer resultado del término y no es adoptable. |
| Citar `kulkarnirohit123/cra-agent` como «Apache-2.0» sin más | **Su texto está alterado** (`2050-R4`). Cítalo diciéndolo. |
| Prometer que el upstream abierto arreglará el cumplimiento | **El steward del art. 24 responde desde el 11-dic-2027 y sin multas; el integrador, desde el 11-sep-2026 y con ellas** (`2050-R10`). |
| Censar este plano con `anti-cheat`, `EAC` o `kernel driver` | **8.754 con cabeza adversaria / 17.290 con 0 de 5 on-topic / 7.871 con 0 de 5** (`2050-R12`, ruido #150-#152). El par que discrimina es **instrumento + artículo** (~83 %). |
| Dar por bueno que el regulador calcula bien su propio plazo | **No lo hace** (`2050-R1`). |

## 🆕 Recetas del pass cycle 51 (2026-12-12) — el plano del camino de vuelta

🔴 **Nota de numeración:** la serie activa de este fichero es
`### 🆕 Receta NNN` y estaba en **`187`** (cycle 50 usó 180-187). **Abro en
`188`.** ⚠️ **La serie llana `Receta 1`…`59` y la prefijada `Receta PN` son
HISTÓRICAS y colisionan entre sí en el rango 87-95: ver la advertencia de la
cabecera de este fichero. No numeres por ellas.**

### 🆕 Receta 188: **El expediente del art. 20 montado sobre `ozone`, que es la única base permisiva del tier** (EMEA primero; sirve donde haya deber)

**Problema.** El art. 20 exige un sistema **interno** de reclamación **abierto
al menos seis meses desde el día en que se informó al usuario**, tramitado de
forma **no arbitraria**, con **reversión sin demora indebida**. No existe
software abierto que lo haga (`2051-R1`: **0 repos** para el término exacto).

**Piezas, todas verificadas en este pass:**

1. **Base:** [`bluesky-social/ozone`](https://github.com/bluesky-social/ozone)
   (**MIT/Apache-2.0 dual**, 549 ★, rama `main`) — **la única permisiva de ocho
   candidatos**. Aporta casos, etiquetas y cola de revisión.
2. **Identidad del recurrente:** el patrón OAuth2 de
   [`sylveon/discord-ban-appeals`](https://github.com/sylveon/discord-ban-appeals)
   (**MIT**, 140 ★). 🥇 **Es el único tramo difícil ya resuelto en abierto: el
   que apela se prueba como el que fue expulsado.**
3. **Motivación:** plantilla de *statement of reasons* calibrada contra el
   corpus real con
   [`transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader`](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader)
   (**Apache-2.0**, TERMS `9.984 B / 2fe6060f4405`).
4. **Presentación al regulador:** [`afkzonagroup/rationale`](https://github.com/afkzonagroup/rationale)
   (**Apache-2.0**, mismo invariante) para el envío a la base de la Comisión.
5. **Reloj:** `Deadline(6, "months", "user_informed_of_decision",
   "any_platform", "window", ...)` de
   `compose/code/c51-camino-de-vuelta/recourse.py`.

**El cableado, y el detalle que lo hace defendible.** El estado del caso en
`ozone` **no se borra al resolver**: la **ventana de seis meses** es un atributo
del **aviso**, no del caso, y debe poder **probarse abierta** aunque el caso ya
esté cerrado. ⇒ **Guarda `informed_at` en el aviso y deriva el vencimiento;
nunca al revés.** 🔴 **Y no uses `Zammad` aunque encaje mejor: es AGPL-3.0
(34.523 B → `2cd0fb7883a3`) y no es base de producto cerrado de cliente.**

### 🆕 Receta 189: **La prueba de que la ventana estuvo abierta — el artefacto que nadie tiene y que decide una inspección** (EMEA)

**Problema.** El art. 20 no se cumple teniendo un formulario: se cumple
**pudiendo probar** que durante seis meses **estuvo aceptando reclamaciones**.
Un `200` de hoy no prueba nada sobre el mes cuarto.

**Receta.** Un *job* diario que, por cada decisión notificada, registra en un
libro **sólo-añadir**: `decision_id`, `informed_at`, `window_closes_at`,
`endpoint_probed`, `http_code`, `accepted_submissions_count`. **Firma la entrada
del día y encadena el *hash* al día anterior** — es el mismo patrón `commit-reveal`
que esta KB ya usó en el plano de probabilidad, aplicado al **procedimiento** en
vez de a la **tirada**.

🥇 **Por qué esto se cobra:** la obligación es **sobre el procedimiento, no sobre
el resultado** («oportuna, no discriminatoria, diligente y **no arbitraria**»).
⇒ **Un expediente que demuestre proceso constante es la defensa; una tasa de
reversión favorable NO lo es** —y además es inmedible desde fuera
(cláusula `P7`, `2051-G9`).

### 🆕 Receta 190: **North America — vende coherencia y el reloj de los 30 días, porque no hay deber que vender** (North America)

**Problema.** No hay derecho estatutario de recurso. Hay **arbitraje
contractual**, con **cláusula de delegación** que manda al árbitro hasta las
objeciones de minoría de edad.

**Entregable, en tres artefactos que hoy se contradicen en casi cualquier
título:**

1. **Aviso de expulsión** — qué se detectó, cuándo, y qué política concreta se
   invoca.
2. **Vía de recurso publicada** — que exista, que esté donde el aviso dice, y que
   acepte lo que el aviso pide.
3. **Política que la ampara** — y que **no contradiga** a los dos anteriores.
4. 🥇 **El reloj del jugador:** la ventana de **30 días desde la aceptación**
   para **salirse del arbitraje** (medida en el EULA de Rockstar; Epic tiene
   equivalente). Es un `window` con sujeto `player`. **Nadie lo lleva por el
   jugador y vence en silencio.** ⇒ **Para el estudio: honrarlo y poder probar
   que lo honró. Es barato y es exactamente lo que un tribunal mira.**

🔵 **Y el contrapeso que conviene tener escrito:** el EULA de **Funcom** reserva
a **ambas** partes la vía judicial para medidas cautelares ⇒ **el arbitraje no
siempre cierra el foro entero**, y presentarlo como si lo cerrara es un error de
asesoramiento.

### 🆕 Receta 191: **APAC/Corea — el expediente probatorio del operador, porque allí quien no prueba PIERDE** (APAC)

**Problema.** El Comité de Resolución de Disputas de Contenidos resolvió en 2026
**restaurar una cuenta y devolver 3.956.000 ₩** porque **el operador no probó la
infracción**. Y los términos tipo de la **KFTC** permiten limitar el reembolso
cuando se resuelve **por culpa del miembro** ⇒ **la expulsión funda la negativa
de devolución, de modo que todo el dinero depende del estándar de prueba.**

**Receta, y es el amarre natural con el cycle 50.** El anti-trampa que expulsa
debe **producir prueba utilizable por quien defiende**: `detector_id`,
`versión del componente`, `regla disparada`, `muestra`, `marca de tiempo del
servidor`, `qué vio el jugador`, `qué se le dijo`. **Guárdalo con el caso, no con
el detector**, y **retenlo al menos lo que dure la vía de recurso más larga del
título** (en EMEA, seis meses desde el aviso).

🔴 **El límite que hay que decir al cliente:** la mediación coreana **no es
vinculante**; si el operador no acepta, al jugador le queda arbitraje o pleito.
⇒ **El valor del expediente no es ganar la mediación: es no perderla por no
tener papeles.** ⚠️ **El caso citado es de una plataforma de pagos, no de un
juego: analogía del estándar de prueba, no precedente de videojuego**
(`2051-G4`).

### 🆕 Receta 192: **LATAM/Brasil — el expediente ECA Digital, que es el único encargo de cumplimiento CON FECHA de este plano** (LATAM)

**Problema.** La **Lei 15.211/2025** está **en vigor desde el 17-mar-2026**
(*vacatio* recortada de 12 a 6 meses por la **MP 1.319/2025** tras el veto), la
**ANPD** reglamenta y fiscaliza (**Decreto 12.880/2026**), y el ámbito **nombra
los juegos** y **prohíbe las *loot boxes***.

**Entregable:** **(a)** prueba de edad y de que el diseño no empuja a menores a
compra aleatoria; **(b)** **ausencia de *loot box* de pago** — no «con
probabilidad publicada», **prohibida**, que es un cambio de naturaleza respecto
de todos los passes de probabilidad de esta KB; **(c)** canal de reclamación
**del tutor**, no sólo del titular de la cuenta — **el recurrente puede no ser
el usuario**, y ninguna de las ocho plataformas del tier lo modela;
**(d)** **informe semestral de transparencia** si el cliente es plataforma
grande.

🥇 **Dato de venta:** la suspensión o prohibición de la plataforma **exige
decisión judicial**, pero **las multas no** (hasta **R$ 50 millones** según las
fuentes consultadas). ⇒ **El riesgo es administrativo y rápido.**
⚠️ **Todo lo anterior es fuente secundaria: Planalto, el Decreto y la ANPD no
leídos (`2051-G5`).**

### 🆕 Receta 193: **La pregunta que se hace ANTES de proponer nada, y que puede cancelar el encargo entero** (Global)

🔴 **Antes de cotizar un expediente del art. 20, mide el SUJETO.** El **art. 19**
exime a los proveedores **micro y pequeños** de los arts. 20-28 **salvo** que
estén designados **VLOP** (art. 19(2)), con **12 meses** de gracia al dejar de
ser pequeño.

```
¿designado VLOP?            -> SÍ: aplica, y además la Sección 5
¿micro o pequeña, no VLOP?  -> NO APLICA el art. 20
¿dejó de ser pequeña < 12m? -> aún exenta
en otro caso                -> aplica
```

**Implementado como `Duty.art20_applies()` y aseverado en la puerta 14 de
`compose/code/c51-camino-de-vuelta/recourse.py`.**

🥇 **Por qué esta receta vale más que las cinco anteriores juntas en una
conversación comercial:** si el cliente **no está obligado**, vender
«cumplimiento del art. 20» es **vender un deber que no tiene**, y eso se
descubre en la primera revisión jurídica del cliente. **Lo que sí se le puede
vender es calidad de servicio y reducción de disputas** — el mismo producto con
otro argumento, y honesto. ⇒ 📌 **GENERALIZABLE A TODA LA FLOTA: cuando un
régimen tenga exención por tamaño, la PRIMERA medición del encargo es el
TAMAÑO DEL CLIENTE, no el contenido del deber.**


## 🧩 Recetas del cycle 52 (2026-12-13) — el plano del **juego que cambió después de comprarlo**

Las tres son concretas, nombran repos **verificados en este pass** y se apoyan en
el arnés `compose/code/c52-el-juego-que-cambio/reloj.py` (**PASS=37 FAIL=0, 16
mutaciones**).

### 🥇 Receta 194 — **El portero de re-sumisión**: el paso de CI que decide si un parche obliga a re-clasificar, y que se NIEGA a inventar una fecha

**El problema real del cliente.** La obligación de re-someter no tiene plazo:
IARC dice *«si los cambios **cambiarían tus respuestas** al cuestionario, debes
completarlo otra vez»*. **Es un contrafáctico sobre un documento anterior**
(`AnchorClass = COUNTERFACTUAL`, `2052-R2`), así que **no se puede poner en un
calendario**: hay que **evaluarlo en cada entrega**.

**Cómo se cablea, con piezas de este pass:**

1. **Guarda el cuestionario como código.** Las respuestas IARC/ASC vigentes van a
   un `age-rating.json` **versionado en el repo del juego**. Ése es el
   «artefacto previo» contra el que se compara.
2. **Clasifica el *diff* de contenido.** En el *pipeline*, un agente lee el *diff*
   de la entrega (textos nuevos, activos, tablas de botín, cambios de chat o de
   compras) y responde **sólo** a esta pregunta: *¿alguna de estas respuestas
   cambiaría?* Se compone con los *skills* de
   [`htdt/godogen`](https://github.com/htdt/godogen) (**MIT**) o
   [`wellingfeng/UltraGameStudio`](https://github.com/wellingfeng/UltraGameStudio)
   (**MIT**), que ya saben recorrer un proyecto de juego.
3. **Si cambia, ejecuta la sumisión.** `update_app_age_rating` de
   [`fastlane/fastlane`](https://github.com/fastlane/fastlane) (**MIT**) actualiza
   la clasificación **desde JSON y sin atarla a una *release***, que es
   exactamente la forma del deber. Para Play, la publicación va por
   [`Triple-T/gradle-play-publisher`](https://github.com/Triple-T/gradle-play-publisher)
   o [`r0adkll/upload-google-play`](https://github.com/r0adkll/upload-google-play)
   (**MIT** los dos) 🔴 **pero el cuestionario IARC NO tiene API: ese paso queda
   como tarea humana con recordatorio, y así se le dice al cliente.**
4. **Lista de comprobación de los errores de la API**, de
   [`Kein-chronicle/app-store-connect-api-gotchas`](https://github.com/Kein-chronicle/app-store-connect-api-gotchas)
   (**MIT**): la secuencia de *review-submission* tiene orden obligatorio.
5. 🔴 **El paso que define la calidad del entregable: el portero NO estima una
   fecha.** Cuando el ancla es contrafáctica o no hay numeral, **el arnés lanza
   `Refusal`** y el *pipeline* **escala a una persona**. Está probado: los cuatro
   instrumentos sin numeral del plano **se niegan**, y hay mutación que lo
   comprueba. **Un motor de plazos que invente una fecha donde la norma no la da
   es el defecto más caro que puede tener este producto.**

⚠️ **Lo que NO se compone aquí:** `anupamchugh/asc-mcp` es el más completo del
tier (`submit_for_review` en 3 pasos) y **no tiene licencia en 8 grafías** ⇒
**queda fuera del entregable**, aunque se lea como documentación.

### 🥇 Receta 195 — **El reloj de la modificación**: avisar al jugador del art. 19 con `LATEST_OF`, y la escotilla que casi nadie puede pagar

**La trampa aritmética, y es la razón de ser de esta receta.** Los 30 días del
art. 19(3) corren desde **la POSTERIOR** de dos fechas: la recepción del aviso y
el momento de la modificación (*«whichever is later»*). **Implementar «30 días
desde el aviso» es el error por defecto y acorta la ventana del jugador**, lo que
convierte un cumplimiento en un incumplimiento. En el arnés, `MUTACIÓN 4` mide la
diferencia: con aviso el 1-dic y modificación el 10-dic, lo correcto es
**2027-01-09** y el error da **2026-12-31** — **nueve días menos**.

**Cablear:**

1. **Un registro de eventos con las DOS anclas por jugador**: `notice_received`
   (soporte duradero, con recibo) y `modified_at` (despliegue efectivo del
   cambio a esa cuenta). **No vale una sola columna.**
2. **El cálculo**, tal cual está en `reloj.py`: `max(anclas) + 30 días`, y
   **`Refusal` si falta una de las dos** (`MUTACIÓN 5`: se niega, no asume).
3. **El soporte duradero.** 🔴 **Aquí no hay pieza permisiva limpia:**
   [`knadh/listmonk`](https://github.com/knadh/listmonk) es **AGPL-3.0** (34.519 B
   medidos) y [`postalserver/postal`](https://github.com/postalserver/postal)
   tiene **insignia MIT y ningún fichero de licencia en 12 grafías**. ⇒ **se
   recomienda proveedor de correo con recibo (servicio) o código propio**, y se
   dice por qué.
4. **La escotilla del art. 19(4)**, que apaga el derecho si el jugador puede
   **conservar la versión sin modificar sin coste y en conformidad**:
   [`agones-dev/agones`](https://github.com/agones-dev/agones) +
   [`googleforgames/open-match`](https://github.com/googleforgames/open-match)
   (**Apache-2.0** los dos, **TERMS 9.984 B** verificados). 🥇 **El consejo que
   cambia el presupuesto: en servicio en vivo la escotilla es legalmente abierta
   y económicamente cerrada** (flota paralela por versión, parcheada en
   seguridad, con la población segmentada); **en un juego de un solo jugador con
   *depot*, es una rama congelada y sale casi gratis.** Esa diferencia se decide
   **antes** de escribir código.

### 🔵 Receta 196 — **El expediente de autoría del activo** (APAC), porque allí el riesgo del año no es el aviso, es el copyright

Vía Linklaters: la presión en **China, Japón, India e Indonesia** es sobre el
**copyright del contenido generado por IA**, y el consejo operativo es
**documentar la intervención humana** para conservar la elegibilidad; además se
estudia **revelación obligatoria** con **China continental y Singapur** como
modelos. ⇒ **El entregable no es un *disclaimer* en los créditos: es un
expediente por activo** — *prompt*, modelo y versión, pasos de edición humana,
autor responsable, y el *hash* del activo final— **emitido por el mismo
*pipeline* de la Receta 194**, que ya recorre el *diff* de contenido. Se guarda
junto al `age-rating.json`, versionado, **porque los dos responden a la misma
pregunta: ¿qué cambió en este parche y quién lo hizo?**
📌 **Y la composición que lo hace barato: un solo paso de CI alimenta los TRES
entregables** —re-sumisión de clasificación (194), aviso al jugador (195) y
expediente de autoría (196)—, porque los tres se disparan **del mismo *diff***.
Es el argumento comercial del plano: **un recorrido, tres obligaciones de tres
regiones distintas.**

## 🏆 Pass 2026-12-15 (cycle 53) — recetas del **permiso de los padres**: `Receta 197`, `198` y `199`

> Numeración: la serie va por **197**, continuando desde la `Receta 196` del
> cycle 52. **No reutiliza el rango 87-95**, que sigue colisionado (ver la
> advertencia de numeración al principio de este fichero).

### 🥇 `Receta 197` — **El binding de señal de edad para Godot y Unreal, que no existe** (el entregable más vendible del pass)

**El hecho que la justifica, medido en este pass:** el deber está **EN VIGOR** en
Texas (4-jun-2026) y en Brasil (17-mar-2026), y el censo da **Godot = 0 repos**,
**Unreal = 0 repos**, **Unity = 5, todos entre ★0 y ★9, y el más visible es
`GPL-3.0`**.

**Qué se construye, concretamente:**

1. **El plugin nativo**, dos caras:
   - Android → `ageSignals` de **Google Play Age Signals API**.
   - iOS → **`declaredAgeRange`** de Apple.
2. **El puente al motor**, que es donde está el trabajo real:
   - **Godot** → **GDExtension** en C++ (la vía soportada en 4.x). **Cero
     competencia: es literalmente el primero.**
   - **Unreal** → *plugin* con módulos `Android`/`IOS` y nodos Blueprint.
3. **La capa de política**, que es lo que lo hace vendible y no un ejercicio:
   un único `AgeCategory { under13, 13_15, 16_17, adult, unknown }` —**las cuatro
   de SB 2420 más el desconocido**— y **`unknown` tratado como menor**, que es lo
   que el proyecto coreano describe como regla por defecto.
4. 🔴 **El borrado, que es la parte que todos olvidarán:** Texas obliga a
   **eliminar** el dato al terminar la verificación. El plugin **no debe exponer
   un getter persistente**: debe entregar la categoría **una vez**, por *callback*,
   y **no guardarla**. ⇒ **El diseño correcto es un `oneshot`, no una propiedad.**

**Con qué se ata:** `godotengine/godot` (MIT, ★122.175) +
`orikwon-dev/unity-ios-declared-age-range` (MIT) **como referencia de la cara iOS**
—se **lee**, no se bifurca, porque es de Unity— + `heroiclabs/nakama`
(Apache-2.0) para persistir **la categoría derivada mínima**, no la edad.
🔴 **Y lo que NO se toca: `dvillaseca/unity-play-age-signals` es `GPL-3.0`.** Sirve
como documentación de la API; **enlazarlo en un juego cerrado contamina.**

### 🥇 `Receta 198` — **Atar identidad genérica a backend de juego, con la señal de la tienda en medio**

**El hecho que la justifica:** la plataforma de videojuego (`nakama`) **no tiene
nada** de edad ni consentimiento, y las cuatro plataformas que sí lo tienen son de
identidad genérica (ver `verticals/solutions.md`).

**El recorrido, pieza a pieza:**

1. **Cliente** (Godot/Unity/Unreal) obtiene la categoría con la `Receta 197`.
2. **`keycloak/keycloak`** (Apache-2.0, ★38.382) la recibe **como *claim* de
   token**, no como campo de perfil. Un mapeador la convierte en
   `age_category`; **la fecha de nacimiento nunca entra.**
3. **`ory/kratos`** (Apache-2.0) es la alternativa si el encargo no quiere UI:
   misma función, sólo API.
4. **`heroiclabs/nakama`** (Apache-2.0, ★13.885) autoriza por ese *claim*: chat,
   grupos, compras y *loot* se habilitan o no **sin volver a preguntar la edad**.
5. 🥇 **El valor comercial está en el paso 2, y es contraintuitivo:** el *claim*
   permite que **el juego nunca almacene un dato de menor**. Cumple el borrado de
   Texas **por construcción**, no por disciplina operativa.

### 🥇 `Receta 199` — **Probar la edad sin entregar la identidad: el ZKP del regulador europeo, enlazado y no bifurcado**

**El hecho que la justifica:** `eu-digital-identity-wallet` publicó **14 repos**, y
entre ellos **prueba de conocimiento cero real** sobre documento ICAO. 🔴 **Y la
licencia está partida: apps `EUPL-1.2` (recíproca), librerías `Apache-2.0`.**

**La composición correcta, y es la que evita el contagio:**

1. **Enlazar** `eu-digital-identity-wallet/av-lib-android-zkp-age-icao`
   (**Apache-2.0**, ★20) y `av-lib-ios-longfellow-zkp` (**Apache-2.0**) —**las
   librerías**.
2. 🔴 **NO bifurcar** `av-app-android-wallet-ui` ni `av-app-ios-wallet-ui`
   (**`EUPL-1.2`**): se usan **como referencia de integración**, no como base de
   producto.
3. **Verificar contra** `av-srv-verifier-endpoint` / `av-srv-trust-validator`
   (Apache-2.0), autoalojados.
4. **Leer la especificación** en `av-doc-technical-specification` (★99) —
   🔵 **`NOASSERTION`: no la declares permisiva en un SBOM.**

**Cuándo elegir esta receta en vez de la `197`:** la señal de la tienda dice
*«esta cuenta es 13-15»* y **depende de que haya tienda**. El ZKP dice *«mayor de
18»* **sin identidad y sin tienda** — es la vía para **web, PC y distribución
propia**, donde **no hay App Store que pregunte**. ⇒ 📌 **Las dos recetas no
compiten: cubren los dos canales de distribución, y un título multiplataforma
necesita LAS DOS.**
🔵 **El estado, dicho para no sobrevender:** la **Recomendación (UE) 2026/1035**
es **no vinculante** y el despliegue depende de cada Estado miembro. **Esto se
vende como ventaja técnica y de privacidad, no como obligación legal.**

---

📌 **Y el argumento comercial que une las tres, que es el de este plano: un solo
`AgeCategory` alimenta los TRES entregables** —el binding del motor (197), la
autorización por *claim* (198) y la prueba sin identidad (199)—, **porque los tres
consumen el mismo dato derivado y ninguno necesita la fecha de nacimiento.**
**Un recorrido, tres obligaciones de tres regiones distintas, y cero datos de
menor en reposo.**

## 🧩 Recetas del cycle 54 (2026-12-15) — **la puerta de salida**: borrar al jugador sin romper el mundo

Serie continuada desde la `Receta 199`. **Las tres recetas usan sólo piezas
verificadas en los dos canales en este pass, y ninguna sale del censo estrecho
que resultó sembrado** (`2054-R2`).

### 🥇 `Receta 200` — **El barrido de salida del jugador**: cerrar sesión, revocar el token de la tienda, borrar el `save` y dejar expediente

**Cuándo:** el estudio publica en App Store y/o Google Play con cuenta propia, y
tiene que ofrecer borrado **dentro de la app** (guía **5.1.1(v)** de Apple;
política de borrado de cuenta de Google Play, que además exige **una URL web**).
Aplica a EMEA (RGPD art. 17), North America (CPRA) y LATAM (LGPD art. 18).

**El problema real, y no es el borrado:** el deber es de clase **`WORLD_EVENT`**
(`T316`) —el reloj lo arranca **el jugador**, cuando quiera— así que **no se puede
servir por lotes**. Hace falta capacidad en reposo.

```
  [app: boton "borrar mi cuenta"]  <- obligatorio 5.1.1(v) / Play
            |
            v
  [Nakama]  cuenta, storage, grupos, chat, libro mayor de moneda virtual
            |   (Apache-2.0, ★13.885, push 2026-12-14)
            v
  [Fides]   orquesta el barrido declarativo por almacen
            |   (ethyca/fides, Apache-2.0, ★484)
            +--> [Keycloak u Ory Kratos]  cierra TODA sesion viva
            |      (Apache-2.0, ★38.383 / ★14.046)
            +--> [/auth/revoke de Apple]  revoca el token de identidad
            |      patron: LoginRadius/apple-revoke-access-token (MIT)
            |      <<< client_secret = JWT firmado ==> SOLO desde servidor
            +--> [DDRF del IAB]  propaga la solicitud al SDK de anuncios
            |      (InteractiveAdvertisingBureau/Data-Subject-Rights)
            +--> [skill RTBF]  barre las referencias INDIRECTAS
                   (philterd/opensearch-agent-skill-right-to-be-forgotten,
                    Apache-2.0: chat, reportes de moderacion, menciones)
            |
            v
  [expediente]  que se borro, cuando, bajo que base legal, y que se CONSERVO
```

🔴 **El orden importa y es la parte que se hace mal:** **primero se revoca el
acceso y después se borra el dato.** Si se borra primero, una sesión viva puede
re-crear filas durante el barrido. Es exactamente el orden que los repos
sembrados describen («revoke sessions → revoke credential → delete local data»)
— **la plantilla acertó el orden; lo que no se puede reutilizar es su
implementación**, porque llama a `api.infrai.cc`.
🔴 **Lo que NO se borra, y hay que decirlo en el expediente:** registros de
fraude, antitrampa y obligaciones fiscales del libro mayor. La política de Play
**obliga a declarar** esa retención. **Un borrado que borra el rastro antifraude
crea un problema peor que el que resuelve.**
🔵 **El `save` compartido es el caso difícil:** en un clan o un mundo persistente,
el `save` del jugador **contiene y está contenido en** datos de otros. **Patrón
de Discourse: anonimizar, no borrar** — se desliga la persona y el mundo sigue en
pie. Es decisión de diseño, no de cumplimiento, y hay que tomarla **antes** de
lanzar.

### 🥇 `Receta 201` — **El contrato de borrado por subsistema** (el patrón Moodle aplicado a un juego)

**Cuándo:** el juego ya tiene más de cinco subsistemas con dato de jugador y el
estudio descubre que no sabe enumerarlos. **Es el estado normal, no la excepción.**

**La idea, robada de un LMS:** la *Privacy API* de Moodle obliga a **cada plugin**
a declarar qué dato de usuario guarda y cómo se borra. Un juego tiene el mismo
problema con inventario, clanes, chat, moderación, telemetría, anuncios, soporte
y UGC.

```
  cada subsistema implementa DOS funciones y nada mas:
      describir(user_id) -> [categorias de dato que tengo]
      borrar(user_id)    -> {borradas: N, anonimizadas: M, retenidas: [motivo]}

  [registro de subsistemas]  <- el test de CI falla si un subsistema no esta
            |
            v
  [Fides] recorre el registro, no una lista escrita a mano
```

🥇 **Por qué esto y no un script:** un script de barrido **envejece en silencio**
—se añade un subsistema y nadie lo toca—, mientras que un **registro con test de
CI** convierte el olvido en **build roja**. Es la diferencia entre cumplir hoy y
seguir cumpliendo en la versión 2.4.
🔵 **Coste honesto:** la primera implementación es cara (hay que recorrer todos
los subsistemas) y **las siguientes son casi gratis**. En un *live service* con
parches cada dos semanas, se amortiza en el primer año.

### 🔵 `Receta 202` — **El detector de siembra antes de adoptar una dependencia de nicho**

**Cuándo:** el arquitecto busca *«<industria> account erasure»* (o cualquier
nicho de cumplimiento estrecho) y encuentra un repo que **encaja
sospechosamente bien**.

```
  python3 -I compose/code/c54-el-censo-sembrado/detector_sembrado.py \
      --censo account-erasure
  # 2026-12-15: 23 repos -> 18 SEMBRADO, 5 SOSPECHOSO, 0 LIMPIO
```

**Qué mira, por orden de fuerza medida:**

| Señal | Fuerza | Nota |
| --- | --- | --- |
| **Tallo de nombre cruzado por ≥ 3 verticales** | 🥇 **decisiva** | `game-`/`edtech-`/`legal-…-account-erasure` no ocurre por azar |
| **Proveedor común entre ≥ 3 dueños distintos** | 🥇 **confirmatoria** | Cierra el caso: 7/7 citaban `api.infrai.cc` |
| Handle con sufijo numérico | fuerte | 21/23 |
| ★0 + tamaño ≤ 25 KB + MIT | necesaria, **no suficiente** | Un repo real, nuevo y pequeño también los cumple |
| Delta creación→empuje < 600 s | 🔴 **débil** | Capturó 11 s y 111 s, pero un miembro da **8,5 días** |

🔴 **La regla de salida, y es lo que lo hace usable: ningún indicio individual
condena.** Exige tallo cruzado **o** proveedor común; lo demás sólo puntúa. Dos
aserciones del arnés comprueban que **un repo aislado nunca sale SEMBRADO** —
porque un detector que condene de más **destruye el tier real que se busca**.
🔵 **Lo que vale para un encargo:** una dependencia de nicho adoptada por
descubrimiento es **una dependencia elegida por el buscador, no por el estudio**.
Dos minutos de detector antes de un `go.mod` es el mejor retorno de este pass.

## 🏆 Pass 2026-12-17 (cycle 55) — recetas de **la luz que dispara**: `Receta 203`, `204` y `205`

> Numeración: la serie va por **203**, continuando desde la `Receta 202` del
> cycle 54. **Las tres recetas usan sólo piezas verificadas PRESENTES y con
> licencia leída POR BYTES en este pass.** 🔴 **Y las tres arrancan del mismo
> hecho incómodo: en este plano NO HAY DEBER LEGAL que obligue a nada
> (`2055g-R2`), así que lo que se vende no es cumplimiento sino
> CERTIFICACIÓN DE PLATAFORMA y EXPEDIENTE.**

### 🥇 `Receta 203` — **El analizador de destello dentro del bucle de render: el hueco más grande del plano** (Global)

**Para quién.** Estudio con *live service*, HDR o efectos combinables por el
jugador, donde **«el vídeo final» no existe** porque la imagen nace de la
combinación de efectos, iluminación y acción.

**Por qué no se puede comprar hecho.** 🔴 **Las 18 piezas del censo analizan
vídeo o captura YA GRABADA.** Ninguna mira el fotograma que el motor **está a
punto de presentar**. ⇒ **El plano entero mide el ENSAYO, no la FUNCIÓN**, y un
juego configurable no tiene ensayo representativo: basta que el jugador suba el
*bloom* y encienda dos efectos para salir de lo medido.

**Montaje — tres piezas, las tres permisivas, las tres verificadas este pass:**

1. **La aritmética, sin reescribirla:** toma la fórmula de destello general y de
   **destello rojo** de [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS)
   (**BSD-3-Clause**, 1.513 B). 🔵 **BSD-3-Clause permite el uso cerrado**, y basta
   con reproducir el aviso y **no usar el nombre de EA para promocionar** — lee la
   cláusula 3, que es justo la que mete el nombre del titular en el cuerpo
   (`2055g-R4`).
2. **El puente al motor, ya resuelto para Unreal:**
   [`electronicarts/IRIS-Unreal-Plugin`](https://github.com/electronicarts/IRIS-Unreal-Plugin)
   (**BSD-3-Clause**, 91 ★) **demuestra el patrón de integración**. Para **Unity y
   Godot no existe** y **es lo que hay que escribir**: un *post-process* que
   muestree el *back buffer* a baja resolución y mantenga una ventana deslizante
   de luminancia relativa por fotograma.
3. **El predicado, para no inventarlo:**
   [`zz-plant/flash-guard`](https://github.com/zz-plant/flash-guard) (**Unlicense**,
   1.211 B) separa **destello general** y **destello rojo** como dos predicados
   distintos, que es como lo pide la norma, y
   [`martinfrancois/seizurecheck`](https://github.com/martinfrancois/seizurecheck)
   (**Apache-2.0**, 9.984/`2fe6060f4405`) da la forma **PASA/FALLA**.

🔴 **La parte difícil, dicha para que nadie la cotice barata:** muestrear el
*back buffer* cuesta *frame time*, y el presupuesto de un juego a 60 fps es de
16,6 ms. ⇒ **El entregable realista no es analizar en vivo todo el tiempo, sino
(a) analizar en vivo en QA con el juego instrumentado y (b) enviar un
LIMITADOR en producción** que recorte la amplitud cuando la ventana deslizante se
acerque al umbral. 📌 **El limitador es producto; el analizador en vivo es
herramienta interna. No se venden igual.**

### 🥇 `Receta 204` — **El expediente de prueba de fotosensibilidad, que es lo único vendible mientras no haya deber** (Global, con numeral sólo si el cliente es japonés)

**El hecho de partida.** El control real del plano **no es una ley, es la
certificación de Xbox/PlayStation/Nintendo** —ordenación privada, texto no
público (`2055g-R2`)—. Un estudio **no puede demostrar que cumple una ley que no
existe**, pero **sí puede llegar a la certificación con el trabajo hecho y
documentado**. **Eso es el entregable.**

**Qué contiene el expediente, por versión publicada:**

1. **El criterio ELEGIDO Y DECLARADO**, porque no hay uno impuesto. Sólo existen
   dos citables: **WCAG 2.3.1** (≤ 3 destellos en cualquier segundo, con la
   excepción del área menor que el 25 % de 10 grados de campo visual) y el
   **japonés de broadcast** (**≤ 3 destellos rojos/s, ≤ 5/s de cualquier color,
   ningún destello > 2 s**). ⚠️ **Las fuentes del japonés discrepan entre 5/s y
   3/s: se cita la discrepancia, no un promedio** (`2055g-R2`).
2. **El corpus analizado y por qué es representativo:** lista de secuencias, con
   **los ajustes gráficos usados** (HDR sí/no, *bloom*, escala de resolución).
   🔴 **Sin los ajustes, el análisis no es reproducible y el expediente no vale.**
3. **La herramienta y su versión exacta**, con el *commit*:
   [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS) o su port
   [`tokoroten/iris-pse-detection`](https://github.com/tokoroten/iris-pse-detection)
   (**MIT**, 1.023/`f9c4c77baa38`) si el CI no compila C++.
4. **El veredicto por secuencia** en formato PASA/FALLA
   (`martinfrancois/seizurecheck`, **Apache-2.0**) **y la mitigación aplicada a
   cada FALLA**: reducción de amplitud, interruptor de efectos, o aviso.
5. **El aviso, y dónde está.** 🔴 **La lección de *Cyberpunk 2077*: una
   advertencia en el EULA no cuenta.** Tiene que estar **en el primer arranque y
   en el menú de accesibilidad**, y el expediente debe incluir **la captura que lo
   demuestra**.

**Entregable.** Un `photosensitivity-dossier/` por versión: criterio declarado +
corpus + versión de herramienta + veredictos + mitigaciones + captura del aviso.
🥇 **Mismo patrón que el `release-dossier/` de la `Receta 115`, y por la misma
razón: lo que se compra es poder DEMOSTRARLO después.**

### 🔵 `Receta 205` — **El *gate* de CI de destello, montado hoy con piezas permisivas** (Global)

**Dos horas de montaje, coste cero de licencia.** Para un estudio que todavía no
tiene nada:

1. **Captura** las secuencias candidatas (cinemáticas, pantallas de carga,
   habilidades con destello) a vídeo, con los ajustes gráficos de la
   `Receta 204.2`.
2. **Analiza** en el CI con
   [`tokoroten/iris-pse-detection`](https://github.com/tokoroten/iris-pse-detection)
   (**MIT**) — dependencia Python trivial — o con
   [`mateopinto56-go/media-qa`](https://github.com/mateopinto56-go/media-qa)
   (**MIT**, 1.068 B) si además quieres **cobertura de subtítulo (WCAG 1.2.2)** en
   la misma pasada.
3. **Convierte a veredicto** con
   [`martinfrancois/seizurecheck`](https://github.com/martinfrancois/seizurecheck)
   (**Apache-2.0**) y **rompe el build** cuando FALLE.
4. **Comprueba el lado del jugador** con
   [`Pi-0r-Tau/EPI-LENS`](https://github.com/Pi-0r-Tau/EPI-LENS) (**MIT**) si el
   título tiene *build* de navegador o portal web.

🔴 **Lo que NO hay que usar y por qué:**
[`rajathtirumangalam/flashlint`](https://github.com/rajathtirumangalam/flashlint)
es **GPL-3.0** (35.149 B) ⇒ **fuera de un entregable cerrado**;
[`rakeeb-hossain/PEAT_V2`](https://github.com/rakeeb-hossain/PEAT_V2) y
[`traceRERC/pseGuidelines`](https://github.com/traceRERC/pseGuidelines) **no
tienen fichero de licencia** ⇒ **se citan, no se incorporan**; y
[`dylanhthomas/peat-media-converter`](https://github.com/dylanhthomas/peat-media-converter)
es **CC0-1.0**, utilísimo para preparar medios, pero **no es un analizador**.
⚠️ **Y la advertencia que cierra el pass: `harding test` devuelve CERO repos
(`2055g-R3`), así que este *gate* NO reproduce el criterio HardingFPA que una
cadena de televisión aplicaría. Si el título lleva emisión o anuncio en TV, el
*gate* abierto NO es suficiente y hay que pagar la certificación propietaria.
Decírselo al cliente por adelantado es más barato que descubrirlo en el *flight
check* de la campaña.**

## 🧩 Recetas del cycle 56 (2026-12-17) — **el dinero del torneo**: `Receta 206`, `207` y `208`

### 🥇 `Receta 206` — **El torneo que PAGA: atar la estructura MIT a un ERP, porque el premiado es un proveedor** (Global; el eslabón que no existe en abierto)

**El problema, medido:** los eslabones 1-3 (inscripción, estructura, resultado)
tienen piezas permisivas y maduras; los eslabones 4-7 (bolsa, custodia, pago,
retención) **no tienen ninguna** (`prize pool escrow` = 0 con tres controles
positivos). **No se construye lo que falta: se RECATEGORIZA el acto.**

**Las piezas, con licencia y rama verificadas el 2026-12-17:**

1. [`slashinfty/tournament-organizer`](https://github.com/slashinfty/tournament-organizer)
   (**MIT**, `main`, 57 ★) — corre la competición y **emite el resultado
   ordenado**. Es la única del tier con empuje en 2026.
2. [`heroiclabs/nakama`](https://github.com/heroiclabs/nakama)
   (**Apache-2.0**, 🔴 rama **`master`**, 13.896 ★) — identidad del competidor,
   grupos y *leaderboard*. **El torneo cuelga de aquí.**
3. [`frappe/erpnext`](https://github.com/frappe/erpnext)
   (**GPL-3.0**, 🔴 rama **`develop`**, 42.244 ★) — **la pieza clave y la
   contraintuitiva**: cada ganador se da de alta como **proveedor (`Supplier`)**
   y el premio se emite como **`Payment Entry`** contra él.
4. [`DougButdorf/TaxClaw`](https://github.com/DougButdorf/TaxClaw) (**MIT**) —
   extracción local del documento fiscal del beneficiario.

**El cableado, concreto:**

```
tournament-organizer  --(standings JSON: [{player_id, rank}])-->  adaptador
        nakama        --(player_id -> identidad real + país)----->  adaptador
                                                                      |
                                      ERPNext REST: POST /api/resource/Supplier
                                      ERPNext REST: POST /api/resource/Payment Entry
                                                                      |
                                  retención, comprobante y libro de auditoría: GRATIS
```

**Por qué funciona:** un ERP ya sabe **pagar a N beneficiarios en M países con
retención y comprobante**. Son exactamente los cuatro eslabones que el tier
abierto de torneos no tiene, y **no hay que escribirlos**. 🔴 **Las dos cautelas,
dichas: (a) `ERPNext` es GPL-3.0 ⇒ el adaptador se despliega como servicio
separado, no embebido en el cliente de juego; (b) la rama es `develop`, no
`main`** — leer `/main/` da 404.

### 🥇 `Receta 207` — **El *gate* de elegibilidad del torneo: tres preguntas antes de abrir inscripciones** (por región, y el orden importa)

**El hallazgo que la motiva:** el riesgo no está donde el organizador mira. Las
tres preguntas, **en este orden**, porque la primera invalida a las otras dos:

1. **¿Tengo el permiso del *publisher*?** No es metafórico: es la **licencia
   única de competición comunitaria** de Riot (LoL ago-2026 / VALORANT jun-2026)
   o lo que corresponda al título. 🔴 **Es el permiso que de verdad hace falta, no
   lo da ningún Estado, y cambió en 2026 sin período transitorio.**
2. **¿De dónde sale la bolsa?** ⇒ **Si sale de las cuotas de inscripción, el
   evento se acerca a juego de azar en Norteamérica Y en Japón, por doctrinas
   distintas.** Mitigación idéntica en ambas: **las cuotas cubren sólo gasto
   operativo y la bolsa la financia el patrocinio.** En los estados restrictivos
   de EE. UU. esto no es prudencia, es requisito (bolsa de tercero patrocinador).
3. **¿Dónde está el JUGADOR?** No dónde está el organizador. **AL/AR** exigen
   bolsa ≥ 75 % de inscripciones (⚠️ dato de ≈1.170 días); **CA/CO/CT** piden
   registro; **Portugal** prohíbe; **Japón** puede exigir **visado** al jugador
   no residente para cobrar.

**Implementación mínima, con lo que hay:** una tabla de reglas por jurisdicción
evaluada en el alta, montada sobre el motor de flags que esta KB ya publicó en el
cycle 49 (`Receta 176` y siguientes). 📌 **La salida del *gate* no es
«permitido/prohibido»: es «permitido / permitido con bolsa de patrocinador /
permitido con registro / bloqueado», que son cuatro estados y no dos.**

### 🔵 `Receta 208` — **El detector de familia coordinada antes de adoptar una dependencia de nicho** (Global; sustituye y amplía a la `Receta 202`)

**Por qué hace falta otra:** la `Receta 202` (cycle 54) propuso el
`detector_sembrado.py`, cuyo discriminador decisivo es el **tallo cruzado de
vertical**. Este pass midió que **declara `LIMPIO` a 10 de 11 miembros de la
familia `stillfield`**, porque esa familia **no se plantilla sobre industrias
sino sobre palabras de PRODUCTO** (`-studio`, `-legal`, `bank`, `---Documents`).

**Los dos discriminadores que sí la cazan**, ya como código con self-test
(**33 aserciones**) en `compose/code/c56-el-dinero-del-torneo/sonda_y_detector.py`:

```python
colision_de_nombre(repos, minimo=3)     # el MISMO nombre bajo >=3 duenos distintos
sincronia_entre_duenos(repos, ventana)  # empujes a <=120 s entre duenos DISTINTOS
clasificar_familia(repos)               # FAMILIA_COORDINADA / _SOSPECHOSA / SIN_SENAL
```

**Evidencia sobre la que se calibró:** `stillfield` bajo **4 dueños**;
`stillfield-legal` bajo **2 dueños** creados con **146 s** de diferencia; y
`aliashifc/stillfield` ~ `AliveOrdinary/stillfield` empujando con **UN SEGUNDO**
de diferencia. Sobre los repos reales del plano: `SIN_SENAL_DE_FAMILIA`.

🔴 **La regla de salida se conserva del c54: ningún indicio condena en solitario.**
Y se añade una de publicación: **un repo citado sin `owner/` no es una dirección,
es una cadena** — el cycle 55 publicó `stillfield` así, y la cadena tenía once
dueños.

### 🧪 Y la corrección de instrumento que arrastra a todas las recetas de licencia

La sonda del cycle 55 recortaba el título MIT con `startswith(b'mit license')` y
**dejaba pasar `The MIT License`**, fabricando un disidente falso
(`teijo/jquery-bracket`: `1041 B`). Corregido: **bytes `1022` en 6/6**, hash
`21a2121221d2` en 5/6, y **desplegado `bccaa8b6c09f` en 6/6**. 📌 **Toda receta
de esta KB que cite el invariante MIT debe citar también SU CORTE: el c54 publicó
`1022` y el c55 `1023`, y la diferencia es el salto de línea final.**
