import streamlit as st
import pandas as pd
from pathlib import Path

# ============================================================
# MPLADS INTELLIGENCE
# Karnataka AI-Powered Development & Project Monitoring System
# Main Streamlit Application
# ============================================================

st.set_page_config(
    page_title="MPLADS Intelligence | Karnataka",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- IMPORT MODULES -------------------------

from data_loader import load_all_records

from dashboard import render_dashboard
from project_management import render_project_management
from fund_management import render_fund_management
from district_monitoring import render_district_monitoring
from citizen_feedback import render_citizen_feedback
from infrastructure_gallery import render_infrastructure_gallery
from ai_project_intelligence import render_ai_project_intelligence
from reports_analytics import render_reports_analytics
from administration import render_administration

# Existing Supabase and authentication files
try:
    from database import get_supabase_client
except ImportError:
    get_supabase_client = None

try:
    from auth_backend import (
        login_user,
        logout_user,
        is_logged_in,
        get_current_user
    )
except ImportError:
    login_user = None
    logout_user = None
    is_logged_in = None
    get_current_user = None


# ============================================================
# GOVERNMENT-STYLE DESIGN
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --forest: #173D32;
    --deep: #102B24;
    --gold: #B18A42;
    --ivory: #F7F5EE;
    --cream: #EEE9DC;
    --text: #263B32;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--ivory);
    color: var(--text);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102B24, #1D493A);
}

[data-testid="stSidebar"] * {
    color: #F7F5EE !important;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 14px;
    padding: 5px 0;
}

h1, h2, h3 {
    color: var(--forest);
    font-family: 'Playfair Display', serif;
}

.hero {
    background:
        linear-gradient(90deg,
        rgba(12,39,31,0.96),
        rgba(12,39,31,0.78)),
        url("https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1800");
    background-size: cover;
    background-position: center;
    border-radius: 16px;
    padding: 35px 30px;
    color: white;
    border-bottom: 5px solid var(--gold);
    margin-bottom: 22px;
}

.hero h1 {
    color: #F5E9C8 !important;
    font-size: 35px;
    margin-bottom: 5px;
}

.hero p {
    color: #F5F1E8;
    font-size: 15px;
}

.eyebrow {
    color: #E3C47D;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.gov-card {
    background: #FFFFFF;
    border: 1px solid #E4DDCC;
    border-left: 4px solid #B18A42;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 14px;
    box-shadow: 0 3px 12px rgba(20,50,35,0.05);
}

.gov-card h3 {
    margin-top: 0;
}

.section-label {
    color: #A27A32;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.stButton > button {
    background: var(--forest);
    color: white;
    border: 1px solid var(--gold);
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #285B47;
    color: white;
    border-color: #D6B66B;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E5DDCC;
    border-radius: 10px;
    padding: 14px;
}

hr {
    border-color: #D8CFBA;
}

.footer {
    background: #102B24;
    color: #F7F5EE;
    padding: 22px;
    border-radius: 12px;
    text-align: center;
    margin-top: 35px;
}

