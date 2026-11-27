import streamlit as st
import base64
import os
from PyPDF2 import PdfReader
from rag_engine import create_rag_db, search_rag
from llm_analyzer import ask_llm

def set_bg():
    with open("bg.jpg", "rb") as f:
        data = base64.b64encode(f.read()).decode()
    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{data}");
        background-size: cover;
        background-position: center;
    }}
    /* Background mela oru light white shade - ezhuthu theriyanum */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background: rgba(255,255,255,0.65);
        z-index: 0;
    }}
    /* Ella content ah naduvula kondu varom, perusa theriyama */
    .block-container {{
        max-width: 750px !important;
        padding-top: 2rem !important;
        position: relative;
        z-index: 1;
    }}
    /* Title, ezhuthu ellam karuppa theriyanum */
    h1, h2, h3, p, label {{
        color: #1a1a1a !important;
        text-shadow: 0px 0px 8px white;
    }}
    /* Input box - perusa illa, azhaga chinna height */
    .stTextInput > div > div > input {{
        height: 42px !important;
        border-radius: 12px !important;
        border: 1.5px solid #d0d0d0 !important;
        background: white !important;
        font-size: 15px !important;
    }}
    /* Upload box - perusa illa */
    [data-testid="stFileUploader"] {{
        background: white;
        border-radius: 14px;
        padding: 10px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }}
    [data-testid="stFileUploaderDropzone"] {{
        padding: 12px !important;
        min-height: 60px !important;
    }}
    /* Button azhaga */
    .stButton > button {{
        border-radius: 20px !important;
        padding: 6px 22px !important;
        background: #007bff !important;
        color: white !important;
        border: none !important;
        font-weight: 600 !important;
    }}
    /* Success box chinna */
    [data-testid="stAlert"] {{
        border-radius: 12px !important;
        padding: 8px 14px !important;
    }}
    </style>
    """, unsafe_allow_html=True)

set_bg()

st.set_page_config(page_title="Financial Document Intelligence", layout="centered")

st.title("📊 Financial Document Intelligence System")
st.subheader("RAG + LLM Powered Annual Report Analyzer")
st.markdown("---")

st.header("Upload Annual Report PDF")
pdf = st.file_uploader("Upload Annual Report PDF", type="pdf")

if pdf:
    reader = PdfReader(pdf)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    
    st.success(f"✅ PDF Read Successfully! Total Characters: {len(text)}")
    
    if st.button("🧠 Build RAG Database"):
        with st.spinner("Building RAG Database... Please wait..."):
            chunks, index = create_rag_db(text)
            st.session_state['chunks'] = chunks
            st.session_state['index'] = index
            st.success("✅ RAG Ready! You can now ask questions.")

    if 'index' in st.session_state:
        st.header("Ask a Question")
        question = st.text_input("Ask a Question: Ex: What is Net Profit?")
        
        if st.button("Ask Question"):
            with st.spinner("Analyzing..."):
                context = search_rag(question, st.session_state['chunks'], st.session_state['index'])
                answer = ask_llm(context, question)
                st.markdown("### 📝 Answer:")
                st.write(answer)