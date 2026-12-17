import streamlit as st
from fpdf import FPDF
from datetime import date

st.set_page_config(page_title="Recuento Frutas Gisbert", page_icon="📦", layout="centered")
st.title("📦 Existencias Frutas Gisbert S.L.")
st.caption("VERSION 08 · 02/02/2025 — Suma automática entre cámaras (total para Esteban)")

ZONAS = ["Cámara 1", "Cámara 2", "Cámara 3", "Cámara 4", "Pasillo"]

CATALOGO = {
    "FRUTA": [
        "AGUACATE EXTRA",
        "AGUACATE TROP",
        "ALBARICOQUES EXTRA",
        "PICOTA GORDA",
        "CEREZA CAL 30 +",
        "CHIRIMOLLA",
        "CIRUELA AMARILLA",
        "CIRUELA ROJA",
        "FRESON 2",
        "FRESON EXTRA",
        "GRANADAS",
        "CAQUIS",
        "KIWI ZESPRI",
        "KIWIS GOLD",
        "KIWIS PRIMERA",
        "LIMONES EXTRA",
        "MANDARINA CAL. 1X",
        "MANGO BARCO",
        "MANGOS AVION",
        "MANZA GOLDEN cal. 18",
        "MANZA GOLDEN cal.24",
        "MANZANA AMBROSIA",
        "MANZA Golden Perlin",
        "MANZA GRANY SMIT",
        "MANZA FUJI",
        "MANZA KENCY",
        "MANZA PINK LADY",
        "MANZA REINETA",
        "MANZA ROYAL GALA",
        "MANZA STARKIN",
        "MELOCOTON AMARILLO",
        "MELON BOLLO",
        "MELON CANTALU",
        "MELON GALIA",
        "MELON EXTRA",
        "NARANJA ZUMO GRANEL",
        "NARANJA MESA GORDA 1ª",
        "NARANJA MESA MEDIANA 4/5",
        "NECTARINA",
        "PAPAYA",
        "PARAGUAYAS",
        "PERA AGUA CAL. 18 / 20",
        "PERA RINCON DEL SOTO",
        "PERA CONFE CAL. 18",
        "PERA CONFE CAL. 24",
        "PIÑA",
        "PIÑA AVION",
        "PLATANO BANANA",
        "PLATANO CANARIO",
        "PLATANO MACHO",
        "YUCA",
        "SANDIA NEGRA RAYADA",
        "SANDIA FASION",
        "POMELO",
        "UVA BLANCA",
        "UVA ROJA",
        "UVA ROJA SIN PEPITA",
        "UVA BLANCA SIN PEPITA",
    ],
    "PATATAS": [
        "PATATA TORNEAR",
        "PATATA VIOLETA",
        "PATATA ARRUGA",
        "PATATA LAVADA 25 K",
        "PATATA ROJA",
        "PATATA CALIBRADA",
    ],
    "VERDURA": [
        "ACELGAS",
        "ACELGA ROJA",
        "AJETES",
        "AJOS EXTRA",
        "AJOS PELADOS",
        "ALCACHOFAS",
        "APIO BOLSA AMARILLO",
        "APIO VERDE RAMA",
        "BATATA",
        "BERENJENAS",
        "BERENJENA RAYADA",
        "BERENJENA CHINA",
        "BROCOLI",
        "CALABACINES",
        "CALABAZA",
        "CEBOLLA ROJA",
        "CEBOLLAS",
        "CEBOLLAS DULCE",
        "CEBOLLETAS FRANCESA",
        "CEBOLLETAS MANOJO",
        "CHALOTA",
        "CHAMPIÑONES",
        "CHAMPI ENTERO BANDE",
        "CHAMPI LAMINA BANDE",
        "CHAMPI PIE CORTADO",
        "CHAMPI PORTOBELO",
        "SETAS",
        "SETAS BANDEJA",
        "SETAS EHRENJI",
        "SETAS SHITAKE",
        "SETAS SIMENGI BLANCO",
        "SETAS SIMENGI MARON",
        "SETA ENOKI",
        "COGOLLO",
        "COLCHINA",
        "COLIFLOR",
        "CORAZON DE COGOLLOS",
        "ENDIA ROJA",
        "ENDIVIAS",
        "ESPARAGO VERDE",
        "ESPARAGO VERDE GORDO",
        "JENJIBRE",
        "JUDIAS VERDES",
        "LECHUGA ACHICORIA",
        "LECHUGA BATAVIA",
        "LECHUGA FRISE",
        "LECHUGA HOJA ROBLE",
        "LECHUGA ICEBER",
        "LECHUGA LOLLO ROSO",
        "LECHUGA ROMANA BOLSA",
        "LECHUGA ROMANA LUCAS",
        "LECHUGA TROCADERO",
        "LECHUGA VIVA",
        "LOMBARDA",
        "PEPINO",
        "PEPINO HOLANDES",
        "PIMIENTO AMARILLO",
        "PIMIENTO ITALIANO",
        "PIMIENTO ITALIANO ROJO",
        "PIMIENTO PADRON granel",
        "PIMIENTO ROJO EXTRA",
        "PIMIENTO VERDE EXTRA",
        "TOMATE AZUL",
        "TOMATE CHEROKI",
        "TOMATE CHERRY DIVINO",
        "TOMATE CHERRY LOBELLO",
        "TOMATE CHERRY AMARILLO",
        "TOMATE CHERRY CAPARROS",
        "TOMATE CHERRY COKTEL",
        "TOMATE CHERRY GRANEL",
        "TOMATE CHERRY KUMATO",
        "TOMATE CHERRY PERA",
        "TOMATE CHERRY RAMA",
        "TOMATE COLGAR",
        "TOMATE CORAZON BUEY",
        "TOMATE ENSALADA",
        "TOMATE GORDO 3G",
        "TOMATE KUMATO",
        "TOMATE PERA",
        "TOMATE RAF",
        "TOMATE RAMA",
        "TOMATE REVELION",
        "TOMATE ROSA",
        "TOMATE SALSA",
        "BIMI",
        "KALE GRANEL",
        "CELERY",
        "CHIRIVIA",
        "HINOJO TRONCO",
        "MAIZ NATURAL CRUDO",
        "MAIZ COCIDO",
        "NABO DAICON",
        "NABO PEQUEÑO",
        "PACHOY",
        "PUERROS FINOS",
        "PUERROS GORDOS",
        "RABANITO BOLSA",
        "REMOLACHA COCIDA",
        "REMOLACHA CRUDA",
        "REPOLLO RIZADO",
        "REPOLLO LISO",
        "REPOLLO CONICO",
        "ZANAHORIAS GORDAS",
        "GUINDILLA ROJA PAQUETE",
        "ÑORAS PAQUETE",
        "PTO CHORRIZERO PAQUETE",
    ],
    "BROTES Y GERMINADOS": [
        "BROTE DE ALFALFA",
        "BROTE DE SOJA",
        "GERMINADO REMOLA",
        "GERMINADO DE CEBOLLA",
        "GERMINADO DE ESPARRAGO",
        "GERMINADO DE LENTEJAS",
        "GERMINADO DE PUERROS",
        "GERMINADO DE RAVANO",
        "GERMINADO LOMBARDA",
        "CHILE ROJO VERDE",
        "HOJA DE SHISO VERDE",
        "SAKURA MIX",
        "AFILIA-BROTE RABANO",
        "RAIZ DE LOTTO",
        "BROTE DE ROK CHIVES",
        "TAHOO",
        "GHOA CRESS BROTE CILANTRO",
        "BROTE DE GUISANTE DE TAGUS",
    ],
    "4ª GAMA / FLORETTE": [
        "ES FLO BROTES ESPINACA 125G/6",
        "ES FLO ICEBERG PARA ENSALADA 1000G/5",
        "ES FLO L-6 1000G/3",
        "ES FLO CAJA 1 KG RUCULA 500G/2",
        "ES FLO CAJA 1 KG CANONIGO 500G/2",
        "ES FLO SILVESTRE 250G/4",
        "ES FLO MEZCLUM FS 500G/4",
        "ES FLO BARQUETA CANONIGO 100G/6",
        "ES FLO BARQUETA RUCULA 100G/6",
        "ES FLO MICROBROTES 50G/4",
        "ES FLO PICATOSTES FOOD SERVICE 500G/10",
        "ES FRM PENSAMIENTOS MINI 10G/6",
        "ES FLO ENS COMPLETA CESAR 210G/6",
        "ES FLO ENS COMPLETA PASTA Y RUCULA 325G/6",
        "ES FLO MANZANA FLORETTE 80G/20",
        "ES FLO ACELGA 300G/6",
        "ES FLO CAMPESTRE 500G/4",
        "ES FLO ZANAHORIA RALLADA 2 500G/5",
        "ES FLO COLESLAW 500G/6",
        "ES FLO HOJA DE ESPINACA 250G/4",
        "ES FRM MIX PETALOS 10G/6",
        "ES FLO BROTES DELUXE 100G/6",
        "ENSALADA VARIADA",
        "BROTES VERDES DEL HUERTICO",
        "ZUMO DE LIMON",
        "ZUMO DE NARANJA",
    ],
    "FRUTAS DEL BOSQUE": [
        "ARANDANOS",
        "FRAMBUESA",
        "GROSELLA",
        "MORAS",
    ],
    "MINIS Y VARIOS": [
        "ZANAHORIA BABY",
        "MAIZ BABY",
        "BERENJENA BABY",
        "CALABACIN BABY",
        "FRISALI",
        "FRUTA LA PASION",
        "GUISANTE LAGRIMA",
        "JALAPEÑO",
        "KUNKUAT",
        "LEMON GRASS",
        "LIMAS",
        "MARACUYA",
        "TIRABEQUE",
        "CHILE",
    ],
    "HIERBAS AROMATICAS": [
        "ALBAHACA",
        "CEBOLLINO CHINO",
        "CIBULE",
        "CILANTRO",
        "ENELDO",
        "H.BUENA",
        "LAUREL",
        "MENTA",
        "PEREJIL",
        "PEREJIL RIZADO",
        "PERIFOLLO",
        "ROMERO",
        "SALICORNIA",
        "SALVIA",
        "TOMILLO",
        "BORRUJA O PAMPLINA",
    ],
}