.small-note {
    color: #756F62;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SUPABASE CONNECTION
# ============================================================

@st.cache_resource(show_spinner=False)
def get_supabase_connection():
    if get_supabase_client is None:
        return None

    try:
        return get_supabase_client()
    except Exception:
        return None


supabase = get_supabase_connection()


# ============================================================
# AUTHENTICATION HELPERS
# ============================================================

def current_user_details():
    if get_current_user is None:
        return None

    try:
        return get_current_user()
    except Exception:
        return None


def logged_in():
    if is_logged_in is None:
        return False

    try:
        return bool(is_logged_in())
    except Exception:
        return False


def user_role(user):
    if not user:
        return "citizen"

    return str(user.get("role", "citizen")).lower()


def login_section():

    st.sidebar.markdown("## 🔐 User Login")

    with st.sidebar.form("mplads_login_form"):

        email = st.text_input("Email Address")
        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submit:

            if not email or not password:
                st.error("Enter email and password.")

            elif login_user is None:
                st.error("Authentication module is unavailable.")

            else:
                try:
                    result = login_user(email, password)

                    if result:
                        st.success("Login successful.")
                        st.rerun()
                    else:
                        st.error("Login unsuccessful. Check your credentials.")

                except Exception as error:
                    st.error("Login failed. Check your Supabase configuration.")
                    st.caption(str(error))


# ============================================================
# LOAD PROJECT RECORDS
# ============================================================

@st.cache_data(ttl=300, show_spinner=False)
def get_uploaded_records():
    try:
        return load_all_records()
    except Exception as error:
        st.error("Could not load uploaded project records.")
        st.caption(str(error))
        return {}


records = get_uploaded_records()


# ============================================================
# HEADER AND IDENTITY
# ============================================================

def render_header():

    left, right = st.columns([4, 1])

    with left:
        st.markdown("""
        <div class="hero">
            <div class="eyebrow">
                Government-Inspired Academic Demonstration
            </div>
            <h1>🏛️ MPLADS INTELLIGENCE</h1>
            <p>
                Karnataka AI-Powered Development &
                Project Monitoring System
            </p>
            <p>
                Transparent monitoring • District insights •
                Project accountability
            </p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div style="
            background:#fff;
            border:1px solid #D7C49A;
            border-radius:14px;
            padding:12px;
            text-align:center;
            margin-top:5px;
        ">
            <div style="font-size:34px;">🦁</div>
            <b style="color:#173D32;">KARNATAKA</b>
            <div style="font-size:11px;color:#8B713F;">
                ರಾಜ್ಯ ಅಭಿವೃದ್ಧಿ
            </div>
            <hr>
            <svg viewBox="0 0 160 180"
                 width="100%"
                 xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <clipPath id="karnatakaShape">
                        <path d="
                        M75 5 L105 15 L120 35 L145 45
                        L137 68 L150 87 L132 103
                        L140 126 L120 145 L104 166
                        L78 174 L62 158 L43 151
                        L35 128 L17 112 L25 91
                        L12 72 L30 55 L35 34
                        L55 22 Z"/>
                    </clipPath>
                </defs>
                <g clip-path="url(#karnatakaShape)">
                    <rect x="0" y="0" width="160" height="90"
                          fill="#F5C400"/>
                    <rect x="0" y="90" width="160" height="100"
                          fill="#D71920"/>
                </g>
                <path d="
                    M75 5 L105 15 L120 35 L145 45
                    L137 68 L150 87 L132 103
                    L140 126 L120 145 L104 166
                    L78 174 L62 158 L43 151
                    L35 128 L17 112 L25 91
                    L12 72 L30 55 L35 34
                    L55 22 Z"
                    fill="none" stroke="#8B713F"
                    stroke-width="3"/>
            </svg>
            <small style="color:#776B55;">
                Karnataka map illustration
            </small>
        </div>
        """, unsafe_allow_html=True)


# ============================================================
# LEADERSHIP INFORMATION
# ============================================================

def render_leadership():

    st.title("Government Leadership Information")

    st.write(
        "Leadership information displayed for the academic "
        "demonstration. Verify current designations before official use."
    )

    c1, c2 = st.columns(2)

    with c1:
        st.image(
            "https://www.dkshivakumar.co.in/images/about.jpg",
            use_container_width=True
        )

        st.markdown("""
        <div class="gov-card">
            <div class="section-label">Chief Minister of Karnataka</div>
            <h2>D. K. Shivakumar</h2>
            <p>Chief Minister, Government of Karnataka</p>
            <p class="small-note">
                Portrait source: official public profile website.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(
            "[Official profile](https://www.dkshivakumar.co.in/)"
        )

    with c2:
        st.markdown("""
        <div style="
            background:linear-gradient(135deg,#E8E1D1,#FFFFFF);
            border:1px solid #D5C49D;
            border-radius:14px;
            min-height:260px;
            display:flex;
            align-items:center;
            justify-content:center;
            flex-direction:column;
            text-align:center;
        ">
            <div style="font-size:75px;">👤</div>
            <b style="color:#173D32;">Official portrait reference</b>
            <span style="font-size:12px;color:#766D5B;">
                Karnataka Legislative Assembly profile
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="gov-card">
            <div class="section-label">Public Works Department</div>
            <h2>Satish L. Jarkiholi</h2>
            <p>Minister for Public Works</p>
            <p class="small-note">
                Official legislative profile is linked below.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(
            "[Karnataka Legislative Assembly profile (PDF)]"
            "(https://kla.kar.nic.in/assembly/member/16thWhosWho.pdf)"
        )

    st.info(
        "The leadership section is informational. "
        "This application is not operated by or affiliated with "
        "the Government of Karnataka."
    )


# ============================================================
# HOME PAGE
# ============================================================

def render_home():

    render_header()

    st.markdown(
        '<div class="section-label">System Overview</div>',
        unsafe_allow_html=True
    )

    st.title("Karnataka Development Monitoring Portal")

    st.write(
        "A unified academic demonstration platform for exploring "
        "MPLADS project records, financial information, district "
        "coverage, citizen feedback and development analytics."
    )

    total_records = sum(
        len(item["data"]) for item in records.values()
    )

    districts_found = set()

    for item in records.values():
        df = item["data"]

        for column in df.columns:
            if "district" in str(column).lower():
                districts_found.update(
                    df[column].dropna().astype(str).tolist()
                )
                break

    a, b, c, d = st.columns(4)

    a.metric("Uploaded Data Files", len(records))
    b.metric("Total Uploaded Records", f"{total_records:,}")
    c.metric("Districts in Karnataka", 31)
    d.metric("Districts in Uploaded Data", len(districts_found))

    st.divider()

    st.subheader("Monitoring Modules")

    module_cards = [
        ("📊", "Government Dashboard",
         "Project statistics and development overview."),
        ("🗺️", "District Monitoring",
         "District-wise project coverage and records."),
        ("📋", "Project Management",
         "Search and inspect project information."),
        ("💰", "Fund Management",
         "Sanctioned and expenditure record analysis."),
        ("🤖", "AI Project Intelligence",
         "Automated monitoring observations."),
        ("🗣️", "Citizen Feedback",
         "Submit public feedback about projects."),
        ("🏗️", "Infrastructure Gallery",
         "Nine illustrative infrastructure photographs."),
        ("📈", "Reports and Analytics",
         "Download project reports."),
        ("⚙️", "Administration",
         "Administrator profile and user records.")
    ]

    columns = st.columns(3)

    for index, item in enumerate(module_cards):
        with columns[index % 3]:
            st.markdown(f"""
            <div class="gov-card">
                <div style="font-size:27px;">{item[0]}</div>
                <h3>{item[1]}</h3>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Government Leadership")

    render_leadership()

    st.markdown("""
    <div class="footer">
        <h3 style="color:#F0D99D;">
            MPLADS INTELLIGENCE
        </h3>
        Karnataka AI-Powered Development & Project Monitoring System
        <br><br>
        Academic Demonstration • Data Transparency • Public Accountability
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown("""
<div style="text-align:center;padding:12px 5px;">
    <div style="font-size:35px;">🏛️</div>
    <h2 style="color:#E7CD8E !important;">
        MPLADS
    </h2>
    <p style="font-size:11px;">
        INTELLIGENCE SYSTEM
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

user = current_user_details() if logged_in() else None
role = user_role(user)

if user:
    st.sidebar.success(
        f"Signed in: {user.get('full_name', user.get('email', 'User'))}"
    )
    st.sidebar.caption(f"Role: {role.upper()}")

    if st.sidebar.button("Logout", use_container_width=True):
        if logout_user:
            try:
                logout_user()
            except Exception as error:
                st.sidebar.error(str(error))

        st.rerun()

else:
    login_section()


st.sidebar.divider()
st.sidebar.markdown("### MAIN NAVIGATION")

navigation = [
    "Home",
    "Government Dashboard",
    "Leadership Information",
    "Karnataka District Monitoring",
    "MPLADS Project Management",
    "Fund Management",
    "Infrastructure Gallery",
    "AI Project Intelligence",
    "Citizen Feedback",
    "Reports and Analytics",
    "Administration"
]

selected_page = st.sidebar.radio(
    "Select Module",
    navigation,
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("### DATA STATUS")

st.sidebar.metric("Data Files", len(records))

st.sidebar.metric(
    "Total Records",
    sum(len(item["data"]) for item in records.values())
)

if supabase is not None:
    st.sidebar.success("Supabase connection available")
else:
    st.sidebar.warning("Supabase connection unavailable")

st.sidebar.caption(
    "Academic demonstration. Not an official government portal."
)


# ============================================================
# PAGE ROUTING
# ============================================================

if selected_page == "Home":

    render_home()

elif selected_page == "Government Dashboard":

    render_header()
    render_dashboard(records)

elif selected_page == "Leadership Information":

    render_header()
    render_leadership()

elif selected_page == "Karnataka District Monitoring":

    render_header()
    render_district_monitoring(records)

elif selected_page == "MPLADS Project Management":

    render_header()
    render_project_management(records)

elif selected_page == "Fund Management":

    render_header()
    render_fund_management(records)

elif selected_page == "Infrastructure Gallery":

    render_header()
    render_infrastructure_gallery()

elif selected_page == "AI Project Intelligence":

    render_header()
    render_ai_project_intelligence(records)

elif selected_page == "Citizen Feedback":

    render_header()
    render_citizen_feedback(supabase, records)

elif selected_page == "Reports and Analytics":

    render_header()
    render_reports_analytics(records)

elif selected_page == "Administration":

    render_header()

    if not user:
        st.warning(
            "Please log in with an authorised administrator account."
        )
    else:
        render_administration(supabase, user)


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    <b style="color:#E7CD8E;">
        MPLADS INTELLIGENCE
    </b>
    <br>
    Karnataka AI-Powered Development & Project Monitoring System
    <br><br>
    <span style="font-size:11px;">
        Academic demonstration only • Uploaded records are not
        independently verified • Not an official Government of
        Karnataka website
    </span>
</div>
""", unsafe_allow_html=True)
