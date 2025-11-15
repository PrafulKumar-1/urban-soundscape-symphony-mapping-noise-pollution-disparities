import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from shapely.geometry import Point
import contextily as ctx

# Synthetic data generation
np.random.seed(42)

# Number of data points
n = 100

# Generate random coordinates within a bounding box (example: city coordinates)
min_lon, max_lon = -74.05, -73.90  # Example longitude range
min_lat, max_lat = 40.70, 40.85   # Example latitude range

longitudes = np.random.uniform(min_lon, max_lon, n)
latitudes = np.random.uniform(min_lat, max_lat, n)

# Generate random noise levels (in dB)
noise_levels = np.random.normal(60, 10, n)  # Mean 60 dB, std dev 10 dB
noise_levels = np.clip(noise_levels, 30, 90) # Ensure noise levels are within a reasonable range

# Generate random socioeconomic data (example: income level)
income_levels = np.random.normal(50000, 20000, n) # Mean $50k, std dev $20k
income_levels = np.clip(income_levels, 20000, 150000) # Ensure income levels are within a reasonable range

# Create a Pandas DataFrame
data = {'longitude': longitudes, 'latitude': latitudes, 'noise_level': noise_levels, 'income': income_levels}
df = pd.DataFrame(data)

# Create GeoDataFrame
geometry = [Point(xy) for xy in zip(df['longitude'], df['latitude'])]
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326") # WGS 84

# Data Analysis and Visualization

# 1. Spatial Distribution of Noise Levels
fig, ax = plt.subplots(figsize=(10, 10))
gdf.plot(column='noise_level', cmap='viridis', legend=True, markersize=10, ax=ax)
ctx.add_basemap(ax, crs=gdf.crs, source=ctx.providers.OpenStreetMap.Mapnik)
ax.set_title('Spatial Distribution of Noise Levels')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
plt.savefig('noise_distribution.png') # Save the plot to a file
plt.close(fig)

# 2. Correlation between Noise Levels and Income
correlation = df['noise_level'].corr(df['income'])
print(f"Correlation between Noise Level and Income: {correlation}")

# 3. Scatter plot of Noise Level vs. Income
plt.figure(figsize=(8, 6))
plt.scatter(df['income'], df['noise_level'], alpha=0.5)
plt.title('Noise Level vs. Income')
plt.xlabel('Income')
plt.ylabel('Noise Level (dB)')
plt.grid(True)
plt.savefig('noise_vs_income.png') # Save the plot to a file
plt.close()

print("Analysis complete.  Plots saved to noise_distribution.png and noise_vs_income.png.")