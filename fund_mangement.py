import streamlit as st
import pandas as pd
import plotly.express as px


def find_column(df, keywords):
    for column in df.columns:
        name = str(column).lower().replace("_", " ")
        if any(word in name for word in keywords):
            return column
    return None


def to_amount(series):
    return pd.to_numeric(
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("₹", "", regex=False)
        .str.strip(),
        errors="coerce"
    )


def render_fund_management(records):

    st.title("💰 MPLADS Fund Management")
    st.write(
        "Financial overview based on the project records "
        "uploaded to this application."
    )

    if not records:
        st.warning("No financial records available.")
        return

    frames = []

    for item in records.values():
        df = item["data"].copy()
        df["SOURCE_FILE"] = item["filename"]
        df["PROJECT_STAGE"] = item["stage"]
        frames.append(df)

    data = pd.concat(frames, ignore_index=True, sort=False)

    sanctioned_col = find_column(
        data, ["sanction_amount", "sanctioned_amount",
               "sanction amount", "sanctioned amount"]
    )

    recommended_col = find_column(
        data, ["recommended_amount", "recommended amount"]
    )

    actual_col = find_column(
        data, ["actual_amount", "actual amount",
               "spent_amount", "expenditure"]
    )

    utilised_col = find_column(
        data, ["utilised_amount", "utilized_amount",
               "utilised amount", "utilized amount"]
    )

    district_col = find_column(data, ["district"])

    st.subheader("Financial Summary")

    metrics = []

    for label, column in [
        ("Sanctioned Amount", sanctioned_col),
        ("Recommended Amount", recommended_col),
        ("Actual Expenditure", actual_col),
        ("Utilised Amount", utilised_col)
    ]:
        if column:
            metrics.append((label, column))

    if not metrics:
        st.warning(
            "No recognised financial amount columns were found. "
            "Please check the actual column names in your uploaded files."
        )
        st.write("Available columns:", list(data.columns))
        return

    cols = st.columns(min(len(metrics), 4))

    for index, (label, column) in enumerate(metrics):
        amount = to_amount(data[column]).sum()

        cols[index % len(cols)].metric(
            label,
            f"₹{amount:,.2f}"
        )

    st.divider()

    # Financial chart
    chart_data = []

    for label, column in metrics:
        amount = to_amount(data[column]).sum()

        chart_data.append({
            "Financial Category": label,
            "Amount": amount
        })

    chart_df = pd.DataFrame(chart_data)

    st.subheader("Financial Comparison")

    fig = px.bar(
        chart_df,
        x="Financial Category",
        y="Amount",
        color="Financial Category",
        title="Amounts in Uploaded Records"
    )

    st.plotly_chart(fig, use_container_width=True)

    # District-wise summary
    if district_col:
        st.subheader("District-wise Financial Overview")

        district_data = data.copy()

        amount_col = sanctioned_col or actual_col or utilised_col

        if amount_col:
            district_data["_AMOUNT"] = to_amount(
                district_data[amount_col]
            )

            summary = (
                district_data.groupby(district_col)["_AMOUNT"]
                .sum()
                .reset_index()
            )

            summary.columns = ["District", "Amount"]

            fig = px.bar(
                summary.sort_values("Amount", ascending=False),
                x="District",
                y="Amount",
                title=f"Financial Amount by District ({amount_col})"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.dataframe(
                summary.sort_values("Amount", ascending=False),
                use_container_width=True,
                hide_index=True
            )

    st.subheader("Financial Records")

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Values are calculated from uploaded records. "
        "Different financial categories may overlap and must not "
        "be added together as a single fund balance. "
        "Currency units and duplicate records should be verified."
    )
