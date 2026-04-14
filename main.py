from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

# Load text
with open("data.txt") as f:
    data = f.read()

# Split text
splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=10)
texts = splitter.split_text(data)

# Create embeddings
embeddings = HuggingFaceEmbeddings()

# Store in vector DB
db = FAISS.from_texts(texts, embeddings)

# Query
query = "What is AI?"
docs = db.similarity_search(query)

# Output
print("Answer:", docs[0].page_content)
