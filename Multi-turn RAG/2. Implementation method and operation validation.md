# Implementation Method: Custom Build vs Knowledge Bases(AWS Bedrock RAG service)  
Selection criteria depend on how much direct control is needed over rewriting and branching logic.  
<img width="483" height="187" alt="image" src="https://github.com/user-attachments/assets/2ee9d9a9-5b2a-4dc5-9b1b-d7202da2a7be" />  


## Roles by Processing Step  
The key difference is how much the service handles for you.  
<img width="683" height="346" alt="image" src="https://github.com/user-attachments/assets/da2d0b02-4c1d-4fb4-bc4a-7567cc7bb8d0" />


## Evaluation: Measuring Multi-turn Quality  
Build *a conversation-level test set and evaluate step-by-step* to pinpoint issues.  
<img width="696" height="255" alt="image" src="https://github.com/user-attachments/assets/4558161a-92db-4e21-b43e-ed98150e4479" />

## Operations: Latency, Cost, and Error Handling  
Since rewriting calls and history passing add latency and cost, **predefine fallback behaviors** for failures.  
<img width="713" height="298" alt="image" src="https://github.com/user-attachments/assets/8439b0a9-cc8a-4019-a499-122e5bca3ea2" />  

An example of configuring timeouts and retries, *falling back to the original question on rewrite failure.*  
<img width="702" height="496" alt="image" src="https://github.com/user-attachments/assets/c7b2ddf3-9c3f-4011-a809-ebe3db525688" />  


During operations, log **latency and token usage** for rewriting, retrieval, and generation steps to **prioritize optimizing slow or costly stages**.  

## Validation checklist  
Test multi-turn RAG with multiple questions instead of single questions, and isolate issues in this order:  
<img width="626" height="153" alt="image" src="https://github.com/user-attachments/assets/4dfe031e-7af1-4bf3-973a-04c00ca4c711" />  

- Inspect the original query, rewritten query, and retrieved chunks (within managed API limits).
- Ensure it replies "Cannot be verified from the documents" when evidence is lacking.
- Measure added latency and cost from multi-turn processing.
- Compare before and after using the same conversation test set.
- Verify fallback behavior on rewrite failures and session errors.

