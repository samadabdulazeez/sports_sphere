"""
Table tennis module - Features specific to Table tennis category
"""
import streamlit as st
import pandas as pd
import numpy as np


def render_sidebar_options():
    """Render sidebar options specific to Table tennis"""
    st.selectbox("Select Player", ["N/A"], key="table_tennis_player_select")


def render_dashboard_content(GREEN):
    """Render main dashboard content for Table tennis"""
    # KPI Metrics - Row 1
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Win Rate")
        st.markdown(f"<h2 style='color:{GREEN}'>72%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Rally Length Avg")
        st.markdown(f"<h2 style='color:{GREEN}'>8.5</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Serve Accuracy")
        st.markdown(f"<h2 style='color:{GREEN}'>85%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Spin Rate")
        st.markdown(f"<h2 style='color:{GREEN}'>3200 rpm</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # KPI Metrics - Row 2
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Forehand Success %")
        st.markdown(f"<h2 style='color:{GREEN}'>78%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col6:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Backhand Success %")
        st.markdown(f"<h2 style='color:{GREEN}'>72%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col7:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Unforced Errors")
        st.markdown(f"<h2 style='color:{GREEN}'>12</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col8:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Reaction Time")
        st.markdown(f"<h2 style='color:{GREEN}'>0.15s</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Player Overview + Charts
    left, right = st.columns([2, 1])
    
    with left:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Player Overview")
        st.write("**Name**")
        st.write("Age / Playing Style / Ranking")
        st.write("Table Tennis Player Profile")
        
        st.write("### Performance Trends - Season")
        # Generate realistic table tennis performance data
        matches = list(range(1, 21))
        df = pd.DataFrame({
            "Win Rate (%)": np.random.normal(72, 5, 20),
            "Rally Length Avg": np.random.normal(8.5, 1.2, 20),
            "Serve Accuracy (%)": np.random.normal(85, 3, 20)
        }, index=matches)
        st.line_chart(df)
        
        st.write("### Shot Placement Heatmap")
        # Create a simple heatmap representation using a table
        heatmap_data = pd.DataFrame({
            "Zone": ["Backhand Corner", "Forehand Corner", "Center", "Wide Forehand", "Wide Backhand"],
            "Frequency": [25, 30, 20, 15, 10]
        }).set_index("Zone")
        st.bar_chart(heatmap_data)
        
        st.write("### Match Results")
        st.table(pd.DataFrame({
            "Date": ["Jan 15"],
            "Opponent": ["Player X"],
            "Result": ["W"],
            "Score": ["3-1"],
            "Key Stats": ["72% Win Rate, 8.5 Avg Rally"]
        }))
        st.markdown("</div>", unsafe_allow_html=True)
    
    with right:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Top Players")
        
        st.write("Player 1")
        st.progress(0.88)
        
        st.write("Player 2")
        st.progress(0.75)
        
        st.write("Player 3")
        st.progress(0.82)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Performance Profile")
        
        performance_data = pd.DataFrame({
            "Metric": ["Win Rate", "Serve Accuracy", "Forehand", "Backhand", "Reaction"],
            "Score": [72, 85, 78, 72, 90]
        }).set_index("Metric")
        
        st.bar_chart(performance_data)
        st.markdown("</div>", unsafe_allow_html=True)

