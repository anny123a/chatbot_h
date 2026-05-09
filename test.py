from rag_with_reranking import RAGPipeline

# 1. Prepare documents
documents = [
    "Python is a high-level programming language.",
    "Machine learning enables computers to learn from data.",
    "Deep learning uses neural networks with multiple layers.",
]

# 2. Initialize RAG with reranking
rag = RAGPipeline(use_reranking=True)
rag.setup(documents)

# 3. Query
results = rag.retrieve_and_rerank(
    "What is machine learning?",
    retrieval_k=5,
    final_k=3
)

# 4. View results
for result in results["final_results"]:
    print(f"Rank {result.rerank_rank}: {result.document.content}")
    print(f"Score: {result.rerank_score:.4f}\n")