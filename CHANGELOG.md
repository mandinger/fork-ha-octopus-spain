# Cambios

## v20261229.1

El consumo diario ya no se queda parado cuando a Octopus le falta alguna hora.

### 🔧 Correcciones

- Si Octopus no publicaba una hora de un día, el consumo de ese día y de todos los siguientes dejaba de llegar al panel de Energía y a los gráficos. Ahora las horas que faltan se calculan con el total de ese día, en cuanto hay datos de días posteriores. Si la lectura real llega más tarde, sustituye al cálculo.
- A principios de mes se revisan los últimos **14 días** en lugar de 7, para recuperar lecturas que llegaron tarde o que se habían quedado fuera.

### Al actualizar

Los días que faltaban aparecen solos tras reiniciar Home Assistant, si son del mes en curso o de los últimos 14 días. Por ejemplo, para recuperar el 23 de diciembre, actualiza como tarde el 6 de enero.

Los sensores y controles no cambian.

## v20261227.1

La automatización que apaga aparatos mientras carga el coche ya no corta el lavavajillas a mitad de un programa. También corrige un error al actualizar la factura.

### 🍽️ Aparatos que no cortar a medias

En el nuevo ajuste **Aparatos que no cortar a medias**, elige el enchufe del lavavajillas o la lavadora y su sensor de potencia.

- Si está funcionando cuando el coche empieza a cargar, se queda encendido durante toda la carga. Su consumo se suma al del coche.
- Si no, se apaga y se vuelve a encender como los demás.
- Un programa se da por terminado tras **30 minutos** sin consumo, porque un lavavajillas puede pasar más de 20 así mientras seca. Puedes cambiarlo.

