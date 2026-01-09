import streamlit as st

st.set_page_config(
    page_title="Name",
    layout="wide"
)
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

if page == "Entity View":
    st.header("🔍 Entity View")
    st.write("View and explore entities, relationships, and profiles.")

elif page == "Alerts":
    st.header("🚨 Alerts")
    st.write("Monitor alerts, notifications, and risk signals.")

elif page == "Explainability":
    st.header("🧠 Explainability")
    st.write("Understand model decisions and reasoning.")

elif page == "Shared Intelligence":
    st.header("🤝 Shared Intelligence")
    st.write("Collaborate and share insights across teams.")

elif page == "Admin / Settings":
    st.header("⚙️ Admin / Settings")
    st.write("Manage users, roles, configurations, and system settings.")
