import warnings
warnings.filterwarnings("ignore", category=UserWarning)
import pandas as pd
import numpy as np


df = pd.read_csv('weatherHistory.csv')


#print(f"Total rows (timestamps): {df.shape[0]}")


month_order = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc = True)
df['Week'] = df['Formatted Date'].dt.to_period('W')
df['Month'] = df['Formatted Date'].dt.to_period('M')
df['Months'] = df['Formatted Date'].dt.month_name()
df['Months'] = pd.Categorical(df['Months'], categories=month_order, ordered=True)

is_humid = df['Humidity'] > 0.95
low_visibility = df['Visibility (km)'] < 10.0
is_cloudy = df['Summary'].str.contains('Cloudy|Overcast|Foggy|Rain', case=False, na=False)

df['True_Rain'] = is_humid & low_visibility & is_cloudy

weekly_rain = df.groupby('Week').agg({
    'Temperature (C)': 'mean',
    'True_Rain': 'sum'
}).reset_index()

weekly_rain.rename(columns={'True_Rain': 'Estimated_Rain_Hours'}, inplace=True)
#with pd.option_context('display.max_rows', None, 'display.max_columns', None):
    #print(weekly_rain)
print("================Rainiest Week================")
print(weekly_rain.loc[weekly_rain["Estimated_Rain_Hours"].idxmax()])
print("=============================================")

monthly_weather = df.groupby('Month')[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].mean().reset_index()
monthly_weather.columns = ["Month", "Avg_Temp", "Avg_Humidity", "Avg_Wind_Speed"]
monthly_max_weather = df.groupby('Month')[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].max().reset_index()
monthly_max_weather.columns = ["Month", "Max_Temp", "Max_Humidity", "Max_Wind_Speed"]
monthly_min_weather = df.groupby('Month')[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].min().reset_index()
monthly_min_weather.columns = ["Month", "Min_Temp", "Min_Humidity", "Min_Wind_Speed"]

temp_array = df['Temperature (C)'].to_numpy()
print("===Overall Records===")
print(f"Mean temp: {np.mean(temp_array):.2f}")
print(f"Max temp:  {np.max(temp_array):.2f}")
print(f"Min temp:  {np.min(temp_array):.2f}")
print("=====================")

monthly_array = df.groupby("Months")[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].mean().reset_index()
monthly_array.columns = ["Month", 'Avg_Temp', 'Avg_Humidity', 'Avg_Wind_Speed']

print("===================Monthly Averages===================")
print(monthly_array)
print("======================================================")

monthly_max = df.groupby("Months")[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].max().reset_index()
monthly_max.columns = ["Month", 'Max_Temp', 'Max_Humidity', 'Max_Wind_Speed']

print("===================Monthly Maximums===================")
print(monthly_max)
print("======================================================")

monthly_min = df.groupby("Months")[['Temperature (C)', 'Humidity', 'Wind Speed (km/h)']].min().reset_index()
monthly_min.columns = ["Month", 'Min_Temp', 'Min_Humidity', 'Min_Wind_Speed']

print("===================Monthly Minimums===================")
print(monthly_min)
print("======================================================")

#with pd.option_context('display.max_rows', None, 'display.max_columns', None):
    ##print(monthly_weather)
    #print(monthly_max_weather)
    #print(monthly_min_weather)



