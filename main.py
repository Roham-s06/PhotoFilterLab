# Photo Filter Lab

from io import BytesIO
from pathlib import Path

import streamlit as st
from PIL import Image, ImageEnhance, ImageOps


def roham_filter(photo, brightness, contrast, colour):
    edited = ImageEnhance.Brightness(photo).enhance(brightness)
    edited = ImageEnhance.Contrast(edited).enhance(contrast)
    return ImageEnhance.Color(edited).enhance(colour)


st.title("Photo Filter Lab")
uploaded_file = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png"])
if uploaded_file is None:
    st.stop()

with Image.open(uploaded_file) as image:
    photo = ImageOps.exif_transpose(image).convert("RGB")
st.image(photo, caption="Original photo")

brightness = st.slider("Brightness", -100, 100, 0)
contrast = st.slider("Contrast", -100, 100, 0)
colour = st.slider("Colour", -100, 100, 0)
edited_photo = roham_filter(
    photo, 1 + brightness / 100, 1 + contrast / 100, 1 + colour / 100
)

shadows = st.slider("Shadows", -100, 100, 0)
highlights = st.slider("Highlights", -100, 100, 0)
warmth = st.slider("Warmth", -100, 100, 0)
tint = st.slider("Tint", -100, 100, 0)

# Use the brightness of each pixel to decide how much to change it.
light = edited_photo.convert("L")
masks = {
    "shadows": light.point(lambda p: round(255 * (1 - p / 255) ** 2)),
    "highlights": light.point(lambda p: round(255 * (p / 255) ** 2)),
}

for region, amount in [("shadows", shadows), ("highlights", highlights)]:
    if amount != 0:
        target = "white" if amount > 0 else "black"
        layer = Image.new("RGB", edited_photo.size, target)
        strength = masks[region].point(lambda p: round(p * abs(amount) / 200))
        edited_photo = Image.composite(layer, edited_photo, strength)

red, green, blue = edited_photo.split()
red = red.point(lambda p: round(p * (1 + warmth / 250 + tint / 500)))
green = green.point(lambda p: round(p * (1 - tint / 300)))
blue = blue.point(lambda p: round(p * (1 - warmth / 250 + tint / 500)))
edited_photo = Image.merge("RGB", (red, green, blue))

preset = st.selectbox("Filter", ["Original colours", "Black and white", "Sepia", "Vivid"])
if preset == "Black and white":
    edited_photo = ImageOps.grayscale(edited_photo).convert("RGB")
elif preset == "Sepia":
    grey = ImageOps.grayscale(edited_photo)
    edited_photo = ImageOps.colorize(grey, "#29190e", "#ffe2ad")
elif preset == "Vivid":
    edited_photo = ImageEnhance.Color(edited_photo).enhance(1.4)
    edited_photo = ImageEnhance.Contrast(edited_photo).enhance(1.15)

with st.expander("Rotate and crop"):
    angle = st.slider("Rotate clockwise (degrees)", -180, 180, 0)
    horizontal = st.slider("Keep horizontal range (%)", 0, 100, (0, 100))
    vertical = st.slider("Keep vertical range (%)", 0, 100, (0, 100))

if angle != 0:
    edited_photo = edited_photo.rotate(
        -angle, resample=Image.Resampling.BICUBIC, expand=True, fillcolor="white"
    )

width, height = edited_photo.size
left = min(width - 1, width * horizontal[0] // 100)
top = min(height - 1, height * vertical[0] // 100)
right = max(left + 1, width * horizontal[1] // 100)
bottom = max(top + 1, height * vertical[1] // 100)
edited_photo = edited_photo.crop((left, top, right, bottom))

st.image(edited_photo, caption="Edited photo")

output = BytesIO()
edited_photo.save(output, format="PNG")
st.download_button(
    "Download edited photo",
    data=output.getvalue(),
    file_name=f"{Path(uploaded_file.name).stem}_edited.png",
    mime="image/png",
)

