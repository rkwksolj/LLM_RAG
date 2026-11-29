# Multi-turn RAG  
**History-aware RAG**. If a user asks "What's the transfer limit?" and then "Can I increase it?", searching the second question directly(*without any context*) won't work because "it" is unclear, leading to wrong chunks.  

Multi-turn RAG pipeline:  
<img width="643" height="208" alt="image" src="https://github.com/user-attachments/assets/3b4ea8c8-415e-4b1c-a6d8-f6be73d1d6e6" />
Add Query Rewriting before retrieval, and save the conversation after answering for the next turn.  

*Note:* You can keep your existing document index (from parsing, chunking, and indexing) untouched, and only update the query handling logic right before the retrieval step.  

## Chat history management  
