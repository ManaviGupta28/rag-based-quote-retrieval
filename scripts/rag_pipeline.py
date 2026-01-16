import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini using environment variable
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# Simple, explicit choice of Gemini model.
# This is based on the currently available models for the API key
# (e.g. `models/gemini-2.5-flash`), and can be updated in one place if needed.
GEMINI_MODEL = "models/gemini-2.5-flash"


class QuoteRAG:
    def __init__(self, model_path="all-MiniLM-L6-v2"):
        print(f"Loading embedding model: {model_path}")
        self.model = SentenceTransformer(model_path)
        self.index = None
        self.df = None
        
    def load_data(self, data_path="data/processed_quotes.csv"):
        self.df = pd.read_csv(data_path)
        print(f"Loaded {len(self.df)} quotes.")
        
    def build_index(self, index_path="data/faiss_index.bin"):
        if os.path.exists(index_path):
            print("Loading existing FAISS index...")
            self.index = faiss.read_index(index_path)
        else:
            print("Encoding quotes and building FAISS index...")
            embeddings = self.model.encode(self.df['semantic_text'].tolist(), show_progress_bar=True)
            embeddings = np.array(embeddings).astype('float32')
            
            dimension = embeddings.shape[1]
            self.index = faiss.IndexFlatL2(dimension)
            self.index.add(embeddings)
            
            os.makedirs(os.path.dirname(index_path), exist_ok=True)
            faiss.write_index(self.index, index_path)
            print(f"Index built and saved to {index_path}")
            
    def retrieve(self, query, k=5):
        query_embedding = self.model.encode([query]).astype('float32')
        distances, indices = self.index.search(query_embedding, k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            row = self.df.iloc[idx]
            results.append({
                "quote": row['quote'],
                "author": row['author'],
                "tags": row['tags'],
                "similarity_score": float(1 / (1 + distances[0][i])), # Simple normalization
                "semantic_text": row['semantic_text']
            })
        return results

    def generate_response(self, query, retrieved_quotes):
        # Provide the LLM a structured context that includes the similarity score
        # so it can faithfully copy it into the output.
        context_items = [
            {
                "quote": q.get("quote"),
                "author": q.get("author"),
                "tags": q.get("tags"),
                "similarity_score": q.get("similarity_score"),
            }
            for q in retrieved_quotes
        ]
        context_json = json.dumps(context_items, ensure_ascii=False, indent=2)
        
        prompt = f"""
        You are a Quote Expert. Given the user query and the retrieved quotes below, synthesize a high-fidelity response.
        
        User Query: {query}
        
        Retrieved Quotes (JSON):
        {context_json}
        
        Instructions:
        1. Use ONLY the provided quotes to answer the query.
        2. Output a valid JSON OBJECT with the following shape:
           {{
             "quotes": [ ... ],
             "summary": "..."
           }}
        3. Each item in "quotes" must be an object containing:
           - quote: The original quote text.
           - author: The author of the quote.
           - tags: List of tags (or a string if tags are unavailable).
           - similarity_score: Copy EXACTLY from the retrieved quote input.
           - thematic_summary: A brief explanation of how this quote relates to the query.
        4. If none match, return an empty list for "quotes" and explain in "summary".
        5. Do not include any text outside the JSON.
        """
        
        try:
            if not GEMINI_API_KEY:
                raise RuntimeError("GEMINI_API_KEY is not set. Please add it to your .env file.")

            # Single, explicit model choice for clarity in the assignment.
            # If this fails, the error message will clearly mention the model name.
            model = genai.GenerativeModel(GEMINI_MODEL)
            result = model.generate_content(prompt)

            # Gemini returns text; we instructed it to output pure JSON
            response_text = result.text.strip()
            
            # Handle cases where Gemini might add markdown code blocks
            if response_text.startswith("```json"):
                response_text = response_text[7:]  # Remove ```json
            if response_text.startswith("```"):
                response_text = response_text[3:]   # Remove ```
            if response_text.endswith("```"):
                response_text = response_text[:-3]  # Remove trailing ```
            response_text = response_text.strip()
            
            return json.loads(response_text)
        except json.JSONDecodeError as e:
            print(f"JSON decode error: {e}")
            print(f"Response text: {result.text if 'result' in locals() else 'No response'}")
            return {"error": f"Failed to parse JSON response: {e}", "fallback": retrieved_quotes}
        except Exception as e:
            print(f"Error generating response: {e}")
            return {"error": str(e), "fallback": retrieved_quotes}

if __name__ == "__main__":
    # Test script
    rag = QuoteRAG()
    rag.load_data()
    rag.build_index()
    
    test_query = "Quotes about insanity by Einstein"
    retrieved = rag.retrieve(test_query)
    # Note: LLM generation might fail if API key is invalid, we'll handle that in app.py
    print(f"Retrieved {len(retrieved)} quotes for query: '{test_query}'")
