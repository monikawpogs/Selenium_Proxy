
import csv

# Path to your CSV file
csv_file_path = 'phone.csv'

# List to store phone numbers
phone_numbers = []

# Open and read the CSV file
with open(csv_file_path, mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        # Find the non-empty cell that contains the phone number and add it to the list
        for cell in row:
            if cell.strip().isdigit():  # Check if the cell contains a number
                phone_numbers.append(cell.strip())

# Print phone numbers
print(phone_numbers)