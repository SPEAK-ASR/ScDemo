# 🇱🇰 Sinhala Spelling Correction Demo

A Streamlit application for demonstrating Sinhala spelling correction across 21 different pre-trained models.

## 🎯 Features

- **Interactive Demo**: Input Sinhala text with spelling errors and see real-time corrections
- **Model Selection**: Choose from 21 fine-tuned Sinhala spelling correction models
- **Performance Evaluation**: Benchmark all models against a dataset of 599 test samples
- **Detailed Metrics**: Compare models using Accuracy, WER (Word Error Rate), and CER (Character Error Rate)
- **Visual Analytics**: Charts and tables showing model performance comparisons

## 📊 Models Included

The application includes 21 models from the [SPEAK-PP](https://huggingface.co/SPEAK-PP) organization:

- **T5 Variants**: mt5-small, mT5-base (with various dataset configurations)
- **mBART Models**: mBART-large-50 (with different training setups)
- **mBERT**: Multilingual BERT fine-tuned for spelling correction
- **LoRA Models**: Parameter-efficient variants using LoRA adaptation

## 📈 Evaluation Metrics

- **Accuracy**: Percentage of exact matches between corrected and reference text
- **WER (Word Error Rate)**: Word-level Levenshtein distance (lower is better)
- **CER (Character Error Rate)**: Character-level Levenshtein distance (lower is better)

## 🚀 Quick Start

### Local Deployment

1. **Clone and setup**:
   ```bash
   cd ScDemo
   pip install -r requirements.txt
   ```

2. **Run the app**:
   ```bash
   streamlit run app.py
   ```

3. **Access**: Open http://localhost:8501 in your browser

### Hugging Face Spaces Deployment

1. Create a new Space on Hugging Face
2. Select **Streamlit** as the SDK
3. Upload these files:
   - `app.py`
   - `inference.py`
   - `evaluation.py`
   - `requirements.txt`
   - `models.txt`
   - `prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv`
4. HF Spaces will automatically run `streamlit run app.py`

## 📁 File Structure

```
ScDemo/
├── app.py                                              # Main Streamlit application
├── inference.py                                        # Model loading and inference utilities
├── evaluation.py                                       # Evaluation metrics and batch processing
├── models.txt                                          # List of 21 model URLs
├── prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv  # Test dataset
├── requirements.txt                                    # Python dependencies
├── README.md                                           # This file
└── .gitignore                                          # Git ignore patterns
```

## 💡 Usage Guide

### Demo Tab
1. Select a model from the dropdown in the sidebar
2. Enter a Sinhala sentence with spelling errors in the input box
3. The corrected output appears in real-time on the right

### Statistics Tab
1. Click "Evaluate All Models" to run evaluation on all 21 models
2. Results are cached in `evaluation_cache.csv` for future use
3. View:
   - Performance table sorted by accuracy
   - Top 5 models by accuracy (bar chart)
   - WER vs CER trade-off analysis
   - Best scores for each metric

### About Tab
Information about the dataset, models, and metrics

## 🔧 Technical Details

### Dependencies
- **streamlit**: Web UI framework
- **pandas**: Data manipulation
- **torch**: Deep learning framework
- **transformers**: Model loading and inference
- **plotly**: Interactive visualizations
- **jiwer**: Evaluation metrics (WER, CER)

### Performance Considerations

- **Model Caching**: Models are cached in memory after first load for faster subsequent inference
- **Evaluation Time**: Full evaluation of 21 models takes ~5-10 minutes depending on hardware
- **GPU Support**: Automatically detects and uses GPU if available (CUDA)
- **Batch Processing**: Uses batching for evaluation to optimize memory usage

### Memory Requirements

- **Minimum**: ~4GB RAM (CPU inference)
- **Recommended**: 8GB+ RAM or GPU with 6GB+ VRAM

## 📝 Dataset Information

- **Total Samples**: 599
- **Format**: CSV with two columns:
  - `prediction`: Sinhala text from ASR (may contain spelling errors)
  - `reference`: Correct Sinhala text (reference standard)
- **Source**: YouTube Sinhala ASR predictions

## 🐛 Troubleshooting

### Model Loading Errors
- Check internet connection (models are downloaded from Hugging Face)
- Ensure you have sufficient disk space for model files
- Try clearing cache: `rm -rf ~/.cache/huggingface/`

### Out of Memory
- Use CPU instead of GPU (slower but uses less memory)
- Reduce batch size in `evaluation.py` if needed
- Close other applications to free up memory

### Slow Inference
- GPU acceleration is recommended for faster inference
- First inference with a model is slower due to loading/compilation
- Subsequent inferences are faster due to caching

## 📄 License

Dataset and models are from SPEAK-PP organization on Hugging Face.

## 🤝 Contributing

To improve this demo:
1. Add more metrics in `evaluation.py`
2. Improve UI/UX in `app.py`
3. Optimize performance in `inference.py`

## 📞 Support

For issues with:
- **Models**: Visit [SPEAK-PP](https://huggingface.co/SPEAK-PP) on Hugging Face
- **Streamlit**: Check [Streamlit documentation](https://docs.streamlit.io/)
- **Transformers**: See [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers/)
