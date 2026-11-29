# Multi-turn RAG  
**History-aware RAG**. If a user asks "What's the transfer limit?" and then "Can I increase it?", searching the second question directly(*without any context*) won't work because "it" is unclear, leading to wrong chunks.  

Multi-turn RAG pipeline:  
<img width="643" height="208" alt="image" src="https://github.com/user-attachments/assets/3b4ea8c8-415e-4b1c-a6d8-f6be73d1d6e6" />  
So, we can add **query rewriting before retrieval**, and save the conversation after answering **for the next turn**.  

**Note:** You can keep your existing document index (from parsing, chunking, and indexing) *untouched*, and **only update the query handling logic** right before the retrieval step.  

## Chat history management  
The application must store the conversation history and pass only the relevant parts back (see the AWS implementation below for AWS-managed sessions).  
<img width="691" height="277" alt="image" src="https://github.com/user-attachments/assets/4d81ddef-d356-4aa0-886b-2d1571aebbe7" />  
You can start with a 3–5 turn sliding window (1 turn = 1 Q&A pair), and add summarization only if early context gets missed.  

### Storage schema design  
In DynamoDB, set session_id as the partition key and turn_id as the sort key for sequential conversation reads.  
<img width="601" height="332" alt="image" src="https://github.com/user-attachments/assets/dd117a32-68b8-4a50-99f7-e9ffe999fe2c" />  


### Query rewriting  
This step rewrites follow-ups into *standalone queries—key* to Multi-turn RAG retrieval quality. Below is an example following 'How many days of annual leave do I get?  
<img width="541" height="161" alt="image" src="https://github.com/user-attachments/assets/93c97540-75b7-408c-a1c5-f3699de30851" />  

Make sure you **specify clear rules in the rewriting prompt.**
