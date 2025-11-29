"""NexBank Frontend - Main Application"""
import streamlit as st
from pages import dashboard, transactions, reports
from utils import api_client, helpers

# Configure page
st.set_page_config(
    page_title="NexBank - Banking Application",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "user" not in st.session_state:
    st.session_state.user = None
if "token" not in st.session_state:
    st.session_state.token = None


def main():
    """Main application entry point."""
    # Apply custom styling
    helpers.apply_custom_styling()
    
    # Check if user is logged in
    if st.session_state.token is None:
        show_login_page()
    else:
        show_main_app()


def show_login_page():
    """Display login/registration page."""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div style='text-align: center;'><h1>🏦 NexBank</h1></div>", 
                   unsafe_allow_html=True)
        st.markdown("<div style='text-align: center;'><p>Next Generation Banking</p></div>", 
                   unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Login/Register tabs
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        with tab1:
            st.subheader("Login to Your Account")
            email = st.text_input("Email", key="login_email")
            password = st.text_input("Password", type="password", key="login_password")
            
            if st.button("Login", use_container_width=True):
                if email and password:
                    result = api_client.login(email, password)
                    if result:
                        st.session_state.user = result
                        st.session_state.token = result["access_token"]
                        st.rerun()
                    else:
                        st.error("Invalid email or password")
                else:
                    st.warning("Please enter email and password")
        
        with tab2:
            st.subheader("Create New Account")
            reg_email = st.text_input("Email", key="reg_email")
            reg_first = st.text_input("First Name", key="reg_first")
            reg_last = st.text_input("Last Name", key="reg_last")
            reg_password = st.text_input("Password", type="password", key="reg_password")
            
            if st.button("Register", use_container_width=True):
                if all([reg_email, reg_first, reg_last, reg_password]):
                    result = api_client.register(reg_email, reg_first, reg_last, reg_password)
                    if result:
                        st.session_state.user = result
                        st.session_state.token = result["access_token"]
                        st.success("Account created successfully!")
                        st.rerun()
                    else:
                        st.error("Registration failed. Email may already exist.")
                else:
                    st.warning("Please fill in all fields")


def show_main_app():
    """Display main application with sidebar navigation."""
    # Header
    col1, col2, col3 = st.columns([1, 3, 1])
    with col1:
        st.markdown("### 🏦 NexBank")
    with col3:
        if st.button("Logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.token = None
            st.rerun()
    
    st.markdown("---")
    
    # Sidebar navigation
    with st.sidebar:
        st.markdown("### Navigation")
        page = st.radio(
            "Select Page",
            ["Dashboard", "Transactions", "Reports"],
            label_visibility="collapsed"
        )
    
    # Route to selected page
    if page == "Dashboard":
        dashboard.show()
    elif page == "Transactions":
        transactions.show()
    elif page == "Reports":
        reports.show()


if __name__ == "__main__":
    main()
