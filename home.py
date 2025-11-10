import streamlit as st

# Page config must come first
st.set_page_config(
    page_title="Data Vizard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main Title and Welcome Message
st.title("Welcome to Data Vizard!")
st.markdown(
    """
    _Build and customize beautiful charts and maps from your data, instantly._
    <br>
    **Features:**
    - Upload CSV data and preview it
    - Explore Line, Bar, Pie, and Map charts
    - Customize and download your visualizations
    - Use the sidebar to navigate between different chart tools
    """,
    unsafe_allow_html=True
)

# Logo (if you want to display one, add below with a valid path or URL)
# st.image("your_logo.png", width=120)

# Sidebar Navigation Instructions
st.sidebar.header("Navigation 🧭")
st.sidebar.markdown(
    "Please select a chart type from the sidebar menu to begin visualizing your data:\n\n"
    "- Line Chart\n"
    "- Bar Chart\n"
    "- Pie Chart\n"
    "- Map Chart\n\n"
    "_You can always return to this home page for instructions and tips._"
)



# Footer/Credits (optional)
st.caption(f"Last updated: November 10, 2025")
