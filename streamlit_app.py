import streamlit as st

st.set_page_config(
    page_title="Name",
    layout="wide"
)
# bg colour
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0f172a;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.title("Name")
# button styling
st.markdown("""
<style>
.stButton > button {
    width: 100%;
    height: 3em;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
/* Control spacing between columns (buttons) */
div[data-testid="stHorizontalBlock"] {
    gap: 1rem;
}
</style>
""", unsafe_allow_html=True)



# Create 5 columns for buttons
# Navigation bar layout
col1, col2, col3, col4, spacer, col_admin = st.columns([1, 1, 1, 2, 3, 1])
#ck if admin is logged in
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if "admin_user" not in st.session_state:
    st.session_state.admin_user = {}



# Store which page is active
if "page" not in st.session_state:
    st.session_state.page = "Entity View"

with col1:
    if st.button("Entity View"):
        st.session_state.page = "Entity View"

with col2:
    if st.button("Alerts"):
        st.session_state.page = "Alerts"

with col3:
    if st.button("Explainability"):
        st.session_state.page = "Explainability"

with col4:
    if st.button("Shared Intelligence"):
        st.session_state.page = "Shared Intelligence"

with col_admin:
    if st.button("Admin"):
        st.session_state.page = "Admin"

st.divider()

# Page content
page = st.session_state.page
#storing client info
"""st.session_state
# Initialize client list (temporary data)
if "clients" not in st.session_state:
    st.session_state.clients = [
        "Aarav Sharma",
        "Diya Patel",
        "Rohan Mehta",
        "Sneha Iyer",
        "Kunal Verma",
        "Ananya Rao",
        "Vikram Singh"
    ]"""


if page == "Entity View":
    st.header("Entity View")
    st.write("View and explore entities, relationships, and profiles.")

elif page == "Alerts":
    st.header("Alerts")
    st.write("Monitor alerts, notifications, and risk signals.")

elif page == "Explainability":
    st.header("Explainability")
    st.write("Understand model decisions and reasoning.")

elif page == "Shared Intelligence":
    st.header("Shared Intelligence")
    st.write("Collaborate and share insights across teams.")
elif page == "Admin":
    st.header("Admin Access")
    if not st.session_state.admin_logged_in:
        st.subheader("Employee Sign In")

        with st.form("admin_login_form"):
            name = st.text_input("Full Name")
            designation = st.text_input("Designation")
            phone = st.text_input("Phone Number")
            emp_id = st.text_input("Employee ID")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")

            submit = st.form_submit_button("Sign In")

        if submit:
            if name and emp_id and email and password:
                st.session_state.admin_logged_in = True
                st.session_state.admin_user = {
                    "name": name,
                    "designation": designation,
                    "phone": phone,
                    "emp_id": emp_id,
                    "email": email,
                }
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Please fill all required fields")

    else:
        st.success(f"Welcome, {st.session_state.admin_user['name']}")

        st.write("### Admin Dashboard")
        st.write("Designation:", st.session_state.admin_user["designation"])
        st.write("Employee ID:", st.session_state.admin_user["emp_id"])
        st.write("Email:", st.session_state.admin_user["email"])

        st.header("Admin Dashboard")

        # Sub-navigation for admin actions
        admin_action = st.radio(
        "Choose an action:",
        ["Existing Clientele", "Add Clients", "Remove Clients"],
        horizontal=True
        )
        if st.button("Log Out"):
            st.session_state.admin_logged_in = False
            st.session_state.admin_user = {}
            st.rerun()

