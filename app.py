
import streamlit as st
from PIL import Image, ImageOps
from streamlit_drawable_canvas import st_canvas

st.set_page_config(page_title="Bild bearbeiten", layout="wide")

st.title("Bild hochladen und darauf zeichnen")

uploaded_file = st.file_uploader(
    "Lade ein Bild hoch",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    image = ImageOps.exif_transpose(
        Image.open(uploaded_file)
    ).convert("RGB")

    # Bild auf eine passende Größe bringen
    max_width = 900
    if image.width > max_width:
        new_height = int(image.height * max_width / image.width)
        image = image.resize((max_width, new_height))

    st.subheader("Zeichne auf dein Bild")

    stroke_color = st.color_picker(
        "Farbe auswählen",
        "#ff0000"
    )

    stroke_width = st.slider(
        "Strichbreite",
        1,
        30,
        5
    )

    canvas_result = st_canvas(
        fill_color="rgba(0, 0, 0, 0)",
        stroke_width=stroke_width,
        stroke_color=stroke_color,
        background_image=image,
        background_color=None,
        height=image.height,
        width=image.width,
        drawing_mode="freedraw",
        key="canvas",
    )

    if canvas_result.image_data is not None:
        st.subheader("Deine Zeichnung")

        st.image(
            canvas_result.image_data,
            caption="Bild mit Zeichnung",
            use_container_width=True
        )
