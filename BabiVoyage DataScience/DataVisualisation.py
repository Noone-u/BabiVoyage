import matplotlib.pyplot as plt
import seaborn as sns

# Bar chart of top 10 countries
top_countries = df['country'].value_counts().head(10)
top_countries.plot(kind='bar')
plt.title("Top 10 Travelled Countries")
plt.xlabel("Country")
plt.ylabel("Number of Trips")
plt.show()

# Line chart - trips over time
df['start_month'] = df['start_date'].dt.to_period('M')
monthly_trips = df['start_month'].value_counts().sort_index()
monthly_trips.plot(kind='line')
plt.title("Trips Over Time")
plt.xticks(rotation=45)
plt.ylabel("Trip Count")
plt.show()

# Pie chart - trip purposes
df['purpose'].value_counts().plot.pie(autopct='%1.1f%%')
plt.title("Trip Purpose Distribution")
plt.show()

# Heatmap - correlation
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()
