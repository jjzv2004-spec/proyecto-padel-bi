# Importamos librerias
import os
import streamlit as st
import pandas as pd
import datetime as dt
import oracledb as db
from dotenv import load_dotenv
# ---------------------------------------------------
# CONFIGURACION GENERAL Y ESTILOS
# ---------------------------------------------------

st.set_page_config(
    page_title="Padel Club BI",
    page_icon="🎾",
    layout="wide"
)

st.markdown("""
<style>

/* Fondo general */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #111827 45%, #0b1120 100%);
}

/* Contenedor principal */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #1f2937 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #f9fafb !important;
}

/* Titulos */
h1, h2, h3 {
    color: #f9fafb !important;
    font-weight: 700 !important;
}

p, label, span, div {
    color: #e5e7eb;
}

/* Tarjeta principal */
.hero-card {
    background: linear-gradient(135deg, rgba(34,197,94,0.18), rgba(59,130,246,0.16));
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 24px;
    padding: 32px;
    margin-bottom: 28px;
    box-shadow: 0 20px 45px rgba(0,0,0,0.25);
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
}

.hero-subtitle {
    font-size: 17px;
    color: #d1d5db;
}

/* Cards de indicadores */
.metric-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 12px 30px rgba(0,0,0,0.18);
}

.metric-number {
    font-size: 30px;
    font-weight: 800;
    color: #ffffff;
}

.metric-label {
    font-size: 14px;
    color: #cbd5e1;
}

/* Tarjetas de contenido */
.content-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 20px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.10);
}

/* Botones */
.stButton > button {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: white;
    border: none;
    border-radius: 14px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 24px rgba(34,197,94,0.25);
    color: white;
}

/* Inputs */
.stSelectbox div[data-baseweb="select"],
.stDateInput input,
.stNumberInput input,
.stTextInput input {
    border-radius: 12px !important;
}

/* Separador */
hr {
    border-color: rgba(255,255,255,0.10);
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------
# CONEXION A ORACLE
# ---------------------------------------------------

lib = r"C:\oracle\instantclient_23_26"
load_dotenv()

def conectar():
    try:
        db.init_oracle_client(lib_dir=lib)
    except Exception:
        pass

    conexion = db.connect(
        user=os.getenv("ORACLE_USER"),
        password=os.getenv("ORACLE_PASSWORD"),
        dsn=os.getenv("ORACLE_DSN")
    )

    return conexion


def consultar(sql):
    conn = conectar()

    try:
        df = pd.read_sql(sql, conn)
        df.columns = df.columns.str.lower()
        return df

    finally:
        conn.close()


def ejecutar_sql(sql, params=None):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(sql, params or {})
        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        cursor.close()
        conn.close()


# ---------------------------------------------------
# MENU
# ---------------------------------------------------

st.sidebar.markdown("""
# 🎾 Padel Club BI
Sistema de gestión y reservas
""")

Pagina = st.sidebar.radio(
    "Seleccione una opción",
    [
        "Resumen del sistema",
        "Canchas disponibles",
        "Consultar reservas",
        "Pagos y saldos",
        "Registrar nueva reserva",
        "Registrar pagos",
        "Mantenimientos"
    ]
)

st.markdown(f"""
<div class="hero-card">
    <div class="hero-title">🎾 Sistema de Gestión de Canchas de Pádel</div>
    <div class="hero-subtitle">
        Aplicación conectada a Oracle Cloud para consultar reservas, pagos, canchas, entrenadores y mantenimientos.
        <br><br>
        <strong>Sección activa:</strong> {Pagina}
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------
# RESUMEN DEL SISTEMA
# ---------------------------------------------------

if Pagina == "Resumen del sistema":
    st.subheader("Resumen del sistema")

    resumen = consultar("""
        SELECT 'CLIENTES' AS tabla, COUNT(*) AS total FROM pd_clientes
        UNION ALL
        SELECT 'CANCHAS', COUNT(*) FROM pd_canchas
        UNION ALL
        SELECT 'ENTRENADORES', COUNT(*) FROM pd_entrenadores
        UNION ALL
        SELECT 'RESERVAS', COUNT(*) FROM pd_reservas
        UNION ALL
        SELECT 'PAGOS', COUNT(*) FROM pd_pagos
        UNION ALL
        SELECT 'MANTENIMIENTOS', COUNT(*) FROM pd_mantenimientos
    """)

    cols = st.columns(len(resumen))

    for i, row in resumen.iterrows():
        with cols[i]:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{row["total"]}</div>
                <div class="metric-label">{row["tabla"]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.write(f"Total de tablas consultadas: **{len(resumen)}**")

    st.dataframe(
        resumen.rename(columns={
            "tabla": "Tabla",
            "total": "Total registros"
        }),
        width="stretch",
        hide_index=True
    )


# ---------------------------------------------------
# CANCHAS DISPONIBLES
# ---------------------------------------------------

elif Pagina == "Canchas disponibles":
    st.subheader("Canchas registradas")

    estado = st.selectbox(
        "Filtrar por estado",
        ["TODAS", "DISPONIBLE", "MANTENIMIENTO", "INACTIVA"]
    )

    if estado == "TODAS":
        canchas = consultar("""
            SELECT 
                cancha_id,
                nombre_cancha,
                tipo_cancha,
                precio_hora,
                estado
            FROM pd_canchas
            ORDER BY cancha_id
        """)
    else:
        canchas = consultar(f"""
            SELECT 
                cancha_id,
                nombre_cancha,
                tipo_cancha,
                precio_hora,
                estado
            FROM pd_canchas
            WHERE estado = '{estado}'
            ORDER BY cancha_id
        """)

    st.write(f"Canchas encontradas: **{len(canchas)}**")

    st.dataframe(
        canchas.rename(columns={
            "cancha_id": "ID",
            "nombre_cancha": "Cancha",
            "tipo_cancha": "Tipo",
            "precio_hora": "Precio por hora",
            "estado": "Estado"
        }),
        width="stretch",
        hide_index=True
    )


# ---------------------------------------------------
# CONSULTAR RESERVAS
# ---------------------------------------------------

elif Pagina == "Consultar reservas":
    st.subheader("Reservas registradas")

    estado = st.selectbox(
        "Filtrar por estado",
        ["TODAS", "ACTIVA", "FINALIZADA", "CANCELADA"]
    )

    if estado == "TODAS":
        reservas = consultar("""
            SELECT 
                r.reserva_id,
                c.nombre AS cliente,
                ca.nombre_cancha,
                ca.tipo_cancha,
                e.nombre AS entrenador,
                r.fecha_inicio,
                r.fecha_fin,
                r.valor_total,
                r.estado
            FROM pd_reservas r
            JOIN pd_clientes c 
                ON r.cliente_id = c.cliente_id
            JOIN pd_canchas ca 
                ON r.cancha_id = ca.cancha_id
            LEFT JOIN pd_entrenadores e 
                ON r.entrenador_id = e.entrenador_id
            ORDER BY r.fecha_inicio DESC
        """)
    else:
        reservas = consultar(f"""
            SELECT 
                r.reserva_id,
                c.nombre AS cliente,
                ca.nombre_cancha,
                ca.tipo_cancha,
                e.nombre AS entrenador,
                r.fecha_inicio,
                r.fecha_fin,
                r.valor_total,
                r.estado
            FROM pd_reservas r
            JOIN pd_clientes c 
                ON r.cliente_id = c.cliente_id
            JOIN pd_canchas ca 
                ON r.cancha_id = ca.cancha_id
            LEFT JOIN pd_entrenadores e 
                ON r.entrenador_id = e.entrenador_id
            WHERE r.estado = '{estado}'
            ORDER BY r.fecha_inicio DESC
        """)

    st.write(f"Reservas encontradas: **{len(reservas)}**")

    st.dataframe(
        reservas.rename(columns={
            "reserva_id": "ID",
            "cliente": "Cliente",
            "nombre_cancha": "Cancha",
            "tipo_cancha": "Tipo cancha",
            "entrenador": "Entrenador",
            "fecha_inicio": "Inicio",
            "fecha_fin": "Fin",
            "valor_total": "Valor total",
            "estado": "Estado"
        }),
        width="stretch",
        hide_index=True
    )


# ---------------------------------------------------
# PAGOS Y SALDOS
# ---------------------------------------------------

elif Pagina == "Pagos y saldos":
    st.subheader("Estado financiero de reservas")

    saldos = consultar("""
        SELECT 
            r.reserva_id,
            c.nombre AS cliente,
            r.valor_total,
            NVL(SUM(p.monto_pago), 0) AS total_pagado,
            r.valor_total - NVL(SUM(p.monto_pago), 0) AS saldo_pendiente,
            MAX(p.estado_pago) AS estado_pago
        FROM pd_reservas r
        JOIN pd_clientes c 
            ON r.cliente_id = c.cliente_id
        LEFT JOIN pd_pagos p 
            ON r.reserva_id = p.reserva_id
        GROUP BY 
            r.reserva_id,
            c.nombre,
            r.valor_total
        ORDER BY r.reserva_id
    """)

    st.write(f"Reservas encontradas: **{len(saldos)}**")

    st.dataframe(
        saldos.rename(columns={
            "reserva_id": "ID Reserva",
            "cliente": "Cliente",
            "valor_total": "Valor reserva",
            "total_pagado": "Total pagado",
            "saldo_pendiente": "Saldo pendiente",
            "estado_pago": "Estado pago"
        }),
        width="stretch",
        hide_index=True
    )


# ---------------------------------------------------
# REGISTRAR NUEVA RESERVA
# ---------------------------------------------------

elif Pagina == "Registrar nueva reserva":
    st.subheader("Nueva reserva")

    clientes = consultar("""
        SELECT 
            cliente_id,
            nombre
        FROM pd_clientes
        WHERE estado = 'ACTIVO'
        ORDER BY nombre
    """)

    canchas = consultar("""
        SELECT 
            cancha_id,
            nombre_cancha,
            tipo_cancha,
            precio_hora,
            nombre_cancha || ' - ' || tipo_cancha || ' ($' || TO_CHAR(precio_hora) || ')' AS etiqueta
        FROM pd_canchas
        WHERE estado = 'DISPONIBLE'
        ORDER BY nombre_cancha
    """)

    entrenadores = consultar("""
        SELECT 
            entrenador_id,
            nombre,
            nivel,
            tarifa_hora,
            nombre || ' - ' || nivel || ' ($' || TO_CHAR(tarifa_hora) || ')' AS etiqueta
        FROM pd_entrenadores
        WHERE estado = 'ACTIVO'
        ORDER BY nombre
    """)

    if clientes.empty:
        st.warning("No hay clientes activos registrados.")

    elif canchas.empty:
        st.warning("No hay canchas disponibles para registrar una reserva.")

    else:
        opciones_cliente = (
            clientes["cliente_id"].astype(str)
            + " - "
            + clientes["nombre"]
        ).tolist()

        opciones_cancha = canchas["etiqueta"].tolist()

        if entrenadores.empty:
            opciones_entrenador = ["Sin entrenador"]
        else:
            opciones_entrenador = ["Sin entrenador"] + entrenadores["etiqueta"].tolist()

        col3, col4 = st.columns(2)

        with col3:
            cliente_sel = st.selectbox("Cliente", opciones_cliente)
            cancha_sel = st.selectbox("Cancha", opciones_cancha)

            fecha_reserva = st.date_input(
                "Fecha de la reserva",
                value=dt.date.today()
            )

        with col4:
            entrenador_sel = st.selectbox("Entrenador", opciones_entrenador)

            hora_inicio = st.time_input(
                "Hora de inicio",
                value=dt.time(8, 0)
            )

            hora_fin = st.time_input(
                "Hora de fin",
                value=dt.time(9, 0)
            )

            estado_reserva = st.selectbox(
                "Estado de la reserva",
                ["ACTIVA", "FINALIZADA", "CANCELADA"]
            )

        cliente_id = int(cliente_sel.split(" - ")[0])

        fila_cancha = canchas[
            canchas["etiqueta"] == cancha_sel
        ].iloc[0]

        cancha_id = int(fila_cancha["cancha_id"])
        precio_hora = float(fila_cancha["precio_hora"])

        entrenador_id = None
        tarifa_entrenador = 0

        if entrenador_sel != "Sin entrenador":
            fila_entrenador = entrenadores[
                entrenadores["etiqueta"] == entrenador_sel
            ].iloc[0]

            entrenador_id = int(fila_entrenador["entrenador_id"])
            tarifa_entrenador = float(fila_entrenador["tarifa_hora"])

        fecha_inicio = dt.datetime.combine(fecha_reserva, hora_inicio)
        fecha_fin = dt.datetime.combine(fecha_reserva, hora_fin)

        horas = (fecha_fin - fecha_inicio).total_seconds() / 3600

        if horas > 0:
            valor_total = horas * (precio_hora + tarifa_entrenador)
        else:
            valor_total = 0

        st.info(
            f"{horas:.1f} horas x "
            f"${precio_hora + tarifa_entrenador:,.0f} = "
            f"${valor_total:,.0f}"
        )

        if st.button("Registrar reserva", type="primary"):
            if fecha_fin <= fecha_inicio:
                st.warning("La hora de fin debe ser posterior a la hora de inicio.")

            elif valor_total <= 0:
                st.warning("El valor total debe ser mayor que cero.")

            else:
                try:
                    ejecutar_sql("""
                        INSERT INTO pd_reservas (
                            cliente_id,
                            cancha_id,
                            entrenador_id,
                            fecha_inicio,
                            fecha_fin,
                            valor_total,
                            estado
                        )
                        VALUES (
                            :cliente_id,
                            :cancha_id,
                            :entrenador_id,
                            :fecha_inicio,
                            :fecha_fin,
                            :valor_total,
                            :estado
                        )
                    """, {
                        "cliente_id": cliente_id,
                        "cancha_id": cancha_id,
                        "entrenador_id": entrenador_id,
                        "fecha_inicio": fecha_inicio,
                        "fecha_fin": fecha_fin,
                        "valor_total": valor_total,
                        "estado": estado_reserva
                    })

                    st.success("Reserva registrada correctamente en la base de datos.")
                    st.rerun()

                except Exception as e:
                    st.error("Error al registrar la reserva.")
                    st.code(str(e))


# ---------------------------------------------------
# REGISTRAR PAGOS
# ---------------------------------------------------

elif Pagina == "Registrar pagos":
    st.subheader("Registrar pagos")

    reservas_con_saldo = consultar("""
        SELECT
            r.reserva_id,
            c.nombre AS cliente,
            ca.nombre_cancha,
            r.valor_total,
            NVL(SUM(p.monto_pago), 0) AS total_pagado,
            r.valor_total - NVL(SUM(p.monto_pago), 0) AS saldo_pendiente
        FROM pd_reservas r
        JOIN pd_clientes c
            ON r.cliente_id = c.cliente_id
        JOIN pd_canchas ca
            ON r.cancha_id = ca.cancha_id
        LEFT JOIN pd_pagos p
            ON r.reserva_id = p.reserva_id
        WHERE r.estado = 'ACTIVA'
        GROUP BY
            r.reserva_id,
            c.nombre,
            ca.nombre_cancha,
            r.valor_total
        HAVING r.valor_total - NVL(SUM(p.monto_pago), 0) > 0
        ORDER BY r.reserva_id
    """)

    if reservas_con_saldo.empty:
        st.info("No hay reservas activas con saldo pendiente.")

    else:
        st.write("Reservas activas con saldo pendiente")

        st.dataframe(
            reservas_con_saldo.rename(columns={
                "reserva_id": "ID Reserva",
                "cliente": "Cliente",
                "nombre_cancha": "Cancha",
                "valor_total": "Total reserva",
                "total_pagado": "Total pagado",
                "saldo_pendiente": "Saldo pendiente"
            }),
            width="stretch",
            hide_index=True
        )

        etiquetas = (
            reservas_con_saldo["reserva_id"].astype(str)
            + " - "
            + reservas_con_saldo["cliente"]
            + " - "
            + reservas_con_saldo["nombre_cancha"]
        )

        reserva_sel = st.selectbox(
            "Seleccione la reserva",
            etiquetas.tolist()
        )

        fila = reservas_con_saldo[etiquetas == reserva_sel].iloc[0]

        reserva_id = int(fila["reserva_id"])
        saldo = float(fila["saldo_pendiente"])

        st.write(f"Saldo pendiente: **${saldo:,.0f}**")

        col_1, col_2 = st.columns(2)

        with col_1:
            monto = st.number_input(
                "Monto del pago ($)",
                min_value=1000.0,
                max_value=saldo,
                value=saldo,
                step=10000.0
            )

            fecha_pago = st.date_input(
                "Fecha de pago",
                value=dt.date.today()
            )

        with col_2:
            metodo_pago = st.selectbox(
                "Método de pago",
                ["EFECTIVO", "TARJETA", "TRANSFERENCIA"]
            )

            estado_pago = st.selectbox(
                "Estado del pago",
                ["PAGADO", "PENDIENTE", "REEMBOLSADO"]
            )

        if st.button("Registrar pago", type="primary"):
            try:
                fecha_pago_dt = dt.datetime.combine(fecha_pago, dt.time(0, 0))

                ejecutar_sql("""
                    INSERT INTO pd_pagos (
                        reserva_id,
                        fecha_pago,
                        metodo_pago,
                        monto_pago,
                        estado_pago
                    )
                    VALUES (
                        :reserva_id,
                        :fecha_pago,
                        :metodo_pago,
                        :monto_pago,
                        :estado_pago
                    )
                """, {
                    "reserva_id": reserva_id,
                    "fecha_pago": fecha_pago_dt,
                    "metodo_pago": metodo_pago,
                    "monto_pago": monto,
                    "estado_pago": estado_pago
                })

                st.success(f"Pago de ${monto:,.0f} registrado correctamente.")
                st.rerun()

            except Exception as e:
                st.error("Error al registrar el pago.")
                st.code(str(e))


# ---------------------------------------------------
# MANTENIMIENTOS
# ---------------------------------------------------

elif Pagina == "Mantenimientos":
    st.subheader("Mantenimientos registrados")

    mantenimientos = consultar("""
        SELECT 
            m.mantenimiento_id,
            c.nombre_cancha,
            m.fecha_inicio,
            m.fecha_fin,
            m.descripcion,
            m.costo,
            m.estado
        FROM pd_mantenimientos m
        JOIN pd_canchas c
            ON m.cancha_id = c.cancha_id
        ORDER BY m.fecha_inicio DESC
    """)

    st.write(f"Mantenimientos encontrados: **{len(mantenimientos)}**")

    st.dataframe(
        mantenimientos.rename(columns={
            "mantenimiento_id": "ID",
            "nombre_cancha": "Cancha",
            "fecha_inicio": "Inicio",
            "fecha_fin": "Fin",
            "descripcion": "Descripción",
            "costo": "Costo",
            "estado": "Estado"
        }),
        width="stretch",
        hide_index=True
    )