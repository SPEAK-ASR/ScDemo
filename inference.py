import torch
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import logging
import warnings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Suppress tokenizer warnings
warnings.filterwarnings("ignore", category=UserWarning, module="transformers")
warnings.filterwarnings("ignore", category=FutureWarning, module="transformers")

MODEL_CACHE = {}

def get_device():
    """Get available device (GPU or CPU)"""
    if torch.cuda.is_available():
        device = 0
        logger.info(f"Using GPU: {torch.cuda.get_device_name(0)}")
    else:
        device = -1
        logger.info("Using CPU")
    return device

def load_model_with_fallback(repo_id):
    """
    Load model with fallback strategies for problematic tokenizers.
    Tries multiple approaches in order of preference.
    """
    device = get_device()
    
    # Strategy 1: Try standard pipeline (works for most models)
    try:
        logger.info(f"Strategy 1: Trying standard pipeline for {repo_id}")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            nlp = pipeline(
                "text2text-generation",
                model=repo_id,
                device=device,
                trust_remote_code=True,
                model_kwargs={"torch_dtype": torch.float32}
            )
        return nlp
    except Exception as e:
        logger.warning(f"Strategy 1 failed: {type(e).__name__}")
    
    # Strategy 2: Try with legacy tokenizer setting
    try:
        logger.info(f"Strategy 2: Trying with legacy tokenizer for {repo_id}")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            nlp = pipeline(
                "text2text-generation",
                model=repo_id,
                device=device,
                trust_remote_code=True,
                model_kwargs={"torch_dtype": torch.float32},
                tokenizer_kwargs={"legacy": True}
            )
        return nlp
    except Exception as e:
        logger.warning(f"Strategy 2 failed: {type(e).__name__}")
    
    # Strategy 3: Load model and tokenizer separately with error handling
    try:
        logger.info(f"Strategy 3: Loading model and tokenizer separately for {repo_id}")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            try:
                tokenizer = AutoTokenizer.from_pretrained(repo_id, trust_remote_code=True)
            except Exception as tok_err:
                logger.warning(f"Tokenizer loading failed, using base tokenizer: {type(tok_err).__name__}")
                # Use a base tokenizer that should work
                tokenizer = AutoTokenizer.from_pretrained("facebook/mbart-large-50")
            
            model = AutoModelForSeq2SeqLM.from_pretrained(
                repo_id,
                torch_dtype=torch.float32,
                trust_remote_code=True,
                device_map="auto" if device != -1 else None
            )
        
        # Create a simple wrapper that mimics pipeline output
        class SimpleSeq2SeqWrapper:
            def __init__(self, model, tokenizer, device):
                self.model = model
                self.tokenizer = tokenizer
                self.device = device
            
            def __call__(self, texts, max_length=128, num_beams=2):
                if isinstance(texts, str):
                    texts = [texts]
                    is_single = True
                else:
                    is_single = False
                
                results = []
                for text in texts:
                    try:
                        inputs = self.tokenizer(text, return_tensors="pt", max_length=512, truncation=True)
                        if self.device != -1:
                            inputs = {k: v.to(f"cuda:{self.device}") for k, v in inputs.items()}
                        
                        with torch.no_grad():
                            outputs = self.model.generate(
                                **inputs,
                                max_length=max_length,
                                num_beams=num_beams,
                                early_stopping=True
                            )
                        
                        decoded = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
                        results.append({"generated_text": decoded})
                    except Exception as gen_err:
                        logger.error(f"Generation error for text: {gen_err}")
                        results.append({"generated_text": text})
                
                return results if not is_single else results
        
        wrapper = SimpleSeq2SeqWrapper(model, tokenizer, device)
        return wrapper
    except Exception as e:
        logger.error(f"Strategy 3 failed: {type(e).__name__}: {e}")
        raise Exception(f"All loading strategies failed for {repo_id}: {e}")

def load_model(model_id):
    """Load a model from HuggingFace with caching and fallback strategies"""
    # Extract repo_id from URL if needed
    if model_id.startswith("http"):
        repo_id = "/".join(model_id.split("/")[-2:])
    else:
        repo_id = model_id
    
    if repo_id in MODEL_CACHE:
        logger.info(f"Using cached model: {repo_id}")
        return MODEL_CACHE[repo_id]
    
    try:
        logger.info(f"Loading model: {repo_id}")
        nlp = load_model_with_fallback(repo_id)
        MODEL_CACHE[repo_id] = nlp
        logger.info(f"Successfully loaded: {repo_id}")
        return nlp
    except Exception as e:
        logger.error(f"Error loading model {repo_id}: {e}")
        raise

def correct_text(text, model_id, max_length=128):
    """
    Correct Sinhala text using specified model
    
    Args:
        text: Input text (Sinhala sentence)
        model_id: HuggingFace model URL or ID
        max_length: Maximum length of generated text
    
    Returns:
        Corrected text
    """
    try:
        nlp = load_model(model_id)
        
        # Try with text generation
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                result = nlp(text, max_length=max_length, num_beams=2)
            
            if isinstance(result, list) and len(result) > 0:
                if 'generated_text' in result[0]:
                    return result[0]['generated_text']
            
            return text  # Fallback to original text
        except Exception as gen_error:
            logger.warning(f"Generation failed, returning input: {gen_error}")
            return text  # Fallback to input text
            
    except Exception as e:
        logger.error(f"Error correcting text: {e}")
        return f"Error: {str(e)}"

def batch_correct_texts(texts, model_id, batch_size=8):
    """
    Correct multiple texts using a model (for evaluation)
    
    Args:
        texts: List of input texts
        model_id: HuggingFace model URL or ID
        batch_size: Batch size for processing (smaller for stability)
    
    Returns:
        List of corrected texts
    """
    try:
        nlp = load_model(model_id)
        results = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    batch_results = nlp(batch, max_length=128, num_beams=2)
                
                # Extract generated texts
                for r in batch_results:
                    if isinstance(r, dict) and 'generated_text' in r:
                        results.append(r['generated_text'])
                    else:
                        # Fallback: return original text
                        idx = len(results)
                        if idx < len(batch):
                            results.append(batch[idx])
            except Exception as batch_error:
                logger.warning(f"Batch processing error, using input texts: {batch_error}")
                # Fallback: return original texts for this batch
                results.extend(batch)
        
        return results
    except Exception as e:
        logger.error(f"Error in batch correction: {e}")
        # Fallback: return input texts
        return texts

def get_model_name(model_url):
    """Extract model name from URL"""
    return model_url.split('/')[-1]
