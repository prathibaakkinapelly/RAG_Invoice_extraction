import re
from langchain_community.document_loaders import PyPDFLoader

# Load PDF
loader = PyPDFLoader("invoice.pdf")
documents = loader.load()
text = "\n".join([doc.page_content for doc in documents])

# Extract fields using regex
invoice_number = re.search(r"INVOICE # (\S+)", text)
invoice_date = re.search(r"DATE:\s*([\d\.]+)", text)
subtotal = re.search(r"SUBTOTAL\s+([\d\.]+)", text)
sales_tax = re.search(r"SALES TAX\s+([\d\.]+)", text)
shipping = re.search(r"SHIPPING & HANDLING\s+([\d\.]+)", text)
total_due = re.search(r"TOTAL DUE\s+([\d\.]+)", text)
vendor_name = re.search(r"^(\w+)", text)

data = {
    "vendor_name": vendor_name.group(1) if vendor_name else None,
    "invoice_number": invoice_number.group(1) if invoice_number else None,
    "invoice_date": invoice_date.group(1) if invoice_date else None,
    "subtotal": float(subtotal.group(1)) if subtotal else None,
    "sales_tax": float(sales_tax.group(1)) if sales_tax else None,
    "shipping_and_handling": float(shipping.group(1)) if shipping else None,
    "total_due": float(total_due.group(1)) if total_due else None,
}

print("\nExtracted Invoice Data:\n")
print(data)
