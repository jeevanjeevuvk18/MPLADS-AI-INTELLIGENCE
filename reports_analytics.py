import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import datetime


def render_reports_analytics(records):

    st.title("📊 Reports and Analytics")

    st.write(
        "Generate and download reports from uploaded "
        "Karnataka MPLADS project records."
    )

    if not records:
        st.warning("No records are available to generate reports.")
        return

    frames = []

    for item in records.values():
        df = item["data"].copy()
        df["SOURCE_FILE"] = item["filename"]
        df["PROJECT_STAGE"] = item["stage"]
        frames.append(df)

    data = pd.concat(frames, ignore_index=True, sort=False)

    st.subheader("Report Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(data))
    col2.metric("Total Columns", len(data.columns))
    col3.metric("Source Files", len(records))

    st.divider()

    st.subheader("Select Report")

    report_type = st.selectbox(
        "Choose report category",
        [
            "Complete Project Report",
            "District-wise Report",
            "Stage-wise Report",
            "Financial Records Report"
        ]
    )

    report_data = data.copy()

    if report_type == "District-wise Report":

        district_col = next(
            (
                column for column in data.columns
                if "district" in str(column).lower()
            ),
            None
        )

        if district_col:
            report_data = (
                data.groupby(district_col, dropna=False)
                .size()
                .reset_index(name="Total Records")
            )
        else:
            st.warning("No district column was found.")

    elif report_type == "Stage-wise Report":

        if "PROJECT_STAGE" in data.columns:
            report_data = (
                data.groupby("PROJECT_STAGE")
                .size()
                .reset_index(name="Total Records")
            )

    elif report_type == "Financial Records Report":

        financial_columns = [
            column for column in data.columns
            if any(
                word in str(column).lower()
                for word in [
                    "amount", "sanction", "expenditure",
                    "utilised", "utilized", "spent"
                ]
            )
        ]

        if financial_columns:
            report_data = data[
                financial_columns + ["SOURCE_FILE", "PROJECT_STAGE"]
            ]
        else:
            st.warning("No financial columns were found.")

    st.subheader("Report Preview")

    st.dataframe(
        report_data,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Download Reports")

    csv_data = report_data.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="mplads_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    excel_buffer = BytesIO()

    with pd.ExcelWriter(
        excel_buffer,
        engine="openpyxl"
    ) as writer:

        report_data.to_excel(
            writer,
            sheet_name="MPLADS Report",
            index=False
        )

    st.download_button(
        label="⬇️ Download Excel Report",
        data=excel_buffer.getvalue(),
        file_name="mplads_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

    st.caption(
        "Reports are generated from uploaded records. "
        "Please verify figures before official use."
    )
