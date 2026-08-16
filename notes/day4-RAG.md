RAG — Running Notes

1. What is RAG?

RAG (Retrieval-Augmented Generation) retrieves relevant external knowledge first, then gives it to an LLM to generate a grounded answer.

Core flow: Question → Retrieval → Relevant Context → LLM → Grounded Answer.

Retriever = finds relevant knowledge; LLM = understands the context and generates the answer.

2. Complete RAG Workflow

User Question → Query Embedding → Vector DB Search → Similarity Ranking → Top-K Chunks → Context + Question → LLM → Grounded Answer.

Why retrieved data goes to the LLM: the retriever finds information, while the LLM explains it naturally.

Analogy: Retriever = librarian finding pages; LLM = teacher explaining those pages.

3. Architecture

Offline: Dataset → Cleaning → Chunking → Embeddings → Vector DB.

Online: Query → Embedding → Retrieval → Reranking → Prompt → LLM → Output Guardrail → Answer.

Embedding Model converts text to vectors; Vector DB stores/searches vectors; Retriever selects relevant chunks.

4. Embeddings

Embedding = numerical vector representing the meaning of text.

Semantically similar sentences generally have vectors close to each other.

Query → Query Embedding → Similarity Search → Relevant Chunks.

Common similarity measure: cosine similarity.

5. Chunking

Chunking = breaking passages into smaller meaningful pieces before embedding.

Strategies: fixed-size, fixed-size + overlap, sentence-based, paragraph-based, semantic, recursive, metadata-aware.

Fixed-size is simple/fast but can split ideas; overlap preserves boundary context.

Semantic chunking groups meaningfully related sentences but costs more computation.

For this project, compare/select strategies according to the scenario rather than relying on one naive splitter.

6. Vector DB & Retrieval

Vector DB stores vectors + original text + metadata.

Vector search finds semantic similarity rather than only exact keywords.

Top-K = number of candidate chunks retrieved.

Hybrid retrieval = vector/semantic search + keyword search; metadata filtering can narrow results.

7. Reranking

Reranking = second-stage relevance check after initial retrieval.

Flow: Query → Fast Retrieval → Top candidates → Reranker → Best 3–5 chunks → LLM.

Purpose: improve relevance while keeping initial retrieval fast.

8. LLM & Grounded Generation

LLM receives the original question + retrieved/reranked context.

Prompt should instruct the LLM to use supplied context and avoid unsupported claims.

If context is insufficient, say there is not enough information instead of guessing.

9. Speech-to-Text

Voice → Audio → Sarvam/ElevenLabs STT → Text Query → RAG Pipeline.

STT is the entry point and adds its own latency.

10. MSMARCO-XI & Hugging Face

MSMARCO-XI is the provided Indic-language retrieval dataset containing queries, passages, answers, and metadata.

Important fields: query, answer, passages, is_selected, translated_passages, query_id/language metadata.

Hugging Face provides the dataset plus models, datasets libraries, documentation, and tooling.

Do not blindly download the entire large dataset; inspect/stream required portions and process efficiently.

11. Guardrails

Guardrails control what the system accepts, retrieves, and returns.

Input: check relevance, unsafe/inappropriate input, and validity.

Retrieval: check whether enough relevant context was found.

Output: check whether the answer is grounded and safe.

Key rule: No reliable context → do not answer confidently.

12. Harness / Orchestration

Harness = control layer around the AI pipeline.

Handles tool calls, retries, timeouts, structured input/output, errors, logging, and fallback behavior.

13. Latency & Analytics

Requirement: full pipeline target under 200 ms.

P50 = 50% of requests finish within this time; P70 = 70%; P100 = slowest observed request.

Measure across many test queries, not one best-case query.

IMPORTANT: Measure every pipeline stage separately → identify bottleneck → optimize the slowest stage.

14. Key Insights / Doubts

Why give retrieved data to the LLM? Retriever finds evidence; LLM uses it to formulate the answer.

Why store original text with vectors? The vector enables similarity search, but the LLM needs the original text as context.

Why multiple chunking strategies? Different situations benefit from different boundaries, and the task explicitly requires more than naive fixed-size chunking.

15. Final Project Pipeline

Voice → STT → Input Guardrail → Query Embedding → Hybrid Retrieval → Reranking → Context + Query → LLM → Output Guardrail → Final Answer.

Offline: MSMARCO-XI → Clean → Multiple Chunking Strategies → Embed → Vector DB.

Target: voice-enabled RAG + harness + guardrails + <200 ms + P50/P70/P100.