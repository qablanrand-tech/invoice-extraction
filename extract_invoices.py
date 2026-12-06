import json

invoice1 = """Fourth Coffee
Invoice Number: INV-1001
Date: 2024-08-15
Subtotal: $6.48
Tax: $0.49
Total: $6.97"""

invoice2 = """Blue Sky Supplies
Invoice Number: A-2045
Date: 2024-12-09
Item: Printer paper
Total: $1250.00"""

invoice3 = """City Garage
Invoice Number: 7783
Date: 2025-03-03
Labor: $60.00
Total: $89.99"""

invoices = [invoice1, invoice2, invoice3]

results = []

for invoice in invoices:
    number = ""
    date = ""
    total = ""

    for line in invoice.split("\n"):
        if "Invoice Number" in line:
            number = line.replace("Invoice Number:", "").strip()
        if "Date" in line:
            date = line.replace("Date:", "").strip()
        if "Total" in line:
            total = line.replace("Total:", "").strip()

    results.append({"invoice_number": number, "date": date, "total": total})

file = open("output.json", "w")
json.dump(results, file, indent=4)
file.close()

for r in results:
    print(r)