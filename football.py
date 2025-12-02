"""
Football module - Features specific to Football category
"""
import streamlit as st
import pandas as pd
import numpy as np

# Player names list - shared across the module
PLAYER_NAMES = ["Player 1", "Player 2", "Player 3"]


def render_sidebar_options():
    """Render sidebar options specific to Football"""
    st.selectbox("Select Team", ["Safehouse FC"], key="football_team_select")
    st.selectbox("Select Player", PLAYER_NAMES, key="player_select")


def render_dashboard_content(GREEN):
    """Render main dashboard content for Football"""
    # KPI Metrics - Row 1
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Goals")
        st.markdown(f"<h2 style='color:{GREEN}'>15</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Assists")
        st.markdown(f"<h2 style='color:{GREEN}'>8</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Shots on Target")
        st.markdown(f"<h2 style='color:{GREEN}'>42</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Pass Accuracy")
        st.markdown(f"<h2 style='color:{GREEN}'>87%</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # KPI Metrics - Row 2
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Tackles")
        st.markdown(f"<h2 style='color:{GREEN}'>68</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col6:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Interceptions")
        st.markdown(f"<h2 style='color:{GREEN}'>24</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col7:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Expected Goals (xG)")
        st.markdown(f"<h2 style='color:{GREEN}'>12.4</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col8:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.text("Match Rating")
        st.markdown(f"<h2 style='color:{GREEN}'>7.8/10</h2>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Player Overview + Charts
    left, right = st.columns([2, 1])
    
    with left:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Player Overview")
        st.write("**Name**")
        st.write("Age / Position / Team")
        st.write("Brief summary goes here…")
        
        st.write("### Performance Trends - Season")
        # Generate realistic football performance data
        matches = list(range(1, 21))
        df = pd.DataFrame({
            "Goals": np.random.randint(0, 3, 20),
            "Assists": np.random.randint(0, 2, 20),
            "Match Rating": np.random.normal(7.5, 0.8, 20)
        }, index=matches)
        st.line_chart(df)
        st.write("### Game Results")
        st.table(pd.DataFrame({
            "Date": ["Jan 15"],
            "Opponent": ["City FC"],
            "Result": ["W"],
            "Score": ["2-1"],
            "Key Stats": ["1 Goal, 1 Assist"]
        }))
        st.markdown("</div>", unsafe_allow_html=True)
    
    with right:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Top Players")
        
        st.write(PLAYER_NAMES[0])
        st.progress(0.90)
        
        st.write(PLAYER_NAMES[1])
        st.progress(0.75)
        
        st.write(PLAYER_NAMES[2])
        st.progress(0.85)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.subheader("Performance Profile")
        
        performance_data = pd.DataFrame({
            "Metric": ["Goals", "Assists", "Pass Accuracy", "Tackles", "Match Rating"],
            "Score": [85, 70, 87, 75, 78]
        }).set_index("Metric")
        
        st.bar_chart(performance_data)
        st.markdown("</div>", unsafe_allow_html=True)

