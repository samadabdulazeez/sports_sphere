"""
e-sport module - Features specific to e-sport category
"""
import streamlit as st
import pandas as pd
import numpy as np


def render_sidebar_options():
    """Render sidebar options specific to e-sport"""
    st.selectbox("Select Team", ["N/A"], key="team_na_select")
    st.selectbox("Select Player", ["N/A"], key="player_select")


def render_dashboard_content(GREEN):
    """Render main dashboard content for e-sport"""
    # KPI Metrics - Row 1
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("APM (Actions/Min)")
        st.markdown(f"<h2 style='color:{GREEN}'>285</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Accuracy %")
        st.markdown(f"<h2 style='color:{GREEN}'>78%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("K/D Ratio")
        st.markdown(f"<h2 style='color:{GREEN}'>1.85</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Win Rate")
        st.markdown(f"<h2 style='color:{GREEN}'>68%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # KPI Metrics - Row 2
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Strategy Score")
        st.markdown(f"<h2 style='color:{GREEN}'>8.2/10</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col6:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Reaction Latency")
        st.markdown(f"<h2 style='color:{GREEN}'>125ms</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col7:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Map Performance")
        st.markdown(f"<h2 style='color:{GREEN}'>82%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col8:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Ranking (MMR)")
        st.markdown(f"<h2 style='color:{GREEN}'>2450</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Player Overview + Charts
    left, right = st.columns([2, 1])
    
    with left:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Player Overview")
        st.write("**Name**")
        st.write("Age / Game / Team")
        st.write("E-Sports Player Profile")
        
        st.write("### Performance Trends - Season")
        # Generate realistic e-sports performance data
        matches = list(range(1, 21))
        df = pd.DataFrame({
            "APM": np.random.normal(285, 20, 20),
            "Win Rate (%)": np.random.normal(68, 5, 20),
            "K/D Ratio": np.random.normal(1.85, 0.3, 20)
        }, index=matches)
        st.line_chart(df)
        
        st.write("### Map Performance")
        map_data = pd.DataFrame({
            "Map": ["Map A", "Map B", "Map C", "Map D", "Map E"],
            "Win Rate (%)": [75, 82, 68, 90, 72]
        }).set_index("Map")
        st.bar_chart(map_data)
        
        st.write("### Match Results")
        st.table(pd.DataFrame({
            "Date": ["Jan 15"],
            "Opponent": ["Team X"],
            "Result": ["W"],
            "Score": ["2-1"],
            "Key Stats": ["285 APM, 1.85 K/D"]
        }))
        st.markdown("</div>", unsafe_allow_html=True)
    
    with right:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Top Players")
        
        st.write("Player 1")
        st.progress(0.88)
        
        st.write("Player 2")
        st.progress(0.72)
        
        st.write("Player 3")
        st.progress(0.85)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Performance Profile")
        
        performance_data = pd.DataFrame({
            "Metric": ["APM", "Accuracy", "K/D", "Strategy", "Reaction"],
            "Score": [85, 78, 82, 80, 88]
        }).set_index("Metric")
        
        st.bar_chart(performance_data)
        st.markdown("</div>", unsafe_allow_html=True)

