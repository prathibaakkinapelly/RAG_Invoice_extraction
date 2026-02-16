from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from transformers import pipeline

# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS index
vector_db = FAISS.load_local(
    "invoice_index",
    embedding_model,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(search_kwargs={"k": 3})

# Load local LLM
llm = pipeline("text-generation", model="microsoft/phi-2")

query = "What is the total invoice amount?"

# 🔥 Updated line
docs = retriever.invoke(query)

context = "\n".join([doc.page_content for doc in docs])

prompt = f"""
Answer using only this invoice context:

{context}

Question: {query}
Answer:
"""

response = llm(
    prompt,
    max_new_tokens=80,
    do_sample=True,
    temperature=0.3
)


generated_text = response[0]["generated_text"]
answer = generated_text.split("Answer:")[-1].strip()
print("\nFinal Answer:\n", answer)

