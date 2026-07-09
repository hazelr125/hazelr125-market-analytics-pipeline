import pandas as pd
import numpy as np

def harmonize_market_data():
    print("Starting Market Data Harmonization...")
    
    # 1. Load Raw Data & Master Lookup
    apac_df = pd.read_csv('data/raw/nielsen_apac_q1.csv')
    latam_df = pd.read_csv('data/raw/kantar_latam_q1.csv')
    master_sku = pd.read_csv('data/master/master_sku_mapping.csv')
    
    # 2. Standardize Schema (Column Renaming)
    apac_df = apac_df.rename(columns={
        'date': 'Date', 'region': 'Division', 'hub': 'Hub',
        'item_code': 'Vendor_SKU_Code', 'sales_local': 'Revenue_Local',
        'volume_units': 'Volume_Units', 'vendor_name': 'Data_Source',
        'currency': 'Currency'
    })
    apac_df['Currency'] = 'AUD'
    
    latam_df = latam_df.rename(columns={
        'Period': 'Date', 'Country_Cluster': 'Hub',
        'SKU_ID': 'Vendor_SKU_Code', 'Units_Sold': 'Volume_Units',
        'Source': 'Data_Source'
    })
    latam_df['Currency'] = 'BRL'
    
    # 3. Combine Datasets
    combined_df = pd.concat([apac_df, latam_df], ignore_index=True)
    
    # 4. Standardize Date Formats to YYYY-MM-DD
    combined_df['Date'] = pd.to_datetime(combined_df['Date'], format='mixed').dt.strftime('%Y-%m-%d')
    
    # 5. Master Data Mapping (Merge with Global SKU Master)
    harmonized_df = pd.merge(combined_df, master_sku, on='Vendor_SKU_Code', how='left')
    
    # 6. Currency Conversion to USD (Simulated FX Rates)
    fx_rates = {'AUD': 0.65, 'BRL': 0.20, 'USD': 1.00}
    harmonized_df['FX_Rate'] = harmonized_df['Currency'].map(fx_rates)
    harmonized_df['Revenue_USD'] = harmonized_df['Revenue_Local'] * harmonized_df['FX_Rate']
    
    # 7. Calculate Market Share per Hub per Month
    # Formula: Market Share = (Brand Revenue / Total Hub Revenue in Month) * 100
    hub_monthly_total = harmonized_df.groupby(['Date', 'Hub'])['Revenue_USD'].transform('sum')
    harmonized_df['Market_Share_Pct'] = (harmonized_df['Revenue_USD'] / hub_monthly_total) * 100
    
    # Select clean output columns
    final_columns = [
        'Date', 'Division', 'Hub', 'Global_Brand', 'Category', 
        'Global_SKU_Name', 'Volume_Units', 'Revenue_USD', 
        'Market_Share_Pct', 'Data_Source'
    ]
    clean_data = harmonized_df[final_columns].sort_values(by=['Date', 'Division', 'Hub'])
    
    # Save to processed folder
    clean_data.to_csv('data/processed/harmonized_global_data.csv', index=False)
    print("Harmonization Complete! Output saved to data/processed/harmonized_global_data.csv")

if __name__ == '__main__':
    harmonize_market_data()