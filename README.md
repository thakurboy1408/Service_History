# Service History QR System

## Overview

Service History QR System is a Python-based application that helps maintain vehicle service records 
and generate a QR code containing the latest service information. 
The system stores service records in a CSV file and automatically creates a QR code for the most recent service entry, 
making it easy to access and share vehicle maintenance details.

## Problem Statement

Vehicle service records are often maintained manually, making it difficult to quickly access 
the latest maintenance information. Service centers and vehicle owners need a simple system to 
store service history and generate a quick reference that can be accessed digitally. 
This project addresses that need by storing service records and generating a QR code containing the latest service summary.

## Project Objective

The objective of this project is to:

- Store vehicle service records
- Maintain service history in a CSV file
- Retrieve the latest service record
- Generate a QR code containing service details
- Provide a simple menu-driven interface
- Improve accessibility of vehicle maintenance information

## Features

- Add vehicle service records
- Store records in CSV format
- Automatic CSV file creation
- Generate QR code for the latest service
- Display latest service summary
- Input validation for service cost
- Menu-driven user interface
- Automatic QR image generation

## Technologies Used

- Python
- CSV File Handling
- QR Code Generation (qrcode library)
- File Management
- Functions and Modular Programming

## Project Structure

```text
Service_History_QR/
│
├── service_history_qr.py
├── service_history.csv
├── latest_service_qr.png
└── README.md
```

## How to Run

### Step 1: Install Required Library

```bash
pip install qrcode[pil]
```

### Step 2: Navigate to the Project Directory

```bash
cd Service_History_QR
```

### Step 3: Run the Application

```bash
python service_history_qr.py
```

## Menu Options

```text
===== Service History QR System =====

1. Add Service Record
2. Generate Latest Service QR
3. Exit
```

## Example Workflow

### Add Service Record

```text
Enter Service Date (YYYY-MM-DD): 2026-04-20
Enter Service Type: Oil Change
Enter Service Cost: 2500
```

### Generate QR Code

```text
QR Code generated successfully as 'latest_service_qr.png'
```

### Sample Service History CSV

```csv
Date,Service Type,Cost
2026-04-10,Oil Change,2500
2026-04-15,Brake Service,4000
2026-04-20,Full Inspection,3000
```

## Output

The application generates:

```text
latest_service_qr.png
```

The QR code contains:

```text
Latest Service
Date: 2026-04-20
Type: Full Inspection
Cost: ₹3000
```

## Future Enhancements

- Update existing service records
- Delete service records
- Search service history
- Multiple vehicle support
- Vehicle registration tracking
- Service due reminders
- Database integration (MySQL/SQLite)
- Web-based interface

## Learning Outcomes

This project helped me gain practical experience in:

- Python Programming
- CSV File Handling
- QR Code Generation
- File Operations
- Data Management
- User Input Validation
- Menu-Driven Applications

## Author

**Ankit Thakur**