import streamlit as st
import numpy as np
import pandas as pd
from libreria_funciones_proyecto1 import calcular_margen_neto
from libreria_clases_proyecto1 import InventarioProducto

# ── Configuración de página ──────────────────────────────────────────────────
st.set_page_config(page_title="Python Fundamentals – Proyecto 1", layout="wide")

# ── Menú lateral ─────────────────────────────────────────────────────────────
pagina = st.sidebar.selectbox(
    "Navegación",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

# ══════════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════════
if pagina == "Home":
    st.title("📊 Proyecto 1 – Python Fundamentals")
    st.subheader("Especialización Python for Analytics · DMC Institute")

    st.markdown("---")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### 👤 Datos del estudiante")
        st.write("**Nombre:** Gerardo Prado")
        st.write("**Módulo:** Módulo 1 – Python Fundamentals")
        st.write("**Institución:** DMC Institute")
        st.write("**Año:** 2025")

    with col2:
        st.markdown("### 📌 Descripción del proyecto")
        st.markdown(
            """
            Esta aplicación interactiva fue desarrollada como **Proyecto 1** del Módulo de
            Python Fundamentals. Integra los conceptos fundamentales del módulo:

            - 📋 **Ejercicio 1:** Flujo de caja con listas
            - 🗃️ **Ejercicio 2:** Registro de productos con NumPy y DataFrame
            - 🧮 **Ejercicio 3:** Cálculo de margen neto usando funciones externas
            - 🏭 **Ejercicio 4:** Gestión de inventario con clases (CRUD)
            """
        )

    st.markdown("---")
    st.markdown("### 🛠️ Tecnologías utilizadas")
    st.markdown("`Python` · `Streamlit` · `NumPy` · `Pandas`")


# ══════════════════════════════════════════════════════════════════════════════
# EJERCICIO 1 – Flujo de caja con listas
# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "Ejercicio 1":
    st.title("💰 Ejercicio 1 – Flujo de Caja")
    st.markdown(
        """
        Registra movimientos financieros (ingresos y gastos) en una lista.
        Cada movimiento requiere un concepto, tipo y valor.
        Al finalizar se calcula el **saldo final** y se indica si el flujo está a favor o en contra.
        """
    )
    st.markdown("---")

    # Inicializar lista en session_state
    if "movimientos" not in st.session_state:
        st.session_state.movimientos = []

    # Formulario de ingreso
    col1, col2, col3 = st.columns(3)
    with col1:
        concepto = st.text_input("Concepto", placeholder="Ej: Venta de uvas")
    with col2:
        tipo = st.selectbox("Tipo de movimiento", ["Ingreso", "Gasto"])
    with col3:
        valor = st.number_input("Valor (S/)", min_value=0.01, step=0.01, format="%.2f")

    if st.button("➕ Agregar movimiento"):
        if concepto.strip() == "":
            st.warning("Por favor ingresa un concepto.")
        else:
            st.session_state.movimientos.append({
                "Concepto": concepto.strip(),
                "Tipo": tipo,
                "Valor (S/)": round(valor, 2)
            })
            st.success(f"Movimiento '{concepto}' agregado correctamente.")

    st.markdown("---")

    if st.session_state.movimientos:
        df = pd.DataFrame(st.session_state.movimientos)
        st.subheader("📋 Movimientos registrados")
        st.dataframe(df, use_container_width=True)

        total_ingresos = df[df["Tipo"] == "Ingreso"]["Valor (S/)"].sum()
        total_gastos   = df[df["Tipo"] == "Gasto"]["Valor (S/)"].sum()
        saldo          = total_ingresos - total_gastos

        col1, col2, col3 = st.columns(3)
        col1.metric("✅ Total Ingresos", f"S/ {total_ingresos:,.2f}")
        col2.metric("❌ Total Gastos",   f"S/ {total_gastos:,.2f}")
        col3.metric("📊 Saldo Final",    f"S/ {saldo:,.2f}")

        if saldo >= 0:
            st.success(f"✅ El flujo de caja está **a favor** con un saldo de S/ {saldo:,.2f}")
        else:
            st.error(f"❌ El flujo de caja está **en contra** con un saldo de S/ {saldo:,.2f}")

        if st.button("🗑️ Limpiar movimientos"):
            st.session_state.movimientos = []
            st.rerun()
    else:
        st.info("Aún no hay movimientos registrados. Agrega el primero arriba.")


# ══════════════════════════════════════════════════════════════════════════════
# EJERCICIO 2 – Registro con NumPy y DataFrame
# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "Ejercicio 2":
    st.title("📦 Ejercicio 2 – Registro de Productos con NumPy")
    st.markdown(
        """
        Registra productos usando **arreglos de NumPy**. Cada registro almacena
        nombre, categoría, precio, cantidad y total calculado automáticamente.
        Los datos se consolidan en un **DataFrame** actualizado en pantalla.
        """
    )
    st.markdown("---")

    # Inicializar arrays en session_state
    if "np_nombres"     not in st.session_state: st.session_state.np_nombres     = np.array([], dtype=str)
    if "np_categorias"  not in st.session_state: st.session_state.np_categorias  = np.array([], dtype=str)
    if "np_precios"     not in st.session_state: st.session_state.np_precios     = np.array([], dtype=float)
    if "np_cantidades"  not in st.session_state: st.session_state.np_cantidades  = np.array([], dtype=float)

    # Formulario
    col1, col2 = st.columns(2)
    with col1:
        prod_nombre    = st.text_input("Nombre del producto", placeholder="Ej: Uva Red Globe")
        prod_categoria = st.selectbox("Categoría", ["Fruta fresca", "Producto procesado", "Insumo", "Otro"])
    with col2:
        prod_precio    = st.number_input("Precio unitario (S/)", min_value=0.01, step=0.01, format="%.2f")
        prod_cantidad  = st.number_input("Cantidad (unidades)", min_value=1, step=1)

    if st.button("➕ Agregar producto"):
        if prod_nombre.strip() == "":
            st.warning("Por favor ingresa el nombre del producto.")
        else:
            st.session_state.np_nombres    = np.append(st.session_state.np_nombres,    prod_nombre.strip())
            st.session_state.np_categorias = np.append(st.session_state.np_categorias, prod_categoria)
            st.session_state.np_precios    = np.append(st.session_state.np_precios,    prod_precio)
            st.session_state.np_cantidades = np.append(st.session_state.np_cantidades, prod_cantidad)
            st.success(f"Producto '{prod_nombre}' agregado.")

    st.markdown("---")

    if len(st.session_state.np_nombres) > 0:
        totales = st.session_state.np_precios * st.session_state.np_cantidades
        df_prod = pd.DataFrame({
            "Producto":   st.session_state.np_nombres,
            "Categoría":  st.session_state.np_categorias,
            "Precio (S/)": st.session_state.np_precios,
            "Cantidad":   st.session_state.np_cantidades.astype(int),
            "Total (S/)": np.round(totales, 2)
        })
        st.subheader("📋 Tabla de productos registrados")
        st.dataframe(df_prod, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        col1.metric("📦 Productos registrados", len(df_prod))
        col2.metric("💰 Total ventas",  f"S/ {totales.sum():,.2f}")
        col3.metric("📊 Precio promedio", f"S/ {st.session_state.np_precios.mean():,.2f}")

        if st.button("🗑️ Limpiar productos"):
            for k in ["np_nombres","np_categorias","np_precios","np_cantidades"]:
                del st.session_state[k]
            st.rerun()
    else:
        st.info("Aún no hay productos registrados.")


# ══════════════════════════════════════════════════════════════════════════════
# EJERCICIO 3 – Función externa: calcular_margen_neto
# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "Ejercicio 3":
    st.title("📈 Ejercicio 3 – Cálculo de Margen Neto")
    st.markdown(
        """
        Utiliza la función **`calcular_margen_neto`** de la librería externa para analizar
        la rentabilidad de una empresa o periodo contable.
        Cada cálculo se guarda en un historial tipo DataFrame.
        """
    )
    st.markdown("---")

    if "historial_margen" not in st.session_state:
        st.session_state.historial_margen = []

    col1, col2 = st.columns(2)
    with col1:
        periodo   = st.text_input("Periodo / Empresa", placeholder="Ej: UVICA SAC – Q1 2025")
        ingresos  = st.number_input("Ingresos (S/)",           min_value=0.01, step=1000.0, format="%.2f")
        costos    = st.number_input("Costos de ventas (S/)",   min_value=0.0,  step=1000.0, format="%.2f")
    with col2:
        gastos_op = st.number_input("Gastos operativos (S/)",  min_value=0.0,  step=1000.0, format="%.2f")
        impuestos = st.number_input("Impuestos (S/)",          min_value=0.0,  step=100.0,  format="%.2f")

    if st.button("🧮 Calcular margen neto"):
        if periodo.strip() == "":
            st.warning("Por favor ingresa el nombre del periodo o empresa.")
        else:
            try:
                resultado = calcular_margen_neto(ingresos, costos, gastos_op, impuestos)
                st.success(f"✅ Cálculo completado para: **{periodo}**")

                col1, col2, col3 = st.columns(3)
                col1.metric("Utilidad Bruta",  f"S/ {resultado['utilidad_bruta']:,.2f}")
                col2.metric("Utilidad Neta",   f"S/ {resultado['utilidad_neta']:,.2f}")
                col3.metric("Margen Neto",     f"{resultado['margen_neto_pct']}%")

                st.session_state.historial_margen.append({
                    "Periodo / Empresa":    periodo,
                    "Ingresos (S/)":        ingresos,
                    "Costos (S/)":          costos,
                    "Gastos Op. (S/)":      gastos_op,
                    "Impuestos (S/)":       impuestos,
                    "Utilidad Bruta (S/)":  resultado["utilidad_bruta"],
                    "Utilidad Neta (S/)":   resultado["utilidad_neta"],
                    "Margen Neto (%)":      resultado["margen_neto_pct"]
                })
            except ValueError as e:
                st.error(f"Error de validación: {e}")

    st.markdown("---")
    if st.session_state.historial_margen:
        st.subheader("📋 Historial de cálculos")
        df_hist = pd.DataFrame(st.session_state.historial_margen)
        st.dataframe(df_hist, use_container_width=True)

        if st.button("🗑️ Limpiar historial"):
            st.session_state.historial_margen = []
            st.rerun()
    else:
        st.info("Aún no hay cálculos en el historial.")


# ══════════════════════════════════════════════════════════════════════════════
# EJERCICIO 4 – CRUD con clase InventarioProducto
# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "Ejercicio 4":
    st.title("🏭 Ejercicio 4 – Gestión de Inventario (CRUD)")
    st.markdown(
        """
        Gestiona un inventario usando la clase **`InventarioProducto`** de la librería externa.
        Permite **Crear**, **Leer**, **Actualizar** y **Eliminar** registros de productos.
        """
    )
    st.markdown("---")

    if "inventario" not in st.session_state:
        st.session_state.inventario = {}   # {nombre: dict con atributos}

    tab_crear, tab_ver, tab_actualizar, tab_eliminar = st.tabs(
        ["➕ Crear", "📋 Ver registros", "✏️ Actualizar", "🗑️ Eliminar"]
    )

    # ── CREAR ─────────────────────────────────────────────────────────────────
    with tab_crear:
        st.subheader("Registrar nuevo producto")
        col1, col2 = st.columns(2)
        with col1:
            c_nombre   = st.text_input("Nombre del producto", key="c_nombre")
            c_costo    = st.number_input("Costo unitario (S/)",   min_value=0.01, step=0.01, key="c_costo")
            c_precio   = st.number_input("Precio de venta (S/)",  min_value=0.01, step=0.01, key="c_precio")
        with col2:
            c_stock    = st.number_input("Stock actual (unidades)",  min_value=0, step=1, key="c_stock")
            c_min      = st.number_input("Stock mínimo (unidades)",  min_value=0, step=1, key="c_min")

        if st.button("✅ Crear producto"):
            nombre = c_nombre.strip()
            if nombre == "":
                st.warning("Ingresa un nombre de producto.")
            elif nombre in st.session_state.inventario:
                st.warning(f"El producto '{nombre}' ya existe. Usa la pestaña Actualizar.")
            else:
                try:
                    prod = InventarioProducto(nombre, c_costo, c_precio, c_stock, c_min)
                    st.session_state.inventario[nombre] = prod.resumen()
                    st.session_state.inventario[nombre]["costo_unitario"] = c_costo
                    st.session_state.inventario[nombre]["precio_unitario"] = c_precio
                    st.session_state.inventario[nombre]["stock_minimo"] = c_min
                    st.success(f"Producto '{nombre}' creado exitosamente.")
                except ValueError as e:
                    st.error(f"Error: {e}")

    # ── VER ───────────────────────────────────────────────────────────────────
    with tab_ver:
        st.subheader("Inventario actual")
        if st.session_state.inventario:
            filas = []
            for datos in st.session_state.inventario.values():
                filas.append({
                    "Producto":             datos["producto"],
                    "Stock":                datos["stock_actual"],
                    "Valor Inventario (S/)": datos["valor_inventario"],
                    "Margen Unitario (S/)": datos["margen_unitario"],
                    "Margen (%)":           datos["margen_pct"],
                    "¿Reponer?":            "⚠️ Sí" if datos["necesita_reposicion"] else "✅ No"
                })
            df_inv = pd.DataFrame(filas)
            st.dataframe(df_inv, use_container_width=True)

            col1, col2 = st.columns(2)
            col1.metric("📦 Total productos", len(df_inv))
            col2.metric("💰 Valor total inventario",
                        f"S/ {df_inv['Valor Inventario (S/)'].sum():,.2f}")
        else:
            st.info("No hay productos en el inventario. Ve a la pestaña Crear.")

    # ── ACTUALIZAR ────────────────────────────────────────────────────────────
    with tab_actualizar:
        st.subheader("Actualizar producto existente")
        if not st.session_state.inventario:
            st.info("No hay productos para actualizar.")
        else:
            seleccion = st.selectbox("Selecciona producto", list(st.session_state.inventario.keys()), key="sel_act")
            datos_act = st.session_state.inventario[seleccion]

            col1, col2 = st.columns(2)
            with col1:
                u_costo  = st.number_input("Nuevo costo unitario (S/)",  value=float(datos_act["costo_unitario"]),  step=0.01, key="u_costo")
                u_precio = st.number_input("Nuevo precio de venta (S/)", value=float(datos_act["precio_unitario"]), step=0.01, key="u_precio")
            with col2:
                u_stock  = st.number_input("Nuevo stock actual",  value=int(datos_act["stock_actual"]), step=1, key="u_stock")
                u_min    = st.number_input("Nuevo stock mínimo",  value=int(datos_act["stock_minimo"]), step=1, key="u_min")

            if st.button("✏️ Guardar cambios"):
                try:
                    prod = InventarioProducto(seleccion, u_costo, u_precio, u_stock, u_min)
                    actualizado = prod.resumen()
                    actualizado["costo_unitario"]  = u_costo
                    actualizado["precio_unitario"] = u_precio
                    actualizado["stock_minimo"]    = u_min
                    st.session_state.inventario[seleccion] = actualizado
                    st.success(f"Producto '{seleccion}' actualizado.")
                except ValueError as e:
                    st.error(f"Error: {e}")

    # ── ELIMINAR ──────────────────────────────────────────────────────────────
    with tab_eliminar:
        st.subheader("Eliminar producto")
        if not st.session_state.inventario:
            st.info("No hay productos para eliminar.")
        else:
            seleccion_del = st.selectbox("Selecciona producto a eliminar",
                                         list(st.session_state.inventario.keys()), key="sel_del")
            st.warning(f"¿Confirmas que deseas eliminar **'{seleccion_del}'**? Esta acción no se puede deshacer.")
            if st.button("🗑️ Confirmar eliminación"):
                del st.session_state.inventario[seleccion_del]
                st.success(f"Producto '{seleccion_del}' eliminado.")
                st.rerun()
