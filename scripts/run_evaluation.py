import pandas as pd
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from sklearn.metrics import classification_report, confusion_matrix
import json
from pathlib import Path
import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_evaluation(model_path: str, test_data_path: str):
    """
    Evaluate the model on a test set and save metrics.
    """
    logger.info(f"Loading model from {model_path}...")
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    model.eval()
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device)
    
    logger.info(f"Loading test data from {test_data_path}...")
    test_df = pd.read_csv(test_data_path)
    
    # Sample if too large for quick evaluation
    if len(test_df) > 1000:
        test_df = test_df.sample(1000, random_state=42)
    
    texts = test_df['text'].tolist()
    labels = test_df['label'].tolist()
    
    predictions = []
    start_time = time.time()
    
    logger.info(f"Evaluating {len(texts)} samples...")
    for text in texts:
        inputs = tokenizer(text, return_tensors='pt', truncation=True, padding='max_length', max_length=128)
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = model(**inputs)
            pred = torch.argmax(outputs.logits, dim=-1).item()
            predictions.append(pred)
            
    end_time = time.time()
    avg_latency = (end_time - start_time) / len(texts) * 1000
    
    report = classification_report(labels, predictions, output_dict=True)
    
    metrics = {
        "accuracy": report['accuracy'],
        "macro_f1": report['macro avg']['f1-score'],
        "weighted_f1": report['weighted avg']['f1-score'],
        "avg_latency_ms": avg_latency,
        "sample_count": len(texts)
    }
    
    # Save metrics
    output_path = Path(model_path) / "metrics.json"
    with open(output_path, 'w') as f:
        json.dump(metrics, f, indent=4)
        
    logger.info(f"✅ Evaluation complete. Metrics saved to {output_path}")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Macro F1: {metrics['macro_f1']:.4f}")

if __name__ == "__main__":
    run_evaluation("models/distilbert-v1", "data/processed/test.csv")
