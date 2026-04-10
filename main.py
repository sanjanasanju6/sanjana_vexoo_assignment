from ingestion import sliding_window
from pyramid import build_pyramid
from retrieval import retrieve

# Load text
with open("sample.txt", "r") as f:
    text = f.read()

# Process
chunks = sliding_window(text)
pyramid = build_pyramid(chunks)

# Query
query = input("Enter your query: ")
result = retrieve(query, pyramid)

print("Best Match:", result)