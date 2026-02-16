import pandas as pd

def generate_mapped_output(raw_file, reference_file,
                           raw_column, lookup_column,
                           output_file="mapped_output.csv"):
    try:
        # Load files
        raw_df = pd.read_csv(raw_file)
        reference_df = pd.read_excel(reference_file)

        # Clean raw data
        raw_df = raw_df.dropna(subset=[raw_column])
        unique_values = raw_df[raw_column].astype(str).str.strip().unique()

        # Standardize reference column
        reference_df[lookup_column] = (
            reference_df[lookup_column]
            .astype(str)
            .str.strip()
        )

        # Filter matching rows
        mapped_df = reference_df[
            reference_df[lookup_column].isin(unique_values)
        ].drop_duplicates()

        # Export
        mapped_df.to_csv(output_file, index=False)

        print("Mapping completed successfully!")
        print(f"Total Matches Found: {len(mapped_df)}")

        # Return DataFrames for validation
        return raw_df, reference_df, mapped_df

    except Exception as e:
        print("Error occurred:", str(e))
        return None, None, None


# Capture returned values
if __name__ == "__main__":
    raw_df, reference_df, mapped_df = generate_mapped_output(
        raw_file="raw_data.csv",
        reference_file="reference_data.xlsx",
        raw_column="lookup_key",
        lookup_column="lookup_key"
    )