# Cambios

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
- HACS no instala los blueprints. En *Ajustes → Automatizaciones → Blueprints → Importar blueprint*, pega la dirección del que quieras:
  - Solo horas solares: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/solar_hours_only.yaml`
  - Factura nueva: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/new_invoice.yaml`
  - Renovación del contrato: `https://github.com/mandinger/fork-ha-octopus-spain/blob/main/blueprints/automation/octopus_spain_fork/contract_renewal.yaml`

Todos los detalles, en [docs/FEATURES.md](https://github.com/mandinger/fork-ha-octopus-spain/blob/main/docs/FEATURES.md).
