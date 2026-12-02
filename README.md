---
industry: gaming
region: Global
updated: 2026-12-02
---

# 🎮 Gaming KB

> Knowledge base de la industria **Gaming** para Globant AI Studios.
> NPC agents, procedural content, soporte in-game, anti-cheat, game analytics,
> desde el cycle 13 la capa de **diálogo autorado, voz, moderación de chat y
> localización**, desde el cycle 14 la de **producción de assets** (malla, textura,
> rig, movimiento, música y SFX), desde el cycle 15 la **operativa de cara al
> jugador**, desde el cycle 16 el **plano de datos del jugador** y —desde el cycle
> 17— la **fábrica**: versionado de binarios, CI de build, caché de compilación,
> seguimiento de producción y automatización de QA. **Desde el cycle 19**, el
> **plano de decisión**: *remote config*, *feature flags*, asignación de
> experimentos, recomendación y valor del jugador — la capa que decide qué ve y
> qué paga cada jugador, y la que la regulación de 2026 persigue por su nombre.
>
>
> **Desde el cycle 20**, el **camino del dinero**: tienda y webshop D2C,
> validación de recibo, otorgamiento del derecho (*entitlement*), libro mayor de
> moneda virtual, y la entrega de lo comprado (parcheo diferencial, actualizador,
> tienda propia). Es la capa que **2026 abrió por ley en las cuatro regiones** —
> Japón MSCA, DMA, acuerdo CADE de Brasil, *Epic v. Apple*— y la primera capa de
> esta KB donde el entregable es **transaccional**: si falla, no se ve mal, se
> pierde dinero.
>
>
> **Desde el cycle 21**, el **plano del espectador**: cómo el juego llega a quien
> **no** lo está jugando — captura, encode, transporte, servidor de medios, cloud
> gaming y pixel streaming, espectador, clip automático, relato (*caster*) y
> archivo. Es la **primera capa de esta KB donde el copyleft es el default y no la
> excepción** (12 repos del lado píxel medidos, **cero permisivos**), y la primera
> donde el **gate de licencia y el gate regulatorio son la misma línea de
> pipeline**: la etiqueta de contenido sintético que exige China va embebida en el
> archivo, y el metadato se escribe **al encodear**.
>
> **Desde el cycle 22**, el **plano de la puerta**: quién puede jugar, con qué
> identidad, a qué **edad verificada** y con qué consentimiento. Es la capa que
> **las cuatro regiones legislaron en cuatro puntos distintos del stack** —NA en
> el sistema operativo, EMEA en el wallet del jugador, APAC en un registro
> estatal, LATAM en la plataforma con cuenta parental—, de modo que el *age gate*
> **no es un componente sino cuatro adapters detrás de una interfaz** (Receta
> 61). Y es la primera capa de esta KB donde **una norma nombra un repositorio**:
> el Annex A §A.8 del perfil europeo manda `longfellow-libzk-v1` y declara que
> cualquier otro sistema de prueba de conocimiento cero **no es conformidad**.
> Trae tres regímenes legales en un mismo stack obligatorio —spec **CC-BY-4.0**,
> bibliotecas **Apache-2.0/MPL-2.0**, apps **EUPL-1.2**— y el modo de falla
> cambia: si esta capa falla, no se ve mal, **nadie entra**.

>
> **Desde el cycle 23**, el **plano del dispositivo**: cómo el jugador **toca** el
> juego — entrada, mando, háptica, runtime XR, manos y ojos. Es la **primera capa
> de esta KB donde el estándar convergió SOLO**: OpenXR es Apache-2.0 y Khronos
> publica hasta la **suite de conformance** (`OpenXR-CTS`, 11.358 B), sin que
> ninguna norma lo obligue — al revés del cycle 22, donde la UE *nombraba* un
> repositorio. La fricción se movió al **objeto físico**: un mando inalámbrico
> necesita **cuatro homologaciones** (FCC · RED+EN 18031 · Giteki+PSE · ANATEL) y
> **ninguna región acepta el certificado de otra**, así que —a diferencia del age
> gate— **esto no se puede esconder detrás de una interfaz**: son cuatro
> expedientes. Y trae el primer reloj **ya vencido** de esta KB: el estudio que
> empaqueta Monado + SDL es **fabricante** bajo el CRA y reporta desde el
> **11-sep-2026**, mientras el upstream es *steward* y no entra hasta el
> **11-dic-2027, sin sanciones**.

