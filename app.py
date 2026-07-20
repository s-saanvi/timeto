from datetime import datetime, timedelta
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Working Hours Calculator",
    page_icon="⏱️",
    layout="centered"
)

st.title("⏱️ Working Hours Calculator")
st.write("Calculate the total number of hours worked.")

st.markdown("---")

# User Inputs
start_time = st.text_input(
    "Start Time (24-hour format)",
    placeholder="Example: 09:00"
)

end_time = st.text_input(
    "End Time (12-hour format)",
    placeholder="Example: 5:30 PM"
)

# Calculate Button
if st.button("Calculate Hours", use_container_width=True):
    try:
        # Convert input strings to datetime objects
        start = datetime.strptime(start_time.strip(), "%H:%M")
        end = datetime.strptime(end_time.strip(), "%I:%M %p")

        # Set end date to same date as start
        end = end.replace(
            year=start.year,
            month=start.month,
            day=start.day
        )

        # Handle overnight shift
        if end < start:
            end += timedelta(days=1)

        # Calculate difference
        difference = end - start
        total_hours = difference.total_seconds() / 3600

        # Convert to hours and minutes
        hours = int(total_hours)
        minutes = int((total_hours - hours) * 60)

        st.success("Calculation Completed!")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Hours", f"{total_hours:.2f}")

        with col2:
            st.metric("Hours & Minutes", f"{hours}h {minutes}m")

    except ValueError:
        st.error(
            "❌ Invalid time format.\n\n"
            "Start Time: **HH:MM** (24-hour)\n"
            "Example: **09:00**\n\n"
            "End Time: **HH:MM AM/PM** (12-hour)\n"
            "Example: **5:30 PM**"
        )