UNIDADES = ["C", "Kg", "S", "P", "PZ", "BAN", "MJOS", "BLS", "L"]
ETIQUETAS_UNIDAD = {
    "C": "C (Cajas)",
    "Kg": "Kg (Kilos)",
    "S": "S (Sacos)",
    "P": "P (Palets)",
    "PZ": "PZ (Piezas)",
    "BAN": "BAN (Bandejas)",
    "MJOS": "MJOS (Manojos)",
    "BLS": "BLS (Bolsas)",
    "L": "L (Litros)",
}

if "conteo" not in st.session_state:
    st.session_state["conteo"] = {}
if "unidades" not in st.session_state:
    st.session_state["unidades"] = {}

def unidad_por_defecto(prod):
    return "L" if prod.startswith("ZUMO DE ") else "C"

def formato_num(val):
    return str(int(val)) if val == int(val) else f"{val:g}"

def resumen_producto(prod):
    sumas = {}
    for z in ZONAS:
        clave = f"{z}::{prod}"
        val = float(st.session_state["conteo"].get(clave, 0.0))
        if val > 0:
            uni = st.session_state["unidades"].get(clave, unidad_por_defecto(prod))
            sumas[uni] = sumas.get(uni, 0.0) + val
    partes = [f"{formato_num(sumas[u])}{u}" for u in UNIDADES if u in sumas]
    return "+".join(partes)

