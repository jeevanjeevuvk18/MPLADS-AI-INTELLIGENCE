import streamlit as st
import pandas as pd
import plotly.express as px


def find_column(df, keywords):
    for column in df.columns:
        name = str(column).lower().replace("_", " ")
        if any(word in name for word in keywords):
            return column
    return None


def render_ai_project_intelligence(records):

    st.title("🤖 AI Project Intelligence")

    st.write(
        "Automated analysis of uploaded MPLADS project records "
        "to identify patterns and potential monitoring concerns."
    )

    st.info(
        "This is a rule-based analytical demonstration, "
        "not a trained AI model or an official government assessment."
    )

    if not records:
        st.warning("No project records available for analysis.")
        return

    frames = []

    for item in records.values():
        df = item["data"].copy()
        df["SOURCE_FILE"] = item["filename"]
        df["PROJECT_STAGE"] = item["stage"]
        frames.append(df)

    data = pd.concat(frames, ignore_index=True, sort=False)

    progress_col = find_column(
        data, ["progress", "completion percentage", "work progress"]
    )

    status_col = find_column(
        data, ["status", "work stage"]
    )

    district_col = find_column(
        data, ["district"]
    )

    amount_col = find_column(
        data, ["sanction amount", "sanctioned amount",
               "recommended amount", "actual amount"]
    )

    st.subheader("Analysis Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Records Analysed", len(data))

    col2.metric(
        "Districts Found",
        data[district_col].nunique()
        if district_col else "Unavailable"
    )

    col3.metric(
        "Available Analysis Fields",
        sum([
            progress_col is not None,
            status_col is not None,
            district_col is not None,
            amount_col is not None
        ])
    )

    st.divider()

    # Progress analysis
    if progress_col:

        st.subheader("📈 Project Progress Analysis")

        progress = pd.to_numeric(
            data[progress_col].astype(str)
            .str.replace("%", "", regex=False)
            .str.replace(",", "", regex=False),
            errors="coerce"
        )

        valid_progress = progress.dropna()

        if not valid_progress.empty:

            st.metric(
                "Average Recorded Progress",
                f"{valid_progress.mean():.1f}%"
            )

            progress_data = data.copy()
            progress_data["_PROGRESS"] = progress

            fig = px.histogram(
                progress_data.dropna(subset=["_PROGRESS"]),
                x="_PROGRESS",
                nbins=10,
                title="Distribution of Recorded Project Progress"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            low_progress = progress_data[
                progress_data["_PROGRESS"] < 30
            ]

            st.markdown("#### Potential Low-Progress Records")

            st.write(
                f"{len(low_progress)} records have progress below 30%."
            )

            if not low_progress.empty:
                st.dataframe(
                    low_progress,
                    use_container_width=True,
                    hide_index=True
                )

    else:
        st.warning(
            "No recognised progress column was found."
        )

    # Status analysis
    if status_col:

        st.subheader("📌 Project Status Analysis")

        status_counts = (
            data[status_col]
            .fillna("Not specified")
            .astype(str)
            .value_counts()
            .reset_index()
        )

        status_counts.columns = ["Status", "Records"]

        fig = px.pie(
            status_counts,
            names="Status",
            values="Records",
            hole=0.4,
            title="Project Status Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        delayed = data[
            data[status_col]
            .astype(str)
            .str.contains(
                "delay|delayed|stalled",
                case=False,
                na=False
            )
        ]

        st.markdown("#### Records Marked as Delayed")

        st.write(f"{len(delayed)} records match delayed status terms.")

        if not delayed.empty:
            st.dataframe(
                delayed,
                use_container_width=True,
                hide_index=True
            )

    # District analysis
    if district_col:

        st.subheader("📍 District-Level Observations")

        district_summary = (
            data.groupby(district_col)
            .size()
            .reset_index(name="Records")
            .sort_values("Records", ascending=False)
        )

        st.dataframe(
            district_summary,
            use_container_width=True,
            hide_index=True
        )

    # Financial analysis
    if amount_col:

        st.subheader("💰 Financial Pattern Analysis")

        amounts = pd.to_numeric(
            data[amount_col].astype(str)
            .str.replace(",", "", regex=False)
            .str.replace("₹", "", regex=False),
            errors="coerce"
        )

        st.metric(
            f"Total of {amount_col}",
            f"₹{amounts.sum():,.2f}"
        )

        st.metric(
            "Records with Missing Amount",
            int(amounts.isna().sum())
        )

    st.divider()

    st.subheader("AI Monitoring Recommendations")

    st.markdown(
        """
        - Verify projects with recorded progress below 30%.
        - Review records explicitly marked as delayed.
        - Check missing district and financial information.
        - Compare sanctioned amounts with verified expenditure.
        - Obtain updated field reports before taking action.
        """
    )

    st.caption(
        "Automated flags are preliminary observations, "
        "not proof of irregularity or project failure. "
        "All findings require human verification."
    )
