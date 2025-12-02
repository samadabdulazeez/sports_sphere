"""
Keep fit program module - Features specific to Keep fit program category
"""
import streamlit as st
import pandas as pd
import numpy as np


def render_sidebar_options():
    """Render sidebar options specific to Keep fit program"""
    st.selectbox("Select Team", ["N/A"], key="team_na_select")
    st.selectbox("Select Player", ["N/A"], key="player_select")


def render_dashboard_content(GREEN):
    """Render main dashboard content for Keep fit program"""
    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Points / Goals Per")
        st.markdown(f"<h2 style='color:{GREEN}'>25.3</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Win Rate")
        st.markdown(f"<h2 style='color:{GREEN}'>72%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Efficiency Rating")
        st.markdown(f"<h2 style='color:{GREEN}'>1.25</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Recent Form")
        st.write("W  L  W  L  W")
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Player Overview + Charts
    left, right = st.columns([2, 1])
    
    with left:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Participant Overview")
        st.write("**Name**")
        st.write("Age / Position / Team")
        st.write("Brief summary goes here…")
        
        st.write("### Trend - Season")
        df = pd.DataFrame({
            "Points": np.random.randint(15, 30, 20),
            "Goals": np.random.randint(1, 5, 20)
        })
        st.line_chart(df)
        st.write("### Game Results")
        st.table(pd.DataFrame({
            "Date": ["Jan 5"],
            "Opponent": ["Tigers"],
            "Result": ["W"],
            "Score": ["102–94"],
            "Key Stats": ["28 PTS 10 AST"]
        }))
        st.markdown("</div>", unsafe_allow_html=True)
    
    with right:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Top Participants")
        
        st.write("Participant 1")
        st.progress(80)
        
        st.write("Participant 2")
        st.progress(65)
        
        st.write("Participant 3")
        st.progress(90)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Skill Profile")
        
        radar_data = pd.DataFrame({
            "Skill": ["Offense", "Defense", "Passing", "Shooting"],
            "Score": [80, 60, 75, 85]
        }).set_index("Skill")
        
        st.bar_chart(radar_data)
        st.markdown("</div>", unsafe_allow_html=True)