Los aparatos que ya tenías elegidos funcionan como antes. La [guía](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/README.md#apagar-aparatos-mientras-carga-el-coche) explica cada paso.

### 🔧 Correcciones

- Al renovar el enlace del PDF de la factura, a veces aparecía en el registro el error `Signature of the JWT has expired`. Ahora la sesión con Octopus se renueva antes de que caduque. Gracias a [@Falonsob86](https://github.com/Falonsob86) por encontrarlo y corregirlo ([#45](https://github.com/mandinger/fork-ha-octopus-spain/pull/45)).

### Al actualizar

HACS no actualiza los blueprints. Si ya usas esta automatización, ve a *Configuración → Automatizaciones y escenas → Planos* y, en el menú de los tres puntos del plano, impórtalo de nuevo. Conserva tus ajustes. Después, abre la automatización y añade el lavavajillas en el nuevo ajuste.

Los sensores y controles no cambian respecto a v20261226.4.

## v20261226.4

La automatización "solo horas solares" puede preparar la carga unos minutos antes, para aprovechar las horas solares desde el principio.

### ☀️ Minutos de antelación

Octopus tarda uno o dos minutos en planificar la carga. Con el nuevo ajuste **Minutos de antelación**, el objetivo sube antes de la hora de inicio y el coche puede empezar a cargar en cuanto empieza la ventana.

- El valor por defecto es **5 minutos**, y se puede poner de 0 a 60. Con 0 funciona como antes.
- Con más antelación de la necesaria, el coche puede empezar a cargar antes de la hora, a un precio más alto. La [guía](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/README.md#cuántos-minutos-de-antelación) explica qué valor elegir.

### Al actualizar

HACS no actualiza los blueprints. Si ya usas esta automatización, ve a *Configuración → Automatizaciones y escenas → Planos* y, en el menú de los tres puntos del plano, impórtalo de nuevo. Conserva tus ajustes y empieza a usar los 5 minutos.

Los sensores y controles no cambian respecto a v20261226.3.

## v20261226.3

Calcula cuánto cargará tu coche con los amperios que has elegido, y cuántos necesitas para aprovechar las horas solares.

### ⚡ Carga con tus amperios

Octopus planifica con la potencia del cargador que indicaste al conectar el coche, aunque luego la cambies. Si tu coche o cargador tiene en Home Assistant un sensor con los amperios elegidos, ahora puedes ver:

- **Amperios recomendados** para llegar al nivel que quieres antes de las 17:00.
- **Batería al acabar las horas solares** y **fin de carga estimado** con los amperios de ahora.
- Un **aviso** si el coche carga más despacio de lo que Octopus espera, porque su plan puede quedarse corto.

Se activa en las opciones de la integración, en _Estimación de la carga del coche_. La [guía](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/README.md#calcular-la-carga-con-tus-amperios) explica cada campo. Solo informa: no cambia nada en el coche ni en Octopus.

### 🔧 Correcciones

- La automatización "solo horas solares" podía cambiar el objetivo a tu mínimo mientras la integración se cargaba. **Si la usas, importa de nuevo su blueprint** con el botón de la [guía](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/README.md#automatizaciones-listas-para-usar).
- Guardar las opciones ya no recarga la integración dos veces.

### 📊 Panel de ejemplo

La pestaña "Coche" de [ha/dashboard.yml](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/ha/dashboard.yml) incluye estos datos. Si ya usas el panel, copia de nuevo esa pestaña.

### Al actualizar

Si tienes coche, las opciones de la integración muestran ahora un menú. El método de autenticación está en _Cuenta de Octopus_.

## v20261226.2

Una automatización nueva para no superar la potencia contratada y una guía de uso con capturas.

### 🔌 Apagar aparatos mientras carga el coche

Un blueprint (_plano_ en Home Assistant en español) apaga los enchufes, interruptores y aires acondicionados que elijas cuando el coche empieza a cargar en casa.

- Solo apaga lo que estaba encendido y, al terminar la carga, solo vuelve a encender eso.
- Los aires acondicionados vuelven al modo que tenían (calor, frío...).
- Recuerda qué tiene que encender aunque Home Assistant se reinicie o un enchufe se quede sin conexión.

No mide el consumo de la casa: actúa siempre que el coche carga. No elijas nada que deba estar siempre encendido, como un servidor, el router o un frigorífico.

[![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fmandinger%2Ffork-ha-octopus-spain%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Foctopus_spain_fork%2Fpause_switches.yaml)

### 📖 Guía de uso

El [README](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/README.md#guía-rápida) explica paso a paso, con capturas, cómo instalar el componente, crear el panel, controlar la carga del coche e importar cada automatización con un botón.

### Al actualizar

Los sensores y controles no cambian respecto a v20261226.1. Para usar la automatización nueva, impórtala con el botón de arriba: HACS no instala los blueprints.

Si vienes de una versión anterior, mira también [las notas de v20261226.1](https://github.com/mandinger/fork-ha-octopus-spain/releases/tag/v20261226.1).

## v20261226.1

La versión más grande hasta ahora: tu coche eléctrico, un comparador de tarifas y una estimación de la próxima factura.

### 🚗 Coche eléctrico (Intelligent Octopus Go)

Si tienes un coche o cargador conectado a Octopus, aparece solo, como un dispositivo propio.

- **Sensores:** estado, inicio y fin de la carga, energía prevista (separada en horas solares, otras horas y precio normal), batería, potencia y última carga.
- **Controles:** objetivo de carga, hora a la que debe estar listo, pausar la carga inteligente y "Cargar ahora" a precio normal.
- **Acciones** para tus automatizaciones: `set_charge_preferences` y `start_boost_charge`.
- **Blueprint "solo horas solares":** mueve el objetivo para que el coche cargue de 12:00 a 17:00, con un mínimo de batería que tú eliges.

Los controles se han probado en una cuenta real con un solo coche y sin cargador inteligente. Al parar "Cargar ahora", el coche puede tardar unos minutos en dejar de cargar. Si algo no funciona con el tuyo, [abre una incidencia](https://github.com/mandinger/fork-ha-octopus-spain/issues).

### 💶 Facturas y tarifa

- **Comparador de tarifas:** cuánto habrías pagado con cada tarifa que Octopus vende hoy, con tu consumo real.
- **Coste desde la última factura** y **estimación de la próxima**.
- Consumo del mes en punta, llano y valle.
- Facturas del último año, día del cargo y si está pagada.
- Fecha de renovación del contrato, crédito reembolsable y teléfono de averías de tu distribuidora.
- Blueprints para avisarte de una factura nueva o de la renovación del contrato.

El comparador, el coste y la estimación necesitan un contrato 2.0TD de precio fijo y sin autoconsumo.

### 📊 Panel de ejemplo nuevo

[ha/dashboard.yml](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/ha/dashboard.yml) tiene ahora cuatro pestañas (Resumen, Facturas, Contrato y Coche) y solo usa tarjetas incluidas en Home Assistant.

### 🔧 Correcciones

- "Consumo Último Día" marcaba de menos y se quedaba en desconocido cuando Octopus publicaba los datos tarde.
- Los totales diarios solo contaban uno de los tres periodos. Provocaba avisos falsos de "hourly/daily mismatch" en el registro.
- El calendario de festivos ya no bloquea el arranque de Home Assistant.

### ⚠️ Al actualizar

- Las entidades de cada cuenta se agrupan ahora en un dispositivo con el número de cuenta, la calle y el número. **Los `entity_id` no cambian**, así que tus paneles y automatizaciones siguen funcionando, pero los nombres que ves empiezan por el del dispositivo. Puedes renombrarlo.
- HACS no instala los blueprints. En *Configuración → Automatizaciones y escenas → Planos → Importar plano*, pega la dirección del que quieras:
  - Solo horas solares: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/solar_hours_only.yaml`
  - Factura nueva: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/new_invoice.yaml`
  - Renovación del contrato: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/contract_renewal.yaml`

Todos los detalles, en [docs/FEATURES.md](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/docs/FEATURES.md).
