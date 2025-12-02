"""
Athlete module - Features specific to Athlete category
"""
import streamlit as st
import pandas as pd
import numpy as np

# Athlete names list - shared across the module
ATHLETE_NAMES = ["John Doe", "Jane Smith", "Jim Beam"]


def render_sidebar_options():
    """Render sidebar options specific to Athlete"""
    st.selectbox("Select Athlete", ATHLETE_NAMES, key="athlete_select")
    st.selectbox("Select Player", ["N/A"], key="player_select")


def render_dashboard_content(GREEN):
    """Render main dashboard content for Athlete"""
    # KPI Metrics - Row 1
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Speed (m/s)")
        st.markdown(f"<h2 style='color:{GREEN}'>9.85</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Reaction Time")
        st.markdown(f"<h2 style='color:{GREEN}'>0.12s</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Vertical Jump")
        st.markdown(f"<h2 style='color:{GREEN}'>85cm</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Endurance (VO2 max)")
        st.markdown(f"<h2 style='color:{GREEN}'>58.2</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # KPI Metrics - Row 2
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Strength Index (1RM)")
        st.markdown(f"<h2 style='color:{GREEN}'>185kg</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col6:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Flexibility Score")
        st.markdown(f"<h2 style='color:{GREEN}'>8.5/10</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col7:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Competition Ranking")
        st.markdown(f"<h2 style='color:{GREEN}'>#12</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col8:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Training Load")
        st.markdown(f"<h2 style='color:{GREEN}'>85%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Athlete Overview + Charts
    left, right = st.columns([2, 1])
    
    with left:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Athlete Overview")
        st.write("**Name**")
        st.write("Age / Discipline / Training Group")
        st.write("Track & Field / Fitness Athlete Profile")
        
        st.write("### Performance Trends - Season")
        # Generate realistic performance data
        weeks = list(range(1, 21))
        df = pd.DataFrame({
            "Speed (m/s)": np.random.normal(9.2, 0.3, 20),
            "VO2 Max": np.random.normal(55, 2, 20),
            "Training Load (%)": np.random.normal(70, 5, 20)
        }, index=weeks)
        st.line_chart(df)
        
        st.write("### Competition Results")
        st.write("N/A")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with right:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Top Athletes")
        
        st.write(ATHLETE_NAMES[0])
        st.progress(0.92)
        
        st.write(ATHLETE_NAMES[1])
        st.progress(0.78)
        
        st.write(ATHLETE_NAMES[2])
        st.progress(0.85)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Performance Profile")
        
        performance_data = pd.DataFrame({
            "Metric": ["Speed", "Strength", "Endurance", "Flexibility", "Reaction"],
            "Score": [92, 78, 85, 88, 90]
        }).set_index("Metric")
        
        st.bar_chart(performance_data)
        st.markdown("</div>", unsafe_allow_html=True)

