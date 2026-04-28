import streamlit as st
from login_page import login_page
from register_page import register_page
from db_manager import init_db
from streamlit_option_menu import option_menu
from home_page import home_page
from about_page import about_page
# Initialize the database
init_db()

# Streamlit Page Config
st.set_page_config(page_title="Loan Prediction", layout="wide",page_icon=":moneybag:")

# Session State Initialization
if "page" not in st.session_state:
    st.session_state["page"] = "Home"

if st.session_state["page"] == "Home":
    # Horizontal navigation for non-logged-in users
    st.markdown(
        """
        <h1 style="
            text-align: center;
            color: #1F4FD8;
            font-weight: 800;
            letter-spacing: 1px;
            margin-top: 20px;
            margin-bottom: 10px;
            ">
            🤖 AI-Powered Financial Decision Support System
        </h1>
        """,
        unsafe_allow_html=True
    )
    selected_page = option_menu(
        menu_title=None,
        options=["Home", "Login", "Register",'Forgot Password'],
        icons=["house", "box-arrow-in-right", "person-plus","info-circle"],
        menu_icon="cast",
        default_index=0,
        orientation="horizontal",
        styles={
            "nav-link-selected": {
                "background-color": "blue",
                "color": "white",
            },
            "nav-link": {
                "background-color": "#c5c1fd",
                "color": "black",
            },
        },
    )
    # Render the selected page
    if selected_page == "Home":
        home_page()
    elif selected_page == "Login":
        login_page()
    elif selected_page == "Register":
        register_page()
    elif selected_page == "Forgot Password":
        about_page()

elif st.session_state["page"] == "user_home":
    # Redirect to the user dashboard after login
    from user_home import user_home_page
    user_home_page()