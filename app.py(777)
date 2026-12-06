import streamlit as st
import base64
from pathlib import Path

# ---------------------------------
# MPLADS INTELLIGENCE
# Karnataka Project Monitoring
# ---------------------------------

st.set_page_config(
    page_title="MPLADS INTELLIGENCE | Karnataka",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Government-inspired colour theme
GREEN = "#173D32"
DARK_GREEN = "#102D25"
GOLD = "#D6B56D"
IVORY = "#F7F5EE"
RED = "#D62828"
YELLOW = "#FFCD00"

st.markdown(f"""
<style>
.stApp {{
    background-color: {IVORY};
    color: #24352D;
}}
[data-testid="stSidebar"] {{
    background-color: {DARK_GREEN};
}}
[data-testid="stSidebar"] * {{
    color: white !important;
}}
.main-header {{
    background: linear-gradient(115deg, #102D25, #245744);
    padding: 28px;
    border-radius: 12px;
    color: white;
    border-bottom: 5px solid {GOLD};
}}
.main-header h1 {{
    color: white;
    font-size: 35px;
    margin-bottom: 5px;
}}
.main-header p {{
    color: #E8D9AF;
    letter-spacing: 2px;
}}
.section-title {{
    color: {GREEN};
    border-bottom: 2px solid {GOLD};
    padding-bottom: 8px;
    margin-top: 25px;
}}
.metric-card {{
    background: white;
    border-left: 5px solid {GOLD};
    padding: 18px;
    border-radius: 8px;
    box-shadow: 0 2px 9px rgba(0,0,0,0.07);
}}
.footer {{
    background: {GREEN};
    color: white;
    padding: 18px;
    border-radius: 8px;
    text-align: center;
    margin-top: 35px;
}}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.markdown("# 🏛️ MPLADS")
st.sidebar.markdown("### INTELLIGENCE")
st.sidebar.caption("KARNATAKA DEVELOPMENT PORTAL")

page = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "Home Dashboard",
        "Leadership",
        "District Monitoring",
        "MPLADS Projects",
        "Fund Management",
        "Infrastructure Gallery",
        "AI Project Intelligence",
        "Citizen Feedback",
        "Reports",
        "Administration"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("Karnataka | Development Monitoring")

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<div class="main-header">
    <h1>🏛️ MPLADS INTELLIGENCE</h1>
    <p>KARNATAKA PROJECT MONITORING & DEVELOPMENT SYSTEM</p>
    <h3>Transparency • Accountability • Development</h3>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# ---------------------------------
# HOME DASHBOARD
# ---------------------------------

if page == "Home Dashboard":

    st.markdown(
        '<h2 class="section-title">Government Development Overview</h2>',
        unsafe_allow_html=True
    )

    st.info(
        "Welcome to MPLADS Intelligence. "
        "Monitor infrastructure development, "
        "project progress and fund utilisation."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Projects", "0", "Demo data")
    col2.metric("Sanctioned Funds", "₹0 Cr", "Demo data")
    col3.metric("Completed Projects", "0", "Demo data")
    col4.metric("Districts", "31", "Karnataka")

    st.markdown(
        '<h2 class="section-title">Karnataka Development</h2>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.2, 1])

    with left:
        st.image(
            "https://images.unsplash.com/photo-1595658658481-d53d3f999875"
            "?auto=format&fit=crop&w=1200&q=85",
            caption="Vidhana Soudha-inspired Karnataka government setting",
            use_container_width=True
        )

    with right:
        st.markdown("### Karnataka State")

        st.markdown("""
        <div style="
            background:linear-gradient(to bottom,
            #FFCD00 0%,#FFCD00 50%,
            #D62828 50%,#D62828 100%);
            padding:35px;
            border-radius:12px;
            text-align:center;
            color:#173D32;
            font-weight:bold;
            font-size:23px;">
            KARNATAKA<br>ಕರ್ನಾಟಕ
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "Illustrative Karnataka-inspired colour panel. "
            "A verified state map will be added separately."
        )

    st.markdown(
        '<h2 class="section-title">Infrastructure Development</h2>',
        unsafe_allow_html=True
    )

    image1, image2, image3 = st.columns(3)

    with image1:
        st.image(
            "https://images.unsplash.com/photo-1541888946425-d81bb19240f5"
            "?auto=format&fit=crop&w=700&q=80",
            caption="Construction Development",
            use_container_width=True
        )

    with image2:
        st.image(
            "https://images.unsplash.com/photo-1519501025264-65ba15a82390"
            "?auto=format&fit=crop&w=700&q=80",
            caption="Urban Infrastructure",
            use_container_width=True
        )

    with image3:
        st.image(
            "https://images.unsplash.com/photo-1509391366360-2e959784a276"
            "?auto=format&fit=crop&w=700&q=80",
            caption="Development Infrastructure",
            use_container_width=True
        )

# ---------------------------------
# LEADERSHIP
# ---------------------------------

elif page == "Leadership":

    st.markdown("## Karnataka Government Leadership")

    st.warning(
        "Leadership photographs and current office designations "
        "must be verified before public deployment."
    )

    leaders = [
        ("Siddaramaiah", "Chief Minister of Karnataka"),
        ("D. K. Shivakumar", "Deputy Chief Minister of Karnataka"),
        ("Satish Jarkiholi", "Minister for Public Works")
    ]

    for name, position in leaders:
        st.markdown(f"### {name}")
        st.write(position)
        st.divider()

# ---------------------------------
# DISTRICT MONITORING
# ---------------------------------

elif page == "District Monitoring":

    st.markdown("## Karnataka District Monitoring")

    districts = [
        "Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural",
        "Bengaluru Urban", "Bidar", "Chamarajanagar",
        "Chikkaballapur", "Chikkamagaluru", "Chitradurga",
        "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag",
        "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar",
        "Koppal", "Mandya", "Mysuru", "Raichur",
        "Ramanagara", "Shivamogga", "Tumakuru",
        "Udupi", "Uttara Kannada", "Vijayanagara",
        "Vijayapura", "Yadgir"
    ]

    district = st.selectbox("Select District", districts)
    st.success(f"Selected District: {district}")
    st.info("District project records will be connected to the database.")

# ---------------------------------
# PROJECTS
# ---------------------------------

elif page == "MPLADS Projects":

    st.markdown("## MPLADS Project Management")

    with st.form("project_form"):
        project_name = st.text_input("Project Name")
        district = st.text_input("District")
        amount = st.number_input("Sanctioned Amount (₹)", min_value=0)
        status = st.selectbox(
            "Project Status",
            ["Proposed", "Approved", "Ongoing", "Completed", "Delayed"]
        )

        submitted = st.form_submit_button("Add Project")

        if submitted:
            if project_name and district:
                st.success(
                    f"Project '{project_name}' entered for demonstration."
                )
                st.warning(
                    "Permanent database saving will be enabled "
                    "in the database integration step."
                )
            else:
                st.error("Please enter the project name and district.")

# ---------------------------------
# FUND MANAGEMENT
# ---------------------------------

elif page == "Fund Management":

    st.markdown("## Fund Management")
    st.info("Financial records will be connected to Supabase.")
    st.metric("Total Sanctioned", "₹0")
    st.metric("Total Utilised", "₹0")
    st.metric("Balance", "₹0")

# ---------------------------------
# INFRASTRUCTURE GALLERY
# ---------------------------------

elif page == "Infrastructure Gallery":

    st.markdown("## Infrastructure Gallery")

    gallery = [
        ("Highway Development",
         "https://images.unsplash.com/photo-1519501025264-65ba15a82390"),
        ("Construction Projects",
         "https://images.unsplash.com/photo-1541888946425-d81bb19240f5"),
        ("Infrastructure",
         "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab")
    ]

    cols = st.columns(3)

    for col, (title, url) in zip(cols, gallery):
        with col:
            st.image(url, caption=title, use_container_width=True)

# ---------------------------------
# AI INTELLIGENCE
# ---------------------------------

elif page == "AI Project Intelligence":

    st.markdown("## AI Project Intelligence")
    st.info("AI project analysis module")

    st.write("Future analysis features:")
    st.write("- Project delay detection")
    st.write("- Budget utilisation analysis")
    st.write("- Risk identification")
    st.write("- Project performance insights")

    st.warning(
        "AI analysis will be activated after real project data "
        "and the analysis backend are connected."
    )

# ---------------------------------
# CITIZEN FEEDBACK
# ---------------------------------

elif page == "Citizen Feedback":

    st.markdown("## Citizen Feedback")

    with st.form("feedback"):
        citizen = st.text_input("Citizen Name")
        district = st.text_input("District")
        message = st.text_area("Your Feedback")

        if st.form_submit_button("Submit Feedback"):
            if citizen and district and message:
                st.success("Feedback received for demonstration.")
                st.warning(
                    "Permanent storage will be enabled "
                    "with Supabase integration."
                )
            else:
                st.error("Please complete all fields.")

# ---------------------------------
# REPORTS
# ---------------------------------

elif page == "Reports":

    st.markdown("## Reports & Analytics")
    st.info("Reports will be generated from verified database records.")
    st.write("Available planned reports:")
    st.write("- District-wise project reports")
    st.write("- Fund utilisation reports")
    st.write("- Project completion reports")
    st.write("- Pending project reports")

# ---------------------------------
# ADMINISTRATION
# ---------------------------------

elif page == "Administration":

    st.markdown("## Administration")
    st.info("Administrator authentication will be configured in the backend.")
    st.write("Planned controls:")
    st.write("- Officer management")
    st.write("- User roles")
    st.write("- Project approvals")
    st.write("- Database administration")

# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("""
<div class="footer">
    <b>MPLADS INTELLIGENCE</b><br>
    Karnataka Development Monitoring Portal<br>
    <small>Academic Demonstration Project | Not an Official Government Website</small>
</div>
""", unsafe_allow_html=True)
