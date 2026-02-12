import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="StyleAI 👗", layout="wide")

st.title("👗 StyleAI - AI Powered Fashion Stylist")
st.write("Upload your photo to get personalized fashion recommendations!")

# --------- Skin Tone Detection Function ----------
def detect_skin_tone(image):
    img = np.array(image)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    # Convert to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Skin mask range
    lower = np.array([0, 40, 60])
    upper = np.array([25, 255, 255])
    mask = cv2.inRange(hsv, lower, upper)

    skin = cv2.bitwise_and(img, img, mask=mask)

    # Calculate average brightness
    mean_color = cv2.mean(skin, mask=mask)

    brightness = np.mean(mean_color[:3])

    if brightness > 170:
        return "Fair"
    elif brightness > 130:
        return "Medium"
    elif brightness > 90:
        return "Olive"
    else:
        return "Deep"

# --------- Recommendation Engine ----------
def get_recommendations(skin_tone, gender):
    recommendations = {}

    if skin_tone == "Fair":
        colors = ["Emerald Green", "Royal Blue", "Burgundy", "Lavender"]
    elif skin_tone == "Medium":
        colors = ["Coral", "Teal", "Mustard", "Navy Blue"]
    elif skin_tone == "Olive":
        colors = ["Olive Green", "Cream", "Rust", "Deep Purple"]
    else:
        colors = ["Bright Yellow", "White", "Hot Pink", "Cobalt Blue"]

    if gender == "Female":
        recommendations["Dress Codes"] = ["Formal Gown", "Business Suit", "Casual Kurti & Jeans", "Party Dress"]
        recommendations["Hairstyles"] = ["Soft Curls", "Layered Cut", "Sleek Ponytail"]
        recommendations["Accessories"] = ["Gold Earrings", "Statement Necklace", "Bracelet", "Handbag"]
    else:
        recommendations["Dress Codes"] = ["Blazer & Trousers", "Formal Shirt & Pants", "Casual T-shirt & Jeans"]
        recommendations["Hairstyles"] = ["Undercut", "Side Fade", "Classic Short Cut"]
        recommendations["Accessories"] = ["Watch", "Leather Belt", "Sunglasses"]

    recommendations["Best Colors"] = colors

    return recommendations

# --------- Shopping Links ----------
def get_shopping_links():
    return {
        "Amazon": "https://www.amazon.in/s?k=fashion+clothing",
        "Myntra": "https://www.myntra.com/",
        "Zara": "https://www.zara.com/in/"
    }

# --------- UI ----------
uploaded_file = st.file_uploader("Upload Your Clear Face Image", type=["jpg", "png"])

gender = st.selectbox("Select Your Gender", ["Female", "Male"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, width=True)

    skin_tone = detect_skin_tone(image)
    st.success(f"Detected Skin Tone: {skin_tone}")

    recs = get_recommendations(skin_tone, gender)

    st.subheader("🎨 Recommended Color Palette")
    for color in recs["Best Colors"]:
        st.write("✔️", color)

    st.subheader("👗 Outfit Suggestions")
    for outfit in recs["Dress Codes"]:
        st.write("✔️", outfit)

    st.subheader("💇 Hairstyle Suggestions")
    for style in recs["Hairstyles"]:
        st.write("✔️", style)

    st.subheader("👜 Accessories")
    for acc in recs["Accessories"]:
        st.write("✔️", acc)

    st.subheader("🛍️ Shop Your Look")
    links = get_shopping_links()
    for store, link in links.items():
        st.markdown(f"[Shop on {store}]({link})")
