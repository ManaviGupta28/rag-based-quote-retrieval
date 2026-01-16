import pandas as pd
from datasets import load_dataset
import os

def preprocess_data():
    print("Loading Abirate/english_quotes dataset...")
    dataset = load_dataset("Abirate/english_quotes")
    df = pd.DataFrame(dataset['train'])
    
    print(f"Loaded {len(df)} quotes.")
    
    # Cleaning
    print("Cleaning and normalizing text...")
    df['quote'] = df['quote'].apply(lambda x: x.strip().replace('“', '"').replace('”', '"'))
    
    # Text normalization: remove extra spaces
    df['quote'] = df['quote'].apply(lambda x: " ".join(x.split()))
    
    # Add semantic context tagging
    # Format: "Quote: [quote] | Author: [author] | Tags: [tags]"
    def create_semantic_text(row):
        tags_str = ", ".join(row['tags']) if isinstance(row['tags'], list) else str(row['tags'])
        return f"Quote: {row['quote']} | Author: {row['author']} | Tags: {tags_str}"
    
    df['semantic_text'] = df.apply(create_semantic_text, axis=1)
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Save processed data
    output_path = "data/processed_quotes.csv"
    df.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path}")
    
    return df

if __name__ == "__main__":
    preprocess_data()
