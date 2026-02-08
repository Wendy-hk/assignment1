import argparse
import pandas as pd

def main():
    parser = argparse.ArgumentParser(description="Clean respondent data from two CSV files.")
    parser.add_argument('input1', help='Path to respondent_contact.csv')
    parser.add_argument('input2', help='Path to respondent_other.csv')
    parser.add_argument('output', help='Path to the output cleaned CSV file')
    args = parser.parse_args()

    contact_df = pd.read_csv(args.input1)
    other_df = pd.read_csv(args.input2)

    merged_df = pd.merge(
        contact_df,
        other_df,
        left_on='respondent_id',
        right_on='id',
        how='inner'
    )

    merged_df = merged_df.drop(columns=['id'])

    merged_df = merged_df.dropna()

    insurance_mask = merged_df['job'].str.contains(r'insurance', case=False, na=False)
    cleaned_df = merged_df[~insurance_mask]

    cleaned_df.to_csv(args.output, index=False)

    # Optional: print summary
    print(f"Final shape: {cleaned_df.shape}")

if __name__ == "__main__":
    main()
