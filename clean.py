import argparse
import pandas as pd

def main():
    # Step 0: Parse command-line arguments
    parser = argparse.ArgumentParser(description="Clean respondent data from two CSV files.")
    parser.add_argument('input1', help='Path to respondent_contact.csv')
    parser.add_argument('input2', help='Path to respondent_other.csv')
    parser.add_argument('output', help='Path to the output cleaned CSV file')
    args = parser.parse_args()

    # Step 1: Load data
    contact_df = pd.read_csv(args.input1)
    other_df = pd.read_csv(args.input2)

    # Step 2: Merge on respondent_id (from contact) and id (from other)
    # Only keep respondents in both files (inner join)
    merged_df = pd.merge(
        contact_df,
        other_df,
        left_on='respondent_id',
        right_on='id',
        how='inner'
    )

    # Drop redundant 'id' column, keep 'respondent_id'
    merged_df = merged_df.drop(columns=['id'])

    # Step 3: Drop rows with any missing values
    merged_df = merged_df.dropna()

    # Step 4: Drop rows where job contains 'insurance' or 'Insurance'
    # Use case-insensitive matching via regex
    insurance_mask = merged_df['job'].str.contains(r'insurance', case=False, na=False)
    cleaned_df = merged_df[~insurance_mask]

    # Step 5: Save to output path
    cleaned_df.to_csv(args.output, index=False)

    # Optional: print summary
    print(f"Cleaned data saved to {args.output}")
    print(f"Final shape: {cleaned_df.shape}")

if __name__ == "__main__":
    main()