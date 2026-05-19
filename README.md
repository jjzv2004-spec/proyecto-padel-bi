# Sistema de Gestión de Canchas de Pádel

## 1. Descripción del sistema

Este proyecto consiste en una aplicación de base de datos para administrar las operaciones principales de un club de pádel. El sistema permite gestionar clientes, canchas, entrenadores, reservas, pagos y mantenimientos.

La solución integra una base de datos Oracle SQL con una aplicación desarrollada en Streamlit, permitiendo consultar información operativa y registrar nuevas reservas y pagos directamente desde la interfaz.

La aplicación funciona como una herramienta de apoyo para la administración del club, ya que permite visualizar el estado general del sistema, consultar reservas, revisar pagos y saldos pendientes, identificar canchas disponibles y registrar nuevas operaciones de forma sencilla.

## 2. Integrantes del grupo

- Juan José Zapata
- Juanita Pineda

## 3. Dominio elegido y justificación

El dominio elegido es la gestión de reservas de canchas de pádel. Este tipo de negocio requiere controlar clientes, disponibilidad de canchas, entrenadores, reservas, pagos y mantenimientos, por lo que resulta adecuado para aplicar modelado relacional, restricciones de integridad y operaciones de lectura y escritura sobre una base de datos.

Además, el dominio permite representar relaciones reales entre entidades. Por ejemplo, un cliente puede realizar varias reservas, una cancha puede ser reservada múltiples veces en diferentes horarios, una reserva puede tener pagos asociados y una cancha puede requerir mantenimientos programados. Por esta razón, el sistema permite evidenciar claramente el uso de claves primarias, claves foráneas, restricciones `CHECK`, restricciones `UNIQUE` y reglas de integridad referencial.

## 4. Diagrama Entidad-Relación ERD

El modelo relacional está compuesto por seis tablas principales:

- `pd_clientes`
- `pd_canchas`
- `pd_entrenadores`
- `pd_reservas`
- `pd_pagos`
- `pd_mantenimientos`

Relaciones principales del modelo:

- Un cliente puede realizar muchas reservas.
- Una cancha puede tener muchas reservas.
- Un entrenador puede estar asociado a muchas reservas.
- Una reserva puede tener uno o varios pagos.
- Una cancha puede tener varios mantenimientos.

Insertar aquí la imagen del diagrama ERD:

```markdown
![Diagrama ERD](images/erd_padel.png)
```

## 5. Descripción de las tablas

### pd_clientes

Almacena la información básica de los clientes del club, incluyendo tipo de documento, número de documento, nombre, teléfono, correo y estado.

Campos principales:

- `cliente_id`: identificador único del cliente.
- `tipo_documento`: tipo de documento del cliente.
- `num_documento`: número de documento del cliente.
- `nombre`: nombre completo del cliente.
- `telefono`: número de contacto.
- `correo`: correo electrónico.
- `estado`: estado del cliente dentro del sistema.

Restricciones principales:

- Clave primaria en `cliente_id`.
- Restricción `UNIQUE` sobre `tipo_documento` y `num_documento`.
- Restricción `UNIQUE` sobre `correo`.
- Restricción `CHECK` para validar los estados permitidos.
- Restricción `CHECK` para validar los tipos de documento permitidos.

### pd_canchas

Registra las canchas disponibles en el club, su tipo, precio por hora y estado operativo.

Campos principales:

- `cancha_id`: identificador único de la cancha.
- `nombre_cancha`: nombre asignado a la cancha.
- `tipo_cancha`: tipo de cancha, interior o exterior.
- `precio_hora`: precio por hora de uso.
- `estado`: estado operativo de la cancha.

Restricciones principales:

- Clave primaria en `cancha_id`.
- Restricción `UNIQUE` sobre `nombre_cancha`.
- Restricción `CHECK` para validar el tipo de cancha.
- Restricción `CHECK` para validar el estado de la cancha.
- Restricción `CHECK` para garantizar que el precio por hora sea mayor que cero.

### pd_entrenadores

Contiene la información de los entrenadores disponibles, incluyendo nivel, tarifa por hora y estado.

Campos principales:

- `entrenador_id`: identificador único del entrenador.
- `nombre`: nombre completo del entrenador.
- `telefono`: número de contacto.
- `correo`: correo electrónico.
- `nivel`: nivel del entrenador.
- `tarifa_hora`: tarifa por hora del entrenador.
- `estado`: estado del entrenador.

Restricciones principales:

