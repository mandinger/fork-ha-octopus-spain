Fork de (https://github.com/MiguelAngelLV/ha-octopus-spain)
# Componente Octopus Spain para Home Assistant

[![hacs_badge](https://img.shields.io/badge/HACS-default-A855F7.svg)](https://github.com/hacs/default)
![installation_badge](https://img.shields.io/badge/dynamic/json?color=A855F7&logo=home-assistant&label=usage&suffix=%20installs&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=%24.octopus_spain_fork.total)
![Downloads](https://img.shields.io/github/downloads/mandinger/fork-ha-octopus-spain/total)

## ¿Qué es Octopus Energy?

[Octopus Energy](https://octopusenergy.es/) es una comercializadora eléctrica española.

Entre otras ventajas, dispone de la **Solar Wallet**, un servicio que permite acumular crédito obtenido
por los excedentes solares para reducir a 0€ la factura así como acumular para posteriores facturas.


## ¿Qué hace el componente Octopus Spain?

Este componente conecta con tu cuenta de _Octopus Energy_ para obtener el estado actual de tu **Solar Wallet** 
así como los datos básicos de última factura.

Además:

- **Consumo por horas** para el Panel de Energía de Home Assistant.
- **Facturas:** la última, el historial, lo que llevas gastado desde la última y una estimación de la próxima.
- **Comparador de tarifas** con tu consumo real.
- **Coche eléctrico (Intelligent Octopus Go):** ver el plan de carga y controlarlo.

Este componente ha sido revisado por los ingenerios de _Octopus Energy_ y ha recibido su visto bueno.

## Guía rápida

1. [Instala el componente](#instalación)
2. [Conéctalo con tu cuenta](#configuración)
3. [Añade el consumo al Panel de Energía](#panel-de-energía)
4. [Crea tu panel](#panel-de-ejemplo)
5. [Controla la carga del coche](#coche-eléctrico-intelligent-octopus-go)
6. [Calcula la carga con tus amperios](#calcular-la-carga-con-tus-amperios)
7. [Añade automatizaciones](#automatizaciones-listas-para-usar)

Los menús que se citan son los de Home Assistant en español.

## Instalación

Puedes instalar el componente usando HACS:

### Directa usando _My Home Assistant_
[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=mandinger&repository=fork-ha-octopus-spain&category=integration)


### Manual
```
HACS -> Integraciones -> Tres puntitos -> Repositorios Personalizados
```
Copias la URL del repositorio ( https://github.com/mandinger/fork-ha-octopus-spain ), como categoría seleccionas _Integración_ y pulsas en _Añadir_.

En los dos casos, pulsa después en _Descargar_ y **reinicia Home Assistant**.


## Configuración

Una vez instalado, ve a _Configuración → Dispositivos y servicios → Añadir integración_ y busca _Octopus_.

<img src="img/guia-configurar.png" alt="Primera pantalla de la configuración" width="480">

Durante la configuración podrás elegir el tipo de autenticación:
- Credenciales (email y contraseña)
- API Key

La opción recomendada es usar **API Key**:
- Si ya tienes una API key, introdúcela y no se requiere email/contraseña.
- Si no tienes API key, puedes usar email/contraseña y activar la opción **"Usar mis credenciales para obtener una API key"** durante la configuración.
- Importante: Octopus Energy España no ofrece directamente una forma para que el usuario genere o gestione sus API keys; la integración puede generarla por ti.
- Al generar una nueva API key, se invalidarán las API keys anteriores de ese usuario.
- La API key generada solo se muestra una vez para que puedas copiarla.

Podrás cambiar el método más tarde: en la página de la integración, pulsa en la rueda dentada y, si tienes coche, elige _Cuenta de Octopus_. Para más información sobre tu cuenta, consulta [Octopus Energy](https://octopusenergy.es/).



## Entidades
Una vez configurado el componente, tendrás un conjunto de entidades por cada cuenta que tengas asociada a tu email (normalmente una). La referencia completa de entidades, atributos y servicios está en [docs/FEATURES.md](docs/FEATURES.md); el backlog de mejoras en [docs/IMPROVEMENTS.md](docs/IMPROVEMENTS.md).

### Solar Wallet
La entidad Solar Wallet devuelve el valor actual de tu Solar Wallet. Este valor (en euros) estará actualizado al de tu última factura. Actualmente no se puede consultar en tiempo real.

## Octopus Credit
La entidad Octopus Credit devuelve el valor actual de tu crédito en Octopus obtenido por cuentas referedidas u otras posibles bonificaciones.

### Última Factura
Esta entidad devuelve el coste de tu última factura.

Adicionalmente, en los atributos, están disponibles las fechas de emisión de esa factura así el periodo (inicio y final) de la misma.

### Sensores de Factura (individuales)
Además del sensor agregado "Última Factura Octopus", el componente expone sensores individuales para cada campo de la última factura. Esto facilita su uso directo en tarjetas, automatizaciones y gráficos:

- sensor.factura_importe_facturado: Importe facturado (€)
- sensor.factura_total_bruto: Total bruto (€)
- sensor.factura_total_neto: Total neto (€)
- sensor.factura_impuestos: Impuestos (€)
- sensor.factura_emitida: Fecha de emisión (fecha)
- sensor.factura_inicio_cargos: Inicio de cargos (fecha)
- sensor.factura_pdf: Estado del PDF (atributos url remota y copia local)
- sensor.factura_id: Identificador de la factura

Nota: las entidades de cada cuenta se agrupan en un dispositivo con el número de cuenta, la calle y el número. Los `entity_id` incluyen el número de cuenta, p. ej. `sensor.factura_a_12345678_total_neto`.

Para ver una tarjeta de ejemplo con estos sensores, consulta el panel de muestra en [ha/dashboard.yml](ha/dashboard.yml).

### PDF de la factura (descarga local)
El enlace de PDF que devuelve Octopus es una URL firmada que **caduca a los pocos minutos**. Para que siempre tengas un enlace válido, la integración descarga automáticamente el PDF de la última factura y lo guarda en `config/www/octopus_spain_fork/`, sirviéndolo en una URL permanente `/local/octopus_spain_fork/<cuenta>/invoice_<id>.pdf` (atributos `PDF local` del sensor de factura y `local_url` del sensor PDF).

⚠️ **Privacidad**: Home Assistant sirve `config/www` sin autenticación a cualquier dispositivo que alcance tu instancia; ten en cuenta que las facturas contienen datos personales.

También existe el servicio `octopus_spain_fork.download_invoice` para forzar la descarga:

```yaml
service: octopus_spain_fork.download_invoice
data:
  account: "A-12345678"  # opcional
```

### Tarifa y contrato
Sensores con tu tarifa actual y sus precios: nombre de tarifa, precio de la energía (€/kWh), precio de la potencia, compensación de excedentes (si aplica), potencia contratada (kW) y CUPS (diagnóstico). Detalles en [docs/FEATURES.md](docs/FEATURES.md).

### Precio actual y precios por periodo (2.0TD)
- **Precio Actual**: precio vigente en €/kWh según el periodo 2.0TD en curso (punta/llano/valle, incluyendo fines de semana y festivos), recalculado cada hora mediante [tariff-td](https://pypi.org/project/tariff-td/). Atributos: `period` y precio sin impuestos.
- **Precio Punta / Llano / Valle**: sensores individuales con el precio de cada periodo (con impuestos; el precio sin impuestos va como atributo).

Estos sensores solo se crean si tu tarifa tiene precios de 3 periodos.

### Consumo del último día
Sensor "Consumo Último Día" con el total en kWh del último día con datos horarios disponibles (atributo `Fecha`).

### Próxima facturación y pago
Sensores con la fecha de la próxima facturación (con el periodo en curso como atributos) y el importe previsto del próximo pago.


## Consumo eléctrico (estadísticas)
El componente no ofrece consumo en tiempo real. En su lugar, importa de forma retroactiva los datos horarios de consumo facilitados por Octopus y los inserta en el sistema de estadísticas de Home Assistant.

- Fuente: datos horarios (hourly) de consumo por cuenta.
- Funcionamiento: en cada actualización se vuelve a consultar el mes natural en curso, usando la zona horaria de Home Assistant, y se reimportan las estadísticas horarias acumuladas en un único `statistic_id` externo estable. Esto permite corregir horas que Octopus publica con retraso o que aparecen días después.
- Cambio de mes: durante los primeros 7 días de cada mes la ventana se amplía hacia atrás hasta 7 días, de modo que las lecturas de los últimos días del mes anterior (que la distribuidora suele publicar con 1-3 días de retraso) se siguen importando en lugar de perderse al cambiar el mes.
- Si Octopus todavía no ha publicado datos horarios del mes, se crea una estadística base con el total acumulado anterior para que el Panel de Energía pueda reconocer la estadística.
- Backfill inicial: en instalaciones nuevas (sin estadísticas previas) se importan hasta 365 días de histórico horario en bloques de 30 días. Las series existentes no se modifican.
- Diagnóstico: la entidad incluye atributos como `current_month_imported_total_kwh`, `api_data_through`, `hours_not_yet_available`, `current_month_api_hourly_rows`, `current_month_hourly_rows`, `current_month_zero_filled_hours` e `import_window_start_utc` para comprobar hasta qué hora ha devuelto datos la API y qué ventana se está reimportando.
- Tipo de dato: estadística externa con suma acumulada por hora.
- Unidad: kWh.
- Identificador de estadística (`statistic_id`): `octopus_spain_fork:energy_consumption_<cuenta_slug>`.
- Nombre mostrado en HA: "Consumo Electrico" o "Consumo Electrico (<cuenta>)" cuando hay varias cuentas.

### Excedente solar (estadísticas)
Si tu cuenta tiene Solar Wallet, el componente también importa la energía **exportada a la red** (generación) como estadística acumulada:

- Identificador: `octopus_spain_fork:energy_export_<cuenta_slug>` ("Excedente Solar").
- Puedes seleccionarla como **"Retorno a la red"** en el Panel de Energía.
- Las horas sin producción (noche) que la API omite se rellenan con 0 tras confirmarlas contra los totales diarios.

Uso en interfaz:
- Tarjeta "Gráfico de estadísticas": selecciona la estadística con el nombre anterior para visualizar la serie acumulada por horas.
- Panel de Energía: puedes seleccionar esta estadística como fuente de consumo (al ser kWh con suma acumulada y marcada como externa).
- Mas detalles pendientes de documentación.

### Facturas, coste y contrato
Coste acumulado desde la última factura, estimación de la próxima, consumo del mes en punta, llano y valle, historial de facturas, día del cargo y fecha de renovación del contrato. Incluye dos blueprints para avisarte de una factura nueva o de la renovación. Detalles en [docs/FEATURES.md](docs/FEATURES.md#facturas-coste-y-contrato).

### Comparador de tarifas
Compara tu tarifa con las que Octopus vende hoy, usando tu consumo real en punta, llano y valle: cuál es la más barata para ti y cuánto cambiaría la factura. Detalles en [docs/FEATURES.md](docs/FEATURES.md#comparador-de-tarifas).

## Panel de Energía

1. Ve a _Configuración → Paneles de control → Energía_.
2. En _Red eléctrica_, pulsa en _Añadir conexión a la red_ y elige **"Consumo Electrico"** como energía consumida.
3. Si tienes placas y Solar Wallet, elige también **"Excedente Solar"** como energía devuelta a la red.

Octopus publica el consumo con uno a tres días de retraso, así que los últimos días aparecerán vacíos. La primera vez se importa hasta un año de histórico.

## Panel de ejemplo

[ha/dashboard.yml](ha/dashboard.yml) tiene cuatro pestañas: Resumen, Facturas, Contrato y Coche. Solo usa tarjetas incluidas en Home Assistant.

![Panel de ejemplo: resumen](img/dashboard.png)

1. Copia el contenido de [ha/dashboard.yml](ha/dashboard.yml) en un editor de texto.
2. Sustituye `a_12345678` por tu número de cuenta en minúsculas y con guion bajo: `A-98765432` pasa a ser `a_98765432`.
3. Sustituye `mi_coche` por el nombre de tu coche tal como aparece en sus entidades (`sensor.<nombre>_estado`). Si no tienes coche, borra la pestaña "Coche".
4. Crea un panel vacío en _Configuración → Paneles de control_ y ábrelo.
5. Pulsa en _Editar_ y, en el menú de los tres puntos, en _Editor de configuración en bruto_. Pega el texto y guarda.

## Coche eléctrico (Intelligent Octopus Go)

Si tienes un coche o cargador conectado a Octopus, aparece solo como un dispositivo propio. Lo encontrarás en _Configuración → Dispositivos y servicios → Octopus Spain (Mandinger Fork)_.

<img src="img/guia-coche.png" alt="El dispositivo del coche" width="640">

| Quiero… | Usa |
|---|---|
| Cambiar hasta qué nivel carga | **Objetivo de carga** |
| Tenerlo cargado a una hora | **Listo a las** (de 04:00 a 11:00) |
| Que Octopus no lo cargue por ahora | Apaga **Permitir carga inteligente** |
| Cargar ya, al precio normal de tu tarifa | Enciende **Cargar ahora a precio normal** |

⚠️ El objetivo también es el límite del propio coche: con un 60 %, tampoco pasará del 60 % en un cargador de carretera.

La pestaña "Coche" del panel de ejemplo muestra el plan de carga y su coste. La parte "Con tus amperios" solo aparece si activas [ese cálculo](#calcular-la-carga-con-tus-amperios):

![Panel de ejemplo: coche](img/dashboard-coche.png)

### Calcular la carga con tus amperios

Octopus planifica con la potencia del cargador que indicaste al conectar el coche, y no se puede cambiar desde Home Assistant. Si ajustas los amperios en la app del coche y carga más despacio, el plan de Octopus se queda corto.

Con un sensor de los amperios de tu coche o cargador, la integración calcula la carga real en las horas solares (de 12:00 a 17:00) y añade al coche:

| Entidad | Qué indica |
|---|---|
| **Amperios recomendados** | Los mínimos para llegar a tu nivel antes de las 17:00 |
| **Batería al acabar las horas solares** | Hasta dónde llegará con los amperios de ahora |
| **Fin de carga estimado** | Cuándo alcanzará el nivel que quieres |
| **Carga más lenta de lo planificado** | Avisa si el coche carga con menos potencia de la que espera Octopus |

Para activarlo:

1. Ve a _Configuración → Dispositivos y servicios → Octopus Spain (Mandinger Fork)_ y pulsa en la rueda dentada.
2. Elige _Estimación de la carga del coche_.
3. Rellena el formulario y pulsa en _Enviar_. No hace falta reiniciar.

<img src="img/guia-estimacion.png" alt="Opciones de la estimación de la carga" width="420">

| Campo | Qué poner |
|---|---|
| Coche | El coche conectado a Octopus |
| Sensor de amperios | Los amperios **elegidos** en el coche o cargador, de su propia integración. Con TeslaMate, _Charge Current Request_ |
| Amperios máximos | La recomendación no pasará de aquí. Cada 10 A son unos 2,3 kW: deja margen para el resto de la casa |
| Nivel de batería que quieres alcanzar | El mismo que en la automatización de horas solares, si la usas |
| Voltaje | El que muestra el coche mientras carga. Si no lo sabes, deja 230 |
| Fases | 1 en la mayoría de las casas |

Solo informa: los amperios se cambian en la app del coche o del cargador. Para desactivarlo, deja vacío el sensor de amperios.

### Más detalles

Los estados, los precios y las acciones para tus automatizaciones están en [FEATURES.md](docs/FEATURES.md#coche-eléctrico-intelligent-octopus-go).

## Automatizaciones listas para usar

El componente incluye cuatro planos (_blueprints_). HACS no los instala: hay que importarlos una vez.

| Plano | Qué hace | |
|---|---|---|
| Cargar solo en horas solares | Mueve el objetivo para que el coche cargue de 12:00 a 17:00, el precio más bajo | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fmandinger%2Ffork-ha-octopus-spain%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Foctopus_spain_fork%2Fsolar_hours_only.yaml) |
| Apagar aparatos mientras carga el coche | Apaga los enchufes y aires acondicionados que elijas, y los vuelve a encender al terminar | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fmandinger%2Ffork-ha-octopus-spain%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Foctopus_spain_fork%2Fpause_switches.yaml) |
| Factura nueva | Te avisa cuando hay una factura nueva | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fmandinger%2Ffork-ha-octopus-spain%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Foctopus_spain_fork%2Fnew_invoice.yaml) |
| Renovación del contrato | Te avisa antes de que se renueve | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fmandinger%2Ffork-ha-octopus-spain%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Foctopus_spain_fork%2Fcontract_renewal.yaml) |

### Importar un plano

Pulsa en el botón de la tabla. Si no te funciona, ve a _Configuración → Automatizaciones y escenas → Planos → Importar plano_ y pega la dirección del archivo, que está en [esta carpeta](blueprints/automation/octopus_spain_fork).

<img src="img/guia-importar-plano.png" alt="Importar un plano" width="480">

Después, pulsa en el plano de la lista para crear la automatización.

### Cargar solo en horas solares

1. Elige el **Estado**, la **Batería** y el **Objetivo de carga** de tu coche.
2. En **Objetivo en horas solares**, pon hasta qué nivel quieres cargar.
3. En **Mínimo para la mañana siguiente**, pon la batería que necesitas siempre. Si el coche se enchufa con menos, cargará hasta ahí a cualquier hora.
4. En **Minutos de antelación**, deja **5** para empezar. [Abajo](#cuántos-minutos-de-antelación) se explica cuándo cambiarlo.
5. Guarda y deja el coche enchufado.

Desde entonces, cambia el objetivo en la automatización y no en la app de Octopus.

<img src="img/guia-horas-solares.png" alt="Automatización de horas solares" width="480">

#### Cuántos minutos de antelación

Octopus tarda uno o dos minutos en planificar la carga después de un cambio de objetivo. Si el objetivo sube un poco antes de la hora de inicio, no pierdes ese tiempo.

| Valor | Cuándo usarlo |
|---|---|
| **5** | Para empezar. Deja tiempo a Octopus para planificar |
| 10 | Si con 5 el coche sigue empezando tarde |
| 0 a 2 | Si el coche empieza a cargar antes de la hora y quieres evitarlo |
| Más de 15 | No lo recomendamos: el coche puede cargar un buen rato antes de la hora |

Para ajustarlo, mira durante un par de días a qué hora empieza el coche, en el historial de **Potencia de carga**. Ten en cuenta que ese sensor puede tardar unos minutos en notar la carga.

Octopus elige las horas, así que la carga puede empezar antes o después de lo previsto. Si empieza antes de las 12:00, esos minutos se pagan a 0,13 €/kWh en vez de 0,068. Con un cargador de 7 kW, 5 minutos son unos 4 céntimos más.

### Apagar aparatos mientras carga el coche

Ayuda a no superar la potencia contratada, por ejemplo apagando el termo eléctrico.

1. Crea un ayudante de tipo **Texto** en _Configuración → Dispositivos y servicios → Ayudantes_. La automatización guarda ahí qué tiene que volver a encender.
2. Elige el **Estado** de tu coche y un sensor de **Potencia de carga**. Si tu coche o cargador tiene uno propio en Home Assistant, elige ese: suele notar la carga antes que el de Octopus.
3. En **Aparatos que apagar**, añade los enchufes y aires acondicionados que se pueden apagar en cualquier momento, como el termo.
4. En **Aparatos que no cortar a medias**, añade los que tienen programas, como el lavavajillas. Necesitas un enchufe que mida la potencia.
5. Elige el ayudante de texto y guarda.

Solo apaga lo que estaba encendido, y solo vuelve a encender eso. Los aires vuelven al modo que tenían.

Si el lavavajillas está funcionando cuando el coche empieza a cargar, se queda encendido durante toda la carga. Su consumo se suma entonces al del coche, así que deja margen. Si no está funcionando, se apaga como los demás.

Muchos programas tienen pausas sin consumo: un lavavajillas puede pasar más de 20 minutos así mientras seca. Por eso solo se da por terminado tras **30 minutos** sin consumo. Si el tuyo hace pausas más largas, sube ese valor.

⚠️ No mide el consumo de la casa: actúa siempre que el coche carga, y la carga puede durar horas. No elijas nada que deba estar siempre encendido, como un servidor, el router o un frigorífico.

<img src="img/guia-apagar-aparatos.png" alt="Automatización que apaga aparatos" width="480">

## Licencia

Este repositorio incluye una licencia MIT en [LICENSE.txt](LICENSE.txt), pero el proyecto está basado en código de
[MiguelAngelLV/ha-octopus-spain](https://github.com/MiguelAngelLV/ha-octopus-spain), que no incluía una licencia
explícita en el momento en que se creó este fork.

Por ese motivo, la licencia MIT de este repositorio se aplica únicamente a las contribuciones, cambios y código nuevo
añadidos en este fork por sus autores. No pretende relicenciar el código preexistente del proyecto original ni conceder
derechos sobre partes cuyo copyright pertenezca a terceros.

## 💜 Apoya el proyecto

Si te está gustando la integración y todavía no eres cliente de Octopus Energy, ¿por qué no usar mi enlace de referido al darte de alta?

👉 [https://share.octopusenergy.es/subtle-prize-761](https://share.octopusenergy.es/subtle-prize-761)

*If you are enjoying the integration, why not use my referral link if you're not already a part of Octopus Energy?*
