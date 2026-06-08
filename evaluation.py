import pandas as pd
from jiwer import wer, cer
from inference import batch_correct_texts, get_model_name
import logging
from typing import Dict, List, Tuple

logger = logging.getLogger(__name__)

def load_dataset(csv_path: str) -> Tuple[List[str], List[str]]:
    """
    Load dataset from CSV
    
    Args:
        csv_path: Path to CSV file with 'prediction' and 'reference' columns
    
    Returns:
        Tuple of (prediction_list, reference_list)
    """
    df = pd.read_csv(csv_path)
    predictions = df['prediction'].tolist()
    references = df['reference'].tolist()
    return predictions, references

def calculate_accuracy(predicted: List[str], reference: List[str]) -> float:
    """Calculate exact match accuracy"""
    matches = sum(1 for p, r in zip(predicted, reference) if p.strip() == r.strip())
    return (matches / len(predicted)) * 100 if predicted else 0

def calculate_wer(predicted: List[str], reference: List[str]) -> float:
    """Calculate Word Error Rate"""
    total_wer = 0
    valid_count = 0
    
    for p, r in zip(predicted, reference):
        try:
            w = wer(r.split(), p.split())
            total_wer += w
            valid_count += 1
        except Exception as e:
            logger.warning(f"Error calculating WER: {e}")
            continue
    
    return (total_wer / valid_count) if valid_count > 0 else 0

def calculate_cer(predicted: List[str], reference: List[str]) -> float:
    """Calculate Character Error Rate"""
    total_cer = 0
    valid_count = 0
    
    for p, r in zip(predicted, reference):
        try:
            c = cer(r, p)
            total_cer += c
            valid_count += 1
        except Exception as e:
            logger.warning(f"Error calculating CER: {e}")
            continue
    
    return (total_cer / valid_count) if valid_count > 0 else 0

def evaluate_model(
    model_id: str,
    predictions: List[str],
    references: List[str]
) -> Dict[str, float]:
    """
    Evaluate a single model on the dataset
    
    Args:
        model_id: HuggingFace model ID
        predictions: List of input texts to correct
        references: List of reference (correct) texts
    
    Returns:
        Dictionary with metrics
    """
    logger.info(f"Evaluating model: {model_id}")
    
    try:
        corrected_texts = batch_correct_texts(predictions, model_id)
        
        accuracy = calculate_accuracy(corrected_texts, references)
        wer_score = calculate_wer(corrected_texts, references)
        cer_score = calculate_cer(corrected_texts, references)
        
        return {
            'model_name': get_model_name(model_id),
            'model_id': model_id,
            'accuracy': accuracy,
            'wer': wer_score,
            'cer': cer_score
        }
    except Exception as e:
        logger.error(f"Error evaluating {model_id}: {e}")
        return {
            'model_name': get_model_name(model_id),
            'model_id': model_id,
            'accuracy': 0,
            'wer': float('inf'),
            'cer': float('inf'),
            'error': str(e)
        }

def evaluate_all_models(
    model_ids: List[str],
    csv_path: str,
    sample_size: int = None
) -> pd.DataFrame:
    """
    Evaluate all models
    
    Args:
        model_ids: List of model IDs
        csv_path: Path to CSV dataset
        sample_size: If set, evaluate only on a sample
    
    Returns:
        DataFrame with evaluation results
    """
    predictions, references = load_dataset(csv_path)
    
    if sample_size and sample_size < len(predictions):
        predictions = predictions[:sample_size]
        references = references[:sample_size]
    
    results = []
    for i, model_id in enumerate(model_ids, 1):
        logger.info(f"[{i}/{len(model_ids)}] Evaluating {model_id}")
        result = evaluate_model(model_id, predictions, references)
        results.append(result)
    
    return pd.DataFrame(results)

def get_best_models(results_df: pd.DataFrame, metric: str = 'accuracy', top_k: int = 5):
    """Get top-k models by metric"""
    if metric == 'accuracy':
        sorted_df = results_df.sort_values('accuracy', ascending=False)
    elif metric == 'wer':
        sorted_df = results_df.sort_values('wer', ascending=True)
    elif metric == 'cer':
        sorted_df = results_df.sort_values('cer', ascending=True)
    else:
        sorted_df = results_df.sort_values('accuracy', ascending=False)
    
    return sorted_df.head(top_k)