- Clave primaria en `entrenador_id`.
- Restricción `UNIQUE` sobre `correo`.
- Restricción `CHECK` para validar el nivel del entrenador.
- Restricción `CHECK` para validar el estado.
- Restricción `CHECK` para garantizar que la tarifa no sea negativa.

### pd_reservas

Registra las reservas realizadas por los clientes, asociando cliente, cancha, entrenador opcional, horario, valor total y estado.

Campos principales:

- `reserva_id`: identificador único de la reserva.
- `cliente_id`: cliente que realiza la reserva.
- `cancha_id`: cancha reservada.
- `entrenador_id`: entrenador asociado, si aplica.
- `fecha_inicio`: fecha y hora de inicio de la reserva.
- `fecha_fin`: fecha y hora de finalización de la reserva.
- `valor_total`: valor total de la reserva.
- `estado`: estado de la reserva.

Restricciones principales:

- Clave primaria en `reserva_id`.
- Clave foránea hacia `pd_clientes`.
- Clave foránea hacia `pd_canchas`.
- Clave foránea hacia `pd_entrenadores`.
- Restricción `UNIQUE` para evitar reservas duplicadas en la misma cancha y hora de inicio.
- Restricción `CHECK` para validar el estado de la reserva.
- Restricción `CHECK` para garantizar que el valor total no sea negativo.
- Restricción `CHECK` para garantizar que la fecha de fin sea posterior a la fecha de inicio.

### pd_pagos

Registra los pagos asociados a cada reserva, incluyendo método de pago, monto y estado del pago.

Campos principales:

- `pago_id`: identificador único del pago.
- `reserva_id`: reserva asociada al pago.
- `fecha_pago`: fecha en la que se registra el pago.
- `metodo_pago`: método de pago utilizado.
- `monto_pago`: valor pagado.
- `estado_pago`: estado del pago.

Restricciones principales:

- Clave primaria en `pago_id`.
- Clave foránea hacia `pd_reservas`.
- Restricción `CHECK` para validar el método de pago.
- Restricción `CHECK` para validar el estado del pago.
- Restricción `CHECK` para garantizar que el monto no sea negativo.
- Integridad referencial con eliminación en cascada de pagos cuando se elimina una reserva.

### pd_mantenimientos

Permite registrar mantenimientos programados o ejecutados sobre las canchas.

Campos principales:

- `mantenimiento_id`: identificador único del mantenimiento.
- `cancha_id`: cancha asociada al mantenimiento.
- `fecha_inicio`: fecha y hora de inicio del mantenimiento.
- `fecha_fin`: fecha y hora de finalización del mantenimiento.
- `descripcion`: descripción del mantenimiento.
- `costo`: costo del mantenimiento.
- `estado`: estado del mantenimiento.

Restricciones principales:

- Clave primaria en `mantenimiento_id`.
- Clave foránea hacia `pd_canchas`.
- Restricción `CHECK` para validar el estado del mantenimiento.
- Restricción `CHECK` para garantizar que el costo no sea negativo.

## 6. Reglas de negocio implementadas

- Un cliente no puede tener el mismo tipo y número de documento registrado más de una vez.
- Una cancha no puede tener dos reservas en la misma fecha y hora de inicio.
- Una reserva debe tener una fecha de fin posterior a la fecha de inicio.
- Los estados de clientes, canchas, entrenadores, reservas, pagos y mantenimientos se controlan mediante restricciones `CHECK`.
- Los valores monetarios como precio por hora, tarifa de entrenador, valor total, monto de pago y costo de mantenimiento no pueden ser negativos.
- Los pagos dependen de una reserva existente.
- Los mantenimientos dependen de una cancha existente.
- Si se elimina una reserva, se eliminan sus pagos asociados mediante integridad referencial.
- Un entrenador puede ser opcional dentro de una reserva.
- Una cancha puede estar disponible, en mantenimiento o inactiva.

Estas reglas permiten proteger la consistencia de la información y evitar registros inválidos dentro del sistema.

## 7. Aplicación en Streamlit

La aplicación permite:

- Consultar el resumen general del sistema.
- Ver canchas disponibles.
- Consultar reservas con filtros por estado.
- Revisar pagos y saldos pendientes.
- Registrar nuevas reservas.
- Registrar pagos.
- Consultar mantenimientos.

La interfaz está organizada mediante un menú lateral y utiliza componentes visuales como tablas, formularios, selectores, botones y mensajes de confirmación. Además, la aplicación cuenta con un diseño visual personalizado para mejorar la experiencia de uso.

## 8. Instrucciones para ejecutar la aplicación

### 1. Clonar o descargar el repositorio

