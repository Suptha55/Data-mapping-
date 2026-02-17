import pandas as pd
import logging

# -------------------------------------------------
# Logging Configuration (Console Only)
# -------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)


def generate_mapped_output(raw_file, reference_file,
                           raw_column, lookup_column,
                           output_file="mapped_output.csv"):
    try:
        # -----------------------------
        # Load files
        # -----------------------------
        raw_df = pd.read_csv(raw_file)
        reference_df = pd.read_excel(reference_file)

        logger.info(f"Raw file loaded with {len(raw_df)} rows")
        logger.info(f"Reference file loaded with {len(reference_df)} rows")

        # -----------------------------
        # Clean raw data
        # -----------------------------
        before_drop = len(raw_df)
        raw_df = raw_df.dropna(subset=[raw_column])
        removed_nulls = before_drop - len(raw_df)

        if removed_nulls > 0:
            logger.info(f"Removed {removed_nulls} rows with null lookup keys")

        # Check duplicates in raw data
        raw_duplicate_count = raw_df[raw_column].duplicated().sum()
        if raw_duplicate_count > 0:
            logger.warning(f"Found {raw_duplicate_count} duplicate key(s) in raw data")

        unique_values = raw_df[raw_column].astype(str).str.strip().unique()
        logger.info(f"Total unique lookup keys in raw data: {len(unique_values)}")

        # -----------------------------
        # Standardize reference column
        # -----------------------------
        reference_df[lookup_column] = (
            reference_df[lookup_column]
            .astype(str)
            .str.strip()
        )

        # -----------------------------
        # Filter matching rows
        # -----------------------------
        mapped_df = reference_df[
            reference_df[lookup_column].isin(unique_values)
        ]

        logger.info(f"Matching rows found in reference: {len(mapped_df)}")

        # -----------------------------
        # Remove duplicates in output
        # -----------------------------
        before_dedup = len(mapped_df)
        mapped_df = mapped_df.drop_duplicates()
        removed_duplicates = before_dedup - len(mapped_df)

        if removed_duplicates > 0:
            logger.warning(f"Removed {removed_duplicates} duplicate row(s) from output")

        # -----------------------------
        # Export output
        # -----------------------------
        mapped_df.to_csv(output_file, index=False)
        logger.info(f"Output file written to '{output_file}'")

        # ✅ RETURN VALUES UNCHANGED
        return raw_df, reference_df, mapped_df

    except Exception as e:
        logger.error(f"Error occurred: {str(e)}")
        return None, None, None


# -------------------------------------------------
# Prevent auto-execution during import (for testing)
# -------------------------------------------------
if __name__ == "__main__":
    generate_mapped_output(
        raw_file="raw_data.csv",
        reference_file="reference_data.xlsx",
        raw_column="lookup_key",
        lookup_column="lookup_key"
    )
