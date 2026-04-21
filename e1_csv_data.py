import csv
from datetime import datetime

# Part 1: Reading and Writing CSV Files using csv module

# Task 1: Reading Data from a CSV File
def read_data(file_path):
  # try-except block to handle exceptions
  try:
    print(f"Reading data from {file_path}...")
    data = []
    with open(file_path, 'r') as file:
      reader = csv.reader(file)
      for row in reader:
        data.append(row)
    return data
  except FileNotFoundError:
    print("File not found.")
  except csv.Error as e:
    print(f"CSV error: {e}")
  # if there is an error return None
  return None
# Task 2: Writing Data to a CSV File
def write_data(data, file_path, headers):
  # try-except block to handle exceptions
  try:
    # open the file in write mode
    with open(file_path, 'w', newline='') as file:
      # create a csv writer object (not the DictWriter object)
      writer = csv.writer(file)
      # write the headers
      writer.writerow(headers)
      # write the data rows
      writer.writerows(data)
    print(f"Data successfully written to {file_path}")
  except csv.Error as e:
    print(f"CSV error: {e}")
  # if there is an error return None
  return None

# Task 3: Data Cleaning and Transformation
def clean_and_transform_data(file_path):
  # try-except block to handle exceptions
  try:
    # open the file in read mode
    with open(file_path, 'r') as file:
      # create a csv dictionary reader object
      reader = csv.DictReader(file)
      cleaned_data = []
      # iterate over each row in the csv reader object
      for row in reader:
        # Remove leading and trailing spaces from 'Product' and 'Customer' columns
        row['Product'] = row['Product'].strip()
        row['Customer'] = row['Customer'].strip()
        # Remove leading and trailing spaces from 'Sales' column and convert to float
        row['Sales'] = float(row['Sales'].strip())
        # Transform 'Date' column to datetime object
        row['Date'] = str(datetime.strptime(row['Date'], '%Y-%m-%d'))
        # add the row to the cleaned_data list
        cleaned_data.append(row)
      return cleaned_data
  except FileNotFoundError:
    print("File not found.")
  except csv.Error as e:
    print(f"CSV error: {e}")
  # if there is an error return None
  return None

# Task 4: Data Aggregation and Analysis
def data_aggregation_and_analysis(data):
  # Calculate total sales
  try:
    total_sales = sum(float(row['Sales']) for row in data)
    # Calculate average sales
    average_sales = total_sales / len(data) if data else 0
    # Find the row with the maximum sales
    max_sale = max(data, key=lambda x: float(x['Sales']))
    # Find the row with the minimum sales
    min_sale = min(data, key=lambda x: float(x['Sales']))
  except (ValueError, TypeError) as e:
    print(f"Error calculating sales: {e}")
    total_sales = None
    # Calculate average sales
    average_sales = None
    # Find the row with the maximum sales
    max_sale = None
    # Find the row with the minimum sales
    min_sale = None
  return total_sales, average_sales, max_sale, min_sale

# Task 5: Data Filtering
def filter_and_select_data(file_path, category, min_quantity):
  # try-except block to handle exceptions
  try:
    # open the file in read mode
    with open(file_path, 'r') as file:
      # create a csv dictionary reader object
      reader = csv.DictReader(file)
      # filter the data rows where the 'Category' column matches the category argument and the 'Quantity' column is less than the min_quantity argument
      filtered_data = [row for row in reader if row['Category'] == category and float(row['Quantity']) < min_quantity]
    return filtered_data
  except FileNotFoundError:
    print("File not found.")
  except csv.Error as e:
    print(f"CSV error: {e}")
  # if there is an error return None
  return None
