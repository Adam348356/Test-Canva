
import streamlit as st
from streamlit_drawable_canvas import st_canvas
from PIL import Image
import numpy as np
import io

# Seiteneinstellungen
st.set_page_config(
    page_title="Image Painter",
    page_icon="🎨",
    layout="wide"
)

st.title("🎨 Image Painter")
st.write("Lade ein Bild hoch und male direkt darauf.")

# Bild hochladen
uploaded_file = st.file_uploader(
    "Bild hochladen",
    type=["png", "jpg", "jpeg", "webp"]
)

if uploaded_file is not None:

    original_image = Image.open(uploaded_file).convert("RGBA")

    # Bild verkleinern, falls es zu groß ist
    max_width = 900

    if original_image.width > max_width:
        ratio = max_width / original_image.width
        new_size = (
            max_width,
            int(original_image.height * ratio)
        )
        original_image = original_image.resize(new_size)

    st.subheader("Deine Leinwand")

    # Werkzeuge
    col1, col2, col3 = st.columns(3)

    with col1:
        drawing_mode = st.selectbox(
            "Werkzeug",
            ["Freihand", "Linie", "Rechteck", "Kreis", "Radierer"]
        )

    with col2:
        stroke_color = st.color_picker(
            "Farbe",
            "#FF0000"
        )

    with col3:
        stroke_width = st.slider(
            "Stiftgröße",
            min_value=1,
            max_value=50,
            value=5
        )

    # Zeichenmodi
    mode_mapping = {
        "Freihand": "freedraw",
        "Linie": "line",
        "Rechteck": "rect",
        "Kreis": "circle",
        "Radierer": "eraser"
    }

    selected_mode = mode_mapping[drawing_mode]

    if selected_mode == "eraser":
        stroke_color = "#FFFFFF"

    # Zeichenfläche
    canvas_result = st_canvas(
        fill_color="rgba(255, 255, 255, 0.0)",
        stroke_width=stroke_width,
        stroke_color=stroke_color,
        background_image=original_image,
        height=original_image.height,
        width=original_image.width,
        drawing_mode=selected_mode,
        return_image_data=True,
        key="canvas",
    )

    # Bild zum Download bereitstellen
    if canvas_result.image_data is not None:

        result_image = Image.fromarray(
            canvas_result.image_data.astype("uint8")
        ).convert("RGBA")

        buffer = io.BytesIO()
        result_image.save(buffer, format="PNG")
        buffer.seek(0)

        st.download_button(
            label="⬇️ Bild herunterladen",
            data=buffer,
            file_name="mein_bild.png",
            mime="image/png",
            use_container_width=True
        )

else:
    st.info("Bitte lade zuerst ein Bild hoch.")
