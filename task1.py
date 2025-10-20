import pandas as pd

# Load dataset (change filename as needed)
file_path = "marketing_campaign.xlsx"
df = pd.read_excel(file_path)

# Show original column names
print("Original Columns:\n", df.columns)

# Automatically detect possible date columns by name
date_columns = [col for col in df.columns if 'date' in col.lower()]
print("\nDetected Date Columns:", date_columns)

# Convert each detected date column to datetime
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors='coerce', infer_datetime_format=True)
    # Optional: fill missing/invalid dates with NaT or drop them
    # df[col].fillna(pd.NaT, inplace=True)

# Example: if your dataset has specific known date columns, uncomment below
# df['Dt_Customer'] = pd.to_datetime(df['Dt_Customer'], errors='coerce', dayfirst=True)

# Verify conversion
print("\nDate columns after conversion:")
print(df[date_columns].dtypes)

# Save cleaned dataset
output_path = "cleaned_" + file_path
df.to_excel(output_path, index=False)
print(f"\nCleaned file saved as: {output_path}")