> **Desde el cycle 24**, el **plano del cable**: cómo dos jugadores comparten un
> mismo estado — transporte, replicación, rollback, relay y sesión. Es la capa que
> **todo juego multijugador atraviesa sin excepción** y la que esta KB tenía más
> vacía: `netcode`, `rollback`, `replication` y `dedicated server` medían **cero
> ocurrencias en 23 passes**. Es la **primera capa donde la gran pregunta
> regulatoria de 2026 se respondió NO**: la ICE *Stop Destroying Videogames* llegó
> con **1.294.188 firmas verificadas** y la Comisión contestó el **16-jun-2026**
> que **no propondrá requisitos obligatorios**, sólo un **código de conducta
> voluntario** —no publicado a 2026-11-15—, así que el *apagado digno* del
> servidor es **diferenciador de producto, no requisito legal**. Y es la primera
> capa donde el riesgo medido no es conformidad ni homologación sino
> **supervivencia del proveedor**: **Hathora cerró el 5-may-2026** y **Rivet
> repivotó a infraestructura de agentes**, mientras las siete plataformas open
> source de la capa siguen en pie.

> **Desde el cycle 26**, el **plano del expediente**: el reporte, la cola, la
> clasificación, la decisión, los motivos y la apelación. Corrige el *"oferta
> cero"* que el cycle 15 declaró para soporte al jugador: **el cero es de la
> forma del producto, no de la oferta** — no hay mesa nativa de juegos, pero la
> mesa genérica es una de las capas permisivas más grandes de esta KB
> (`chatwoot`, 40.725 ★). Lo que de verdad no existe —ni genérico ni de juego—
> es **el expediente**: cola → revisor → motivos → apelación → rastro.

> **Desde el cycle 27**, el **plano del píxel**: del código fuente del shader al
> frame — lenguaje de shading, compilador, abstracción de API, acondicionamiento
> del asset, reescalado y porteo. Es la capa que **todo juego atraviesa en cada
> frame** y la que esta KB tenía más vacía (`bgfx`, `wgpu`, `SPIR-V`, `KTX`,
> `OpenColorIO`, `OpenUSD`, `DXVK`, `HLSL`, `FSR`, `Tracy`, `RenderDoc`,
> `meshopt`, `Draco`: **cero ocurrencias en 26 passes**; `shader` medía **1**, y
> era una palabra dentro de la descripción de un hub de links). Y es la **primera
> capa donde los estándares convergieron abiertos arriba y abajo con un CUELLO
> CERRADO en el medio**: el formato es abierto (SPIR-V, glTF, KTX2, MaterialX,
> OpenPBR, OpenUSD), el motor de render es permisivo (Godot, Filament, O3DE,
> bgfx, wgpu) y **el reescalado —la única pieza que decide si el juego corre—
> está íntegramente en manos de tres fabricantes de silicio**, con grants
> *binario-solamente*, prohibición de ingeniería inversa, un tope de
> responsabilidad de **US$10** (AMD) y una **cláusula de mayoría de edad**
> (NVIDIA). La salida medida es una sola y es la misma forma que el cycle 25
> encontró para cuRobo: **`NVIDIA-RTX/Streamline` (MIT) es la interfaz, y el
> permisivo vive en la interfaz, nunca en el motor.**

> **Desde el cycle 28**, el **plano del oído**: cómo un sonido se coloca en el
> espacio, se ocluye tras una pared, se propaga por una sala, se mezcla y llega al
> oído del jugador. Los cycles 13 y 14 cubrieron el audio **generado** (diálogo,
> voz, música, SFX) y el cycle 21 el audio **saliendo** del juego hacia el
> espectador; **el audio DENTRO de la escena no estaba** —`Wwise`, `FMOD`,
> `HRTF`, `ambisonic`, `occlusion`, `mixer`, `DSP`, `Atmos`: **23 de 24 sondas en
> cero literal**—. Es la **primera capa de esta KB donde el reparto open/cerrado
> se INVIERTE respecto del cycle 27**: lo permisivo está en el **motor**
> (`steam-audio`, Apache-2.0, 3.020 ★, que hace HRTF, oclusión y reflexiones) y lo
> cerrado está en la **herramienta de autoría** (Wwise, FMOD, CRIWARE), así que la
> regla no es *"lo permisivo vive en la interfaz"* sino **adoptá el middleware y sé
> dueño del espacializador** — y como `steam-audio` es *plug-in* de FMOD 2.0+ y
> Wwise 2023.1+, **las dos decisiones son independientes**. Es también la capa
> donde la **capa agéntica se fue entera a generar sonido**: 1.390 ★ del lado
> generación contra **18 ★** del lado runtime (`fmod-studio-mcp` 17, `wwise-mcp`
> 1), **asimetría de 77 a 1** y el hueco de producto más concreto del pass. Y es
> el **inverso exacto del cycle 25 frente al Art. 50**: aquel plano quedaba *"fuera
> de alcance"* por no generar contenido sintético; **éste genera audio sintético,
> que es materia central del marcado del Art. 50(2)**, cuyo plazo vence el
> **2-dic-2026**. Dos tiers quedaron **medidos como bloqueados y se escriben así**:
> la **propagación acústica** (no comercial de UNC, o GPL-3.0) y la **autoría**
> (no existe open source, ni genérico ni de juegos).

