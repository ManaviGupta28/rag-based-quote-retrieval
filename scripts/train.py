import json
import logging
from sentence_transformers import SentenceTransformer, InputExample, losses, evaluation
from torch.utils.data import DataLoader
import os

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def train_model():
    model_name = "all-MiniLM-L6-v2"
    logger.info(f"Loading model: {model_name}")
    model = SentenceTransformer(model_name)
    
    # Load training pairs
    logger.info("Loading training pairs...")
    with open("data/training_pairs.json", "r") as f:
        training_data = json.load(f)
    
    train_examples = []
    for item in training_data:
        # MultipleNegativesRankingLoss expects positive pairs (query, passage)
        train_examples.append(InputExample(texts=[item['query'], item['semantic_text']]))
    
    train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=16)
    train_loss = losses.MultipleNegativesRankingLoss(model=model)
    
    # Configure evaluator (using a small subset for quick demo)
    # In a real scenario, this would be a separate validation set
    sentences1 = [item['query'] for item in training_data[:10]]
    sentences2 = [item['semantic_text'] for item in training_data[:10]]
    evaluator = evaluation.InformationRetrievalEvaluator(
        queries={str(i): q for i, q in enumerate(sentences1)},
        corpus={str(i): c for i, c in enumerate(sentences2)},
        relevant_docs={str(i): [str(i)] for i in range(len(sentences1))}
    )
    
    # Train
    num_epochs = 1
    warmup_steps = int(len(train_dataloader) * num_epochs * 0.1)
    
    logger.info("Starting fine-tuning...")
    model.fit(
        train_objectives=[(train_dataloader, train_loss)],
        evaluator=evaluator,
        epochs=num_epochs,
        warmup_steps=warmup_steps,
        output_path="models/fine-tuned-quotes"
    )
    
    logger.info("Fine-tuning complete. Model saved to models/fine-tuned-quotes")

if __name__ == "__main__":
    os.makedirs("models", exist_ok=True)
    train_model()
