from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="microsoft/phi-2"
)

response = pipe(
    "Explain RAG in one line:",
    max_new_tokens=50
)

print(response[0]["generated_text"])
