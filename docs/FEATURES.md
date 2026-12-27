# Funcionalidades — Octopus Spain Fork

Referencia completa de todo lo que expone la integración. La actualización de datos se realiza cada **2 horas** contra la API GraphQL de Octopus Energy España (Kraken). La autenticación puede ser por **API key** (recomendado) o email/contraseña; ver [README](../README.md#configuración).

Cada cuenta es un dispositivo en Home Assistant, con el número de cuenta, la calle y el número como nombre, y agrupa todas sus entidades. Home Assistant muestra ese nombre delante del de cada entidad; si prefieres uno más corto, renombra el dispositivo. Los `entity_id` incluyen el número de cuenta, p. ej. `sensor.tarifa_a_12345678`, y nunca la dirección.

## Saldos

| Entidad | Estado | Notas |
|---|---|---|
| `sensor.octopus_solar_wallet_<cuenta>` | Saldo de la Solar Wallet (€) | Solo con valor real si tienes Solar Wallet |
| `sensor.octopus_octopus_credit_<cuenta>` | Crédito Octopus (€) | Referidos y bonificaciones |

## Última factura

**Sensor agregado** `sensor.octopus_last_invoice_<cuenta>`: estado = importe (€). Atributos: `Emitida`, `Inicio cargos`, `Total bruto`, `Total neto`, `Impuestos`, `Importe facturado`, `ID`, `PDF` (URL remota firmada), `PDF caduca`, `PDF expirada`, **`PDF local`** y **`PDF local path`**.

**Sensores individuales** (`sensor.octopus_last_invoice_<campo>_<cuenta>`): `invoiced_amount`, `gross_total`, `net_total`, `tax_total` (€); `issued`, `earliest_charge_at` (fecha); `id` (texto); `pdf` (ver abajo).

### PDF de la factura (copia local permanente)

La URL de PDF que devuelve la API es un enlace firmado de S3 **que caduca a los pocos minutos**. Para resolverlo, la integración **descarga el PDF automáticamente** en cada actualización (mientras la URL sigue siendo válida) y lo guarda en:

```
config/www/octopus_spain_fork/<cuenta>/invoice_<id>.pdf
```

Home Assistant lo sirve en una URL permanente: `/local/octopus_spain_fork/<cuenta>/invoice_<id>.pdf`.

- El sensor `..._pdf_...` pasa a estado `downloaded` cuando existe la copia local; atributos `local_url`, `local_path`, `url` (remota), `expires_at`, `is_expired`.
- La copia sobrevive a reinicios y no se vuelve a descargar si ya existe; los PDF de facturas anteriores se eliminan al descargar la nueva.
- ⚠️ **Privacidad**: todo lo que hay en `config/www` se sirve **sin autenticación** a cualquiera que alcance tu instancia. Las facturas contienen datos personales (nombre, dirección, CUPS).
- Nota: si `config/www` no existía al arrancar HA, la URL `/local/...` devuelve 404 hasta el siguiente reinicio (la integración crea la carpeta automáticamente).

Ejemplo en una tarjeta Markdown:

```yaml
type: markdown
content: >-
  [📄 Última factura]({{ state_attr('sensor.octopus_last_invoice_a_12345678', 'PDF local') }})
```

### Servicio `octopus_spain_fork.download_invoice`

Fuerza la (re)descarga del PDF de la última factura. Campo opcional `account` (número de cuenta); sin él, descarga para todas las cuentas.

```yaml
service: octopus_spain_fork.download_invoice
data:
  account: "A-12345678"
```

## Tarifa y contrato

| Entidad | Estado | Atributos |
|---|---|---|
| `sensor.octopus_tariff_<cuenta>` | Nombre de la tarifa | `code`, `full_name`, `valid_from`, `valid_to`, `cups`, `status`, `supplier_change_in_progress` |
| `sensor.octopus_energy_price_<cuenta>` | Precio energía P1 con impuestos (€/kWh) | Listas completas P1..Pn con/sin impuestos, `margin_term` |
| `sensor.octopus_current_price_<cuenta>` | **Precio Actual** (€/kWh) del periodo 2.0TD vigente | `period` (P1/P2/P3), `without_taxes`. Se recalcula cada hora (cambio de periodo) usando [tariff-td](https://pypi.org/project/tariff-td/); solo se crea en tarifas de 3 periodos |
| `sensor.octopus_p1_price_<cuenta>` | Precio Punta con impuestos (€/kWh) | `period`, `without_taxes`, `with_taxes` |
| `sensor.octopus_p2_price_<cuenta>` | Precio Llano con impuestos (€/kWh) | `period`, `without_taxes`, `with_taxes` |
| `sensor.octopus_p3_price_<cuenta>` | Precio Valle con impuestos (€/kWh) | `period`, `without_taxes`, `with_taxes` |
| `sensor.octopus_power_price_<cuenta>` | Precio potencia P1 con impuestos | Listas completas, `daily_fee` |
| `sensor.octopus_surplus_price_<cuenta>` | Compensación de excedentes (€/kWh) | Solo se crea si tu contrato la tiene |
| `sensor.octopus_contracted_power_<cuenta>` | Potencia contratada P1 (kW) | `p1`, `p2`, `all_periods` |
| `sensor.octopus_cups_<cuenta>` | CUPS | `status`, `self_consumption` (diagnóstico) |

Si la API no devuelve los datos de contrato, estos sensores aparecen como *no disponibles* y se recuperan en el siguiente ciclo.

## Facturas, coste y contrato

| Entidad | Estado | Atributos |
|---|---|---|
| Facturas del Último Año | Suma de las facturas de los últimos 365 días (€) | `invoices`: la lista con `issued`, `from`, `to` y `amount` |
| Cargo de la Última Factura | Día en que se cobra en el banco | `amount`, `issued`, `paid` |
| Coste desde la Última Factura | Lo que llevas gastado desde la última factura (€) | `first_day`, `last_day`, `days`, `kwh`, `energy_cost`, `power_cost` |
| Próxima Factura Estimada | Importe previsto de la próxima factura (€) | `first_day`, `last_day` |
| Consumo Punta / Llano / Valle del Mes | kWh de cada periodo en el mes natural | `previous_month`, `last_day`, `last_day_kwh` |
| Renovación del Contrato | Día en que se renueva el contrato | `days_left`, `next_tariff_code`: la tarifa a la que pasarías |
| Teléfono de Averías | El de tu distribuidora, para cortes de luz (diagnóstico) | `company` |
| Crédito Reembolsable | Saldo que puedes pedir que te devuelvan (€, diagnóstico) | `can_request`, `reason` |

- **Los datos de consumo llegan con unos dos días de retraso**: `last_day` indica hasta qué día están incluidos. El primer día o dos del mes, el consumo del mes aparece como desconocido.
- El coste incluye energía, potencia, cuota diaria e impuestos. La estimación añade el alquiler del contador y supone que el resto del mes será como los días conocidos y que la factura cubre un mes. Con pocos días se desvía más: a mitad del periodo, un 10 % arriba o abajo es normal. Hacen falta al menos 5 días de datos.
- Los abonos de Intelligent Octopus Go no se descuentan, porque Octopus los devuelve aparte.
- El coste y la estimación tienen los mismos requisitos que el comparador de tarifas: contrato 2.0TD de precio fijo y sin autoconsumo.

### Avisos

Dos blueprints en [blueprints/automation/octopus_spain_fork](../blueprints/automation/octopus_spain_fork/), que se copian en `config/blueprints/automation/octopus_spain_fork/`. Por defecto crean una notificación en Home Assistant; puedes elegir otra acción, como un aviso en el móvil:

- **new_invoice.yaml**: cuando Octopus emite una factura, con el importe y el día del cargo.
- **contract_renewal.yaml**: unos días antes de la renovación del contrato (30 por defecto).

## Comparador de tarifas

Calcula cuánto habrías pagado con cada tarifa que Octopus vende hoy, usando tu consumo real en punta, llano y valle del último año (o desde que hay datos).

| Entidad | Estado | Atributos |
|---|---|---|
| Tarifa Más Barata | La tarifa más barata para tu consumo. Si es la tuya, `Actual (<nombre>)` | `is_current`, `code` y `tariffs`: la lista completa con `cost` y `difference` en € |
| Ahorro con Otra Tarifa | Euros que habrías ahorrado con la mejor alternativa. **Negativo: tu tarifa es más barata** | `first_day`, `last_day`, `days`, `punta_kwh`, `llano_kwh`, `valle_kwh` |

- Los importes son del periodo indicado en los atributos, no anuales, e incluyen energía, potencia, cuota diaria e impuestos. No incluyen el alquiler del contador ni los abonos de Intelligent Octopus Go.
- Tu tarifa se calcula con su precio actual durante todo el periodo.
- Supone que consumes a las mismas horas. Una tarifa como Octopus Go puede salir mejor si mueves consumo al valle.
- Solo compara tarifas para el hogar de precio fijo que cualquiera puede contratar. Quedan fuera las indexadas, las de empresa, las de socios (p. ej. Unicaja) y las que exigen placas solares o batería.
- Se crea solo con un contrato 2.0TD de precio fijo y sin autoconsumo, y necesita al menos 30 días de datos. Se actualiza una vez al día.

## Ciclo de facturación y previsión de pago

| Entidad | Estado | Atributos |
|---|---|---|
| `sensor.octopus_next_billing_date_<cuenta>` | Próxima fecha de facturación | `period_start`, `period_end`, `is_fixed`, `period_start_day` |
| `sensor.octopus_next_payment_amount_<cuenta>` | Importe previsto del próximo pago (€) | `date` |

En cuentas con facturación flexible la API devuelve nulo y el sensor queda *no disponible* (comportamiento esperado).

## Estadísticas de energía

La integración no ofrece consumo en tiempo real: importa retroactivamente los datos horarios en el sistema de estadísticas de Home Assistant, reimportando el mes natural en curso en cada ciclo para corregir horas publicadas con retraso.

| Estadística | `statistic_id` | Uso en Panel de Energía |
|---|---|---|
| Consumo Electrico | `octopus_spain_fork:energy_consumption_<cuenta>` | Consumo de red |
| Excedente Solar | `octopus_spain_fork:energy_export_<cuenta>` | Retorno a la red |

- Ambas son sumas acumuladas horarias en kWh.
- El sensor de excedentes **solo se crea si la cuenta tiene Solar Wallet**. Como la API omite las horas sin producción (noche), esas horas se rellenan con 0 tras confirmarlas contra los totales diarios.
- **Backfill histórico**: en instalaciones nuevas (sin estadísticas previas) se importan hasta **365 días** de histórico horario, en bloques de 30 días. Las series existentes nunca se retro-rellenan (corrompería las sumas acumuladas).
- Atributos de diagnóstico: `current_month_imported_total_kwh`, `api_data_through`, `hours_not_yet_available`, `current_month_zero_filled_hours`, etc.

## Consumo del último día

`sensor.octopus_last_day_consumption_<cuenta>` ("Consumo Último Día"): total en kWh del último día con datos, con el atributo `Fecha`. Útil para tarjetas y automatizaciones sin pasar por estadísticas.

## Coche eléctrico (Intelligent Octopus Go)

Si tienes un coche o cargador conectado a Octopus, aparece como un dispositivo propio en Home Assistant. No hay que configurar nada, y sin coche no se crea ninguna entidad.

| Entidad | Estado | Atributos |
|---|---|---|
| Estado | Qué está haciendo el coche (ver abajo) | `octopus_state`: el estado original de Octopus |
| Carga inteligente | Encendido mientras Octopus tiene un tramo inteligente en marcha | |
| Inicio de carga, Fin de carga | La carga en curso o, si no hay, la siguiente | `type`: `smart` o `boost` |
| Energía prevista | kWh que quedan en el plan | `solar_hours_kwh`, `other_hours_kwh`, `boost_kwh` y `slots` (la lista de tramos) |
| Batería | Nivel en %, si el coche lo comunica | `reported_at` |
| Potencia de carga | kW, si el coche lo comunica | `reported_at` |
| Última carga | kWh de la última carga terminada, según Octopus | `start`, `end`, `type`, `battery_added`, `battery_level`, `problems` |

Valores de **Estado**:

| Valor | Significado |
|---|---|
| `smart_charging` | Carga inteligente en marcha |
| `scheduled` | Carga inteligente programada para más tarde |
| `ready` | Conectado y sin nada programado |
| `boosting` | "Cargar ahora": carga inmediata a precio normal |
| `paused` | Carga inteligente en pausa |
| `unplugged` | Desenchufado o fuera de casa (Octopus no los distingue) |
| `connection_lost` | Octopus ha perdido la conexión con el coche o cargador |
| `setting_up` | Alta del coche sin terminar |
| `needs_attention` | Hay que revisar el coche en la app de Octopus |

Se actualiza cada 3 minutos. El cambio al empezar o terminar un tramo se refleja en el momento exacto.

### Qué precio paga cada carga

A diciembre de 2026, según la [web de Octopus](https://octopusenergy.es/tarifa-intelligent-go) (consulta tu contrato):

- **Carga inteligente de 12:00 a 17:00** (horas solares, hora peninsular): 0,068 €/kWh. Es `solar_hours_kwh`.
- **Carga inteligente a otras horas**: 0,13 €/kWh. Es `other_hours_kwh`.
- **"Cargar ahora"**: el precio normal de tu tarifa. Es `boost_kwh`.

⚠️ El precio reducido es **solo para el coche**. A diferencia del Reino Unido, el resto de la casa paga su precio normal también durante una carga inteligente.

### Controles

Están en la sección *Configuración* del dispositivo. Por eso no les afectan las órdenes para una habitación entera, como "apagar todo". Solo aparecen los que Octopus permite para tu coche.

| Control | Qué hace |
|---|---|
| Objetivo de carga | Nivel de batería al que llegar, todos los días. Con un cargador que no conoce el nivel se llama **Carga a añadir** |
| Listo a las | Hora a la que el coche debe estar cargado: de 04:00 a 11:00, cada media hora |
| Permitir carga inteligente | Apagado, Octopus deja de controlar la carga |
| Cargar ahora a precio normal | Empieza a cargar en el momento. Al apagarlo, vuelve la carga inteligente |

- **Octopus elige las horas**, no tú: solo se puede cambiar cuánto cargar y para cuándo.
- ⚠️ **El objetivo también es el límite del propio coche.** Con un objetivo del 60 %, el coche tampoco pasará del 60 % en un cargador de carretera.
- Cada cambio se envía una sola vez. Si Octopus lo rechaza, verás el motivo. Si no responde, mira el estado al cabo de un minuto antes de repetirlo.
- El nuevo plan tarda uno o dos minutos en aparecer.
- Al apagar "Cargar ahora", el coche puede seguir cargando unos minutos. Si cambias el objetivo justo después, comprueba que se mantiene: Octopus puede volver al anterior.

### Acciones

**`octopus_spain_fork.set_charge_preferences`** cambia el porcentaje, la hora o las dos cosas a la vez:

```yaml
action: octopus_spain_fork.set_charge_preferences
data:
  device_id: <tu coche>
  percentage: 80
  ready_by: "07:30:00"
```

**`octopus_spain_fork.start_boost_charge`** carga ahora, a precio normal, hasta una hora (`end_time`) **o** hasta un nivel (`percentage`). Sin ninguno de los dos, sigue hasta el límite del coche:

```yaml
action: octopus_spain_fork.start_boost_charge
data:
  device_id: <tu coche>
  percentage: 90
```

### Estimación con los amperios reales

Octopus planifica con la potencia del cargador que indicaste al conectar el coche, y su API no permite cambiarla. Si luego cambias los amperios en el coche, su plan ya no se ajusta a la realidad. Sobre todo se nota si cargas **más despacio**: el plan se queda corto y el coche no llega al objetivo.

Si tienes en Home Assistant un sensor con los amperios elegidos en el coche o en el cargador, la integración puede hacer el cálculo con la potencia real. Se activa en *Configuración → Dispositivos y servicios → Octopus Spain (Mandinger Fork) → rueda dentada → Estimación de la carga del coche*. Cada campo se explica en la [guía del README](../README.md#calcular-la-carga-con-tus-amperios).

| Entidad | Estado | Atributos |
|---|---|---|
| Fin de carga estimado | Cuándo llegaría al nivel que quieres, aunque sea después de las 17:00 | `start` |
| Batería al acabar las horas solares | Nivel a las 17:00 | |
| Amperios recomendados | Los mínimos para llegar a tiempo, sin pasar de tu máximo. 0 si ya ha llegado | `reaches_target`: si bastan |
| Carga más lenta de lo planificado | Problema si el coche está enchufado y su potencia es menor que la de Octopus | `car_kw`, `octopus_kw` |

- El cálculo es para las horas solares en curso o, después de las 17:00, para las del día siguiente. Supone que el coche carga sin pausas desde las 12:00, o desde ahora si ya han empezado.
- Cuenta con que un 10 % de la energía se pierde al cargar.
- Solo informa: los amperios se cambian en la app del coche. Antes de subirlos, comprueba que la casa no superará la potencia contratada.
- Funciona con un coche por integración, y Octopus tiene que conocer el nivel y la capacidad de la batería.

### Cargar solo en horas solares

El blueprint [solar_hours_only.yaml](../blueprints/automation/octopus_spain_fork/solar_hours_only.yaml) mueve el objetivo por ti:

| El coche está | Objetivo |
|---|---|
| Enchufado, de 12:00 a 17:00 (y los 5 minutos anteriores, por defecto) | El que elijas (100 % por defecto) |
| Enchufado a otras horas | El nivel actual de la batería, o un mínimo si tiene menos (50 % por defecto) |
| Desenchufado, o con "Cargar ahora" | El de las horas solares, para no dejar limitado el coche |

Qué valor poner en "Minutos de antelación", en la [guía del README](../README.md#cuántos-minutos-de-antelación).

Cómo instalarlo, en la [guía del README](../README.md#automatizaciones-listas-para-usar). Mientras esté activo, cambia el objetivo en la automatización y no en la app de Octopus.

### Apagar enchufes y aires acondicionados mientras carga el coche

El blueprint [pause_switches.yaml](../blueprints/automation/octopus_spain_fork/pause_switches.yaml) ayuda a no superar la potencia contratada:

- Cuando el coche empieza a cargar en casa, apaga los enchufes, interruptores y aires acondicionados que elijas, si están encendidos.
- Cuando termina, vuelve a encender solo esos, tras una espera de 2 minutos que puedes cambiar. Los aires vuelven al modo que tenían (calor, frío...).
- Si enciendes uno a mano durante la carga, se queda encendido.
- No corta a medias los aparatos con programas, como un lavavajillas, si indicas su sensor de potencia en **Aparatos que no cortar a medias**. Si están funcionando cuando empieza la carga, siguen encendidos hasta que termina.
- Recuerda cuáles eran aunque Home Assistant se reinicie. Para eso necesita un ayudante de tipo "Texto", que creas en *Configuración → Dispositivos y servicios → Ayudantes*.

Un aparato está funcionando si consume 5 W o más, o si su sensor de potencia ha cambiado en los últimos 30 minutos, que puedes ajustar. Así no se confunde una pausa del programa con el final. En la duda, se queda encendido: también si el sensor no responde, o si su lectura cambia a menudo en reposo.

No mide el consumo de la casa: actúa siempre que el coche carga. El sensor "Potencia de carga" de Octopus puede tardar unos minutos en notar la carga. Si tu coche o cargador tiene uno más rápido en Home Assistant, elige ese.

No elijas nada que deba estar siempre encendido, como un servidor, el router o un frigorífico.

## Mejoras previstas

Consulta el backlog en [IMPROVEMENTS.md](IMPROVEMENTS.md).
