# Automation Monitor

<p align="center">
  <img src="custom_components/automation_monitor/brand/icon.png" width="96" alt="Logotipo de Automation Monitor">
</p>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/v/release/olli-dot-dev/ha-automation-monitor)](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
![Maintenance](https://img.shields.io/maintenance/yes/2027.svg)

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Español** | [Euskara](README.eu.md)

Una integración personalizada ligera para Home Assistant (HACS) con dos
sensores estructurados: uno detecta ejecuciones fallidas de
automatizaciones a partir de los datos de traza, el otro señala de forma
proactiva las entidades usadas por tus automatizaciones/scripts/escenas
que se quedan `unavailable`, un tipo de fallo que el sensor basado en
trazas no puede ver en absoluto (ver Detección de entidades vinculadas no
disponibles). Además, avisos de reparación opcionales, activables por
separado para cada sensor (ver Avisos de reparación), historial en el
registro/la actividad para ambos, activado por defecto (ver Registro), y
una tarjeta de panel lista para usar con campos y filtros configurables
(ver Tarjeta de panel); nada de almacenamiento de datos más allá de eso.
El foco está en la detección y la exposición estructurada de los datos;
también puedes mostrarlos o reaccionar a ellos tú mismo (una tarjeta
Markdown con las plantillas Markdown más abajo, `auto-entities`, tus
propias automatizaciones, ...).

<img src="assets/card-overview.png" width="460" alt="Tarjeta de panel con automatizaciones fallidas y entidades vinculadas no disponibles">

Las notas de versión están en [CHANGELOG.md](CHANGELOG.md) (en inglés).

Complementa a [Watchman](https://github.com/dummylabs/thewatchman), que
revisa *estáticamente* las entidades/servicios que faltan en tu
configuración. Automation Monitor cubre la otra mitad: los errores *en
tiempo de ejecución*, cuando una automatización se ejecuta de verdad.

## En pocas palabras

Con una automatización pueden fallar dos cosas distintas, y esta
integración vigila ambas:

1. **«Se ejecutó y falló.»** Tu automatización se disparó de verdad y
   algo dentro salió mal (una luz no respondió, un paso lanzó un error).
   Como girar la llave del coche y oír toser el motor.
   → lo vigila **`sensor.failed_automations`**.
2. **«Ya está rota, solo falta la ocasión.»** Una luz, un interruptor u
   otro dispositivo que tu automatización *usa* está desconectado, pero
   ninguna automatización ha intentado usarlo todavía, así que *aún* no
   ha fallado nada. Como una rueda pinchada en un coche aparcado: ya está
   rota, solo que todavía no has salido a conducir para notarlo.
   → lo vigila **`sensor.linked_entities_unavailable`**.

Cada uno es un sensor propio y funcionan de forma totalmente
independiente: usa uno solo o los dos juntos:

| Sensor | Detecta | Ejemplo |
| --- | --- | --- |
| `sensor.failed_automations` | Una automatización se ejecutó y algo en ella dio error | Un paso de script llama a un servicio que falla |
| `sensor.linked_entities_unavailable` | Un dispositivo que una automatización *usaría* está desconectado, se haya ejecutado o no | Una luz Zigbee se cae de la red |

Ambos entregan datos (un sensor con una lista), no una reparación. Esta
integración nunca cambia nada en tu casa: solo observa e informa. Qué
haces con ese informe (una notificación, un panel, una automatización
de seguimiento) depende por completo de ti.

**Lo que no puede hacer:** detectar un error *antes* de que guardes (un
nombre de dispositivo mal escrito, un ajuste que no existe); eso es una
comprobación de configuración, y Ajustes → Sistema → Reparaciones de HA
(o Watchman, por separado) ya lo hace bien. Esta integración solo avisa
cuando algo ha fallado de verdad o ya está roto.

## ¿Por qué no usar simplemente Watchman / las reparaciones integradas de HA?

Ambos buscan problemas *antes* de que te encuentres con ellos, pero solo
errores de configuración **estáticos** (un nombre de servicio mal
escrito, una entidad que falta), la misma categoría que cubre
[Watchman](https://github.com/dummylabs/thewatchman). Automation Monitor
se ocupa de la otra mitad: problemas que solo aparecen **en tiempo de
ejecución**, con una configuración perfectamente válida: una plantilla
que da `None` según el estado actual, un `stop: ... error: true`
intencionado, una integración en la nube que falla por su propio
backend. La comparación completa, incluido en qué se diferencian los
avisos de reparación opcionales de esta integración (ver Avisos de
reparación más abajo) de los estáticos de HA, está en
[TECHNICAL.md](TECHNICAL.md#why-not-just-use-watchman--has-built-in-repairs)
(en inglés).

## Requisitos

- Home Assistant 2024.1 o posterior
- Para instalar desde el Marketplace: Home Assistant 2026.11 o posterior
  (integrado), o [HACS](https://hacs.xyz/) en versiones anteriores; no es
  necesario para una instalación manual

## Instalación

### Marketplace (Home Assistant 2026.11 y posterior)

Desde 2026.11, HACS viene integrado en Home Assistant como
**Marketplace**.

[![Abre tu instancia de Home Assistant y un repositorio en el Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=olli-dot-dev&repository=ha-automation-monitor&category=integration)

Automation Monitor está en el Marketplace, no hace falta un repositorio
personalizado. Haz clic en la insignia de arriba o búscalo a mano:

1. Ve a **Ajustes → Marketplace**
2. Busca **Automation Monitor**
3. Ábrelo y haz clic en **Instalar**

Si Home Assistant pide un reinicio en **Ajustes → Sistema →
Reparaciones**, reinicia una vez.

En Home Assistant anterior a 2026.11 con HACS: abre **HACS**, busca
**Automation Monitor**, descárgalo y reinicia.

### Manual

1. Copia la carpeta `custom_components/automation_monitor` en el directorio `config/custom_components/` de tu HA
2. Reinicia Home Assistant

## Configuración inicial

Tras la instalación y el reinicio:

1. Ve a **Ajustes → Dispositivos y servicios → + Añadir integración**
2. Busca **Automation Monitor** y haz clic
3. Confirma; no hace falta configurar nada para activarla

`sensor.failed_automations` y `sensor.linked_entities_unavailable`
aparecen de inmediato. Para cambiar cualquier ajuste más adelante, abre
la entrada de la integración y haz clic en **Configurar** (ver
Configuración).

## Tarjeta de panel

La integración trae su propia tarjeta de panel y la carga
automáticamente: sin descarga aparte ni recurso de panel manual. Tras
instalar o actualizar, recarga el navegador una vez (la tarjeta tiene la
misma versión que la integración).

Añádela con **Editar panel → Añadir tarjeta → Automation Monitor**, o en
YAML:

```yaml
type: custom:automation-monitor-card
```

Muestra las dos listas (automatizaciones fallidas, entidades vinculadas
no disponibles), un contador por sensor en la cabecera, las etiquetas en
pausa (ver Supervisión condicional) y un breve mensaje de «todo bien»
cuando no hay nada que informar. Al tocar una entrada se abre el editor
de la automatización (automatización fallida) o la página del
dispositivo (entidad no disponible).

Todo se puede configurar en el editor visual o en YAML:

<img src="assets/card-editor.png" width="420" alt="Editor visual de la tarjeta con la sección Filtros desplegada">

Todas las opciones son opcionales:

| Opción | Por defecto | Descripción |
| --- | --- | --- |
| `title` | `Automation Monitor` | Título de la tarjeta; `""` lo oculta |
| `sections` | `[failed, linked]` | Qué listas mostrar, en este orden |
| `failed_fields` | `[last_error_time, error_message]` | Líneas por automatización fallida, bajo su nombre: cualquiera de `entity_id`, `error_step`, `last_error_time`, `error_message`, `consecutive_failures` |
| `linked_fields` | `[unavailable_since, referenced_by]` | Líneas por entidad no disponible: cualquiera de `entity_id`, `state`, `unavailable_since`, `referenced_by` |
| `sort` | `newest` | `newest` (más recientes primero), `oldest` (más antiguas primero) o `name` |
| `time_format` | `relative` | `relative` («hace 5 minutos») o `absolute` |
| `max_items` | `0` | Máx. de entradas por lista, `0` = todas |
| `tap_action` | `default` | `default` (editor/página del dispositivo), `more_info` o `none` |
| `show_search` | `false` | Campo de búsqueda en la tarjeta, filtra mientras escribes |
| `show_paused_labels` | `true` | Mostrar las etiquetas condicionales en pausa |
| `show_reset_button` | `false` | Botón de restablecer por automatización fallida (llama a `automation_monitor.reset`) |
| `hide_if_empty` | `false` | Ocultar toda la tarjeta cuando no hay nada que informar |
| `empty_message` | - | Texto propio en lugar del mensaje de «todo bien» |
| `failed_entity` / `linked_entity` | `sensor.failed_automations` / `sensor.linked_entities_unavailable` | Solo si has renombrado los sensores |

**Filtros**: todos se combinan con Y; los patrones de entidad son
entity_ids con `*` como comodín, como lista o separados por comas:

| Opción | Se aplica a | Descripción |
| --- | --- | --- |
| `include_entities` | ambos | Solo estas entidades (la automatización, o la entidad no disponible) |
| `exclude_entities` | ambos | Ocultar estas entidades |
| `labels` | ambos | Solo entradas con al menos una de estas etiquetas (IDs de etiqueta; entidad o su dispositivo) |
| `exclude_labels` | ambos | Ocultar entradas con una de estas etiquetas |
| `search` | ambos | Filtro de texto fijo sobre nombre, entity_id y texto del error / automatizaciones que la usan |
| `error_contains` | fallidas | Solo fallos cuyo mensaje de error contenga uno de estos textos |
| `min_consecutive_failures` | fallidas | Solo fallos con al menos este número de fallos seguidos |
| `min_unavailable_minutes` | vinculadas | Solo entidades no disponibles durante al menos este tiempo |
| `referenced_by` | vinculadas | Solo entidades usadas por automatizaciones/scripts/escenas que coincidan |

Una tarjeta limitada a una lista, filtrada a las automatizaciones que
coinciden, con todos los campos, horas absolutas y el campo de búsqueda:

<img src="assets/card-filtered.png" width="460" alt="Tarjeta filtrada con una automatización fallida, todos los campos y un campo de búsqueda">

Ejemplo: una tarjeta por zona de la casa, solo lo que lleva un rato
roto, oculta cuando todo está bien:

```yaml
type: custom:automation-monitor-card
title: Jardín
include_entities: automation.jardin_*, switch.jardin_*
min_unavailable_minutes: 60
failed_fields: [error_step, last_error_time, error_message]
show_reset_button: true
hide_if_empty: true
```

Los textos de la tarjeta están en inglés y alemán, según el idioma de
tu perfil; en otros idiomas la tarjeta se muestra en inglés.

## Uso

Una vez instalados, los dos sensores funcionan de forma pasiva: no hay
que activar nada a mano en el día a día:

- **`sensor.failed_automations`** refleja en su atributo `automations`
  las automatizaciones que están fallando; ver Tarjeta de panel arriba, o
  Automatización de notificación recomendada / Plantillas de tarjeta
  Markdown abajo, para formas listas para usar de mostrarlo en un panel o
  como notificación
- **Una automatización consolidada con varios disparadores
  independientes** (por ejemplo, una automatización que reacciona por
  separado a la presencia, un mando y la posición del sol mediante un
  `choose:`) puede aparecer varias veces a la vez en `automations`: una
  entrada por cada disparador que está fallando, no una por
  automatización. Una ejecución correcta en un disparador *distinto* ya
  no borra el fallo aún registrado de otro disparador solo porque
  compartan el mismo entity_id
- **`sensor.linked_entities_unavailable`** refleja en su atributo
  `entities` las entidades usadas por tus automatizaciones/scripts/escenas
  que llevan inaccesibles más tiempo que el umbral configurado
- Con la **supervisión condicional**, ambos sensores muestran además las
  etiquetas en pausa en su atributo `paused_labels` (ver Configuración →
  Supervisión condicional)
- Llama a `automation_monitor.reset` para borrar una entrada de fallo (o
  varias) atascada sin esperar a un reinicio o a una nueva ejecución
  correcta (ver Acciones)
- Llama a `automation_monitor.rebuild_linked_entities` justo después de
  editar el contenido de un script, para aplicar el cambio de inmediato
  en lugar de esperar a la reconstrucción periódica de seguridad (ver
  Acciones)
- **Un reinicio de Home Assistant restablece ambos sensores**: no hay
  persistencia entre reinicios, a propósito.
  `sensor.failed_automations` empieza vacío (solo reacciona a un nuevo
  disparo, no a lo que ya estaba roto antes). En
  `sensor.linked_entities_unavailable`, un dispositivo que lleva días
  roto normalmente tiene que esperar *de nuevo* el umbral completo tras
  un reinicio, porque la mayoría de las entidades reciben una marca de
  tiempo nueva de su integración al arrancar HA.

## Clasificación de fallos

Solo los errores reales de ejecución cuentan como «fallidos»: se lee el
resultado `script_execution` de la traza de HA, no se compara texto de
los registros. Una acción `condition:` que no se cumple a mitad de
ejecución *no* es un fallo (comportamiento previsto); un
`stop: ... error: true`, una excepción no controlada o un paso que usó
`continue_on_error: true` para tragarse un error real *sí* lo son. La
tabla completa de valores de `script_execution` y el razonamiento de
cada uno están en [TECHNICAL.md](TECHNICAL.md#failure-classification)
(en inglés), incluido por qué hicieron falta pruebas reales para
acertar: un primer intento de distinguir «parada intencionada» y
«aborto real» solo a partir de los datos de traza resultó ser erróneo.

Clasificar una ejecución como fallo no implica necesariamente avisar de
inmediato: un segundo ajuste independiente, el umbral de fallos
seguidos (por defecto 1, es decir, aviso al primer fallo), decide
cuántos fallos *consecutivos* necesita una automatización antes de que
`sensor.failed_automations` la muestre de verdad, con una excepción
opcional por entidad para dispositivos especialmente inestables. Ver
Configuración.

Un tercer mecanismo, separado: los **textos de error ignorados** (Ajustes
generales), una lista de fragmentos de texto que se comparan con el
mensaje de error de un fallo. Si alguno coincide, esa ejecución se trata
como si nunca hubiera ocurrido (sin cambio en el contador, sin aviso),
aunque sea un fallo real. Útil para un error concreto y conocido que
aparece de vez en cuando (por ejemplo, un error de conexión transitorio
de un dispositivo concreto) y que quieres silenciar sin perder la
vigilancia de todas las *demás* formas en que esa automatización podría
fallar, a diferencia de excluir toda la automatización (ver Configuración
→ Automatizaciones) o toda una entidad/dispositivo (ver Configuración →
Entidades).

Usa la API de trazas de HA en lugar de analizar mensajes de registro
(frágil: texto libre, depende del idioma, cambia entre versiones de HA);
cómo está implementado y qué revisar primero si deja de funcionar en una
futura versión de HA está en [TECHNICAL.md](TECHNICAL.md#data-source)
(en inglés).

## Detección de entidades vinculadas no disponibles

Un segundo sensor independiente para un tipo de fallo que el sensor
basado en trazas de arriba no puede ver en absoluto: una llamada de
servicio dirigida a una entidad que está `unavailable` (por ejemplo, un
dispositivo Zigbee/Wi-Fi que no responde) se omite en silencio en el
reparto de servicios de HA, sin error en la traza, aviso en el registro
ni ninguna otra señal. Por eso este sensor actúa de forma proactiva en
lugar de esperar a que una automatización se ejecute y falle: busca
todas las entidades usadas por tus automatizaciones, scripts y escenas,
vigila su estado y señala las que llevan `unavailable` de forma continua
(**no** `unknown`, que a menudo es legítimo, por ejemplo justo después de
un reinicio) más tiempo que un umbral configurable (15 minutos por
defecto).

Cómo se resuelven exactamente las entidades (también a través de
objetivos de dispositivo/área), cómo se mantiene actualizado el mapa de
referencias y el razonamiento de cada opción de Configuración de abajo
están en
[TECHNICAL.md](TECHNICAL.md#linked-entity-unavailability-detection-mechanism)
(en inglés).

## Configuración

Haz clic en **Configurar** en la entrada de la integración (Ajustes →
Dispositivos y servicios → Automation Monitor) para abrir un menú con
cuatro entradas (Ajustes generales, Entidades, Automatizaciones,
Supervisión condicional):

![Menú de opciones: Ajustes generales, Entidades, Automatizaciones](assets/options-menu.png)

### Ajustes generales

Ajustes que no son claramente de una entidad o una automatización: el
umbral de `linked_entities_unavailable` (ver Detección de entidades
vinculadas no disponibles), las etiquetas excluidas (afectan a *ambos*
sensores a la vez; más abajo se explica en qué se diferencia de los
ajustes por entidad/automatización), si se abre un aviso de reparación
por sensor (ver Avisos de reparación), el umbral global de fallos
seguidos y los textos de error ignorados (para ambos, ver Clasificación
de fallos).

![Pantalla de ajustes generales](assets/options-general.png)

### Entidades

Ajustes a nivel de entidad: se eligen aquí y los valores se introducen
en una segunda pantalla, porque los selectores de HA no tienen un único
elemento para «entidad + número»:

![Pantalla de ajustes de entidades](assets/options-entities.png)

- **Entidades ignoradas**: solo afecta a
  `sensor.linked_entities_unavailable` (ver Detección de entidades
  vinculadas no disponibles)
- **Entidades con umbral de fallos seguidos propio**: solo afecta a
  `sensor.failed_automations`: sustituye el valor global de Ajustes
  generales para las automatizaciones que usan esa entidad concreta;
  útil para un dispositivo inestable concreto (por ejemplo, un punto
  débil de la red Zigbee) sin subir el umbral para todas las
  automatizaciones. Los detalles de coincidencia y qué pasa con varias
  excepciones están en
  [TECHNICAL.md](TECHNICAL.md#per-entity-streak-threshold-override)
  (en inglés).

### Automatizaciones

Ajustes a nivel de automatización, con el mismo esquema que Entidades
(primero elegir, luego pantalla de detalle):

![Pantalla de ajustes de automatizaciones](assets/options-automations.png)

- **Omitir automatizaciones desactivadas**: solo afecta a
  `sensor.linked_entities_unavailable` (ver Detección de entidades
  vinculadas no disponibles)
- **Automatizaciones con exclusión individual por sensor**: elige aquí
  las automatizaciones y luego indica en la siguiente pantalla de qué
  sensor(es) debe excluirse cada una. A diferencia de una etiqueta
  excluida (Ajustes generales, siempre excluye de *ambos* sensores), así
  una automatización puede excluirse de uno solo: por ejemplo, una
  automatización conocida por ser inestable excluida de
  `sensor.failed_automations`, mientras sus entidades siguen vigiladas
  por `sensor.linked_entities_unavailable` (otras automatizaciones pueden
  usar las mismas entidades).

### Supervisión condicional

Etiquetas cuyas automatizaciones/entidades/dispositivos solo se vigilan
**mientras un sensor tiene un estado concreto**: elige aquí las
etiquetas y luego introduce en la siguiente pantalla el sensor y el/los
estado(s) de cada una.

Caso típico: al salir de casa se apagan varios enchufes inteligentes.
Cada automatización que usaba un dispositivo conectado a uno de ellos
(HomePods, ...) aparecía como fallida, y los propios dispositivos como no
disponibles, aunque en realidad no había nada roto. Pon una etiqueta como
«Depende de la presencia» en esas automatizaciones (y/o en los
dispositivos), vincúlala por ejemplo a `binary_sensor.home_occupied` =
`on`, y simplemente no se comprueban mientras no haya nadie en casa.

Mientras la condición de una etiqueta **no** se cumple, todo lo que la
lleva se trata exactamente como una etiqueta excluida (Ajustes
generales), en ambos sensores:

- **Automatización con la etiqueta**: sus ejecuciones no se clasifican
  (`sensor.failed_automations`) y no se usa como fuente para
  `sensor.linked_entities_unavailable`. Los fallos ya registrados se
  borran en cuanto la condición deja de cumplirse; por ejemplo, un fallo
  causado porque el enchufe se apagó unos segundos antes de que la
  presencia pasara a «fuera».
- **Entidad o dispositivo con la etiqueta**: no lo vigila
  `sensor.linked_entities_unavailable`.

Cada etiqueta tiene su propio sensor y estado(s), así que distintas
etiquetas pueden ir ligadas a distintos sensores, por ejemplo:

| Etiqueta | Sensor | Vigilado mientras |
| --- | --- | --- |
| Depende de la presencia | `binary_sensor.home_occupied` | `on` |
| Oficina | `binary_sensor.office_occupied` | `on` |
| Casa de vacaciones | `person.alex` | `home`, `holiday_home` |

Detalles:

- Los **estados** son estados en bruto, no los mostrados/traducidos
  (`on`/`off`, `home`/`not_home`, ...). Se pueden indicar varios,
  separados por comas: la condición se cumple si el sensor está en
  cualquiera de ellos.
- **Varias etiquetas condicionales** en un mismo objeto: solo se vigila
  mientras se cumplen *todas* sus condiciones.
- **Sensor no disponible, desconocido o inexistente**: la supervisión
  sigue activa (fail-open), para que un sensor de presencia averiado no
  pueda desactivarla en silencio para siempre.
- **Periodo de gracia** (5 minutos por defecto, 0 lo desactiva): cuando
  la condición vuelve a cumplirse, `sensor.failed_automations` sigue
  ignorando durante ese tiempo las automatizaciones con la etiqueta; los
  dispositivos que vuelve a encender el mismo evento de «llegada a casa»
  necesitan un momento para arrancar, y las automatizaciones de llegada
  que los usan fallarían justo en ese intervalo. Solo empieza con un
  cambio real de *no cumplida* a *cumplida*; no cuando el sensor pasa de
  un estado permitido a otro (por ejemplo `home` → `holiday_home`), ni
  tras un reinicio de Home Assistant.
  Para `sensor.linked_entities_unavailable`, el umbral normal de no
  disponibilidad hace el mismo papel: cuenta desde el momento en que se
  reanudó la supervisión, no desde el último cambio de estado del
  dispositivo (quizá no disponible desde hace horas).
- Cambiar una etiqueta en una automatización/entidad/dispositivo tiene
  efecto en la siguiente ejecución (automatizaciones fallidas) o en la
  siguiente reconstrucción del mapa de referencias (entidades vinculadas,
  ver Acciones), igual que con las etiquetas excluidas.
- **Ver qué está en pausa**: ambos sensores tienen un atributo
  `paused_labels` con los nombres de las etiquetas condicionales que no
  se vigilan ahora mismo (lista vacía cuando se comprueba todo). En
  `sensor.failed_automations` incluye también las etiquetas que siguen
  en el periodo de gracia, y se actualiza solo cuando este termina. Útil
  para distinguir «0 fallos» de «0 fallos, pero parte de la casa no se
  está comprobando», por ejemplo en una tarjeta Markdown:

  ```jinja
  {% set paused = state_attr('sensor.failed_automations', 'paused_labels') %}
  {% if paused %}En pausa: {{ paused | join(', ') }}{% endif %}
  ```
- **Registro**: un fallo o una entidad no disponible que desaparece
  porque su supervisión se ha pausado se anota como «no longer monitored
  for now (conditional monitoring paused)», no como «recovered»/«became
  available again»; en realidad no se arregló nada (ver Registro).

## Avisos de reparación

Dos interruptores independientes en Ajustes generales (ver
Configuración), desactivados por defecto: uno para
`sensor.failed_automations` y otro para
`sensor.linked_entities_unavailable`. Activa uno, los dos o ninguno: no
se afectan entre sí.

Aparecen en **Ajustes → Sistema → Reparaciones**, solo visibles para
administradores, a diferencia de la notificación persistente (campana) a
la que sustituyen (ese componente de HA no permite dirigirse a usuarios
o administradores concretos; por qué eso importaba lo suficiente como
para abandonarla del todo está en
[TECHNICAL.md](TECHNICAL.md#repairs-issues-internals), en inglés).

![Vista de reparaciones: un aviso abierto de Automation Monitor](assets/repairs-overview.png)

Un aviso por cada automatización fallida / entidad vinculada no
disponible en ese momento, no una tarjeta combinada como con la antigua
notificación. Encaja con cómo la página de Reparaciones ya muestra varios
avisos, como filas separadas que se pueden descartar una a una:

- Se crea en cuanto se señala una automatización/entidad, se actualiza
  en su sitio con cada fallo posterior (nuevo mensaje de error/marca de
  tiempo; el issue_id no cambia, así que es la misma fila, no una nueva
  que se acumula) y se borra automáticamente cuando se resuelve: una
  ejecución correcta, la entidad vuelve a estar disponible o la acción
  `reset` la borra (ver Acciones). También se borra cuando la
  supervisión condicional pausa la automatización/entidad (ver
  Configuración → Supervisión condicional).
- Al abrir un aviso se ve todo el detalle, incluido un enlace directo al
  editor de la automatización (o, para una entidad vinculada, a la
  página de su dispositivo) y, para una entidad vinculada, qué
  automatizaciones/scripts la usan:

  ![Detalle de un aviso de reparación, con enlace al editor de la automatización](assets/repairs-detail.png)

- Desactivar un interruptor borra de inmediato todos los avisos abiertos
  de ese sensor, aunque hubiera alguno abierto.
- Guardar *cualquier* opción (incluso una sin relación, como el umbral)
  **no** borra avisos ya abiertos que siguen siendo ciertos: cada
  sincronización solo toca los avisos con el prefijo de su propio
  sensor y compara con lo que el sensor informa en ese momento, en lugar
  de borrarlo todo y empezar de cero.
- **«Ignorar» en un aviso** lo oculta de la lista principal de
  reparaciones sin borrar nada y, al contrario de lo que cabría esperar,
  *sigue* oculto aunque el mismo problema se actualice repetidamente
  (nuevo mensaje de error/marca de tiempo con cada fallo). Solo vuelve a
  aparecer cuando el aviso se borra de verdad y se crea de nuevo más
  tarde, es decir, la automatización/entidad tiene que recuperarse
  realmente al menos una vez antes de volver a fallar. Cómo se comprobó
  en el código fuente de HA está en
  [TECHNICAL.md](TECHNICAL.md#what-ignorierenignore-on-an-issue-actually-does)
  (en inglés).

La gravedad es siempre `warning` (no `critical`): un problema real que
merece una mirada, pero nada que haya tumbado HA. Solo detección, como
los sensores: no se ofrece ningún proceso de reparación, el aviso solo
apunta al mismo problema que el sensor ya registra; usa el enlace al
editor, arregla la automatización/el dispositivo, y el aviso desaparece
solo cuando se resuelve.

Está pensado como una vista rápida para administradores, siempre activa
si quieres, no como un aviso push al móvil; para eso, ver Automatización
de notificación recomendada más abajo, que puedes usar junto a estos
interruptores (no entran en conflicto: uno abre una entrada en
Reparaciones, el otro envía una notificación push por cada fallo nuevo).

## Registro

Ambos sensores escriben una entrada en la página integrada **Ajustes →
Actividad** de HA (llamada **Registro** en versiones antiguas de HA; la
entrada de la barra lateral se renombró en una versión más reciente del
frontend, pero la página y la URL siguen siendo `logbook`), una vez por
cada *transición* real entre señalado y resuelto, no en cada
actualización repetida de un aviso ya abierto, para que se lea como
historial real y no como ruido:

- `sensor.failed_automations`: «**\<nombre\>** failed: \<mensaje de error\>» /
  «**\<nombre\>** recovered»
- `sensor.linked_entities_unavailable`: «**\<nombre\>** became unavailable
  (referenced by an automation/script/scene)» / «**\<nombre\>** became
  available again»

Si una entrada desaparece solo porque la supervisión condicional la ha
pausado (ver Configuración → Supervisión condicional), la entrada dice
en su lugar «no longer monitored for now (conditional monitoring
paused)», y el evento `automation_monitor_failure_resolved`/
`automation_monitor_linked_entity_available` correspondiente lleva
`reason: monitoring_paused` (si no, `reason: resolved`), de modo que tus
propias automatizaciones que escuchan esos eventos pueden distinguir
ambos casos.

Activado por defecto e independiente de los interruptores de avisos de
reparación de arriba (Ajustes generales): puedes tener historial de
actividad sin avisos de reparación, o al revés. Sin configuración, igual
que las entradas de registro `automation_triggered` integradas de HA.

## Idioma

Inglés, alemán, francés, español y euskera (`en`/`de`/`fr`/`es`/`eu`)
por ahora; el alemán fue el primero en añadirse, a petición de un
usuario germanohablante al que le costaba seguir las notificaciones
(entonces solo en inglés). Sigue automáticamente el idioma del sistema de
HA (Ajustes → Sistema → General → Idioma, `hass.config.language`): no hay
nada que configurar. Para cualquier otro idioma se usa el inglés.

Los nombres de entidad, el diálogo de opciones y los títulos y
descripciones de los avisos de reparación pasan todos por el sistema de
traducción integrado de HA; nada especial, aunque el texto de los avisos
se genere en tiempo de ejecución a partir de datos reales (mensaje de
error, marca de tiempo, enlace) en lugar de texto fijo de formulario.
Cómo funciona y por qué sustituyó a un enfoque propio anterior está en
[TECHNICAL.md](TECHNICAL.md#language-mechanism) (en inglés). Los
*nombres* de entidades/automatizaciones y los propios mensajes de error
nunca se traducen (son tus propios datos, o el texto de error de otra
integración).

Añadir otro idioma: crea `translations/<lang>.json` siguiendo
`translations/en.json`; cubre a la vez los nombres de entidad, el
diálogo de opciones y el texto de los avisos de reparación, sin ningún
mecanismo aparte que actualizar.

## Acciones

`automation_monitor.reset` borra los fallos registrados sin esperar a un
reinicio ni a que cada automatización vuelva a funcionar; además pone a
cero su contador de fallos seguidos (ver Configuración / Clasificación
de fallos), para que no se vuelva a señalar inmediatamente en el
siguiente fallo:

- Sin objetivo: borra todos los fallos registrados.
- `entity_id: automation.xyz`: borra todas las entradas de esa
  automatización, si las hay; una automatización consolidada con varios
  disparadores independientes (ver Uso arriba) puede tener varias a la
  vez.

`automation_monitor.rebuild_linked_entities` reconstruye de inmediato el
mapa automatización/script/escena → entidad usada del sensor de
entidades vinculadas, en lugar de esperar a la reconstrucción periódica
de seguridad cada 20 minutos. Sin objetivo ni campos; útil justo después
de editar el contenido de un script o una escena (por qué los scripts y
las escenas lo necesitan en particular está en Detección de entidades
vinculadas no disponibles).

## Actualización

¿Instalado con HACS (recomendado, ver Instalación)? HACS crea su propia
entidad de actualización para cada repositorio que gestiona, incluidos
los personalizados; busca una entidad del tipo
`update.automation_monitor_update` (el nombre exacto puede variar), que
puede instalar de verdad la nueva versión, a diferencia de una entidad
propia que consultaba GitHub y que este proyecto incluía antes
(eliminada en v0.9.0 precisamente por eso; ver CHANGELOG). También
puedes mirar directamente en el panel de HACS.

¿Instalado a mano (sin HACS)? No hay ninguna detección automática de
actualizaciones: sigue la
[página de versiones](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
o [CHANGELOG.md](CHANGELOG.md), y repite los pasos de la instalación
manual con la nueva versión cuando quieras actualizar.

## Automatización de notificación recomendada (solo documentación, no forma parte de la integración)

¿Quieres una notificación push en el móvil en lugar de (o además de) los
interruptores de avisos de reparación integrados (ver Avisos de
reparación arriba)? Usa esto: un aviso de reparación solo lo ven los
administradores y está en Ajustes → Sistema → Reparaciones, no llega
como push al móvil. Solo se dispara cuando el número de fallos *sube*
(un fallo realmente nuevo), no en cada escritura de estado ni cuando el
número baja por un restablecimiento o un reintento correcto. Compara la
lista `automations` con su valor anterior para que la notificación solo
incluya las entradas nuevas, aunque lleguen varios fallos en la misma
actualización.

```yaml
triggers:
  - trigger: state
    entity_id: sensor.failed_automations
condition: >
  {{ trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}
actions:
  - variables:
      previous_ids: >
        {{ trigger.from_state.attributes.automations
           | default([]) | map(attribute='entity_id') | list }}
      new_failures: >
        {{ trigger.to_state.attributes.automations
           | rejectattr('entity_id', 'in', previous_ids) | list }}
  - repeat:
      for_each: "{{ new_failures }}"
      sequence:
        - action: notify.notify  # sustitúyelo por tu destino de notificación, p. ej. notify.mobile_app_tu_movil
          data:
            title: "Automatización fallida: {{ repeat.item.name }}"
            message: >
              {{ repeat.item.error_message }}
              ({{ repeat.item.error_step }}, {{ repeat.item.last_error_time }})
mode: queued
```

Sustituye `notify.notify` por un destino de notificación concreto (p.
ej. `notify.mobile_app_tu_movil`). `mode: queued` para que los fallos
que llegan muy seguidos reciban cada uno su propia notificación en lugar
de cancelarse entre sí.

## Plantillas de tarjeta Markdown (solo documentación, no forma parte de la integración)

Una alternativa a la Tarjeta de panel de arriba: tarjetas Markdown
sencillas con plantillas, si prefieres construir la vista tú mismo.
Muestran los mismos datos.

```yaml
type: markdown
content: >
  {% for a in state_attr('sensor.failed_automations', 'automations') %}
  **{{ a.name }}** - {{ a.last_error_time }}
  {{ a.error_message }}

  {% endfor %}
```

Una variante más detallada, compartida por el miembro de la comunidad
ArnaudFeld
([foro smarterkram.de](https://community.smarterkram.de/t/automation-monitor-neue-hacs-integration-fuer-fehlgeschlagene-automationen/551/8),
en alemán): un título con el número actual de fallos, un bloque por
automatización fallida (nombre, entity_id, paso con error, marca de
tiempo con formato, mensaje de error) y un mensaje de éxito cuando no
hay nada que informar (textos en alemán, adáptalos):

```yaml
type: markdown
content: >
  {% set monitor_entity = 'sensor.failed_automations' %}
  {% set failed_list = state_attr(monitor_entity, 'automations') %}
  {% if failed_list is defined and failed_list and failed_list | length > 0 %}
    # 🚨 Fehlgeschlagene Automatisierungen ({{ failed_list | length }})

    {% for item in failed_list %}
      ### ❌ {{ item.name }}
      * **Entität:** `{{ item.entity_id }}`
      * **Fehler-Schritt:** `{{ item.error_step }}`
      * **Zeitpunkt:** {{ as_timestamp(item.last_error_time) | timestamp_custom('%d.%m.%Y um %H:%M Uhr') }}

      > **Fehlermeldung:**
      > `{{ item.error_message }}`

      ---
    {% endfor %}
  {% else %}
    # ✅ Automatisierungs-Monitor

    🎉 **Alles super!** Aktuell wurden keine fehlerhaften Automatisierungen erfasst.
  {% endif %}
```

El mismo patrón para el sensor de entidades vinculadas, con su atributo
`entities`:

```yaml
type: markdown
content: >
  {% for e in state_attr('sensor.linked_entities_unavailable', 'entities') %}
  **{{ e.name }}** - no disponible desde {{ e.unavailable_since }}
  Usada por: {{ e.referenced_by | join(', ') }}

  {% endfor %}
```

## Contribuir

Las notas de implementación y la verificación del comportamiento interno
de HA detrás de las decisiones no evidentes de este código están en
[TECHNICAL.md](TECHNICAL.md) (en inglés).

1. Haz un fork del repositorio
2. Coloca `custom_components/automation_monitor` en el `config/custom_components/` de tu HA
3. Reinicia Home Assistant tras cambiar cualquier archivo `.py`; recargar
   la integración desde Ajustes → Dispositivos y servicios **no** basta,
   porque una recarga vuelve a ejecutar el módulo ya importado en lugar
   de leerlo de nuevo del disco
4. Ejecuta `pytest` (antes `pip install -r requirements_test.txt` si hace falta) antes de abrir un PR
5. Abre un pull request

## Licencia

[MIT](LICENSE)
