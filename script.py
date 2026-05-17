import pandas as pd
import matplotlib.pyplot as plt

# Load file
file_path = "call log.csv.xlsx"   # change if needed
df = pd.read_excel(file_path)

# Convert Date & Time
df['Datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
df['Hour'] = df['Datetime'].dt.hour

# -------------------------------
# 📊 1. Active Hours Analysis
# -------------------------------
active_hours = df['Hour'].value_counts().sort_index()

plt.figure()
active_hours.plot(kind='bar')
plt.title("Active Calling Hours")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Calls")
plt.savefig("active_hours.png")

print("\nMost Active Hours:")
print(active_hours.sort_values(ascending=False).head())

# -------------------------------
# 📞 2. Frequently Called Numbers
# -------------------------------
top_numbers = df['Number'].value_counts().head(5)

plt.figure()
top_numbers.plot(kind='bar')
plt.title("Top 5 Frequently Called Numbers")
plt.xlabel("Phone Number")
plt.ylabel("Call Count")
plt.savefig("top_numbers.png")

print("\nTop Called Numbers:")
print(top_numbers)

# -------------------------------
# 📍 3. Location (Basic Approximation)
# -------------------------------
# Using first 4 digits (approx telecom circle idea)
df['Prefix'] = df['Number'].astype(str).str[:4]
location_counts = df['Prefix'].value_counts().head(5)

print("\nPossible Location Clusters (Prefix-based):")
print(location_counts)

# -------------------------------
# 🚨 4. Suspicious Activity Detection
# -------------------------------

# Rule 1: Very long calls (>1000 sec)
long_calls = df[df['Duration(sec)'] > 1000]

# Rule 2: Too many calls to same number
frequent_calls = df['Number'].value_counts()
suspicious_numbers = frequent_calls[frequent_calls > 10]

# Rule 3: Late night activity (12 AM - 5 AM)
late_night = df[(df['Hour'] >= 0) & (df['Hour'] <= 5)]

print("\nSuspicious Long Calls:")
print(long_calls[['Number','Duration(sec)']])

print("\nSuspicious Frequent Numbers:")
print(suspicious_numbers)

print("\nLate Night Activity:")
print(late_night[['Datetime','Number']])

# -------------------------------
# 📈 5. Call Duration Trend
# -------------------------------
plt.figure()
df.groupby('Date')['Duration(sec)'].sum().plot()
plt.title("Total Call Duration per Day")
plt.xlabel("Date")
plt.ylabel("Duration (sec)")
plt.savefig("call_duration_trend.png")

# -------------------------------
# ✅ Output Summary
# -------------------------------
print("\nAnalysis Complete!")
print("Graphs saved as:")
print("- active_hours.png")
print("- top_numbers.png")
print("- call_duration_trend.png")