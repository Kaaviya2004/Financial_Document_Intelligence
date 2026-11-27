import ollama

def ask_llm(context, question):
    prompt = f"""
    You are a Financial Expert. Answer only using the PDF Context below.
    If the answer is not in the context, say 'Not found in PDF'. Do not hallucinate.
    
    Context: {context}
    Question: {question}
    Answer in clear, professional English with bullet points.
    """

    # Gemini ku pathila Local AI
    response = ollama.chat(model='qwen3.5:4b', messages=[
      {'role': 'user', 'content': prompt},
    ])
    answer = response['message']['content']
    return answer