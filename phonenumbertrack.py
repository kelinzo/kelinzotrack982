import streamlit as st
import phonenumbers
from phonenumbers import geocoder, carrier, timezone

st.set_page_config(page_title="📱 Phone Number Tracker", page_icon="📱", layout="centered")

st.title("📱 Phone Number Tracker")
st.write("Enter any phone number with country code (e.g., `+2348012345678`) to get details:")

# Input field
phone_number = st.text_input("Enter Phone Number:")

if st.button("Track Number"):
    if phone_number:
        try:
            parsed_number = phonenumbers.parse(phone_number)

            # Extract details
            country = geocoder.description_for_number(parsed_number, "en")
            sim_carrier = carrier.name_for_number(parsed_number, "en")
            timezones = timezone.time_zones_for_number(parsed_number)

            st.success("✅ Number details found!")
            st.write(f"**Number:** {phone_number}")
            st.write(f"**Country/Region:** {country if country else 'Unknown'}")
            st.write(f"**Carrier:** {sim_carrier if sim_carrier else 'Unknown'}")
            st.write(f"**Timezone(s):** {', '.join(timezones) if timezones else 'Unknown'}")

        except Exception as e:
            st.error("❌ Invalid number! Make sure you include the country code (e.g., +1, +234).")
            st.text(f"Error: {e}")
    else:
        st.warning("⚠️ Please enter a phone number first.")
