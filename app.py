import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Ola Rides Insights",
    layout="wide"
)

st.title("🚕Ola Rides Data Dashboard")
st.write("Interactive dashboard for Ola ride-sharing data.")

@st.cache_data
def load_data():
    return pd.read_csv("OLA_Final_Clean.csv")

df = load_data()

total_rides = df.shape[0]
successful_rides = df[df['Booking_Status'] == 'Success'].shape[0]
total_revenue = df[df['Booking_Status'] == 'Success']['Booking_Value'].sum()

cancel_rate = round(
    (df[df['Booking_Status'] != 'Success'].shape[0] / total_rides) * 100, 2
)
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Rides", total_rides)
col2.metric("Successful Rides", successful_rides)
col3.metric("Total Revenue", f"₹ {round(total_revenue,2)}")
col4.metric("Cancellation Rate (%)", cancel_rate)

st.sidebar.header("Filter")

vehicle_type = st.sidebar.selectbox(
    "Select Vehicle Type",
    df["Vehicle_Type"].unique()
)

filtered_df = df[df['Vehicle_Type']== vehicle_type]

st.subheader("Booking Stauts Distribution")
st.bar_chart(filtered_df['Booking_Status'].value_counts())

st.subheader("Ride Demand By Hour")
hourly_rides = filtered_df['Ride_Hour'].value_counts().sort_index()
st.line_chart(hourly_rides)

st.subheader("Revenue by Payment Method")
payment_revenue = (filtered_df[filtered_df['Booking_Status'] == 'Success'].groupby('Payment_Method')['Booking_Value'].sum())
st.bar_chart(payment_revenue)

st.subheader("Sample Ride Records")
st.dataframe(filtered_df.head(20))

#“The project highlighted peak demand hours for driver optimization, identified major cancellation reasons, showed revenue contribution by payment method, and revealed how vehicle types impact ratings and ride distance.”

#“These insights can help improve operational efficiency, customer experience, and revenue planning.”