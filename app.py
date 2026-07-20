from datetime import datetime, timedelta
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Daily Work Log", page_icon="⏱️", layout="centered")

st.title("⏱️ Daily Work Log")

# Initialize storage
if "records" not in st.session_state:
    st.session_state.records = []

# Inputs
date = st.date_input("Date")

start_time = st.text_input(
    "Start Time (24-hour format)",
    placeholder="09:00"
)

end_time = st.text_input(
    "End Time (12-hour format)",
    placeholder="5:30 PM"
)

if st.button("➕ Add Record", use_container_width=True):
    try:
        start = datetime.strptime(start_time, "%H:%M")
        end = datetime.strptime(end_time, "%I:%M %p")

        end = end.replace(
            year=start.year,
            month=start.month,
            day=start.day
        )

        if end < start:
            end += timedelta(days=1)

        difference = end - start
        total_hours = difference.total_seconds() / 3600

        st.session_state.records.append({
            "Date": str(date),
            "Start Time": start_time,
            "End Time": end_time,
            "Hours": round(total_hours, 2)
        })

        st.success("Record added successfully!")

    except ValueError:
        st.error("Please enter the time in the correct format.")

st.divider()

if st.session_state.records:

    df = pd.DataFrame(st.session_state.records)

    st.subheader("📋 Work Log")
    st.dataframe(df, use_container_width=True)

    st.metric(
        "Total Hours Logged",
        f"{df['Hours'].sum():.2f} hrs"
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download CSV",
        csv,
        file_name="work_log.csv",
        mime="text/csv"
    )

    if st.button("🗑️ Clear All Records"):
        st.session_state.records = []
        st.rerun()
