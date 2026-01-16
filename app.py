import streamlit as st
import pandas as pd
import json
import os
from scripts.rag_pipeline import QuoteRAG

st.set_page_config(page_title="Semantic Quote RAG", page_icon="📜", layout="wide")

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
        border-radius: 10px;
    }
    .quote-card {
        background-color: #1e1e26;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #00d4ff;
        margin-bottom: 20px;
        transition: transform 0.2s;
    }
    .quote-card:hover {
        transform: scale(1.01);
    }
    .similarity-badge {
        background-color: #00d4ff;
        color: black;
        padding: 2px 8px;
        border-radius: 5px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_resource
def load_rag_pipeline():
    model_path = "models/fine-tuned-quotes" if os.path.exists("models/fine-tuned-quotes") else "all-MiniLM-L6-v2"
    rag = QuoteRAG(model_path=model_path)
    rag.load_data()
    rag.build_index()
    return rag

def main():
    st.title("📜 Semantic Quote Retrieval-Augmented Generation")
    st.markdown("### Build a high-fidelity quote system with domain-adapted embeddings.")

    rag = load_rag_pipeline()

    query = st.text_input("Search for quotes (e.g., 'Quotes about insanity by Einstein')", placeholder="Type your query here...")

    if query:
        with st.spinner("Retriving and Generating..."):
            retrieved = rag.retrieve(query, k=5)
            response = rag.generate_response(query, retrieved)
            
            st.divider()
            
            if "error" in response:
                st.error(f"LLM Generation Error: {response['error']}")
                st.info("Displaying retrieved quotes as fallback.")
                cols = st.columns(1)
                for quote in retrieved:
                    with cols[0]:
                        st.markdown(f"""
                        <div class="quote-card">
                            <p style="font-size: 1.2rem; font-style: italic;">"{quote['quote']}"</p>
                            <p><strong>— {quote['author']}</strong></p>
                            <p>Tags: {quote['tags']}</p>
                            <span class="similarity-badge">Match: {quote['similarity_score']:.2f}</span>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.subheader("Structured JSON Response")
                st.json(response)
                
                st.subheader("Relevance Visualization")
                # Show results in a clean way
                for item in response.get('quotes', []):
                    if isinstance(item, dict):
                        # Some versions of the prompt might return a different structure
                        quote_text = item.get('quote', 'N/A')
                        author = item.get('author', 'N/A')
                        summary = item.get('thematic_summary', 'N/A')
                        score = item.get('similarity_score', 0.0)
                        
                        st.markdown(f"""
                        <div class="quote-card">
                            <p style="font-size: 1.2rem; font-style: italic;">"{quote_text}"</p>
                            <p><strong>— {author}</strong></p>
                            <p><b>Summary:</b> {summary}</p>
                            <span class="similarity-badge">Similarity: {score:.2f}</span>
                        </div>
                        """, unsafe_allow_html=True)
                
                if isinstance(response, dict) and response.get("summary"):
                    st.subheader("Summary")
                    st.write(response["summary"])

    st.sidebar.title("System Info")
    st.sidebar.info("""
    - **Dataset**: Abirate/english_quotes
    - **Model**: Fine-tuned all-MiniLM-L6-v2
    - **Vector Store**: FAISS
    - **Frameworks**: Sentence-Transformers, OpenAI, Streamlit
    """)

if __name__ == "__main__":
    main()