> **Desde el cycle 31**, el **plano del dictamen**: quién autoriza a **vender** un
> juego terminado en un territorio — clasificación por edad, certificación de
> plataforma y envío a tienda. Medido virgen antes de abrirlo (`certification`,
> `lotcheck`, `TRC`, `submission`, `age rating`, `IARC`, `USK`, `GRAC`: **cero
> ocurrencias en 30 passes**). Es la **primera capa de esta KB donde la oferta
> open source es función de la DISTANCIA AL VEREDICTO**: el envío está resuelto y
> es permisivo (**`fastlane`, 42.542 ★ MIT**, 9 repos), la declaración de edad se
> automatiza **sólo donde Apple o Google publicaron el campo** (4 servidores MCP
> MIT, el mayor vivo con **107 ★**) y la certificación de consola es
> **estructuralmente imposible** — y acá está el hallazgo que la flota debería
> heredar: **la cuarta clase de restricción del catálogo no es una licencia, es el
> SECRETO DEL REQUISITO.** Sony **TRC** y Nintendo **Lotcheck** están **bajo NDA**,
> así que el enunciado **no puede vivir en un repo público**: es la única vez en 31
> passes que esta KB declara un tier **imposible de llenar con open source**, y la
> causa **no caduca**. La hipótesis de entrada (*"el veredicto no se automatiza"*)
> quedó **refutada con evidencia**, y el límite real es más útil: **API de
> plataforma contra portal de Estado** (4 repos permisivos de un lado, **0** del
> otro, con la licencia sin jugar ningún papel). Y el movimiento regulatorio de
> 2026 apunta todo al mismo sitio: **el rating dejó de ser una etiqueta y pasó a
> ser un campo de API por SKU que bloquea el envío** —Apple a **cinco niveles** con
> cuestionario obligatorio desde el **2026-01-31**, **Texas SB 2420** exigiendo nota
> **por cada compra in-app**, y **PEGI clasificando por MODELO DE NEGOCIO** desde
> junio de 2026 (*paid random items* ⇒ **16**; *battle pass* ⇒ **12**, o **7** si el
> gasto viene apagado)—, mientras **Brasil, Indonesia y Corea** mudaron al Estado
> **de clasificar a AUDITAR** lo que el estudio declara.

> **Desde el cycle 32**, el **plano del torneo**: inscripción, siembra,
> estructura, reporte de resultado, clasificación, premio e integridad — quién
> autoriza **competir** y quién certifica un **resultado**. Medido virgen antes
> de abrirlo (`tournament` 1, `bracket` 1, `seeding`/`prize`/`referee`/
> `integrity`/`ESIC`/`JeSU`/`match-fix`/`start.gg`/`FACEIT`: **cero en 31
> passes**), distinguiendo lo que ya estaba: `matchmaking` 39 y `openskill` 27
> son del cycle 24, y `leaderboard` 24 es **estadística persistente, no llave de
> eliminación**. Es la capa donde **el motor de estructura está resuelto y es
> MIT** (`brackets-manager` 332 ★, `bracketeer` con 8 estructuras) y donde las
> **cuatro regiones regulan OBJETOS DISTINTOS** —Francia **el evento**
> (declaración previa + custodia parental de 1 año), Japón **el premio** (Ley de
> Primas y la licencia JeSU, con la propia CAA diciendo que **nunca fue
> requisito**), Corea **el contrato** (3 contratos estándar MCST), India **la
> inscripción en dos puertas en serie** (NSGA 2025 → OGAI, **90 días** que
> empiezan *después*), Brasil **la industria** (Decreto 13.138 del
> **14-oct-2026**) y EEUU **nada**: allí el deber vive en inmigración, impuestos
> y derecho de concursos—. 🔴 **Y por eso el patrón del cycle 22 NO sirve acá**:
> cuando las regiones regulan puntos distintos del mismo objeto, se resuelve con
> *una interfaz y cuatro adapters*; cuando regulan **objetos distintos**, son
> **cuatro productos**, y prometer uno es el error de arquitectura más caro del
> plano. Trae la **16ª lección** (Receta 95): **`sublee/trueskill`, 803 ★, sirve
> un BSD-3 impecable cuya PRIMERA sección veta el uso comercial de la marca
> —"Microsoft permits only Xbox Live games or non-commercial projects"— con el
> autor recomendando por escrito *"find another rating system"*, y el badge dice
> `NOASSERTION`.** Es el primer caso medido donde el grant **es permisivo,
> completo y válido** y el archivo **igualmente prohíbe el caso de uso**, por una
> vía que **no es el derecho de autor**: ningún canal de esta casa la detecta, y
> se encontró **leyendo el archivo hasta el final**. Remedio permisivo real:
> `openskill.py` (378 ★) y `openskill.js` (262 ★). La hipótesis de entrada
> —*"los Olympic Esports Games 2027 son el ancla institucional"*— quedó
> **refutada**: el COI y Arabia Saudí **terminaron la cooperación en oct-2025** y
> hoy **no hay sede ni fecha**, así que el plano **no tiene federación
> internacional** y el árbitro de facto es **ESIC, una asociación privada** — con
> sanciones públicas y detalladas y **cero instrumento open source** para
> producirlas.

