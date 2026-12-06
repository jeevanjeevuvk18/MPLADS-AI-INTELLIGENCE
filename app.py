import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import date

# =========================================================
# MPLADS INTELLIGENCE
# Karnataka Development & Project Monitoring
# Academic demonstration - not an official government site
# =========================================================

st.set_page_config(
    page_title="MPLADS INTELLIGENCE | Karnataka",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

# -------------------- COLOURS ----------------------------

GREEN = "#173D32"
DARK_GREEN = "#102D25"
MID_GREEN = "#285846"
GOLD = "#C5A15A"
IVORY = "#F7F5EE"
RED = "#D62828"
YELLOW = "#FFCD00"

# -------------------- DESIGN -----------------------------

st.markdown(f"""
<style>
.stApp {{
    background: {IVORY};
    color: #24352D;
}}
[data-testid="stSidebar"] {{
    background: {DARK_GREEN};
}}
[data-testid="stSidebar"] * {{
    color: #FFFFFF !important;
}}
.main-banner {{
    background: linear-gradient(110deg, #102D25, #285846);
    padding: 30px;
    border-radius: 16px;
    border-bottom: 5px solid {GOLD};
    color: white;
    margin-bottom: 22px;
}}
.main-banner h1 {{
    color: white;
    font-size: 34px;
    margin: 0;
}}
.main-banner p {{
    color: #E8D9AF;
    letter-spacing: 1.5px;
    margin-top: 8px;
}}
.section-heading {{
    color: {GREEN};
    border-bottom: 2px solid {GOLD};
    padding-bottom: 8px;
    margin-top: 24px;
}}
div[data-testid="stMetric"] {{
    background: white;
    border: 1px solid #E5E0D3;
    border-left: 4px solid {GOLD};
    padding: 14px;
    border-radius: 10px;
}}
.photo-caption {{
    color: {GREEN};
    font-weight: 600;
}}
.footer {{
    background: {DARK_GREEN};
    color: white;
    padding: 18px;
    border-radius: 10px;
    text-align: center;
    margin-top: 30px;
}}
</style>
""", unsafe_allow_html=True)

# -------------------- CSV DATA ---------------------------

CSV_FILES = {
    "Completed Projects": "mplads_completed.csv",
    "Monitoring Projects": "mplads_monitoring.csv",
    "Recommended Projects": "mplads_recommended.csv",
    "Sanctioned Projects": "mplads_sanctioned.csv",
}

@st.cache_data
def load_csv(filename):
    path = BASE_DIR / filename
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception:
        try:
            return pd.read_csv(path, encoding="latin-1")
        except Exception:
            return pd.DataFrame()

datasets = {
    label: load_csv(filename)
    for label, filename in CSV_FILES.items()
}

def clean_columns(df):
    result = df.copy()
    result.columns = [
        str(column).strip().upper().replace(" ", "_")
        for column in result.columns
    ]
    return result

datasets = {
    label: clean_columns(df)
    for label, df in datasets.items()
}

all_data = []
for label, df in datasets.items():
    if not df.empty:
        copy_df = df.copy()
        copy_df["DATASET_SOURCE"] = label
        all_data.append(copy_df)

if all_data:
    combined = pd.concat(all_data, ignore_index=True, sort=False)
else:
    combined = pd.DataFrame()

# -------------------- HELPERS ----------------------------

def find_column(df, possible_names):
    for name in possible_names:
        if name in df.columns:
            return name
    return None

def money_value(series):
    values = (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("₹", "", regex=False)
        .str.replace("Rs.", "", regex=False)
        .str.strip()
    )
    return pd.to_numeric(values, errors="coerce").fillna(0)

def format_rupees(value):
    return "₹{:,.0f}".format(float(value or 0))

def show_table(df):
    if df.empty:
        st.info("No records are available in this dataset.")
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)

# -------------------- SUPABASE ---------------------------

def get_supabase():
    try:
        from supabase import create_client
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception:
        return None

db = get_supabase()

# -------------------- SIDEBAR ----------------------------

st.sidebar.markdown("# 🏛️ MPLADS")
st.sidebar.markdown("### INTELLIGENCE")
st.sidebar.caption("KARNATAKA DEVELOPMENT MONITORING")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home Dashboard",
        "Leadership",
        "District Monitoring",
        "MPLADS Projects",
        "Fund Management",
        "Infrastructure Gallery",
        "AI Project Intelligence",
        "Citizen Feedback",
        "Reports & Analytics",
        "Administration",
    ],
)

st.sidebar.divider()
st.sidebar.caption("Academic demonstration portal")
st.sidebar.caption("Karnataka | India")

# -------------------- HEADER -----------------------------