def texto_pdf(cadena):
    return cadena.encode("latin-1", "replace").decode("latin-1")

def generar_pdf_esteban():
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    margen_x = 5
    ancho_total = 200
    gap = 1.8
    ancho_col = (ancho_total - gap * 3) / 4
    ancho_val = 14.0
    ancho_nom = ancho_col - ancho_val
    alto_fila = 3.85

    hoy = date.today().strftime("%d/%m/%Y")
    pdf.set_font("Helvetica", "B", 7.8)
    pdf.set_xy(margen_x, 5)
    pdf.cell(ancho_total - 108, 5, texto_pdf(f"ESISTENCIAS   FRUTAS GISBERT S.L   -   FECHA: {hoy}"), align="L")
    pdf.set_font("Helvetica", "B", 4.6)
    pdf.cell(108, 5, texto_pdf("C=Cajas Kg=Kilos S=Sacos P=Palets PZ=Piezas BAN=Bandejas MJOS=Manojos BLS=Bolsas L=Litros | V08"), align="R")

    def pintar_bloque(col_idx, y_inicio, titulo, items, mostrar_titulo=True):
        x = margen_x + col_idx * (ancho_col + gap)
        y = y_inicio
        if mostrar_titulo:
            pdf.set_fill_color(218, 223, 230)
            pdf.set_font("Helvetica", "B", 6.0)
            pdf.set_xy(x, y)
            pdf.cell(ancho_col, alto_fila, texto_pdf(titulo), border=1, fill=True, align="C")
            y += alto_fila
        for prod in items:
            valor = resumen_producto(prod)
            pdf.set_xy(x, y)
            pdf.set_font("Helvetica", "", 4.8)
            pdf.cell(ancho_nom, alto_fila, texto_pdf(prod[:26]), border=1, align="L")
            pdf.set_font("Helvetica", "B", 4.9 if len(valor) <= 6 else 4.0)
            pdf.cell(ancho_val, alto_fila, texto_pdf(valor), border=1, align="C")
            y += alto_fila
        return y

    y0 = 11.5
    verdura = CATALOGO["VERDURA"]
    corte_verdura = verdura.index("LOMBARDA") + 1
    verdura_col2 = verdura[:corte_verdura]
    verdura_col3 = verdura[corte_verdura:]

    brotes = CATALOGO["BROTES Y GERMINADOS"]
    brotes_col2 = brotes[:9]
    brotes_col3 = brotes[9:]

    # Columna 1: FRUTA + PATATAS
    y1 = pintar_bloque(0, y0, "FRUTA", CATALOGO["FRUTA"])
    pintar_bloque(0, y1 + 1.5, "PATATAS", CATALOGO["PATATAS"])

    # Columna 2: VERDURA (1ª parte) + BROTES Y GERMINADOS (1ª parte)
    y2 = pintar_bloque(1, y0, "VERDURA", verdura_col2)
    x_brotes = margen_x + 1 * (ancho_col + gap)
    y_brotes = max(y2 + 1.5, y0 + 56 * alto_fila)
    pdf.set_fill_color(218, 223, 230)
    pdf.set_font("Helvetica", "B", 6.0)
    pdf.set_xy(x_brotes, y_brotes)
    pdf.cell(ancho_col * 2 + gap, alto_fila, texto_pdf("BROTES   Y   GERMINADOS"), border=1, fill=True, align="C")
    pintar_bloque(1, y_brotes + alto_fila, "", brotes_col2, mostrar_titulo=False)

    # Columna 3: VERDURA (2ª parte) + BROTES Y GERMINADOS (2ª parte)
    pintar_bloque(2, y0, "VERDURA", verdura_col3)
    pintar_bloque(2, y_brotes + alto_fila, "", brotes_col3, mostrar_titulo=False)

    # Columna 4: 4ª GAMA + FRUTAS DEL BOSQUE + MINIS Y VARIOS + HIERBAS AROMATICAS
    y4 = pintar_bloque(3, y0, "4ª GAMA / FLORETTE", CATALOGO["4ª GAMA / FLORETTE"])
    y4 = pintar_bloque(3, y4 + 1.5, "FRUTAS   DEL   BOSQUE", CATALOGO["FRUTAS DEL BOSQUE"])
    y4 = pintar_bloque(3, y4 + 1.5, "MINIS   Y   VARIOS", CATALOGO["MINIS Y VARIOS"])
    pintar_bloque(3, y4 + 1.5, "HIERBAS   AROMATICAS", CATALOGO["HIERBAS AROMATICAS"])

    return bytes(pdf.output())

