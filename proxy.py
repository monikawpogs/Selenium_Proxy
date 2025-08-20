import csv

# Path to your proxies CSV file
proxy_csv_path = 'proxy.csv'

# List to store proxies
proxies = []

# Open and read the CSV file for proxies
with open(proxy_csv_path, mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        # Each line should contain a proxy string in the format url:port:user:password
        if row:  # Ensure the line is not empty
            proxies.append(row[0].strip())  # Add the whole line as a proxy string

# Print proxies to verify
print("Proxies:", proxies)