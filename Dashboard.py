
import warnings
warnings.filterwarnings("ignore", category=Warning)
import pandas as pd
import numpy as np

df = pd.read_csv("global_power_plant_database.csv")
df = df.drop(columns = "other_fuel3")

top_10_countries = df["country_long"].value_counts().head(10).reset_index()

top_10_countries = top_10_countries.rename(columns={"country_long": "Country", "count": "Number of Power Stations" })
print("=================Number of Power Stations in each country=================")
print(top_10_countries)
print("==========================================================================")
top_10_fuel = df["primary_fuel"].value_counts().head(10).reset_index()#
top_10_fuel = top_10_fuel.rename(columns={"primary_fuel": "Primary Fuel", "count": "Number of Power Stations" })
print("==============Number of Power Stations for each type of Power=============")
print(top_10_fuel)
print("==========================================================================")


known_gen_2017 = df["generation_gwh_2017"].to_numpy()
est_gen_2017 = df["estimated_generation_gwh_2017"].to_numpy()
final_gen_2017 = known_gen_2017.copy()
fallback_mask = np.isnan(known_gen_2017) & ~np.isnan(est_gen_2017)
final_gen_2017[fallback_mask] = est_gen_2017[fallback_mask]
df["clean_gen_2017"] = final_gen_2017

"""
total_plants = len(final_gen_2017)
missing_data_count = np.sum(np.isnan(final_gen_2017))
missing_percentage = (missing_data_count / total_plants) * 100
print(total_plants)
print(missing_data_count)
print(missing_percentage)
"""

potential_gwh = (df['capacity_mw'] * 24 * 365) / 1000

df["cap_factor_2017"] = (df['clean_gen_2017'] / potential_gwh ) * 100
fuel_cf_means = df.groupby('primary_fuel')['cap_factor_2017'].transform('mean') / 100
cap_est_2017 = potential_gwh * fuel_cf_means
df['est_gen_2017'] = df['clean_gen_2017'].fillna(cap_est_2017)



total_energy_2017 = df["est_gen_2017"].sum()
fuel_total = df.groupby(["primary_fuel"])["est_gen_2017"].sum().reset_index()
fuel_total["est_gen_2017"] = fuel_total["est_gen_2017"] / total_energy_2017 * 100
fuel_total = fuel_total.sort_values(by="est_gen_2017", ascending = False)
fuel_total = fuel_total.rename(columns = {"primary_fuel":"Primary Fuel", "est_gen_2017":"% of Total Generation in 2017"})
print("===============Percentage of Total Generation from each Fuel==============")
print(fuel_total)
print("==========================================================================")

country_totals = df.groupby('country_long')['est_gen_2017'].transform('sum')
df['fuel_share_in_country'] = (df['est_gen_2017'] / country_totals) * 100
final_shares = df.groupby(['country_long', 'primary_fuel'])['fuel_share_in_country'].sum().reset_index()
"""
solar_dominant = final_shares[final_shares['primary_fuel'] == 'Solar'].sort_values(by='fuel_share_in_country', ascending=False).head(10)
solar_dominant = solar_dominant.drop(columns='primary_fuel')


solar_dominant = solar_dominant.rename(columns={'country_long': 'Country','fuel_share_in_country': 'Solar Share (%)'})

solar_dominant['Solar Share (%)'] = solar_dominant['Solar Share (%)'].round(1)

solar_dominant = solar_dominant.reset_index(drop=True)
solar_dominant.index = solar_dominant.index + 1
print(solar_dominant)

coal_dominant = final_shares[final_shares['primary_fuel'] == 'Coal'].sort_values(by='fuel_share_in_country', ascending=False).head(10)
coal_dominant = coal_dominant.drop(columns='primary_fuel')
coal_dominant = coal_dominant.rename(columns={'country_long': 'Country','fuel_share_in_country': 'Coal Share (%)'})
coal_dominant['Coal Share (%)'] = coal_dominant['Coal Share (%)'].round(1)
coal_dominant = coal_dominant.reset_index(drop=True)
coal_dominant.index = coal_dominant.index + 1
print(coal_dominant)
print(pd.unique(final_shares["primary_fuel"]))
"""

fuel_types = [
    'Coal','Solar','Gas', 'Hydro', 'Other', 'Oil', 'Wind', 'Nuclear',
    'Biomass', 'Waste', 'Wave and Tidal', 'Petcoke',
    'Geothermal',
]

fuel_tables = {}
print("==========================================================================")
for fuel in fuel_types:

    df_temp = final_shares[final_shares['primary_fuel'] == fuel].sort_values(by='fuel_share_in_country',
                                                                             ascending=False).head(10)


    df_temp = df_temp.drop(columns='primary_fuel')


    df_temp = df_temp.rename(columns={
        'country_long': 'Country',
        'fuel_share_in_country': f'{fuel} Share (%)'
    })


    df_temp[f'{fuel} Share (%)'] = df_temp[f'{fuel} Share (%)'].round(1)


    df_temp = df_temp.reset_index(drop=True)
    df_temp.index = df_temp.index + 1


    fuel_tables[fuel] = df_temp

for fuel, table in fuel_tables.items():
    print(f"\n--- Top 10 {fuel} Dominant Countries ---")
    print(table)

print("==========================================================================")