tab_contar, tab_resumen = st.tabs(["1. Contar por cámara", "2. Total para Esteban"])

with tab_contar:
    zona = st.selectbox("¿En qué zona estás ahora?", ZONAS)
    seccion = st.selectbox("Sección de la hoja:", list(CATALOGO.keys()))
    st.caption("Unidades: **C** = Cajas · **Kg** = Kilos · **S** = Sacos · **P** = Palets · **PZ** = Piezas · **BAN** = Bandejas · **MJOS** = Manojos · **BLS** = Bolsas · **L** = Litros")
    filtro = st.text_input("Buscar producto (opcional):", placeholder="Ej. PIMIENTO, TOMATE, NARANJA...")

    productos = [p for p in CATALOGO[seccion] if filtro.strip().upper() in p.upper()]

    for prod in productos:
        clave = f"{zona}::{prod}"
        clave_uni = f"uni::{zona}::{prod}"
        if clave not in st.session_state:
            st.session_state[clave] = float(st.session_state["conteo"].get(clave, 0.0))
        if clave_uni not in st.session_state:
            st.session_state[clave_uni] = st.session_state["unidades"].get(clave, unidad_por_defecto(prod))

        st.session_state["conteo"][clave] = float(st.session_state[clave])
        st.session_state["unidades"][clave] = st.session_state[clave_uni]
        acum_txt = resumen_producto(prod)

        c1, c2, c3 = st.columns([1.85, 1.15, 1.0])
        with c1:
            etiqueta = f"**{prod}**"
            if acum_txt:
                etiqueta += f"  *(Total: {acum_txt})*"
            st.markdown(etiqueta)
        with c2:
            st.number_input(
                prod,
                min_value=0.0,
                step=0.5,
                key=clave,
                label_visibility="collapsed",
            )
            st.session_state["conteo"][clave] = float(st.session_state[clave])
        with c3:
            st.selectbox(
                f"Unidad {prod}",
                UNIDADES,
                key=clave_uni,
                label_visibility="collapsed",
            )
            st.session_state["unidades"][clave] = st.session_state[clave_uni]

