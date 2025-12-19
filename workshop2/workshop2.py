import pandas as pd

# Load the dataset
df = pd.read_csv('test.csv')

# Handling NaNs in isoform DPI columns for calculation (assuming NaN means 0 contribution or non-existent isoform)
isoform_dpi_cols = ['pos_iso_1_dpi', 'pos_iso_2_dpi', 'neg_iso_1_dpi', 'neg_iso_2_dpi']
df[isoform_dpi_cols] = df[isoform_dpi_cols].fillna(0)

# Calculate the sum of absolute values of the dominant isoforms' DPIs
# Formula from PDF Source 91: sum(|dominant isoform DPI values|)
sum_dominant_abs_dpi = (
    df['pos_iso_1_dpi'].abs() +
    df['pos_iso_2_dpi'].abs() +
    df['neg_iso_1_dpi'].abs() +
    df['neg_iso_2_dpi'].abs()
)

# Calculate Dpi_3
# Formula from PDF Source 91: Dpi_3 = (2 * dpi) - sum(|dominant isoform DPI values|)
df['Dpi_3'] = (2 * df['dpi']) - sum_dominant_abs_dpi

#Filtering
filtered_df = df[df['Dpi_3'] >= 10].copy()

# Select specific columns as per Source 94 in PDF
output_df = filtered_df[['gid', 'p_val', 'Dpi_3', 'gname']].copy()

# Sort by Dpi_3 descending to highlight significant alternative splicing switches
output_df = output_df.sort_values(by='Dpi_3', ascending=False)

# Save the output to 'third_iso.csv' as requested in Source 93
output_filename = 'third_iso.csv'
output_df.to_csv(output_filename, index=False)

# Display the first few rows to verify
print(output_df)
print(f"\nFile '{output_filename}' created successfully.")