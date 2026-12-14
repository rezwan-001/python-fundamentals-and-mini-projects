# A simple serial-number lookup that selects a data table.

print("Dataset Picker")

serial_no = int(input("Enter a serial number (1-500): "))

if 1 <= serial_no <= 100:
    table_number = 0
elif 101 <= serial_no <= 200:
    table_number = 1
elif 201 <= serial_no <= 300:
    table_number = 2
elif 301 <= serial_no <= 400:
    table_number = 3
elif 401 <= serial_no <= 500:
    table_number = 4
else:
    table_number = None

if table_number is not None:
    print(f"Serial number: {serial_no}")
    print(f"Refer to data table {table_number}.")
else:
    print("Serial number is outside the available range.")
