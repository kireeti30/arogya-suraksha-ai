import os
from dotenv import load_dotenv
from pinecone import Pinecone
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq

load_dotenv()

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index(os.getenv("INDEX_NAME"))

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

def retrieve(query, top_k=3):
    query_embedding = embeddings.embed_query(query)
    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )
    contexts = []
    for match in results["matches"]:
        contexts.append(match["metadata"]["text"])
    return contexts

def generate(query, contexts):
    context_text = "\n\n".join(contexts)
    prompt = f"""You are a helpful assistant.
Use the following context to answer the question.
If you don't know the answer, say "I don't know".

Context:
{context_text}

Question: {query}

Answer:"""
    response = llm.invoke(prompt)
    return response.content

def rag(query):
    print(f"Query: {query}")
    contexts = retrieve(query)
    print(f"Retrieved {len(contexts)} chunks")
    answer = generate(query, contexts)
    return answer