from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def split_text(text, chunk_size=2000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def create_rag_db(text):
    # Periya PDF naala, first 30 chunks mattum edukkurom
    chunks = split_text(text)[:30]
    
    # Gemini embedding ku badhila, Local TF-IDF use panrom - FREE!
    vectorizer = TfidfVectorizer()
    index = vectorizer.fit_transform(chunks)
    
    # index kooda vectorizer ah yum serthu return panrom
    return chunks, (index, vectorizer)

def search_rag(question, chunks, index):
    idx, vectorizer = index
    q_vec = vectorizer.transform([question])
    scores = cosine_similarity(q_vec, idx)[0]
    # Top 3 chunk ah eduthu context ah tharom
    top_idx = scores.argsort()[-3:][::-1]
    context = "\n".join([chunks[i] for i in top_idx])
    return context