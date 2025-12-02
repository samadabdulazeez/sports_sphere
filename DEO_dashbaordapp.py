import streamlit as st
import pandas as pd
import numpy as np

# Import sport-specific modules
import athlete
import football
import table_tennis
import esport
import keep_fit_program

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="Sports Analytics Dashboard",
    layout="wide"
)

# Custom green styling
GREEN = "#2ecc71"
LIGHT_GREEN = "#d5f5e3"

st.markdown(f"""
    <style>
        .metric-card {{
            background: white;
            border-radius: 12px;
            padding: 20px;
            border: 1px solid #eee;
        }}
        .sidebar .sidebar-content {{
            background-color: {LIGHT_GREEN};
        }}
        .stSlider > div > div > div {{
            background: {GREEN} !important;
        }}
        .st-af {{
            color: {GREEN} !important;
        }}
        .logo-container {{
            width: 100%;
            padding: 10px 0;
            margin-bottom: 10px;
        }}
        .logo-container img {{
            width: 100% !important;
            height: auto !important;
        }}
    </style>
""", unsafe_allow_html=True)

# -----------------------------
# Logo at the top
# -----------------------------
import os
logo_filename = "Passionate about sports and empowering young adults, while igniting boundless potential through sports....png"

if os.path.exists(logo_filename):
    st.markdown('<div class="logo-container">', unsafe_allow_html=True)
    st.image(logo_filename, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
else:
    # Fallback to other logo files if the main one doesn't exist
    logo_paths = ["IMG_1299.PNG", "logo.png", "logo.jpg", "DEO_logo.png", "DEO_logo.jpg", "deosportsphere_logo.png", "deosportsphere_logo.jpg", "logo.PNG", "logo.JPG"]
    logo_found = False
    
    for logo_path in logo_paths:
        if os.path.exists(logo_path):
            st.markdown('<div class="logo-container">', unsafe_allow_html=True)
            st.image(logo_path, use_container_width=False, width=300)
            st.markdown('</div>', unsafe_allow_html=True)
            logo_found = True
            break
    
    if not logo_found:
        st.markdown("""
        <div class="logo-container">
            <p style="color: #888; font-size: 14px;">
                Logo image not found.
            </p>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    selected_sport = st.selectbox("Select Sport", ["Athlete", "Football", "Table tennis", "e-sport", "Keep fit program"], key="sport_select")
    
    # Show sport-specific league/event options
    if selected_sport == "Football":
        league_options = ["Grassroots"]
    elif selected_sport == "Athlete":
        league_options = ["100m", "200m", "400m", "5km run", "10km run"]
    else:
        league_options = ["N/A"]
    
    st.selectbox("Select League", league_options, key="league_select")
    
    # Render sport-specific sidebar options
    if selected_sport == "Athlete":
        athlete.render_sidebar_options()
    elif selected_sport == "Football":
        football.render_sidebar_options()
    elif selected_sport == "Table tennis":
        table_tennis.render_sidebar_options()
    elif selected_sport == "e-sport":
        esport.render_sidebar_options()
    elif selected_sport == "Keep fit program":
        keep_fit_program.render_sidebar_options()

    st.selectbox("Competition", ["N/A"], key="competition_select")

    st.checkbox("Show Advanced Stats")
    st.checkbox("Compare Players")
    st.checkbox("Predictive Insights")

    st.write("Game Results")
    st.segmented_control("Filter", ["Last 5", "Last 10", "Full season"])

# -----------------------------
# Header
# -----------------------------
st.title("TEAM / PLAYER PERFORMANCE DASHBOARD")

# -----------------------------
# Render sport-specific dashboard content
# -----------------------------
if selected_sport == "Athlete":
    athlete.render_dashboard_content(GREEN)
elif selected_sport == "Football":
    football.render_dashboard_content(GREEN)
elif selected_sport == "Table tennis":
    table_tennis.render_dashboard_content(GREEN)
elif selected_sport == "e-sport":
    esport.render_dashboard_content(GREEN)
elif selected_sport == "Keep fit program":
    keep_fit_program.render_dashboard_content(GREEN)

# -----------------------------
# Footer
# -----------------------------
st.write("\n")
st.markdown(
    f"<p style='text-align:center; color:grey;'>Data updated daily · Built with Streamlit · © 2025</p>",
    unsafe_allow_html=True
)