> **Desde el cycle 33**, el **plano del PAGO AL CREADOR**: el dinero que **sale**
> hacia quien hizo el contenido — libro mayor, rail de payout, cribado del
> pagado, retención y reporte. Cierra el tramo que faltaba entre el *camino del
> dinero* (cycle 20, el dinero que entra) y *el invitado* (cycle 29, el UGC):
> esta KB sabía cobrar y sabía alojar mods, y **nunca supo PAGAR al modder**.
> Es el **primer plano donde las cuatro regiones imponen cuatro deberes de
> NATURALEZA DISTINTA** sobre un mismo hecho, y **sólo uno de los cuatro es
> "retener"**: NA retiene **24 %** y lo dispara **un formulario ausente**; EMEA
> **no retiene nada** y en cambio obliga a **DELATAR** con **retención de datos a
> DIEZ AÑOS** (el plazo más largo de toda esta KB); India retiene **0,1 %** —la
> tasa más baja— y aun así es el régimen más caro de implementar mal, porque el
> **2026-04-01 renumera 194-O dentro de la sección 393** y el riesgo es **de
> software, no fiscal**; y México decide **si el deber EXISTE** según **dónde
> está establecida la plataforma que paga**. El reparto de oferta es el hallazgo
> de mercado: el tier de dinero es **abundante y permisivo** (45.957 ★
> `hyperswitch`, 37.552 ★ `medusa`, 17.549 ★ `tigerbeetle`) y **nada de eso es de
> videojuegos**; lo que **sí** es de videojuegos —`nakama` 13.799 ★, `hiro`—
> gestiona la economía **virtual** y **no paga a una persona ni retiene un
> impuesto**; y el incumbente del plano, **mod.io, no se aloja**. ⇒ **lo abierto
> OPERA y NO DETERMINA EL DEBER**, y lo que determina el deber (Avalara *Agentic
> Tax and Compliance*, SAP Joule) **es propietario sin excepción medida**.
> 🔴 **La 17ª lección de licencia, y es la mejor de su clase:** el grant puede
> estar partido **por ARTEFACTO DE DISTRIBUCIÓN**. `apache/fineract` (**2.689 ★**)
> **no tiene fichero `LICENSE`** —ausencia probada, 12 nombres × 3 ramas, 404 en
> los 36— y sirve **dos grants paralelos**: `LICENSE_SOURCE` (12.315 B ·
> `7e3b13f42d05`) y `LICENSE_RELEASE` (12.387 B · `c86b4df35bc4`), **que difieren
> exactamente en `*The exceptions for source release*` vs `*...binary release*`**
> y traen **listas de excepciones de terceros distintas**. ⇒ **el objeto
> auditable no es el repo ni el commit: es LO QUE SALE EN EL PAQUETE** — y es
> **convención de la ASF**, así que **generaliza a todo proyecto Apache**.
> 🔴 **Y la decimoctava: el grant puede caerse por QUIÉN ERES COMERCIALMENTE.**
> `formancehq/stack` concede MIT sólo si *"(a) no usas `ee/` **y (b) no tienes
> cuenta registrada en nuestra oferta cloud**"*: **abrir una cuenta gratuita
> retira la concesión MIT sobre el código Community.** Primera partición por
> **estado de cuenta del licenciatario** del catálogo (las previas eran
> espaciales, por versión, nominales, por bandera de compilación y por rango de
> fechas). Usar **`formancehq/ledger`** (MIT limpio, 1.083 B · `439125693f50`),
> **no `stack`**.
> 🔴 **El contador de bytes muere EN LA LONGITUD CANÓNICA:** Apache-2.0
> byte-leída en 10 repos da **siete longitudes**, y en **11.358 B** —el ancla de
> esta casa— **hay DOS documentos**: `cfc7749b96f6` (`hyperswitch`, `openmeter`,
> `nakama`, `hiro`) y **`c95bae1d1ce0`** (`accountant24`). **Filtro, nunca
> veredicto, y ya tampoco ancla.**
> 🔵 **La cadena de control canónico ya cruza TRES industrias:** ese
> `cfc7749b96f6` es el mismo que `automotive-kb` registró para `driver-hours`,
> `traccar` y `nadir-core` y `education-kb` para `traccar` y `timefold` ⇒ **9
> repos / 3 industrias / un documento**. Y el AGPL `34.523 B · 0d96a4ff68ad` de
> `getlago/lago` **es byte-idéntico al de `OCA/fleet`** en automotive.

