"""
Custom CSS styling for the dashboard with improved dark mode support.
"""

import streamlit as st

def apply_custom_style(dark_mode=False):
    """Apply custom CSS to the Streamlit app with optional dark mode."""
    
    if dark_mode:
        # IMPROVED Dark Mode Styles with MUCH better text visibility
        st.markdown("""
            <style>
            /* Dark Mode - Main app background */
            .stApp {
                background-color: #0e1117;
                color: #fafafa !important;
            }
            
            /* Dark Mode - Header/Toolbar area with sidebar button */
            [data-testid="stHeader"] {
                background-color: #0e1117 !important;
            }
            
            /* Dark Mode - Toolbar background */
            header[data-testid="stHeader"] {
                background-color: transparent !important;
            }
            
            /* Dark Mode - Sidebar toggle button */
            button[kind="header"] {
                color: #e8e8e8 !important;
            }
            
            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
            }
            
            /* Dark Mode - ALL Text Elements - High priority */
            p, span, div, li, td, th, label {
                color: #e8e8e8 !important;
            }
            
            /* Dark Mode - Markdown text */
            .stMarkdown, .stMarkdown p, .stMarkdown li {
                color: #e8e8e8 !important;
            }
            
            /* Dark Mode - Metric cards with better contrast */
            div[data-testid="stMetric"] {
                background: linear-gradient(135deg, #1e2130 0%, #262b3d 100%);
                border: 1px solid #FFD700;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(255, 215, 0, 0.15);
                text-align: center;
            }
            
            div[data-testid="stMetricLabel"] {
                font-weight: bold;
                color: #ffffff !important;
                opacity: 1;
            }
            
            div[data-testid="stMetricValue"] {
                color: #FFD700 !important;
                font-weight: 700;
                font-size: 1.5rem;
            }
            
            div[data-testid="stMetricDelta"] {
                color: #90EE90 !important;
            }
            
            /* Dark Mode - Sidebar with Olympic theme */
            section[data-testid="stSidebar"] {
                background-color: #1a1d29;
            }
            
            section[data-testid="stSidebar"] > div {
                background-color: #1a1d29;
            }
            
            section[data-testid="stSidebar"] label, 
            section[data-testid="stSidebar"] p, 
            section[data-testid="stSidebar"] span {
                color: #e8e8e8 !important;
            }
            
            /* Dark Mode - Headers with better visibility */
            h1, h2, h3, h4, h5, h6 {
                color: #FFD700 !important;
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            }
            
            /* Dark Mode - Dividers */
            hr {
                margin-top: 1rem;
                margin-bottom: 1rem;
                border: 0;
                border-top: 1px solid #FFD700;
                opacity: 0.3;
            }
            
            /* Dark Mode - Input fields and selectboxes with visible text */
            .stTextInput > div > div > input,
            .stSelectbox > div > div > div,
            .stMultiselect > div > div > div {
                background-color: #262b3d !important;
                color: #ffffff !important;
                border-color: #3d4354 !important;
            }
            
            .stTextInput input::placeholder {
                color: #888 !important;
            }
            
            .stMultiSelect span[data-baseweb="tag"] {
                background-color: #FFD700 !important;
                color: #0e1117 !important;
            }
            
            div[data-baseweb="select"] > div {
                background-color: #262b3d !important;
                color: #ffffff !important;
            }
            
            div[data-baseweb="popover"] {
                background-color: #262b3d !important;
            }
            
            ul[role="listbox"] {
                background-color: #262b3d !important;
                border: 1px solid #3d4354 !important;
            }
            
            li[role="option"] {
                background-color: #262b3d !important;
                color: #ffffff !important;
            }
            
            li[role="option"]:hover {
                background-color: #3d4354 !important;
                color: #FFD700 !important;
            }
            
            li[aria-selected="true"] {
                background-color: #FFD700 !important;
                color: #0e1117 !important;
            }
            
            
            /* Dark Mode - Dataframes with visible text */
            div[data-testid="stDataFrame"],
            div[data-testid="stDataFrame"] * {
                color: #e8e8e8 !important;
                border-color: #3d4354 !important;
            }
            
            div[data-testid="stDataFrame"] table {
                background-color: #1e2130;
            }
            
            /* Dark Mode - Info/Warning/Success boxes */
            .stAlert, .stInfo, .stWarning, .stSuccess {
                background-color: #262b3d !important;
                color: #ffffff !important;
                border-color: #3d4354 !important;
            }
            
            .stAlert *, .stInfo *, .stWarning *, .stSuccess * {
                color: #ffffff !important;
            }
            
            /* Dark Mode - Charts background */
            .stPlotlyChart {
                background-color: #1e2130;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(255, 215, 0, 0.1);
                padding: 10px;
            }
            
            /* Dark Mode - Buttons */
            .stButton > button {
                background-color: #FFD700;
                color: #0e1117 !important;
                font-weight: bold;
                border: none;
            }
            
            .stButton > button:hover {
                background-color: #FFC700;
                border-color: #FFD700;
            }
            
            /* Dark Mode - Download button */
            .stDownloadButton > button {
                background-color: #FFD700 !important;
                color: #0e1117 !important;
            }
            
            /* Dark Mode - Captions */
            .stCaption, small {
                color: #b0b0b0 !important;
            }
            
            /* Dark Mode - Slider */
            .stSlider label {
                color: #e8e8e8 !important;
            }
            
            /* DarkMode - Toggle/Checkbox labels */
            input[type="checkbox"] + label,
            input[type="radio"] + label {
                color: #e8e8e8 !important;
            }
            </style>
        """, unsafe_allow_html=True)
    else:
        # Light Mode Styles
        st.markdown("""
            <style>
            /* Main container padding */
            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
            }
            
            /* Metric cards styling */
            div[data-testid="stMetric"] {
                background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
                border: 1px solid #e0e0e0;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.05);
                text-align: center;
            }
            
            div[data-testid="stMetricLabel"] {
                font-weight: bold;
                color: #555;
            }
            
            div[data-testid="stMetricValue"] {
                color: #B8860B;  /* Dark goldenrod - easier to read than bright gold */
                font-weight: 700;
                font-size: 1.5rem;
            }
            
            /* Headers */
            h1, h2, h3 {
                color: #1a1a1a !important;
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            }
            
            /* Custom divider */
            hr {
                margin-top: 1rem;
                margin-bottom: 1rem;
                border: 0;
                border-top: 1px solid #eee;
            }
            
            /* Dataframe styling */
            div[data-testid="stDataFrame"] {
                border: 1px solid #eee;
                border-radius: 5px;
            }
            
            /* Make URLs in dataframes clickable and visible */
            div[data-testid="stDataFrame"] a,
            .dataframe a,
            table a {
                color: #0066cc !important;
                text-decoration: underline !important;
                cursor: pointer !important;
            }
            
            div[data-testid="stDataFrame"] a:hover,
            .dataframe a:hover,
            table a:hover {
                color: #004499 !important;
                text-decoration: underline !important;
            }
            
            /* Plotly chart container */
            .stPlotlyChart {
                background-color: #ffffff;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.05);
                padding: 10px;
            }
            
            /* General link styling for markdown and other content */
            a {
                color: #0066cc !important;
                text-decoration: none;
            }
            
            a:hover {
                color: #004499 !important;
                text-decoration: underline;
            }
            </style>
        """, unsafe_allow_html=True)