El proyecto debe descargarse o clonarse en el equipo local.

### 2. Instalar las dependencias

Desde la terminal, ubicarse en la carpeta principal del proyecto y ejecutar:

```bash
pip install -r requirements.txt
```

### 3. Ejecutar los scripts SQL

Primero se debe ejecutar el archivo:

```text
scripts/ddl.sql
```

Este archivo crea las tablas, claves primarias, claves foráneas y restricciones de integridad.

Luego se debe ejecutar:

```text
scripts/dml.sql
```

Este archivo inserta los datos de prueba necesarios para validar el funcionamiento del sistema.

### 4. Ejecutar la aplicación

Desde la carpeta principal del proyecto, ejecutar:

```bash
python -m streamlit run .\app\app.py
```

En este proyecto, la aplicación también puede ejecutarse usando el entorno virtual ubicado en `PythonProject4`:

```bash
.\PythonProject4\.venv\Scripts\python.exe -m streamlit run .\app\app.py
```

## 9. Estructura del repositorio

```text
proyecto-padel-bi/
│
├── app/
│   └── app.py
│
├── scripts/
│   ├── ddl.sql
│   └── dml.sql
│
├── PythonProject4/
│   └── .venv/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 10. Dependencias del proyecto

El archivo `requirements.txt` contiene las librerías necesarias para ejecutar la aplicación:

```text
streamlit
pandas
oracledb
python-dotenv
```

Estas dependencias permiten construir la interfaz web, manipular datos en formato tabular y conectar la aplicación con Oracle Cloud.

## 11. Capturas de pantalla

A continuación se deben insertar capturas de pantalla de la aplicación en funcionamiento.

### Resumen del sistema

```markdown
![Resumen del sistema](images/resumen.png)
```

### Canchas disponibles

```markdown
![Canchas disponibles](images/canchas.png)
```

### Consulta de reservas

```markdown
![Consulta de reservas](images/reservas.png)
```

### Pagos y saldos

```markdown
![Pagos y saldos](images/pagos.png)
```

### Registro de nueva reserva

```markdown
![Nueva reserva](images/nueva_reserva.png)
```

### Registro de pagos

```markdown
![Registro de pagos](images/registro_pagos.png)
```

### Mantenimientos

```markdown
![Mantenimientos](images/mantenimientos.png)
```

## 12. Validación del cumplimiento del proyecto

| Requisito | Cumplimiento |
|---|---|
| Dominio de negocio definido | Sí |
| Mínimo 4 tablas relacionadas | Sí, se implementaron 6 tablas |
| Claves primarias | Sí |
| Claves foráneas | Sí |
| Restricciones NOT NULL | Sí |
| Restricciones UNIQUE | Sí |
| Restricciones CHECK | Sí |
| Datos de prueba | Sí, mínimo 5 registros por tabla principal |
| Aplicación en Streamlit | Sí |
| Lectura de datos con SELECT | Sí |
| Mínimo 2 vistas de consulta | Sí |
| Formularios de escritura | Sí |
| Confirmación visual de operaciones | Sí |
| Menú lateral | Sí |

## 13. Reflexión del equipo

El desarrollo de este proyecto permitió integrar los principales componentes trabajados durante el curso: diseño de bases de datos relacionales, creación de tablas mediante DDL, inserción de datos mediante DML, definición de restricciones de integridad y construcción de una aplicación conectada a Oracle mediante Streamlit.

Una de las principales dificultades fue configurar correctamente la conexión entre Python, Oracle Cloud y Streamlit, especialmente por el uso del entorno virtual y Oracle Instant Client. También fue necesario ajustar el diseño de la base de datos para que las reglas del negocio quedaran representadas de manera coherente mediante restricciones SQL.

Como aprendizaje principal, el proyecto permitió comprender que una base de datos no solo almacena información, sino que también puede controlar reglas críticas del negocio. Las claves primarias, claves foráneas, restricciones únicas, validaciones `CHECK` y relaciones entre entidades permiten construir sistemas más seguros, consistentes y útiles para la toma de decisiones.

## 14. Conclusión

El sistema de gestión de canchas de pádel desarrollado permite administrar de manera centralizada la información operativa de un club deportivo. A través de la base de datos y la aplicación en Streamlit, es posible consultar clientes, canchas, reservas, pagos, saldos y mantenimientos, además de registrar nuevas reservas y pagos.

El proyecto evidencia la integración entre modelado relacional, SQL y desarrollo de aplicaciones, cumpliendo con los objetivos del curso y ofreciendo una solución funcional aplicada a un dominio de negocio real.