with tab_resumen:
    st.subheader("Hoja completa en el formato de Esteban")

    pdf_bytes = generar_pdf_esteban()
    st.download_button(
        label="📄 Descargar hoja PDF completa para Esteban",
        data=pdf_bytes,
        file_name=f"existencias_frutas_gisbert_{date.today().strftime('%Y-%m-%d')}.pdf",
        mime="application/pdf",
        type="primary",
    )

    solo_con_stock = st.checkbox("Mostrar en la vista previa solo productos con cantidad mayor que 0", value=False)

    lineas = [
        "ESISTENCIAS FRUTAS GISBERT S.L (VERSION 08 02/02/2025)",
        "C=Cajas | Kg=Kilos | S=Sacos | P=Palets | PZ=Piezas | BAN=Bandejas | MJOS=Manojos | BLS=Bolsas | L=Litros",
        "",
    ]
    for sec, lista in CATALOGO.items():
        bloque = []
        for prod in lista:
            val = resumen_producto(prod)
            if not solo_con_stock or val:
                bloque.append(f"{prod}: {val}" if val else f"{prod}:")
        if bloque:
            lineas.append(f"=== {sec} ===")
            lineas.extend(bloque)
            lineas.append("")

    texto_final = "\n".join(lineas).strip()
    st.text_area("Vista previa / texto para WhatsApp:", value=texto_final, height=340)

    if st.button("🗑️ Reiniciar recuento a cero"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
