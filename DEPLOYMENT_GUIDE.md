# Deployment Guide: Sinhala Spelling Correction Demo

## 🚀 Deploying to Hugging Face Spaces

### Step 1: Create a New Space on Hugging Face

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Fill in the details:
   - **Owner**: Your username or organization
   - **Space name**: `sinhala-spelling-correction` (or your preferred name)
   - **License**: Choose appropriate license (e.g., MIT, Apache 2.0)
   - **Select the SDK**: Choose **Streamlit**
4. Click "Create space"

### Step 2: Upload Files

After creating the space, you'll be redirected to the space page. Upload the following files:

**Essential Files** (must have):
- `app.py` - Main application
- `inference.py` - Model loading utilities
- `evaluation.py` - Evaluation metrics
- `requirements.txt` - Python dependencies
- `models.txt` - List of model URLs
- `prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv` - Test dataset

**Optional Files** (recommended):
- `README.md` - Documentation
- `.gitignore` - Git configuration
- `setup_check.py` - Setup validation script

### Step 3: Configure Space Settings

1. Go to Space Settings
2. Under **Owner**, select your profile/organization
3. Under **SDK**, confirm **Streamlit** is selected
4. Under **Hardware**, select:
   - **Free** (CPU, ~3.5GB RAM)
   - **GPU-small** (NVIDIA T4, recommended for faster inference)

### Step 4: Wait for Build and Launch

- HF Spaces will automatically install dependencies from `requirements.txt`
- Application starts with `streamlit run app.py`
- After ~2-3 minutes, your space will be live at:
  - `https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction`

---

## 💻 Local Development Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- ~4GB RAM (CPU) or GPU with 6GB+ VRAM

### Installation Steps

1. **Clone/Navigate to repository**:
   ```bash
   cd ScDemo
   ```

2. **Create virtual environment** (recommended):
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run validation** (optional):
   ```bash
   python setup_check.py
   ```

5. **Start the application**:
   ```bash
   streamlit run app.py
   ```

6. **Access the app**:
   - Opens automatically at `http://localhost:8501`
   - Or navigate to that URL in your browser

---

## 🔧 Configuration

### Streamlit Configuration

The app uses default Streamlit settings. To customize, create `.streamlit/config.toml`:

```toml
[client]
showErrorDetails = true

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"

[server]
maxUploadSize = 200
```

### Environment Variables (HF Spaces)

For HF Spaces deployment, no special environment variables are needed. However, you can set:
- `HF_TOKEN`: For private model access (if using private models)
- `CUDA_VISIBLE_DEVICES`: To specify GPU devices

---

## 📊 Performance Optimization

### Hardware Recommendations

| Task | RAM | GPU | Time |
|------|-----|-----|------|
| Single inference | 2GB | CPU | 2-5 sec |
| Single inference | 2GB | GPU (T4) | 0.5-1 sec |
| Full evaluation (21 models) | 8GB+ | CPU | 30+ min |
| Full evaluation (21 models) | 8GB | GPU (T4) | 10-15 min |

### Tips for Better Performance

1. **Use GPU**: HF Space GPU-small (T4) is recommended
2. **Cache Results**: Evaluation results are automatically cached in `evaluation_cache.csv`
3. **Model Caching**: Models are cached in memory after first load
4. **Batch Processing**: Evaluation uses batch processing for efficiency

---

## 🐛 Troubleshooting

### Issue: "Model not found"
- **Cause**: Network issue or model server down
- **Solution**: Check internet connection, try again later

### Issue: "Out of memory"
- **Cause**: Insufficient RAM for models
- **Solution**: Use GPU (better memory management) or reduce batch size

### Issue: "Streamlit not found"
- **Cause**: Dependencies not installed
- **Solution**: Run `pip install -r requirements.txt`

### Issue: Very slow inference
- **Cause**: Using CPU for large models
- **Solution**: Upgrade to GPU hardware in HF Spaces or run locally on GPU

### Issue: Files not found
- **Cause**: Incorrect file paths
- **Solution**: Ensure all files are in the same directory as `app.py`

---

## 📋 File Checklist

Before deploying to HF Spaces, verify:

- [ ] `app.py` - Main Streamlit application
- [ ] `inference.py` - Model loading code
- [ ] `evaluation.py` - Evaluation metrics code
- [ ] `requirements.txt` - All dependencies listed
- [ ] `models.txt` - 21 model URLs (one per line)
- [ ] `prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv` - CSV dataset
- [ ] `README.md` - Documentation
- [ ] `.gitignore` - Git ignore file

---

## 📝 Testing Checklist

After deployment:

1. [ ] App loads without errors
2. [ ] Model dropdown shows 21 models
3. [ ] Can select and load a model
4. [ ] Single text correction works
5. [ ] Statistics tab loads (no cache yet)
6. [ ] Can click "Evaluate All Models" button
7. [ ] About tab displays properly

---

## 🔗 Useful Links

- **HF Spaces Documentation**: https://huggingface.co/docs/hub/spaces
- **Streamlit Documentation**: https://docs.streamlit.io/
- **Transformers Documentation**: https://huggingface.co/docs/transformers/
- **SPEAK-PP Models**: https://huggingface.co/SPEAK-PP

---

## 📞 Support

For issues:
1. Check [Streamlit Documentation](https://docs.streamlit.io/)
2. Check [HF Spaces Documentation](https://huggingface.co/docs/hub/spaces)
3. Review the [README.md](README.md) in this repository
4. Check individual model pages on SPEAK-PP organization

---

## 🎯 Next Steps

After successful deployment:

1. **Share your space**: Copy the Space URL and share with others
2. **Monitor usage**: Check space metrics for insights
3. **Iterate**: Improve the app based on user feedback
4. **Contribute**: Share improvements back to the community
