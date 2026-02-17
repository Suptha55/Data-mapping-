import unittest
import pandas as pd
import os
import logging

logging.disable(logging.CRITICAL)

from data_mapping import generate_mapped_output



class TestDataMapping(unittest.TestCase):

    def setUp(self):
        # Create sample raw CSV
        self.raw_file = "test_raw.csv"
        raw_data = pd.DataFrame({
            "lookup_key": [1, 2, 3, 3, 4],  # duplicate 3
            "value": ["A", "B", "C", "C", "D"]
        })
        raw_data.to_csv(self.raw_file, index=False)

        # Create sample reference Excel
        self.reference_file = "test_reference.xlsx"
        reference_data = pd.DataFrame({
            "lookup_key": [2, 3, 5],
            "name": ["John", "Jane", "Mike"],
            "department": ["HR", "IT", "Finance"]
        })
        reference_data.to_excel(self.reference_file, index=False)

        self.output_file = "test_output.csv"

    def tearDown(self):
        # Clean up test files
        for file in [self.raw_file, self.reference_file, self.output_file]:
            if os.path.exists(file):
                os.remove(file)

    #  Only matching rows should be fetched
    def test_only_matching_rows_are_fetched(self):
        _, _, mapped_df = generate_mapped_output(
            raw_file=self.raw_file,
            reference_file=self.reference_file,
            raw_column="lookup_key",
            lookup_column="lookup_key",
            output_file=self.output_file
        )

        expected_keys = {"2", "3"}  # string because function converts to str
        self.assertEqual(set(mapped_df["lookup_key"]), expected_keys)

    # Output should contain all reference columns
    def test_output_contains_all_reference_columns(self):
        _, reference_df, mapped_df = generate_mapped_output(
            raw_file=self.raw_file,
            reference_file=self.reference_file,
            raw_column="lookup_key",
            lookup_column="lookup_key",
            output_file=self.output_file
        )

        for column in reference_df.columns:
            self.assertIn(column, mapped_df.columns)

    # Row count should equal number of unique matches
    def test_row_count_matches_unique_matches(self):
        _, _, mapped_df = generate_mapped_output(
            raw_file=self.raw_file,
            reference_file=self.reference_file,
            raw_column="lookup_key",
            lookup_column="lookup_key",
            output_file=self.output_file
        )

        self.assertEqual(len(mapped_df), 2)

    # Ensure no duplicates in output
    def test_no_duplicates_in_output(self):
        _, _, mapped_df = generate_mapped_output(
            raw_file=self.raw_file,
            reference_file=self.reference_file,
            raw_column="lookup_key",
            lookup_column="lookup_key",
            output_file=self.output_file
        )

        duplicate_count = mapped_df.duplicated().sum()
        self.assertEqual(duplicate_count, 0)


if __name__ == "__main__":
    unittest.main()