# `c61` — la cuenta que sobrevive a su dueño

Código del pass `cycle 61` (2026-12-24) de la KB de gaming.

## `sonda_nombre_canonico.py` — el test falsable de `61-L3`

**La lección:** un nombre de repositorio obsoleto **verifica en `git` y en `raw`**
(los dos siguen la redirección de GitHub en silencio) **y falla en
`search/repositories`** (que no la sigue). El «canal doble» git+raw da por bueno
un nombre muerto.

**Ejecutar:**

```sh
python3 -I sonda_nombre_canonico.py ente-io/ente   # esperado: DESACUERDO
python3 -I sonda_nombre_canonico.py ente/ente      # control positivo: ACUERDO
```

Si el primero da **ACUERDO**, la lección queda **refutada** para ese repo y hay que
decirlo en el pase siguiente. Si el control positivo da **DESACUERDO**, el canal de
búsqueda está roto y **la medición entera no vale** — es el control que
`enterprise` pase 67 enseñó a exigir.

**Dependencias:** `git`, `curl` y `gh` autenticado. No se ejecuta código de terceros.

## Lo que este pase NO ejecutó

Código de terceros **no ejecutado** (29.º pase). `ente/ente` se leyó como
documentación por bytes; **no se instaló, no se enlazó y no se corrió**. Es
AGPL-3.0: en este plano se lee como especificación, no como dependencia.

## ✅ Resultado de la ejecución real (2026-12-24, este mismo pase)

**Las dos ramas se ejecutaron y se comportaron como predijo el sobre:**

```
$ python3 -I sonda_nombre_canonico.py ente-io/ente
  git     OK             5d7fff2384
  raw     OK             LICENSE@main
  search  RECHAZADO      la API no conoce a ese propietario
VEREDICTO: DESACUERDO -> `61-L3` CONFIRMADA            (exit 1)

$ python3 -I sonda_nombre_canonico.py ente/ente
  git     OK             5d7fff2384
  raw     OK             LICENSE@main
  search  OK             ente/ente
VEREDICTO: ACUERDO (OK en los tres canales)            (exit 0)
```

🔑 **El mismo `HEAD 5d7fff2384` en los dos nombres prueba que es EL MISMO
repositorio**, y que la diferencia está sólo en qué canal sigue la redirección.
**Rama de prueba y control positivo, las dos ejecutadas: la lección no queda
declarada, queda medida.**
