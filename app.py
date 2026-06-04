import streamlit as st
from PIL import Image
from predictions import predict
import os

# Professional layout setup
st.set_page_config(page_title="Bone Fracture Detection System", page_icon="🦴", layout="centered")

# Custom CSS injector for medical dashboard aesthetic
st.markdown("""
    <style>
    /* Main App Background Tuning */
    .stApp {
        background-color: #0E1117;
    }
    
   /* Document Headers */
    h1 {
        color: #FFFFFF;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        font-weight: 700;
        margin-bottom: 4px !important;
        white-space: nowrap; /* Prevents text from breaking into multiple lines */
        font-size: clamp(24px, 5vw, 40px); /* Dynamically shrinks font size if the screen gets too small */
    }
    
    /* Result Cards Base Styling */
    .report-card {
        background-color: #161B22;
        border: 1px solid #30363D;
        border-radius: 8px;
        padding: 20px;
        margin-top: 15px;
        margin-bottom: 15px;
    }
    
    .metric-title {
        font-size: 14px;
        color: #8B949E;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 5px;
    }
    
    .metric-value {
        font-size: 24px;
        font-weight: 600;
        color: #C9D1D9;
    }
    </style>
""", unsafe_allow_html=True)

# Application Header Elements
st.markdown("<h1>🦴 Bone Fracture Detection System</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #8B949E; font-size: 16px;'>AI-assisted radiographic evaluation framework for bone fracture detection.</p>", unsafe_allow_html=True)
st.markdown("---")

# Informational Matrix Accordion
with st.expander("ℹ️ System Diagnostics Reference & Performance Rules"):
    try:
        rules_img = Image.open("images/rules.jpeg")
        st.image(rules_img, caption="Operational Processing Hierarchy", use_container_width=True)
    except FileNotFoundError:
        st.caption("Reference image configuration missing from localized storage.")

# Primary Workspace Grid (Image Input Left, Target Render Right)
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("<h3 style='color: #C9D1D9; font-size: 18px; margin-bottom: 10px;'>Target Imaging Selection</h3>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload X-Ray File (DICOM export format / JPG / PNG)", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
    
    predict_clicked = False
    if uploaded_file is not None:
        st.markdown("<br>", unsafe_allow_html=True)
        # Styled processing trigger
        predict_clicked = st.button("Analyze X-Ray Image", type="primary", use_container_width=True)

with col2:
    st.markdown("<h3 style='color: #C9D1D9; font-size: 18px; margin-bottom: 10px;'>Imaging Preview</h3>", unsafe_allow_html=True)
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption=' Preview', use_container_width=True)
    else:
        st.markdown("""
            <div style='border: 2px dashed #30363D; border-radius: 8px; height: 180px; display: flex; align-items: center; justify-content: center;'>
                <p style='color: #484F58;'>Upload an X-ray image to preview..</p>
            </div>
        """, unsafe_allow_html=True)

# Execution Pipeline and Diagnostic Reporting Output
if uploaded_file is not None and predict_clicked:
    temp_dir = "temp_upload"
    os.makedirs(temp_dir, exist_ok=True)
    temp_path = os.path.join(temp_dir, uploaded_file.name)
    
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Analyzing"):
        try:
            # Multi-stage deep model assessment
            bone_type = predict(temp_path, model="Parts")
            fracture_status = predict(temp_path, model=bone_type)
            
            st.markdown("---")
            st.markdown("<h2 style='color: #FFFFFF; font-size: 22px;'>Automated Diagnostic Report</h2>", unsafe_allow_html=True)
            
            # Structural breakdown layout using data cards
            res_col1, res_col2 = st.columns(2)
            
            with res_col1:
                st.markdown(f"""
                    <div class="report-card">
                        <div class="metric-title">Identified Anatomy</div>
                        <div class="metric-value"> {bone_type} Area</div>
                    </div>
                """, unsafe_allow_html=True)
                
            with res_col2:
                if fracture_status == 'fractured':
                    status_banner = """
                        <div style="background-color: #2A1215; border: 1px solid #F85149; border-radius: 8px; padding: 20px; margin-top: 15px; margin-bottom: 15px;">
                            <div style="font-size: 14px; color: #F85149; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px; font-weight: 600;">Condition Assessment</div>
                            <div style="font-size: 24px; font-weight: 700; color: #FF7B72;">🚨 FRACTURE DETECTED</div>
                        </div>
                    """
                else:
                    status_banner = """
                        <div style="background-color: #13231B; border: 1px solid #2EA043; border-radius: 8px; padding: 20px; margin-top: 15px; margin-bottom: 15px;">
                            <div style="font-size: 14px; color: #56D364; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px; font-weight: 600;">Condition Assessment</div>
                            <div style="font-size: 24px; font-weight: 700; color: #56D364;">✅ NO OBVIOUS FRACTURE</div>
                        </div>
                    """
                st.markdown(status_banner, unsafe_allow_html=True)
                
            # Clinical Disclaimer
            st.markdown("<p style='font-size: 12px; color: #8B949E; font-style: italic; text-align: center; margin-top: 10px;'>Disclaimer: Machine learning predictions are assistive tool layers only. Findings require definitive confirmation by a certified radiologist.</p>", unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"An execution pipeline exception occurred: {e}")
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)