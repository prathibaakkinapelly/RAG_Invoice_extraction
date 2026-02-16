from langchain_community.document_loaders import PyPDFLoader
from transformers import pipeline

# Load PDF
loader = PyPDFLoader("invoice.pdf")
documents = loader.load()

full_text = "\n".join([doc.page_content for doc in documents])

# Load local LLM
llm = pipeline("text-generation", model="microsoft/phi-2")

prompt = f"""
Extract the following fields from the invoice text.

Return ONLY valid JSON.

Fields:
- vendor_name
- invoice_number
- invoice_date
- bill_to_name
- subtotal
- sales_tax
- shipping_and_handling
- total_due

Invoice Text:
{full_text}

JSON:
"""

response = llm(prompt, max_new_tokens=250, temperature=0.2)

print(response[0]["generated_text"])
