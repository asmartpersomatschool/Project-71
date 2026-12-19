#Students have to compare between different categories in data using various Comparison Charts.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv('FuelConsumption.csv')

if df.isnull().sum().sum() > 0:
    df.dropna(inplace=True)

df.info()

fuel_mean_df = df.groupby('FUELTYPE').mean(numeric_only=True).reset_index()

plt.figure(figsize=(9, 5))
ax1 = sns.countplot(
    data=df,
    x='FUELTYPE',
    order=df['FUELTYPE'].value_counts().index,
    palette='magma'
)
plt.title('Vehicle Count Comparison by Fuel Type', fontsize=14, fontweight='bold')
plt.xlabel('Fuel Type (X = Regular, Z = Premium, E = Ethanol, D = Diesel)', fontsize=11)
plt.ylabel('Number of Vehicles', fontsize=11)
for container in ax1.containers:
    ax1.bar_label(container, padding=3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
ax2 = sns.barplot(
    data=fuel_mean_df,
    x='FUELTYPE',
    y='CO2EMISSIONS',
    palette='viridis'
)
plt.title('Average CO2 Emissions Comparison by Fuel Type', fontsize=14, fontweight='bold')
plt.xlabel('Fuel Type', fontsize=11)
plt.ylabel('Average CO2 Emissions (g/km)', fontsize=11)
for container in ax2.containers:
    ax2.bar_label(container, fmt='%.1f', padding=3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 7))
ax3 = sns.countplot(
    data=df,
    y='VEHICLECLASS',
    order=df['VEHICLECLASS'].value_counts().index,
    palette='coolwarm'
)
plt.title('Vehicle Count Comparison by Vehicle Class', fontsize=14, fontweight='bold')
plt.xlabel('Number of Vehicles', fontsize=11)
plt.ylabel('Vehicle Class', fontsize=11)
for container in ax3.containers:
    ax3.bar_label(container, padding=3)
plt.tight_layout()
plt.show()

class_mean_df = df.groupby('VEHICLECLASS').mean(numeric_only=True).reset_index()
class_sorted = class_mean_df.sort_values('CO2EMISSIONS', ascending=False)

plt.figure(figsize=(12, 7))
ax4 = sns.barplot(
    data=class_sorted,
    x='CO2EMISSIONS',
    y='VEHICLECLASS',
    palette='rocket'
)
plt.title('Average CO2 Emissions Comparison by Vehicle Class', fontsize=14, fontweight='bold')
plt.xlabel('Average CO2 Emissions (g/km)', fontsize=11)
plt.ylabel('Vehicle Class', fontsize=11)
for container in ax4.containers:
    ax4.bar_label(container, fmt='%.1f', padding=3)
plt.tight_layout()
plt.show()

fuel_cols = ['FUELCONSUMPTION_CITY', 'FUELCONSUMPTION_HWY', 'FUELCONSUMPTION_COMB']
stacked_data = class_mean_df.set_index('VEHICLECLASS')[fuel_cols]

ax5 = stacked_data.plot(
    kind='bar',
    stacked=True,
    figsize=(14, 7),
    colormap='Set2'
)
plt.title('Average Fuel Consumption Comparison by Vehicle Class (Stacked)', fontsize=14, fontweight='bold')
plt.xlabel('Vehicle Class', fontsize=11)
plt.ylabel('Fuel Consumption (L/100 km)', fontsize=11)
plt.xticks(rotation=45, ha='right')
plt.legend(['City (L/100 km)', 'Highway (L/100 km)', 'Combined (L/100 km)'], title='Consumption Type')
plt.tight_layout()
plt.show()

plt.figure(figsize=(14, 7))
sns.barplot(
    data=df,
    x='VEHICLECLASS',
    y='CO2EMISSIONS',
    hue='FUELTYPE',
    errorbar=None,
    palette='Set1'
)
plt.title('CO2 Emissions Comparison by Vehicle Class and Fuel Type (Grouped)', fontsize=14, fontweight='bold')
plt.xlabel('Vehicle Class', fontsize=11)
plt.ylabel('Average CO2 Emissions (g/km)', fontsize=11)
plt.xticks(rotation=45, ha='right')
plt.legend(title='Fuel Type')
plt.tight_layout()
plt.show()
