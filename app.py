import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Call Log Analyzer", layout="wide")

st.title("📞 Call Log Analysis Dashboard")

# Upload file
uploaded_file = st.file_uploader("Upload Call Log Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    df.columns = df.columns.str.strip().str.lower()

    # Combine datetime
    if 'date' in df.columns and 'time' in df.columns:
        df['datetime'] = pd.to_datetime(df['date'].astype(str) + ' ' + df['time'].astype(str))
    else:
        df['datetime'] = pd.to_datetime(df['datetime'])

    df['hour'] = df['datetime'].dt.hour

    st.subheader("📊 Dataset Preview")
    st.dataframe(df.head())

    # -------------------------------
    # Active Hours
    # -------------------------------
    st.subheader("⏰ Active Hours Analysis")
    active_hours = df['hour'].value_counts().sort_index()

    fig1, ax1 = plt.subplots()
    active_hours.plot(kind='bar', ax=ax1)
    ax1.set_title("Active Hours")
    st.pyplot(fig1)

    # -------------------------------
    # Frequent Numbers
    # -------------------------------
    if 'number' in df.columns:
        st.subheader("📱 Frequently Called Numbers")
        top_numbers = df['number'].value_counts().head(10)

        fig2, ax2 = plt.subplots()
        top_numbers.plot(kind='bar', ax=ax2)
        ax2.set_title("Top 10 Numbers")
        st.pyplot(fig2)

    # -------------------------------
    # Location Analysis
    # -------------------------------
    if 'location' in df.columns:
        st.subheader("📍 Location Analysis")
        loc = df['location'].value_counts().head(10)

        fig3, ax3 = plt.subplots()
        loc.plot(kind='bar', ax=ax3)
        ax3.set_title("Top Locations")
        st.pyplot(fig3)

    # -------------------------------
    # Suspicious Activity
    # -------------------------------
    st.subheader("⚠️ Suspicious Activity Detection")

    suspicious = []

    odd_calls = df[(df['hour'] >= 0) & (df['hour'] <= 5)]
    if len(odd_calls) > 0:
        suspicious.append(f"Odd hour calls: {len(odd_calls)}")

    if 'number' in df.columns:
        freq = df['number'].value_counts()
        high_freq = freq[freq > 10]
        if not high_freq.empty:
            suspicious.append("High frequency numbers:\n" + str(high_freq))

    if 'duration' in df.columns:
        long_calls = df[df['duration'] > 3600]
        if len(long_calls) > 0:
            suspicious.append(f"Long calls >1hr: {len(long_calls)}")

    if suspicious:
        for s in suspicious:
            st.error(s)
    else:
        st.success("No suspicious activity detected")

    # -------------------------------
    # Download Reports
    # -------------------------------
    st.subheader("⬇️ Download Processed Data")
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", csv, "processed_data.csv", "text/csv")

else:
    st.info("Upload a file to begin analysis")