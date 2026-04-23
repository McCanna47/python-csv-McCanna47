import pandas as pd

# Part 2: Reading and Writing CSV Files using pandas module

# Task 1: Reading Data from a CSV File using pandas
def read_data(file_path):
  # try-except block to handle exceptions
  try:
    # read the file using pandas
    df = pd.read_csv(file_path)
    # return the dataframe
    return df
  # handle FileNotFoundError
  except FileNotFoundError:
    print("File not found.")
  # handle pd.errors.ParserError
  except pd.errors.ParserError as e:
    print(f"Parser error: {e}")
  # if there is an error return None
  return None

# Task 2: Writing Data to a CSV File
def write_data(data, file_path, headers):
  # try-except block to handle exceptions
  try:
    # create a dataframe using the data and headers
    df = pd.DataFrame(data, columns=headers)
    # write the dataframe to a csv file
    df.to_csv(file_path, index=False)
    print(f"Data successfully written to {file_path}")
  # handle pd.errors.EmptyDataError
  except pd.errors.EmptyDataError as e:
    print(f"Empty data error: {e}")

# Task 3: Data Cleaning and Transformation
def clean_and_transform_data(file_path):
  # try-except block to handle exceptions
  try:
    # read the file using pandas
    df = pd.read_csv(file_path)
    # Strip leading/trailing spaces from Product and Customer columns
    df['Product'] = df['Product'].str.strip()
    df['Customer'] = df['Customer'].str.strip()
    # Convert Date to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    # Ensure Sales is float (though it should be already if numeric)
    df['Sales'] = df['Sales'].astype(float)
    # return the dataframe
    return df
  # handle FileNotFoundError
  except FileNotFoundError:
    print("File not found.")
  # handle pd.errors.ParserError
  except pd.errors.ParserError as e:
    print(f"Parser error: {e}")
  # if there is an error return None
  return None

# Task 4: Data Aggregation and Analysis using pandas
def data_aggregation_and_analysis(data): # data is a dataframe already
  try:
    # Calculate total sales using pandas
    total_sales = data['Sales'].sum()
    # Calculate average sales using pandas
    average_sales = data['Sales'].mean()
    # Find the row with the maximum sales using pandas
    max_sale = data.loc[data['Sales'].idxmax()]
    # Find the row with the minimum sales using pandas
    min_sale = data.loc[data['Sales'].idxmin()]
    return total_sales, average_sales, max_sale, min_sale
  except KeyError as e:
    print(f"Key error: {e}")
  except Exception as e:
    print(f"Unexpected error: {e}")
  # Calculate total sales using pandas
  total_sales = None
  # Calculate average sales using pandas
  average_sales = None
  # Find the row with the maximum sales using pandas
  max_sale = None
  # Find the row with the minimum sales using pandas
  min_sale = None
  return total_sales, average_sales, max_sale, min_sale

# Task 5: Data Filtering
def filter_and_select_data(file_path, category, threshold):
  # try-except block to handle exceptions
  try:
    # read the file using pandas
    df = pd.read_csv(file_path)
    # Filter: Category == category and Quantity < threshold
    filtered_df = df[(df['Category'] == category) & (df['Quantity'] < threshold)]
    # Select only Product, Category, Quantity columns
    result_df = filtered_df[['Product', 'Category', 'Quantity']].copy()
    # Reset index to match test expectations
    result_df.reset_index(drop=True, inplace=True)
  except FileNotFoundError:
    print("File not found.")
  except pd.errors.ParserError as e:
    print(f"Parser error: {e}")
  # if there is an error return None
  return result_df
