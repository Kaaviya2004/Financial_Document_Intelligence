# 📊 Financial Document Intelligence System

RAG + LLM Powered Annual Report Analyzer - 100% FREE & Offline (No API Key Required!)

Upload an Annual Report PDF and ask any question like Net Profit, Revenue, or Total Assets. The AI will answer using only the information from your PDF.

---

## ✨ Features

- 📄 **PDF Upload:** Upload any Annual Report PDF
- 🧠 **RAG Database:** Splits the PDF into small chunks for fast and accurate searching
- 💬 **Ask Anything:** Ask questions like "What is Net Profit?"
- 🤖 **Local AI:** Uses Ollama Local AI instead of Gemini - No Cost, No API Key
- 🔒 **Privacy First:** Your data never leaves your laptop, everything runs locally

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **RAG:** Scikit-learn (TF-IDF) + Cosine Similarity
- **LLM:** Ollama - Qwen3.5:4b (Local Model)
- **PDF Reader:** PyPDF2

## 📁 Project Structure

Financial-Document-Intelligence/
│
├── app.py              # Main Streamlit App
├── rag_engine.py       # RAG logic to chunk and search PDF
├── llm_analyzer.py     # Logic to get answers from Ollama
├── requirements.txt    # Required libraries
├── bg.jpg              # Background image
└── README.md           # Project details


## 🚀 How To Run

### 1. Install Ollama
Download Ollama from https://ollama.com

### 2. Download the Model
Run this in terminal:
```bash
ollama pull qwen3.5:4b

 Install Libraries
 pip install streamlit PyPDF2 scikit-learn ollama

 Keep Ollama App Open
 The Ollama app must be running in the background. Otherwise, you will get a "Connection refused" error.

 Run the App
 streamlit run app.py

 📝 How To Use
 Step 1: Upload your Annual Report PD
 Click "Build RAG Database"
 Step 2: Ask a question like "What is Net Profit?"Click 
 "Ask Question" - You will get the answer!


