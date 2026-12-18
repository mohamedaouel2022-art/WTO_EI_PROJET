import streamlit as st

st.set_page_config(
    page_title="World Trade & Policy Monitor",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      :root { color-scheme: light; }
      html, body, [data-testid="stAppViewContainer"], .stApp {
        background: #ffffff !important;
        color: #273444 !important;
      }
      [data-testid="stHeader"] { background: #ffffff !important; }
      [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
      footer, [data-testid="stToolbar"] { display: none !important; }
      .block-container { max-width: 1500px; padding: 1.2rem 2rem 2rem !important; }
      [data-testid="stTabs"] button { font-weight: 600; }
      [data-testid="stMetric"] { background: #fff; border: 1px solid #dce2e8;
        border-radius: 8px; padding: 14px 16px; }
      div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #dce2e8 !important; border-radius: 8px !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

pg = st.Page("views/trade.py", title="World Trade & Policy Monitor", default=True)
st.navigation([pg], position="hidden").run()