> **Último pass: 2026-12-01 (cycle 33).** (Los cycles **29** —*el plano del
> invitado*— y **30** —*el plano del final*— están registrados en
> `agents/trending.md`, `repos/trending.md` e `intel/trends.md`, pero **no dejaron
> blurb en este README**.)

## Estructura

```
gaming-kb/
├── agents/        # Agentes AI open source de la industria
├── repos/         # Repos MIT/Apache como punto de partida
├── verticals/     # Plataformas verticales customizables con AI
├── intel/         # Mercado, players, tendencias
├── compose/       # Recetas: cómo componer soluciones
└── ingest/        # Scripts de actualización automática
```

## Uso

1. **Nuevo engagement**: leer `intel/market.md` + `repos/foundations.md`
2. **Proponer solución AI**: `agents/top.md` + `compose/patterns.md`
3. **Mantenerse al día**: correr `ingest/update.sh` semanalmente

## Cómo leer esta KB

- **`agents/trending.md` y `repos/trending.md` son APPEND-ONLY.** Cada pass
  agrega una sección fechada arriba y conserva la historia debajo: la historia
  es el dato.
- **Toda licencia de esta KB está leída en bytes del archivo del repo**, no
  tomada del badge de la API. Las reglas de método viven en `agents/top.md` y el
  procedimiento ejecutable en `compose/patterns.md` → **Receta 20**.
  🔴 **Cinco cosas que esta KB aprendió a no confiar: el badge no es el grant,
  el conteo de bytes no es el grant, la rama default no es el repo, *el repo no
  es la organización* (cycle 12), y —desde el cycle 13— **la raíz no es el
  repo**: `meta-llama/PurpleLlama` tiene **14 archivos de licencia y 5 grants**,
  con la raíz **menos** libre que cuatro de sus subcarpetas, que son MIT.
  Y el grant puede estar **en el `README.md`** (`inkle/inky`: 2.758 ★, badge
  `null`, MIT verbatim en la prosa).** Un producto MIT puede tener al
  lado un repo auxiliar sin ningún grant (`TaloDev/hosting`), y un repo con
  **cero** archivos de licencia puede tener el grant **declarado en el README y
  alojado afuera** (`QwenLM/Qwen3`). **`enumeración = 0` es ambiguo, no
  negativo:** el procedimiento para resolverlo es la **Receta 30**.
  🔴 **Y la sexta, del cycle 14: el repo no es su clausura.** La restricción
  puede vivir **fuera del repo**, en una dependencia que sólo se nombra en la
  prosa del `README.md` — `microsoft/TRELLIS` y `TRELLIS.2` (**27.514 ★
  sumadas**) pasan los tres canales de esta casa como MIT limpias y sus tres
  renderers importan paquetes **no comerciales**. El procedimiento es el
  **canal 4** y la **Receta 36**.
  🔴 **Y la séptima, del cycle 22: el archivo de licencia no es la licencia.**
  Puede ser un **PUNTERO**: `paemuri/brdoc` (**206 B**) dice "ver
  `LICENSES/MPL-2.0.txt`" y además que **un aviso por archivo sobrescribe la
  raíz**; la spec de verificación de edad de la UE (**227 B**) sólo apunta a una
  URL de Creative Commons. Un lector que cuente bytes concluye "licencia corta
  tipo MIT" y se equivoca las dos veces. El procedimiento es el **canal 9** y la
  **Receta 63**. Corolario medido: **la confiabilidad del byte-count es por
  FAMILIA** — Apache-2.0 midió **8 pesos distintos en un solo pass** (9.452 a
  11.606), mientras **GPL-3.0 midió 35.149 B en tres repos independientes**.
  🔴 **Y la octava, del cycle 23: el archivo más CORTO puede ser el más
  RESTRICTIVO.** `Unity-Technologies/InputSystem` (**1.527 ★**, vivo) tiene el
  `LICENSE.md` **más corto de todo el catálogo —491 B—** y **no es open source**:
  es un **puntero a un destino propietario** (Unity Companion License) cuyo grant
  está condicionado a *"Unity-dependent projects"*. Orden medido en un solo pass:
  **491 B (propietario) < 884 B (Zlib, permisiva) < 1.064-1.131 B (MIT) <
  1.280/1.338 B (BSL-1.0) < 1.488/1.518 B (BSD-3)**. Y el otro extremo existe
  también: `hifihedgehog/PadForge` tiene **251.044 B** de `LICENSE` que son
  CC-BY-NC-SA-4.0 + un epígrafe + **4.700 líneas de manifiesto de atribución de
  terceros** — *NonCommercial*, es decir inusable, con push de ayer.
  🔵 **Y el corolario del método: BSL-1.0 midió 1.280 B y 1.338 B para un grant
  cuyo texto operativo es palabra por palabra idéntico** — los 58 B de diferencia
  son la línea de título y **el ancho de plegado de línea**. La varianza del
  byte-count puede ser **tipográfica**, no jurídica. El procedimiento del upstream
  inalcanzable es el **canal 10** y la **Receta 64**; el de no confundir un canal
  muerto con un recurso muerto, la **Receta 65**.
  🔴 **Y la novena, del cycle 24: el proveedor no es la licencia, y la licencia
  puede ser función de la VERSIÓN.** `Unity-Technologies/com.unity.netcode.gameobjects`
  (**2.3k ★**) es **MIT** (1.075 B) en `develop` y `release/1.0.0`, y **Unity
  Companion License** (501 B, propietaria, condicionada a *"Unity-dependent
  projects"*) en `release/2.0.0` y en **`develop-3.x.x`, que es la rama default**.
  La frontera está en la **v2.0.0** y **las dos licencias coexisten hoy** en el
  mismo repo. Las 23 particiones de grant catalogadas antes eran **espaciales**
  (repo, organización, subdirectorio, raíz, rama, archivo); ésta es **temporal**.
  Corolario obligatorio: **toda afirmación de licencia lleva la rama o la versión
  donde se midió** — *"NGO es MIT"* no es falso, es **incompleto**, y lo que falta
  invierte el veredicto. El procedimiento es el **canal 11** y la **Receta 68**.
  Y el mismo proveedor publica **MIT en el cable (v1)**, **UCL en el cable (v2/v3)**
  y **UCL en la entrada** (`InputSystem`, 491 B, cycle 23): no se puede decir
  "Unity es X".
  🔴 **Y la décima: un grant puede prohibir la competencia por escrito.**
  `FirstGearGames/FishNet` (**2.1k ★**, vivo) tiene una licencia propia de
  **3.640 B**, sin SPDX, cuyo §2.b dice que *"other products of like Software
  (explicitly **networking solutions**) may not use, reverse engineer, or
  implement Software in part or full"*. Un juego hecho con FishNet está permitido
  (§2.d); **un entregable de red para un cliente no**. Es el extremo opuesto de
  **FCL-1.0-MIT** (cycle 19), que *permite por escrito* los *"professional
  services provided to a licensee"*. **Las licencias de 2026 codifican el modelo
  de negocio del licenciante, a favor o en contra del integrador — y ninguna de
  las dos se detecta por peso de archivo.**
  🔵 **Y la corrección de instrumento del cycle 24: el conteo de bytes se mide
  sobre ARCHIVO, no sobre variable de shell.** `$(curl …)` **elimina los `\n`
  finales**, así que todo archivo terminado en salto de línea mide **un byte
  menos**: el primer barrido de este pass dio `open-match` = 11.344 B contra los
  **11.345 B** correctos del registro. **Un byte de diferencia no es deriva de
  licencia hasta haber descartado el idioma de la herramienta.** Y en el mismo
  pass, `SpacetimeDB` movió su **Change Date de 2031-11-20 a 2031-11-22** (v2.16.2
  → v2.16.3) **con el archivo en los mismos 42.562 B**: la licencia cambió de
  contenido **sin cambiar de tamaño**, de modo que un detector por `size` no ve
  nada. El reloj BUSL **es de la versión, no del proyecto**.
  🔵 **Y las tres formas de leer mal un grant, las tres cometidas y corregidas en
  el cycle 24 (Receta 69):** (1) **falso ENUM=0** — `lucasteles/Backdash` es MIT
  en un archivo llamado **`LICENCE.md`**, ortografía *británica*, invisible a una
  sonda que enumere sólo `LICENSE*`; (2) **falso UNKNOWN** — **el grant MIT puede
  no llevar título** y arrancar en `Copyright (c)` (`enet` 1.060 B,
  `godot-rollback-netcode` 1.062 B, `Facepunch.Steamworks` 1.065 B), así que hay
  que buscar la **cláusula operativa** y nunca el título; (3) **falso positivo** —
  el `LICENSE` de **216 B** de `gschup/ggrs` es un **puntero** que nombra *"Apache
  License"* y en realidad ofrece **dual MIT/Apache a elección del usuario**.
  🔴 **Y la undécima, del cycle 27: el número de ARCHIVOS de licencia no es el
  número de GRANTS, y se midió en las dos direcciones el mismo día.**
  `KhronosGroup/glslang` (**3.626 ★**, el compilador de shaders del sector) tiene
  **un archivo** de 54.615 B con **seis grants** adentro —3-Clause BSD, 2-Clause
  BSD, MIT, Apache-2.0 completo, **GPL-3 con excepción bison** y una **licencia
  NVIDIA de 2002** que cubre *el preprocesador*, con restricción de marca y
  *"No hardware is licensed hereunder"*—. `GPUOpen-Tools/compressonator`
  (**1.466 ★**) tiene **seis archivos** en un **directorio** llamado `license/`
  y **un solo grant**: MIT, con **cinco de los seis byte-idénticos**. Los dos son
  opacos al badge (`NOASSERTION` y `null`). **Contar archivos no responde la
  pregunta, y leer uno tampoco.** El procedimiento es el **canal 15** y las
  **Recetas 81 y 82**.
  🔴 **Y la duodécima: el grant puede traer su propia LISTA DE ALCANCE, y
  entonces la licencia es una pregunta de pertenencia a un conjunto.**
  `GPUOpen-LibrariesAndSDKs/FidelityFX-SDK` (**1.898 ★**, badge `null`, raíz
  `ENUM=0`) guarda el grant en `docs/license.md`, **65.681 B**, que abre con
  *"applies to all files **except as noted below**"*: el default es **binario
  solamente**, **sin ingeniería inversa** y con tope de **US$10**, y la excepción
  MIT enumera **943 archivos** —entre ellos **358 `.h` + 179 `.cpp` + 110
  `.hlsl`**— con **separadores `\` de Windows**, así que un matcher POSIX falla
  entero. **Saber si un archivo cualquiera es MIT exige una diferencia de
  conjuntos, no una lectura.**
  🔵 **Y la corrección de semáforo del cycle 27, que revisa 26 passes de esta
  KB: `NOASSERTION` no es una señal.** De las 9 piezas centrales del plano del
  píxel, **4 devolvieron `NOASSERTION`** y **2 de esas 4 eran impecables**
  (`google/shaderc` sirve Apache-2.0 **verbatim**; `wolfpld/tracy`, **17.199 ★**,
  un BSD-3 limpio con **un párrafo de prosa antes** del grant). Y al revés:
  `gfx-rs/wgpu` (**18.659 ★**) es **dual MIT/Apache a elección** y el badge dice
  un tranquilizador **`Apache-2.0`**, perdiendo justo el brazo que un integrador
  querría, mientras `o3de/o3de` es dual **declarado en prosa** y su badge dice
  `NOASSERTION`: **el mismo hecho jurídico, dos lecturas falsas del mismo
  canal.** 🟡 en `NOASSERTION` se lee **"hay que leer el archivo"**, nunca "hay un
  problema".
  🔴 **Y la decimotercera: hay licencias permisivas que NO SE PUEDEN NOMBRAR.**
  `PixarAnimationStudios/OpenUSD` (**7.683 ★**, rama `dev`) y `OpenSubdiv`
  (**3.092 ★**) usan la **Tomorrow Open Source Technology License 1.0**: es
  Apache-2.0 con la **Sección 6 (Trademarks)** distinta, se llamaba *"modified
  Apache 2.0"* y fue renombrada en USD **24.08** **porque la Apache Software
  Foundation pidió el cambio de nombre**; la revisión de Fedora de la época
  registra que **no estaba en SPDX**. **No restringe nada y no tiene
  identificador**: un SBOM que diga `Apache-2.0` ahí **está mal** y uno que diga
  `NOASSERTION` es correcto e inútil. Primera conformidad que esta KB mide rota
  por un grant **permisivo**. El procedimiento es la **Receta 83**.
  🔵 **Y el tercer modo del delta de 1 byte: el ERROR DE TIPEO en el grant.**
  `compressonator/license/sdklicense.txt` mide **1.097 B** contra los **1.098 B**
  de sus cinco hermanos byte-idénticos, y el `diff` es una línea:
  `…to whom the Software i` — **falta la `s` de "is"**. Tras el `\n` que come
  `$(curl …)` (cycle 24) y el ancho de plegado de BSL-1.0, **éste es el primero
  que está en el documento y no en el instrumento.** Un detector por `size` lo
  ve; un humano que lee "MIT" no lo ve nunca.
  🔴 **Y la decimocuarta, del cycle 28: la licencia puede ser una propiedad del
  BUILD, no del repo — y puede tener un carve-out TEMPORAL que el archivo no
  resuelve.** `leomccormack/Spatial_Audio_Framework` (**774 ★**, Aalto University)
  sirve 1.201 B que dicen que el software es **ISC por defecto**, *"since all of
  the core (non-optional) modules are licensed as such"*, pero que **habilitar
  ciertos módulos opcionales hace que el uso quede gobernado por la GNU GPLv2**:
  el mismo repo, en el mismo commit, es **ISC o GPL-2.0 según qué compiles**, y el
  objeto auditable es la **configuración de build** (declarada en
  `framework/include/saf.h`), no el repositorio. Y
  `alessandrofama/wwise-godot-integration` (**455 ★**) abre su `LICENSE` con
  *"Copyright (c) 2023 **Audiokinetic** — All work created by Alessandro Famà
  between **01.06.2023 and 08.08.2023**, inclusive, is copyrighted by
  Audiokinetic"* **y después** un MIT: saber qué líneas caen en esa ventana de 69
  días **exige `git log` por fecha**. Las 24 particiones de grant catalogadas
  hasta el cycle 27 eran espaciales, de versión o nominales; **éstas son la
  primera por bandera de compilación y la primera por rango de fechas.** El
  procedimiento es la **Receta 85**.
  🔵 **Y el cuarto modo del falso match por bytes, ahora ENTRE familias:**
  `FNA-XNA/FAudio` (**643 ★**) sirve **zlib** en **1.053 B** —dentro de la banda
  MIT de esta casa (**1.052–1.183 B**)— y además **escrito como comentario de C**,
  sin línea de título que detectar. La banda de bytes había fallado por arriba
  (T101) pero nunca había **alojado otra familia entera**. **Filtro, nunca
  veredicto.**
  🔴 **Y la decimoquinta, del cycle 31: la SIGLA no es la entidad, y una sigla
  contaminada puede dejar una afirmación sin verificar durante passes.**
  `ESRB` tiene **dos dueños** y en 2026 domina el **European Systemic Risk Board**
  (aviso **ESRB/2026/3**, riesgo cibernético de modelos frontera elevado a
  *'severe'*), no el *Entertainment Software Rating Board*. Eso **explica
  retroactivamente** por qué esta KB arrastra marcada como no verificable la
  afirmación de una política de clasificación de contenido IA de la ESRB en 2024:
  **el defecto estaba en la sonda, no en la fuente.** La afirmación **sigue sin
  verificar y sigue marcada**; la sonda correcta escribe **`"Entertainment
  Software Rating Board"` literal**. Se suma al registro de homónimos de la flota.
- **`curl` y `WebFetch` no son el mismo canal contra el mismo host.** Medido en el
  cycle 24: `github.com` responde **403 a `curl`** y **200 a `WebFetch`** (★,
  `archived`, rama default), mientras `raw.githubusercontent.com` responde **200 a
  ambos** y `api.github.com/repos/...` y `codeload.github.com` dan **403**. Antes
  de declarar un host política-muerto, **probar los dos canales**.
- **En la capa de modelos generativos, código y pesos son dos licencias
  distintas, en archivos con nombres distintos** (`LICENSE_weights`,
  `MODEL_LICENSE`, o un addendum dentro del propio `LICENSE`). Medición del
  cycle 14: **3 de 3** proyectos de audio con pesos licenciados aparte los
  tienen en **modo no comercial**.
- **Las oportunidades de `intel/market.md` están organizadas bajo un único
  encabezado `## Opportunities by region`** con una subsección por región
  (North America / EMEA / APAC / LATAM). **Los gaps se escriben como gaps**: un
  cero medido es información, un silencio parece cobertura.
- ⚠️ **"Gaming" es ambiguo en fuentes regulatorias**: las consultas con esa
  palabra devuelven la industria del **juego de azar**. El material de *iGaming*
  de esta KB está etiquetado como carril separado y **no debe mezclarse con
  videojuegos**. Para investigar la industria, el instrumento correcto dice
  **"video game"**.

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
## Pass cycle 34 (2026-12-02) — el plano del glifo

La capa que **dibuja** el idioma: cobertura de caracteres, *shaping*, subsetting
y horneado de atlas. La capa de **cadenas** ya estaba medida (cycles ≤ 33); ésta
estaba virgen por censo (`font` 0, `OFL` 0, `glyph` 0, `CJK` 0, `RTL` 0).

- **Clase de mecanismo de licencia NUEVA (T139):** la OFL-1.1 condiciona una **transformación del activo** (subsetear, convertir de formato), no su distribución ni su uso — y **el pipeline normal de cualquier juego ES esa transformación**.
- **El sustrato técnico es permisivo de punta a punta** y Globant puede embarcarlo entero; lo que está **vetado** es la herramienta de producto (`gamestringer`: *Source Available*, excluye a cualquier empresa **por nombre**).
- **Cuatro regiones, cuatro objetos jurídicos:** la **interfaz** (Quebec art. 52.1), la **información al consumidor** (Brasil CDC 31), el **expediente de aprobación** (China/NPPA) y la **lengua del contrato** (Corea).
- **Recetas 100-103.** Tendencias **T139-T145**.
