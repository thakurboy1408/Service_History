import qrcode
import csv
import os

CSV_FILE = "service_history.csv"


# Add service record to CSV
def add_service(date, service_type, cost):
    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Create header if file doesn't exist
        if not file_exists:
            writer.writerow(["Date", "Service Type", "Cost"])

        writer.writerow([date, service_type, cost])

    print("Service record saved successfully.")


# Get latest service record
def get_latest_service():
    if not os.path.exists(CSV_FILE):
        return None

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = list(csv.DictReader(file))

        if not reader:
            return None

        return reader[-1]


# Generate QR code
def generate_qr():
    latest = get_latest_service()

    if latest is None:
        print("No service records found.")
        return

    summary = (
        f"Latest Service\n"
        f"Date: {latest['Date']}\n"
        f"Type: {latest['Service Type']}\n"
        f"Cost: ₹{latest['Cost']}"
    )

    qr = qrcode.make(summary)

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "latest_service_qr.png"
    )

    qr.save(file_path)

    print("\nQR Code generated successfully as 'latest_service_qr.png'")
    print("\nEncoded Summary:")
    print(summary)


# Main Menu
while True:
    print("\n===== Service History QR System =====")
    print("1. Add Service Record")
    print("2. Generate Latest Service QR")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter Service Date (YYYY-MM-DD): ").strip()
        service_type = input("Enter Service Type: ").strip()

        try:
            cost = float(input("Enter Service Cost: "))

            if cost <= 0:
                print("Cost must be greater than 0.")
                continue

            add_service(date, service_type, cost)

        except ValueError:
            print("Invalid cost entered.")

    elif choice == "2":
        generate_qr()

    elif choice == "3":
        print("Exiting application...")
        break

    else:
        print("Invalid choice. Please try again.")