import pandas as pd
from geopy.geocoders import Nominatim
import folium
import os
import seaborn as sns
import matplotlib.pyplot as plt

# ==============================
# 1️⃣ Load Data Safely
# ==============================
file_path = os.path.join(r'skillcraft Technology', 'accident_prediction_india.csv')

try:
    df = pd.read_csv(file_path)
    print("✅ Data loaded successfully.")
except FileNotFoundError:
    print(f"❌ Error: The file '{file_path}' was not found. Please check the folder path.")
    exit()
except Exception as e:
    print(f"❌ Unexpected error: {e}")
    exit()

# ==============================
# 2️⃣ Clean & Prepare Data
# ==============================
# Standardize column names (lowercase, trimmed, underscores)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print("\n📋 Available Columns:", df.columns.tolist())

# Ensure required columns exist before proceeding
required_cols = ['state_name', 'city_name']
for col in required_cols:
    if col not in df.columns:
        print(f"❌ Missing column: '{col}'. Please check the CSV headers.")
        exit()

# Filter and prepare data for mapping
hotspot_data = df[df['city_name'].str.lower() != 'unknown']
hotspot_data['location'] = hotspot_data['city_name'] + ', ' + hotspot_data['state_name']

# Count accidents by location
location_counts = hotspot_data['location'].value_counts().reset_index()
location_counts.columns = ['location', 'accident_count']

# ==============================
# 3️⃣ Geocode City + State
# ==============================
geolocator = Nominatim(user_agent="accident_analysis_app")

def get_coordinates(location):
    try:
        geo = geolocator.geocode(location + ", India", timeout=5)
        if geo:
            return geo.latitude, geo.longitude
        return None, None
    except Exception as e:
        print(f"⚠️ Geocoding error for {location}: {e}")
        return None, None

print("\n🗺️ Starting geocoding (this may take a few minutes)...")
location_coords = {loc: get_coordinates(loc) for loc in location_counts['location']}

# Merge coordinates into main DataFrame
location_counts[['latitude', 'longitude']] = location_counts['location'].apply(
    lambda x: pd.Series(location_coords.get(x, (None, None)))
)

# Remove missing coordinates
location_counts.dropna(subset=['latitude', 'longitude'], inplace=True)
print(f"✅ Geocoding complete. Found coordinates for {len(location_counts)} locations.")

# ==============================
# 4️⃣ Generate Accident Hotspot Map
# ==============================
india_center = [20.5937, 78.9629]
accident_map = folium.Map(location=india_center, zoom_start=4.5)
max_accidents = location_counts['accident_count'].max()

for _, row in location_counts.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=(row['accident_count'] / max_accidents) * 20 + 5,
        popup=f"<b>{row['location']}</b><br>Accidents: {row['accident_count']}",
        color='red',
        fill=True,
        fill_color='red',
        fill_opacity=0.6
    ).add_to(accident_map)

map_filename = 'accident_hotspot_map.html'
accident_map.save(map_filename)
print(f"\n🌍 Map saved successfully as '{map_filename}'. Open this file in a browser to view it.")

# Display preview of top hotspots
print("\n🔥 Top 5 Accident Hotspots:")
print(location_counts.head().to_markdown(index=False))
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"skillcraft Technology\accident_prediction_india.csv")

# 1. Bar Chart – Number of Accidents by Year
plt.figure(figsize=(8,5))
df['Year'].value_counts().sort_index().plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Number of Accidents by Year")
plt.xlabel("Year")
plt.ylabel("Accident Count")
plt.show()
plt.savefig("Number of Accidents by Year")

# 2. Pie Chart – Accident Severity Distribution
plt.figure(figsize=(6,6))
df['Accident Severity'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['red','orange','green'])
plt.title("Accident Severity Distribution")
plt.ylabel("")
plt.show()
plt.savefig("Accident Severity Distribution")

# 3. Histogram – Driver Age Distribution
plt.figure(figsize=(8,5))
plt.hist(df['Driver Age'], bins=20, edgecolor='black', color='purple')
plt.title("Distribution of Driver Age")
plt.xlabel("Driver Age")
plt.ylabel("Frequency")
plt.show()
plt.savefig("Distribution of Driver Age")

# 4. Count Plot – Accidents by Day of Week
plt.figure(figsize=(8,5))
sns.countplot(x='Day of Week', data=df, order=df['Day of Week'].value_counts().index, palette='Set2')
plt.title("Accidents by Day of the Week")
plt.xlabel("Day of Week")
plt.ylabel("Accident Count")
plt.show()
plt.savefig("Accidents by Day of the Week")

# 5. Box Plot – Number of Casualties by Accident Severity
plt.figure(figsize=(8,5))
sns.boxplot(x='Accident Severity', y='Number of Casualties', data=df, palette='coolwarm')
plt.title("Casualties by Accident Severity")
plt.show()
plt.savefig("Casualties by Accident Severity")

# 6. Heatmap – Correlation between Numeric Features
plt.figure(figsize=(8,6))
sns.heatmap(df[['Number of Vehicles Involved','Number of Casualties','Number of Fatalities','Driver Age','Speed Limit (km/h)']].corr(),
            annot=True, cmap="Blues", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.show()
plt.savefig("Correlation Heatmap")

# 7. Bar Chart – Accidents by Vehicle Type
plt.figure(figsize=(10,6))
df['Vehicle Type Involved'].value_counts().head(10).plot(kind='bar', color='teal', edgecolor='black')
plt.title("Top 10 Vehicle Types Involved in Accidents")
plt.xlabel("Vehicle Type")
plt.ylabel("Accident Count")
plt.xticks(rotation=45)
plt.show()
plt.savefig("Top 10 Vehicle Types Involved in Accidents")




