import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
import processing

# Set page layout
st.set_page_config(page_title="Satellite Image Analyzer", layout="wide")

st.title("🌍 Satellite Image Analyzer")
st.markdown("Upload a satellite image or select a sample image to analyze land use (Vegetation, Water, Urban).")

# Sidebar for options
st.sidebar.header("Options")
analysis_type = st.sidebar.radio(
    "Select Analysis Type",
    ("Vegetation Index", "Water Body Detection", "Urban Area Detection", "All")
)

# Function to load sample images
def get_sample_images():
    sample_dir = "sample_images"
    if not os.path.exists(sample_dir):
        return []
    return [f for f in os.listdir(sample_dir) if f.endswith(('.jpg', '.jpeg', '.png'))]

samples = get_sample_images()
upload_mode = st.radio("Choose Image Source:", ("Upload an Image", "Use Sample Image"))

image_file = None
image_path = None

if upload_mode == "Upload an Image":
    image_file = st.file_uploader("Upload an Image", type=["jpg", "png", "jpeg"])
elif upload_mode == "Use Sample Image":
    if samples:
        selected_sample = st.selectbox("Select a Sample Image", samples)
        image_path = os.path.join("sample_images", selected_sample)
        image_file = image_path
    else:
        st.warning("No sample images found. Please upload one or run `download_samples.py`.")

if image_file is not None:
    # Load image
    if isinstance(image_file, str):
        # It's a path
        image = cv2.imread(image_file)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    else:
        # It's an uploaded file
        file_bytes = np.asarray(bytearray(image_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, 1)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
    st.subheader("Original Image")
    st.image(image, use_column_width=True)
    
    # Process image
    st.markdown("---")
    st.header("Analysis Results")
    
    total_pixels = image.shape[0] * image.shape[1]
    hsv_image = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    
    col1, col2, col3 = st.columns(3)
    
    if analysis_type in ("Vegetation Index", "All"):
        veg_mask, veg_pct = processing.detect_vegetation(hsv_image, total_pixels)
        veg_overlay = processing.apply_mask_color(image, veg_mask, (0, 255, 0)) # Green overlay
        with col1:
            st.subheader(f"🌿 Vegetation: {veg_pct:.2f}%")
            st.image(veg_overlay, use_column_width=True, caption="Vegetation Detected")

    if analysis_type in ("Water Body Detection", "All"):
        water_mask, water_pct = processing.detect_water(hsv_image, total_pixels)
        water_overlay = processing.apply_mask_color(image, water_mask, (0, 0, 255)) # Blue overlay
        with col2:
            st.subheader(f"💧 Water: {water_pct:.2f}%")
            st.image(water_overlay, use_column_width=True, caption="Water Detected")
            
    if analysis_type in ("Urban Area Detection", "All"):
        urban_mask, urban_pct = processing.detect_urban(image, total_pixels)
        urban_overlay = processing.apply_mask_color(image, urban_mask, (255, 0, 0)) # Red overlay
        with col3:
            st.subheader(f"🏙️ Urban Area: {urban_pct:.2f}%")
            st.image(urban_overlay, use_column_width=True, caption="Urban Area Detected")
