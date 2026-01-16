import pandas as pd
import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from tqdm import tqdm
import random

load_dotenv()
client = OpenAI()

def generate_queries(quotes, num_queries=50):
    """
    Generate synthetic queries for a subset of quotes to use for fine-tuning.
    """
    gen_data = []
    
    print(f"Generating synthetic queries for {num_queries} quotes...")
    
    # Stratified sample or just random? Let's pick a diverse set
    sample_quotes = random.sample(quotes, num_queries)
    
    for quote_info in tqdm(sample_quotes):
        prompt = f"""
        Given the following quote, generate a short search query that someone might use to find this quote or quotes with similar meaning.
        
        Quote: {quote_info['quote']}
        Author: {quote_info['author']}
        Tags: {quote_info['tags']}
        
        Output only the search query text.
        """
        
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=50
            )
            query = response.choices[0].message.content.strip().strip('"')
            gen_data.append({
                "query": query,
                "quote": quote_info['quote'],
                "semantic_text": quote_info['semantic_text']
            })
        except Exception as e:
            print(f"Error generating query for quote (using fallback): {e}")
            # Heuristic fallback: Use tags and author to form a query
            tags = quote_info['tags']
            if isinstance(tags, str):
                tags_list = tags.replace("['", "").replace("']", "").split("', '")
            else:
                tags_list = tags if isinstance(tags, list) else []
            
            tag_sample = ", ".join(tags_list[:2]) if tags_list else "general"
            query = f"Quotes about {tag_sample} by {quote_info['author']}"
            gen_data.append({
                "query": query,
                "quote": quote_info['quote'],
                "semantic_text": quote_info['semantic_text']
            })
            
    return gen_data

def prepare_training_data():
    df = pd.read_csv("data/processed_quotes.csv")
    
    # Convert back to list of dicts for processing
    quotes_list = df.to_dict('records')
    
    # In a real scenario, we'd do more, but for this task let's do a meaningful sample
    # to avoid hitting rate limits or taking too long, while still showing the pipeline.
    training_queries = generate_queries(quotes_list, num_queries=100)
    
    os.makedirs("data", exist_ok=True)
    with open("data/training_pairs.json", "w") as f:
        json.dump(training_queries, f, indent=2)
        
    print(f"Generated {len(training_queries)} training pairs saved to data/training_pairs.json")

if __name__ == "__main__":
    prepare_training_data()
