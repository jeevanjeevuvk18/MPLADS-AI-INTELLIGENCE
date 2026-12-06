import streamlit as st
import pandas as pd


def render_administration(supabase, user):

    st.title("⚙️ Administration Panel")

    st.write(
        "Administrative overview for MPLADS Intelligence."
    )

    if not user:
        st.error("Please log in to access administration.")
        return

    role = str(user.get("role", "")).lower()

    if role != "admin":
        st.error(
            "Access denied. Administrator permission is required."
        )
        return

    st.success("Administrator access confirmed.")

    st.divider()

    st.subheader("Administrator Information")

    col1, col2 = st.columns(2)

    col1.metric("Account Role", role.upper())

    col2.metric(
        "Account Status",
        "Active" if user.get("is_active", True) else "Inactive"
    )

    st.write("**Name:**", user.get("full_name", "Administrator"))
    st.write("**Email:**", user.get("email", "Not available"))

    st.divider()

    st.subheader("Registered User Records")

    if supabase is None:
        st.error("Supabase connection is unavailable.")
        return

    try:
        response = (
            supabase.table("profiles")
            .select(
                "id, full_name, email, role, district, is_active, created_at"
            )
            .execute()
        )

        profiles = response.data or []

        if profiles:

            users_df = pd.DataFrame(profiles)

            st.metric("Registered Users", len(users_df))

            st.dataframe(
                users_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No user profiles were found.")

    except Exception as error:

        st.error(
            "Could not retrieve user profiles. "
            "Check Supabase permissions and Row Level Security."
        )

        st.caption(str(error))

    st.divider()

    st.subheader("Administration Guidelines")

    st.markdown(
        """
        - Create user accounts through Supabase Authentication.
        - Assign roles through authorised administrator procedures.
        - Review account activity and access permissions.
        - Verify project and financial records before approval.
        - Keep database credentials confidential.
        """
    )

    st.warning(
        "This module provides user-record viewing only. "
        "It does not create accounts, change roles, or deactivate users."
    )