st.markdown("""
<div class="main-banner">
    <h1>🏛️ MPLADS INTELLIGENCE</h1>
    <p>KARNATAKA AI-POWERED DEVELOPMENT & PROJECT MONITORING SYSTEM</p>
    <h3>Transparency&nbsp; • &nbsp;Accountability&nbsp; • &nbsp;Development</h3>
</div>
""", unsafe_allow_html=True)

# -------------------- HOME DASHBOARD --------------------

if page == "Home Dashboard":

    st.markdown(
        '<h2 class="section-heading">Government Development Overview</h2>',
        unsafe_allow_html=True
    )

    st.info(
        "Centralised demonstration dashboard for monitoring project "
        "records, development activities and fund information."
    )

    project_col = find_column(
        combined,
        ["WORK_DESCRIPTION", "PROJECT_NAME", "WORK_NAME", "NAME_OF_WORK"]
    )
    amount_col = find_column(
        combined,
        ["SANCTION_AMOUNT", "SANCTIONED_AMOUNT", "SANCTIONED_COST",
         "APPROVED_AMOUNT"]
    )
    status_col = find_column(
        combined,
        ["WORK_STAGE", "STATUS", "PROJECT_STATUS", "WORK_STATUS"]
    )

    total_projects = len(combined)
    total_amount = (
        money_value(combined[amount_col]).sum()
        if amount_col else 0
    )

    completed_count = 0
    if status_col:
        completed_count = combined[status_col].astype(str).str.lower().str.contains(
            "complet", na=False
        ).sum()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Project Records", f"{total_projects:,}")
    c2.metric("Sanction Amount", format_rupees(total_amount))
    c3.metric("Completed Records", f"{completed_count:,}")
    c4.metric("Datasets Loaded", str(sum(not x.empty for x in datasets.values())))

    st.markdown(
        '<h2 class="section-heading">Karnataka at a Glance</h2>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.35, 1])

    with left:
        st.image(
            "https://images.unsplash.com/photo-1595658658481-d53d3f999875"
            "?auto=format&fit=crop&w=1200&q=85",
            caption="Karnataka government and public administration setting",
            use_container_width=True
        )

    with right:
        st.markdown("### Karnataka")
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg,
            {YELLOW} 0%, {YELLOW} 50%,
            {RED} 50%, {RED} 100%);
            border: 3px solid white;
            border-radius: 14px;
            min-height: 210px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            box-shadow: 0 3px 12px #00000018;">
            <div style="font-size:30px;font-weight:800;color:#173D32;">
                ಕರ್ನಾಟಕ
            </div>
            <div style="font-size:22px;font-weight:700;color:#173D32;">
                KARNATAKA
            </div>
            <div style="font-size:12px;color:#173D32;">
                STATE DEVELOPMENT MONITORING
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.caption(
            "Karnataka-inspired yellow and red panel. "
            "This is a decorative panel, not a geographic state map."
        )

    st.markdown(
        '<h2 class="section-heading">Project Data Overview</h2>',
        unsafe_allow_html=True
    )

    if not combined.empty:
        if status_col:
            status_summary = (
                combined[status_col].fillna("Not specified")
                .astype(str).value_counts().reset_index()
            )
            status_summary.columns = ["Project Status", "Records"]
            fig = px.pie(
                status_summary,
                names="Project Status",
                values="Records",
                hole=0.48,
                title="Project Records by Status"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Latest available dataset records")
        show_table(combined.head(15))
    else:
        st.warning(
            "No CSV records were loaded. Check that the four CSV files "
            "are in the same GitHub folder as app.py."
        )

# -------------------- LEADERSHIP ------------------------

elif page == "Leadership":

    st.markdown("## Karnataka Government Leadership")

    st.info(
        "Leadership names and designations are displayed as supplied "
        "for this project. Verify current official details before presentation."
    )

    leaders = [
        ("D. K. Shivakumar", "Chief Minister of Karnataka"),
        ("Satish Jarkiholi", "Minister for Public Works"),
    ]

    for name, designation in leaders:
        with st.container(border=True):
            st.subheader(name)
            st.write(designation)
            st.caption(
                "Add an authorised portrait image URL here when one is available."
            )

    st.markdown("### Government and public administration")
    st.write(
        "This section is intended to provide leadership information "
        "relevant to the Karnataka development monitoring demonstration."
    )

# -------------------- DISTRICT MONITORING ----------------

elif page == "District Monitoring":

    st.markdown("## Karnataka District Monitoring")

    districts = [
        "Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural",
        "Bengaluru Urban", "Bidar", "Chamarajanagar",
        "Chikkaballapur", "Chikkamagaluru", "Chitradurga",
        "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag",
        "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar",
        "Koppal", "Mandya", "Mysuru", "Raichur", "Ramanagara",
        "Shivamogga", "Tumakuru", "Udupi", "Uttara Kannada",
        "Vijayanagara", "Vijayapura", "Yadgir"
    ]

    district = st.selectbox("Select district", districts)

    district_col = find_column(
        combined,
        ["DISTRICT", "DISTRICT_NAME", "WORK_DISTRICT"]
    )

    if district_col:
        filtered = combined[
            combined[district_col].astype(str).str.strip().str.lower()
            == district.lower()
        ]
        st.metric("Records found", len(filtered))
        show_table(filtered)
    else:
        st.warning(
            "The uploaded CSV files do not show a recognised district column. "
            "Please check their column headings."
        )

# -------------------- MPLADS PROJECTS -------------------

elif page == "MPLADS Projects":

    st.markdown("## MPLADS Project Records")

    source = st.selectbox("Choose dataset", list(datasets.keys()))
    selected_df = datasets[source]

    st.write(f"Dataset: **{source}**")
    st.metric("Records", len(selected_df))
    show_table(selected_df)

    st.divider()
    st.markdown("### Add a project to Supabase")

    st.caption(
        "Project saving requires a working Supabase connection and an "
        "authenticated administrator account."
    )

    with st.form("new_project_form"):
        name = st.text_input("Project name")
        district_name = st.selectbox(
            "District",
            [
                "Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural",
                "Bengaluru Urban", "Bidar", "Chamarajanagar",
                "Chikkaballapur", "Chikkamagaluru", "Chitradurga",
                "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag",
                "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar",
                "Koppal", "Mandya", "Mysuru", "Raichur", "Ramanagara",
                "Shivamogga", "Tumakuru", "Udupi", "Uttara Kannada",
                "Vijayanagara", "Vijayapura", "Yadgir"
            ]
        )
        category = st.selectbox(
            "Category",
            ["Road", "Bridge", "Education", "Health", "Water",
             "Sanitation", "Community Infrastructure", "Other"]
        )
        amount = st.number_input(
            "Sanctioned amount (₹)", min_value=0.0, step=10000.0
        )
        description = st.text_area("Project description")
        submitted = st.form_submit_button("Save project")

        if submitted:
            if not name.strip():
                st.error("Enter a project name.")
            elif db is None:
                st.error("Supabase is not connected. Check Streamlit secrets.")
            else:
                try:
                    result = db.table("projects").insert({
                        "project_name": name.strip(),
                        "district": district_name,
                        "category": category,
                        "sanctioned_amount": amount,
                        "description": description,
                        "status": "Proposed",
                        "progress": 0
                    }).execute()
                    st.success("Project submitted to Supabase.")
                except Exception as error:
                    st.error(
                        "Project could not be saved. Check administrator "
                        "login and Supabase Row Level Security permissions."
                    )
                    st.caption(str(error))

# -------------------- FUND MANAGEMENT ------------------

elif page == "Fund Management":

    st.markdown("## Fund Management")

    amount_col = find_column(
        combined,
        ["SANCTION_AMOUNT", "SANCTIONED_AMOUNT", "SANCTIONED_COST",
         "APPROVED_AMOUNT"]
    )
    actual_col = find_column(
        combined,
        ["ACTUAL_AMOUNT", "UTILISED_AMOUNT", "UTILIZED_AMOUNT",
         "EXPENDITURE"]
    )

    sanctioned = money_value(combined[amount_col]).sum() if amount_col else 0
    utilised = money_value(combined[actual_col]).sum() if actual_col else 0
    balance = sanctioned - utilised

    a, b, c = st.columns(3)
    a.metric("Sanctioned amount", format_rupees(sanctioned))
    b.metric("Actual / utilised amount", format_rupees(utilised))
    c.metric("Calculated balance", format_rupees(balance))

    if amount_col and actual_col:
        st.caption(
            "Calculated from the matching amount columns in the uploaded CSVs. "
            "Check for duplicate records before treating totals as official."
        )
    else:
        st.warning(
            "The CSV files do not contain both recognised sanctioned and "
            "actual amount columns. Fund totals cannot yet be calculated."
        )

# -------------------- INFRASTRUCTURE GALLERY ------------

elif page == "Infrastructure Gallery":

    st.markdown("## Infrastructure Development Gallery")
    st.caption("Illustrative infrastructure photographs from online image sources.")

    gallery = [
        ("Road construction",
         "https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&w=900&q=85"),
        ("Urban development",
         "https://images.unsplash.com/photo-1519501025264-65ba15a82390?auto=format&fit=crop&w=900&q=85"),
        ("Solar infrastructure",
         "https://images.unsplash.com/photo-1509391366360-2e959784a276?auto=format&fit=crop&w=900&q=85"),
        ("Modern buildings",
         "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=900&q=85"),
        ("Bridge and transport",
         "https://images.unsplash.com/photo-1473448912268-2022ce9509d8?auto=format&fit=crop&w=900&q=85"),
        ("Public infrastructure",
         "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=900&q=85"),
        ("Construction activity",
         "https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=900&q=85"),
        ("Road network",
         "https://images.unsplash.com/photo-1519501025264-65ba15a82390?auto=format&fit=crop&w=900&q=85"),
        ("Development planning",
         "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=900&q=85"),
    ]

    for start in range(0, len(gallery), 3):
        cols = st.columns(3)
        for col, item in zip(cols, gallery[start:start + 3]):
            with col:
                st.image(item[1], use_container_width=True)
                st.markdown(f"**{item[0]}**")

# -------------------- AI PROJECT INTELLIGENCE ------------

elif page == "AI Project Intelligence":

    st.markdown("## AI Project Intelligence")
    st.info(
        "This first version uses transparent, rule-based indicators. "
        "It does not claim to run a trained AI model."
    )

    status_col = find_column(
        combined,
        ["WORK_STAGE", "STATUS", "PROJECT_STATUS", "WORK_STATUS"]
    )

    if combined.empty or not status_col:
        st.warning(
            "Project status information is not available in the loaded datasets."
        )
    else:
        risk_df = combined.copy()
        risk_df["RISK_INDICATOR"] = risk_df[status_col].astype(str).apply(
            lambda value:
                "Needs review" if any(
                    word in value.lower()
                    for word in ["delay", "stopped", "pending", "hold"]
                )
                else "No delay keyword found"
        )

        st.metric(
            "Records flagged for review",
            int((risk_df["RISK_INDICATOR"] == "Needs review").sum())
        )
        show_table(
            risk_df[risk_df["RISK_INDICATOR"] == "Needs review"]
        )

    st.markdown("### Analysis capabilities")
    st.write("- Identify records with delay-related status words.")
    st.write("- Compare sanctioned and actual amounts when available.")
    st.write("- Review project records by district.")
    st.write("- Highlight incomplete or missing data.")

# -------------------- CITIZEN FEEDBACK ------------------

elif page == "Citizen Feedback":

    st.markdown("## Citizen Feedback")

    with st.form("citizen_feedback_form"):
        citizen_name = st.text_input("Your name")
        feedback_district = st.selectbox(
            "District",
            [
                "Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural",
                "Bengaluru Urban", "Bidar", "Chamarajanagar",
                "Chikkaballapur", "Chikkamagaluru", "Chitradurga",
                "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag",
                "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar",
                "Koppal", "Mandya", "Mysuru", "Raichur", "Ramanagara",
                "Shivamogga", "Tumakuru", "Udupi", "Uttara Kannada",
                "Vijayanagara", "Vijayapura", "Yadgir"
            ]
        )
        feedback_message = st.text_area("Feedback or project concern")
        send_feedback = st.form_submit_button("Submit feedback")

        if send_feedback:
            if not citizen_name.strip() or not feedback_message.strip():
                st.error("Please enter your name and feedback.")
            elif db is None:
                st.error("Supabase is not connected. Feedback was not saved.")
            else:
                try:
                    db.table("citizen_feedback").insert({
                        "citizen_name": citizen_name.strip(),
                        "district": feedback_district,
                        "feedback_message": feedback_message.strip()
                    }).execute()
                    st.success("Thank you. Your feedback was submitted.")
                except Exception as error:
                    st.error("Feedback could not be saved.")
                    st.caption(str(error))

# -------------------- REPORTS & ANALYTICS ----------------

elif page == "Reports & Analytics":

    st.markdown("## Reports & Analytics")

    st.markdown("### Available datasets")
    for label, df in datasets.items():
        with st.expander(f"{label} — {len(df)} records"):
            show_table(df)

    if not combined.empty:
        st.download_button(
            "Download combined project data (CSV)",
            data=combined.to_csv(index=False).encode("utf-8"),
            file_name="mplads_combined_report.csv",
            mime="text/csv"
        )

# -------------------- ADMINISTRATION ---------------------

elif page == "Administration":

    st.markdown("## Administration")
    st.info(
        "Administrative project creation uses Supabase Row Level Security. "
        "Only a properly authenticated and authorised administrator should "
        "be able to create or manage protected records."
    )

    if db is None:
        st.warning("Supabase connection is not configured.")
    else:
        st.success("Supabase connection settings were detected.")
        st.caption(
            "A successful connection does not by itself confirm that "
            "administrator authentication or permissions are working."
        )

    st.markdown("### Database tables expected")
    st.write(
        "- profiles\n"
        "- projects\n"
        "- citizen_feedback\n"
        "- project_updates"
    )

# -------------------- FOOTER -----------------------------

st.markdown("""
<div class="footer">
    <b>MPLADS INTELLIGENCE</b><br>
    Karnataka Development & Project Monitoring System<br>
    <small>Independent Academic Demonstration | Not an Official Government Website</small>
</div>
""", unsafe_allow_html=True)
