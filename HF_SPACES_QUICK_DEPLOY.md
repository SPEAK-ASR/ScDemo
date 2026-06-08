# 🚀 DEPLOY TO HUGGING FACE SPACES - STEP BY STEP GUIDE

## ⏱️ Total Time: ~5-10 minutes to deploy, ~2-3 minutes for HF to build

---

## 📋 CHECKLIST - What You Need

Before starting, ensure you have:
- [ ] A Hugging Face account (free at https://huggingface.co)
- [ ] All files from ScDemo directory ready
- [ ] Internet connection

---

## 🎯 STEP 1: Create New Space on Hugging Face (2 minutes)

### 1.1 Go to Hugging Face Spaces
- Open browser: https://huggingface.co/spaces
- Click **"Create new Space"** (orange button, top right)

### 1.2 Fill in Space Details
Fill out the form with:

```
Owner:           Your Username (usually pre-selected)
Space name:      sinhala-spelling-correction
License:         MIT (click dropdown, select it)
SDK:             Streamlit (IMPORTANT!)
```

Then click **"Create space"** button.

✅ **Space Created!** You'll be redirected to your new space.

---

## 📤 STEP 2: Upload Files to Your Space (3-5 minutes)

### 2.1 Find the Upload Option
On your space page, look for one of these:
- A **"Files"** tab at the top
- Or an **"Upload"** button/option
- Or drag-and-drop area

### 2.2 Upload These 6 Essential Files

Navigate to `d:\FYP repos\ScDemo\` and upload:

```
1. app.py
2. inference.py
3. evaluation.py
4. requirements.txt
5. models.txt
6. prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv
```

**Optional but Recommended:**
```
7. README.md  (for documentation)
```

### 2.3 Upload Method

**Method A: Web Upload (Easiest)**
1. Click upload area on space page
2. Select files from `d:\FYP repos\ScDemo\`
3. Upload all 6 files
4. Wait for upload to complete

**Method B: Git Push (Advanced)**
If familiar with Git:
```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
cd sinhala-spelling-correction
# Copy files from ScDemo/
git add .
git commit -m "Add spelling correction app"
git push
```

### ✅ Files Uploaded!

After uploading, HF automatically detects:
- ✅ `app.py` as entry point
- ✅ `requirements.txt` for dependencies
- ✅ Other Python files automatically included

---

## ⚙️ STEP 3: Configure Hardware (Optional but Recommended) (1-2 minutes)

### 3.1 Access Settings
On your space page, click **"Settings"** button (gear icon, top right)

### 3.2 Select Hardware

Under **"Hardware"** section, choose:

**Option A: Free (CPU)**
- Slower inference (2-5 sec per text)
- No cost
- ~3.5GB RAM
- ✅ Works fine for demo

**Option B: GPU-small (NVIDIA T4) - RECOMMENDED**
- Fast inference (0.5-1 sec per text)
- Small cost (~$0.50/day, only when running)
- Better for evaluation
- ⭐ Best experience

For this project, **Free tier works fine** if cost is a concern.

### 3.3 Save Settings
Just selecting hardware auto-saves.

---

## ⏳ STEP 4: Wait for Build & Launch (2-3 minutes)

### 4.1 Watch the Build
After uploading files, HF Spaces will:
1. ✅ Detect `requirements.txt`
2. ✅ Install all dependencies
3. ✅ Build the container
4. ✅ Start the app with `streamlit run app.py`

You'll see a **"Building"** status → **"Running"** status

### 4.2 Your Space is Live!

Once status shows **"Running"**, your space is LIVE!

Access it at:
```
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

### 4.3 Test the App
- Click the space URL
- Try Demo tab: input text, select model
- Try Statistics tab
- Try About tab

✅ **All Working?** Deployment Complete!

---

## 🎯 STEP 5: Share Your Space (1 minute)

### 5.1 Get the URL
Your space URL is:
```
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

### 5.2 Make it Public (Optional)
- In Settings, ensure "Private" is OFF
- This makes it publicly accessible
- Anyone with the URL can use it

### 5.3 Share
Copy the URL and share with:
- Team members
- Colleagues
- Social media
- Project documentation

---

## ✅ VERIFICATION CHECKLIST

Your deployment is successful if:

- [ ] Space shows "Running" status (green)
- [ ] Can access space at your URL
- [ ] Demo tab loads
  - [ ] Can select model from dropdown
  - [ ] Can input Sinhala text
  - [ ] Can get correction output
- [ ] Statistics tab shows "Evaluate All Models" button
- [ ] About tab displays content

---

## 🐛 TROUBLESHOOTING

### Issue: "Build Failed" or "Error"
**Solution**: 
1. Check all 6 files were uploaded
2. Check filenames match exactly (case-sensitive)
3. Delete and create new space, try again

### Issue: "Module not found" errors
**Solution**:
1. Ensure `requirements.txt` is uploaded
2. Wait longer for dependencies to install
3. Check dependency versions in requirements.txt

### Issue: Very slow inference
**Solution**:
1. You're using Free (CPU) tier
2. Upgrade to GPU-small in Settings for 10x speed
3. First inference with a model is slower (loading)

### Issue: "Out of memory" during evaluation
**Solution**:
1. Use GPU-small hardware instead of Free
2. Don't evaluate all models at once on CPU
3. Refresh and try again

### Issue: Missing CSV file
**Solution**:
1. Ensure the CSV file is uploaded
2. Filename must match exactly: 
   `prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv`
3. File must be in root directory (same as app.py)

---

## 📚 AFTER DEPLOYMENT

### Monitor Your Space
- HF Spaces shows usage statistics
- View errors in Logs section
- Check running time & costs

### Update Your Space
To update files:
1. Go to Files section
2. Replace files or add new ones
3. Changes take effect within seconds

### Stop Your Space
- Spaces auto-stop when idle
- Or click "Sleep" to stop manually
- Saves on costs

### Advanced: Set Up Auto-Restart
- In Settings, enable auto-restart
- Automatically restarts with new code changes
- Useful for continuous updates

---

## 📊 HARDWARE COMPARISON

| Feature | Free (CPU) | GPU-small (T4) |
|---------|-----------|----------------|
| Cost | Free | ~$0.50/day (when running) |
| Speed | 2-5 sec/text | 0.5-1 sec/text |
| Memory | 3.5GB | 12GB+ |
| Inference | Slower | 10x faster |
| Suitable for | Demo | Production |

---

## 🎓 WHAT HAPPENS AFTER UPLOAD

1. **HF detects `requirements.txt`**
   - Installs: streamlit, pandas, torch, transformers, plotly, jiwer

2. **HF looks for `app.py`**
   - Found! Runs: `streamlit run app.py`

3. **App loads**
   - Reads models.txt (21 models)
   - Loads CSV dataset
   - Ready for use

4. **First user access**
   - Models download from HuggingFace (first time only)
   - ~30 seconds for first model load
   - Subsequent accesses are instant

---

## ✨ YOUR SPACE IS NOW LIVE!

### Share with Others
```
Send them this URL:
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

They can immediately:
- Try spelling correction demo
- Test different models
- Compare model performance
- All without installing anything!

---

## 🎯 NEXT: How Others Use Your Space

**For Colleagues:**
1. Open your space URL
2. Select a model
3. Input Sinhala text
4. Get corrections instantly

**For Research:**
1. Go to Statistics tab
2. Click "Evaluate All Models"
3. Wait 10-15 minutes (GPU) or 30+ min (CPU)
4. See which model performs best

**For Presentations:**
- Just share the URL
- Works on any device with browser
- No installation needed
- Live demo to impress!

---

## 📞 HELP & SUPPORT

### Space Not Building?
- Check HF Spaces status: https://status.huggingface.co
- Verify all files uploaded correctly
- Try creating a new space

### App Not Loading?
- Wait 5 minutes (first build can take time)
- Refresh browser (Ctrl+R or Cmd+R)
- Check browser console for errors

### Inference Errors?
- Check internet connection (needs HF Hub access)
- Verify models.txt file uploaded
- Check error message in space Logs tab

### Still Stuck?
- Read full guide: See DEPLOYMENT_GUIDE.md in project
- HF Spaces Docs: https://huggingface.co/docs/hub/spaces
- Project README: See README.md in your project

---

## 🚀 YOU'RE DONE!

Your Sinhala Spelling Correction Demo is now live on Hugging Face Spaces!

### Summary of What You Did:
1. ✅ Created HF Space
2. ✅ Uploaded 6 files
3. ✅ Selected hardware
4. ✅ Waited for build
5. ✅ Got live URL
6. ✅ Shared with world!

### What Others Can Do:
- ✅ Try spelling correction instantly
- ✅ Compare 21 models
- ✅ See performance metrics
- ✅ All without installing anything!

---

## 📊 QUICK REFERENCE

| Task | Time | Method |
|------|------|--------|
| Create space | 1 min | Web form |
| Upload files | 3-5 min | Web upload |
| Configure hardware | 1 min | Settings |
| Build | 2-3 min | Auto |
| **Total** | **~7-10 min** | Easy! |

---

**Your Space URL:**
```
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

**Share this URL with anyone to let them use your app!**

✨ **Congratulations! Your app is now live!** ✨
