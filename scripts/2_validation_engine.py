import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows

def run_validation_engine():
    print("Running Market Data Validation & Anomaly Detection...")
    df = pd.read_csv('data/processed/harmonized_global_data.csv')
    
    # Sort for sequential month comparison
    df = df.sort_values(by=['Hub', 'Global_SKU_Name', 'Date'])
    
    # Calculate Month-over-Month (MoM) Volume & Revenue Shift
    df['Prev_Month_Revenue'] = df.groupby(['Hub', 'Global_SKU_Name'])['Revenue_USD'].shift(1)
    df['MoM_Revenue_Variance_Pct'] = ((df['Revenue_USD'] - df['Prev_Month_Revenue']) / df['Prev_Month_Revenue']) * 100
    
    # Define Anomaly Threshold (e.g., Variance > 15% or < -15%)
    df['Discrepancy_Flag'] = df['MoM_Revenue_Variance_Pct'].apply(
        lambda x: 'CRITICAL INVESTIGATION REQUIRED' if (x < -15 or x > 15) else 'Normal'
    )
    
    # Filter only anomalies for the report
    anomalies = df[df['Discrepancy_Flag'] == 'CRITICAL INVESTIGATION REQUIRED'].copy()
    
    # Assign automated Root Cause Hypothesis to assist analysts
    def assign_hypothesis(row):
        if row['MoM_Revenue_Variance_Pct'] < -20:
            return "Potential Supply Chain Stockout or Vendor Missing Data"
        elif row['MoM_Revenue_Variance_Pct'] > 20:
            return "Promotional Spike or Data Duplication Error"
        return "Check FX Rate Fluctuations"
        
    anomalies['Root_Cause_Hypothesis'] = anomalies.apply(assign_hypothesis, axis=1)
    
    # --- EXCEL EXPORT WITH FORMATTING (Demonstrating Excel Mastery) ---
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Discrepancy Investigation"
    
    # Write DataFrame to Excel
    for r in dataframe_to_rows(anomalies, index=False, header=True):
        ws.append(r)
        
    # Style Header Row
    header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")
        
    # Highlight Critical Flags in Red
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    red_font = Font(color="9C0006", bold=True)
    
    flag_col_idx = anomalies.columns.get_loc('Discrepancy_Flag') + 1
    for row in range(2, ws.max_row + 1):
        cell = ws.cell(row=row, column=flag_col_idx)
        if cell.value == 'CRITICAL INVESTIGATION REQUIRED':
            cell.fill = red_fill
            cell.font = red_font
            
    # Auto-adjust column widths
    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = openpyxl.utils.get_column_letter(col[0].column)
        ws.column_dimensions[col_letter].width = max(max_len + 3, 12)
        
    wb.save('data/processed/discrepancy_alert_report.xlsx')
    print("Validation Complete! Alert Report saved to data/processed/discrepancy_alert_report.xlsx")

if __name__ == '__main__':
    run_validation_engine()