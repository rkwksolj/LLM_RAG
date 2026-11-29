import boto3

REWRITE_PROMPT = """Refer to the conversation history and rewrite the last question into a single standalone search query.
1. Fill in pronouns and omitted subjects from the history.
2. Do not include the previous topic if the topic has changed.
3. Keep dates, numbers, and proper nouns exactly as they are.
4. Do not invent conditions that are not in the history.
5. Output only the question without answering it."""

llm = boto3.client("bedrock-runtime", region_name="us-east-1")

def rewrite_query(history, question, model_id):
    if not history:  # Use the first question as is
        return question
    # history: [{"role": "user", "text": "..."}, ...]
    dialog = "\n".join(f"{m['role']}: {m['text']}" for m in history[-6:])  # Last 3 turns
    response = llm.converse(
        modelId=model_id,
        system=[{"text": REWRITE_PROMPT}],
        messages=[{"role": "user", "content": [
            {"text": f"[Conversation History]\n{dialog}\n\n[Last Question]\n{question}"}
        ]}],
        inferenceConfig={"maxTokens": 300},
    )
    blocks = response["output"]["message"]["content"]
    rewritten = "".join(b.get("text", "") for b in blocks).strip()
    return rewritten or question  # Fallback to original if empty
