import streamlit as st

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

if "conteo" not in st.session_state:
    st.session_state["conteo"] = {}

def total_producto(prod):
    return sum(st.session_state["conteo"].get(f"{z}::{prod}", 0.0) for z in ZONAS)

def formato_num(val):
    return str(int(val)) if val == int(val) else f"{val:g}"

tab_contar, tab_resumen = st.tabs(["1. Contar por cámara", "2. Total para Esteban"])

with tab_contar:
    zona = st.selectbox("¿En qué zona estás ahora?", ZONAS)
    seccion = st.selectbox("Sección de la hoja:", list(CATALOGO.keys()))
    filtro = st.text_input("Buscar producto (opcional):", placeholder="Ej. PIMIENTO, TOMATE, NARANJA...")

    productos = [p for p in CATALOGO[seccion] if filtro.strip().upper() in p.upper()]

    for prod in productos:
        clave = f"{zona}::{prod}"
        actual = float(st.session_state["conteo"].get(clave, 0.0))
        acum = total_producto(prod)
        c1, c2 = st.columns([2.2, 1.3])
        with c1:
            etiqueta = f"**{prod}**"
            if acum > 0:
                etiqueta += f"  *(Total: {formato_num(acum)})*"
            st.markdown(etiqueta)
        with c2:
            nuevo = st.number_input(
                prod,
                min_value=0.0,
                step=1.0,
                value=actual,
                key=clave,
                label_visibility="collapsed",
            )
            st.session_state["conteo"][clave] = nuevo

with tab_resumen:
    st.subheader("Total acumulado (orden exacto de la hoja)")
    solo_con_stock = st.checkbox("Mostrar solo productos con cantidad mayor que 0", value=True)

    lineas = ["ESISTENCIAS FRUTAS GISBERT S.L (VERSION 08 02/02/2025)", ""]
    for sec, lista in CATALOGO.items():
        bloque = []
        for prod in lista:
            tot = total_producto(prod)
            if not solo_con_stock or tot > 0:
                bloque.append(f"{prod}: {formato_num(tot)}")
        if bloque:
            lineas.append(f"=== {sec} ===")
            lineas.extend(bloque)
            lineas.append("")

    texto_final = "\n".join(lineas).strip()
    st.text_area("Listo para copiar y mandar a Esteban por WhatsApp:", value=texto_final, height=380)

    st.download_button(
        label="💾 Descargar total (.txt)",
        data=texto_final,
        file_name="existencias_frutas_gisbert_total.txt",
        mime="text/plain",
    )

    if st.button("🗑️ Reiniciar recuento a cero"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
