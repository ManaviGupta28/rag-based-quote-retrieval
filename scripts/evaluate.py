import pandas as pd
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
from datasets import Dataset
import os
from dotenv import load_dotenv
import json
import sys
from pathlib import Path

# Allow running as `python scripts/evaluate.py` by ensuring repo root is on sys.path
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.rag_pipeline import QuoteRAG

load_dotenv()

def run_evaluation():
    # Use the fine-tuned model if available, else fall back
    model_path = "models/fine-tuned-quotes" if os.path.exists("models/fine-tuned-quotes") else "all-MiniLM-L6-v2"
    
    rag = QuoteRAG(model_path=model_path)
    rag.load_data()
    rag.build_index()
    
    test_queries = [
        "Quotes about insanity attributed to Einstein",
        "Motivational quotes tagged 'accomplishment'",
        "All Oscar Wilde quotes with humor"
    ]
    
    data = {
        "question": [],
        "answer": [],
        "contexts": [],
        "ground_truth": [] # We don't have explicit ground truth, so we'll focus on RAG metrics
    }
    
    for query in test_queries:
        retrieved = rag.retrieve(query, k=3)
        response = rag.generate_response(query, retrieved)
        
        # Format for Ragas
        # Ragas expects: question, answer, contexts (list of strings)
        data["question"].append(query)
        
        if "error" in response:
            data["answer"].append(str(response['fallback']))
        else:
            # Join quotes into a string for the answer representation
            answer_text = json.dumps(response)
            data["answer"].append(answer_text)
            
        data["contexts"].append([q['semantic_text'] for q in retrieved])
        data["ground_truth"].append("") # Placeholder
        
    dataset = Dataset.from_dict(data)
    
    print("Running Ragas evaluation...")
    metrics = [faithfulness, answer_relevancy]
    os.makedirs("data", exist_ok=True)
    try:
        result = evaluate(dataset, metrics=metrics)

        print("\nEvaluation Results:")
        print(result)

        # Save results
        result_df = result.to_pandas()
        result_df.to_csv("data/evaluation_results.csv", index=False)
        print("Results saved to data/evaluation_results.csv")
    except Exception as e:
        # Common failure mode: LLM quota / missing key. Persist a helpful artifact anyway.
        error_note = (
            "RAGAS evaluation failed. This typically happens if your LLM provider key is missing "
            "or out of quota. Ensure `OPENAI_API_KEY` is set and has available quota, then rerun.\n\n"
            f"Error: {e}"
        )
        with open("data/evaluation_error.txt", "w", encoding="utf-8") as f:
            f.write(error_note)
        print(error_note)

if __name__ == "__main__":
    run_evaluation()
