import streamlit as st
import pandas as pd
import plotly.express as px


KARNATAKA_DISTRICTS = [
    "Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural",
    "Bengaluru Urban", "Bidar", "Chamarajanagar",
    "Chikkaballapur", "Chikkamagaluru", "Chitradurga",
    "Dakshina Kannada", "Davanagere", "Dharwad",
    "Gadag", "Hassan", "Haveri", "Kalaburagi",
    "Kodagu", "Kolar", "Koppal", "Mandya",
    "Mysuru", "Raichur", "Ramanagara", "Shivamogga",
    "Tumakuru", "Udupi", "Uttara Kannada",
    "Vijayanagara", "Vijayapura", "Yadgir"
]


def find_district_column(df):
    for column in df.columns:
        if "district" in str(column).lower():
            return column
    return None


def render_district_monitoring(records):

    st.title("🗺️ Karnataka District Monitoring")

    st.write(
        "Explore uploaded MPLADS project records "
        "across Karnataka's 31 districts."
    )

    if not records:
        st.warning("No records are available.")
        return

    frames = []

    for item in records.values():
        df = item["data"].copy()
        df["SOURCE_FILE"] = item["filename"]
        df["PROJECT_STAGE"] = item["stage"]
        frames.append(df)

    data = pd.concat(frames, ignore_index=True, sort=False)

    district_col = find_district_column(data)

    if not district_col:
        st.error(
            "A district column was not found in your uploaded records."
        )
        st.write("Available columns:", list(data.columns))
        return

    data[district_col] = (
        data[district_col].astype(str).str.strip()
    )

    # Normalise a few common district spelling variations
    aliases = {
        "bangalore urban": "Bengaluru Urban",
        "bangalore rural": "Bengaluru Rural",
        "bellary": "Ballari",
        "gulbarga": "Kalaburagi",
        "bijapur": "Vijayapura",
        "shimoga": "Shivamogga"
    }

    data["_DISTRICT"] = data[district_col].apply(
        lambda value: aliases.get(value.lower(), value)
    )

    st.subheader("District Overview")

    col1, col2 = st.columns(2)

    col1.metric(
        "Districts in Karnataka",
        len(KARNATAKA_DISTRICTS)
    )

    col2.metric(
        "Districts with Uploaded Records",
        data["_DISTRICT"].nunique()
    )

    selected = st.selectbox(
        "Select Karnataka District",
        ["All Districts"] + KARNATAKA_DISTRICTS
    )

    if selected == "All Districts":
        filtered = data.copy()
    else:
        filtered = data[
            data["_DISTRICT"].str.lower() == selected.lower()
        ]

    st.metric("Matching Project Records", len(filtered))

    st.divider()

    # District-wise chart
    st.subheader("District-wise Project Distribution")

    counts = (
        data["_DISTRICT"]
        .value_counts()
        .rename_axis("District")
        .reset_index(name="Records")
    )

    fig = px.bar(
        counts,
        x="District",
        y="Records",
        title="Uploaded Records by District",
        color="Records"
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

    # Stage distribution
    st.subheader("Project Stage Information")

    if "PROJECT_STAGE" in filtered.columns:
        stage_counts = (
            filtered["PROJECT_STAGE"]
            .value_counts()
            .reset_index()
        )

        stage_counts.columns = ["Stage", "Records"]

        fig = px.pie(
            stage_counts,
            names="Stage",
            values="Records",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("District Project Records")

    st.dataframe(
        filtered.drop(columns=["_DISTRICT"], errors="ignore"),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "District coverage is calculated from uploaded records. "
        "A district without records is not necessarily a district "
        "without MPLADS projects. This is an academic demonstration."
    )
