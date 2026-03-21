import pandas as pd


def load_csv(file_path):
    """Load a CSV file into a pandas DataFrame."""
    try:
        data = pd.read_csv(file_path)
        print(f"Loaded data from {file_path}")
        return data
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: The file {file_path} is empty.")
        return None


def handle_missing_values(df):
    """Handle missing values in the DataFrame: drop or fill them."""
    # Example: filling missing values with the mean for numerical columns
    for column in df.select_dtypes(include=["float64", "int64"]).columns:
        df[column].fillna(df[column].mean(), inplace=True)
    print("Handled missing values.")
    return df


def validate_data(df):
    """Validate the DataFrame for expected data types and ranges."""
    # Add your validation logic here (this is just a placeholder)
    if df.isnull().values.any():
        print("Data validation failed: Missing values found.")
        return False
    print("Data validation passed.")
    return True


def aggregate_data(df, group_by_columns):
    """Aggregate the data by specified columns and calculate sum."""
    aggregated_df = df.groupby(group_by_columns).sum().reset_index()
    print(f"Aggregated data by columns: {group_by_columns}")
    return aggregated_df


# Example usage:
# df = load_csv('your_file.csv')
# df = handle_missing_values(df)
# if validate_data(df):
#     aggregated_data = aggregate_data(df, ['column_to_group_by'])
