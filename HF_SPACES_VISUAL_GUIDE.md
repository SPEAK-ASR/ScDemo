# 🚀 HUGGING FACE SPACES DEPLOYMENT - VISUAL STEP-BY-STEP GUIDE

## 5 EASY STEPS (10 minutes total)

---

## ✅ STEP 1: Create Your Space (1-2 minutes)

### What to do:
1. Go to: **https://huggingface.co/spaces**
2. Click **"Create new Space"** button (orange, top right)

### What you'll see:
```
┌─────────────────────────────────────────┐
│  Create a new Space                     │
├─────────────────────────────────────────┤
│                                         │
│  Owner:        [Your Username ✓]       │
│  Space name:   [___________________]   │
│  License:      [MIT ▼]                 │
│  SDK:          [Streamlit ▼] ← IMPORTANT│
│                                         │
│  ☑ Private (optional)                  │
│                                         │
│            [Create space]               │
│                                         │
└─────────────────────────────────────────┘
```

### Fill in:
- **Owner**: Your username (pre-selected)
- **Space name**: `sinhala-spelling-correction`
- **License**: MIT
- **SDK**: **Streamlit** (⭐ MUST BE STREAMLIT)

### Then click: **"Create space"**

✅ **DONE! Your space is created!**

---

## ✅ STEP 2: Upload Your Files (3-5 minutes)

### You'll be on your space page. Look for:
- **"Files"** tab at the top, OR
- **"Upload"** button, OR
- **Drag & drop** area

### Files to Upload from `d:\FYP repos\ScDemo\`:

**REQUIRED (6 files):**
```
1. app.py                                    ← Main app
2. inference.py                              ← Model utilities
3. evaluation.py                             ← Metrics
4. requirements.txt                          ← Dependencies
5. models.txt                                ← Model list
6. prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv  ← Data
```

**OPTIONAL but RECOMMENDED:**
```
7. README.md                                 ← Documentation
```

### Upload Steps:

**Method A - Web Upload (Easiest):**

1. Click **"Files"** tab on space page
2. Look for upload area or button
3. Click to select files
4. Navigate to: `d:\FYP repos\ScDemo\`
5. Select all 6 required files
6. Click **Open** or **Upload**
7. Wait for upload to finish

**Visual:**
```
Your Space Page
├── Files [TAB] ← Click here
├── Settings
└── ...

Files View:
┌──────────────────────────────┐
│  Drop files here or click    │
│  to upload from your PC      │
└──────────────────────────────┘

Select files from:
d:\FYP repos\ScDemo\
  ✓ app.py
  ✓ inference.py
  ✓ evaluation.py
  ✓ requirements.txt
  ✓ models.txt
  ✓ prediction_youtube-sinhala-asr...csv
```

✅ **Files uploaded!** You'll see them listed.

---

## ✅ STEP 3: Automatic Build Starts (2-3 minutes)

### What Happens Automatically:

After files upload, HF Spaces will:

```
Status Timeline:
├─ "Building..." (1-2 min)
│  └─ Installing dependencies from requirements.txt
│     └─ streamlit
│     └─ pandas
│     └─ torch
│     └─ transformers
│     └─ plotly
│     └─ jiwer
│
├─ "Building..." (1-2 min)
│  └─ Preparing container
│
└─ "Running ✅" (READY!)
   └─ App started with: streamlit run app.py
```

You can watch the build logs if you want details.

### ⏳ Wait Time:
- First time: 2-3 minutes
- Subsequent updates: 30-60 seconds

✅ **When status shows "Running" (green) - YOU'RE LIVE!**

---

## ✅ STEP 4: Configure Hardware (OPTIONAL, ~1 minute)

### Why Configure Hardware?
- **Free (CPU)**: Slow but free
- **GPU-small (T4)**: Fast, ~$0.50/day when running

### How to Configure:

1. On your space page, click **Settings** (gear icon)
2. Scroll to **Hardware** section
3. Choose:

```
☐ CPU        (Free, Slow, 2-5 sec/text)
☑ GPU-small  (Small cost, Fast, 0.5-1 sec/text) ← RECOMMENDED
☐ GPU-medium (Higher cost, Faster)
```

**Recommendation:**
- For Demo: **Free tier** is fine
- For Best Performance: **GPU-small** gives 10x speed
- For Production: **GPU-small** recommended

4. Click outside or Save settings

✅ **Hardware configured!**

---

## ✅ STEP 5: Test Your Space (1-2 minutes)

### Your Space is Now LIVE at:
```
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

### Test It:

1. **Click your space URL** (or wait for auto-redirect)

2. **You should see:**
   ```
   🇱🇰 Sinhala Spelling Correction Demo
   
   [Model Dropdown] ← Click to select model
   
   [Three tabs: Demo | Statistics | About]
   ```

3. **Test Demo Tab:**
   - Select a model (dropdown in left sidebar)
   - Enter Sinhala text
   - See corrected output
   - ✅ Should work instantly

4. **Test Statistics Tab:**
   - See "Evaluate All Models" button
   - (You can run later, takes 10-15 min)
   - ✅ Should load fine

5. **Test About Tab:**
   - Should show documentation
   - ✅ Should display correctly

✅ **All working? YOU'RE DONE!**

---

## 🎉 YOUR SPACE IS LIVE!

### Your Space URL:
```
https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction
```

### Copy & Share:
Send this URL to colleagues, and they can:
- Try spelling correction immediately
- Test different models
- Evaluate performance
- **No installation needed!**

---

## 📸 WHAT YOU'LL SEE (Screenshots Description)

### Main App View:
```
┌─────────────────────────────────────────────────────┐
│ 🇱🇰 Sinhala Spelling Correction Demo              │
│                                                     │
│ ┌─── SIDEBAR ──────┐  ┌── MAIN AREA ──────────────┐
│ │                  │  │                            │
│ │ Select Model:    │  │ [Demo | Statistics|About] │
│ │ ☑ 1. mbert-... │  │                            │
│ │ ☐ 2. mt5-small  │  │ DEMO TAB:                 │
│ │ ☐ 3. mBART...   │  │                            │
│ │ [More models]   │  │ Input:  [_____________]   │
│ │                  │  │                            │
│ │                  │  │ Output: _______________   │
│ │                  │  │                            │
│ └──────────────────┘  └────────────────────────────┘
```

---

## 📊 QUICK REFERENCE TABLE

| Step | Task | Time | How |
|------|------|------|-----|
| 1 | Create Space | 1-2 min | Fill form, click Create |
| 2 | Upload Files | 3-5 min | Click Files, select files |
| 3 | Build (Auto) | 2-3 min | Wait for "Running" status |
| 4 | Configure (Opt) | 1 min | Settings → Hardware |
| 5 | Test | 1-2 min | Try Demo tab |
| **TOTAL** | **DEPLOY** | **~10 min** | **Easy!** |

---

## 🎯 COMMON QUESTIONS

### Q: Where do I get the files to upload?
**A:** All files are in: `d:\FYP repos\ScDemo\`

### Q: Can I upload files without GitHub?
**A:** Yes! Use web upload (easiest). No Git needed.

### Q: How much does it cost?
**A:** Free tier is completely free. GPU-small is ~$0.50/day (only when space is running).

### Q: How long does build take?
**A:** 2-3 minutes for first build. Subsequent updates: 30-60 seconds.

### Q: Can others access my space?
**A:** Yes! Share the URL. Anyone can use it without installing anything.

### Q: Can I update the code later?
**A:** Yes! Just replace files in the Files tab. Auto-rebuilds.

### Q: What if something breaks?
**A:** Check the Logs tab for errors. Usually can fix by re-uploading files.

---

## ✅ VERIFICATION CHECKLIST

Your deployment is successful when:

- [ ] Space created on HF
- [ ] 6 files uploaded successfully
- [ ] Build shows "Running ✅" status
- [ ] Space URL is accessible
- [ ] Demo tab loads without errors
- [ ] Can select model from dropdown
- [ ] Can input text and get output
- [ ] Statistics tab loads
- [ ] About tab displays content

---

## 🚀 YOU'RE DONE!

### What Happened:
✅ Created free Hugging Face Space  
✅ Uploaded your Sinhala spelling correction app  
✅ HF Spaces auto-built your app  
✅ App is now live and public  

### What's Next:
- 🔗 Copy your space URL
- 👥 Share with colleagues
- 💬 They can use it immediately
- 📊 They can evaluate models
- 🎉 All without installing anything!

---

## 📞 IF SOMETHING GOES WRONG

### Build Failed?
1. Check all 6 files are uploaded
2. Check file names exactly match (case-sensitive)
3. Delete space and try again

### App Won't Load?
1. Wait 5 minutes (first build slower)
2. Refresh browser page
3. Check space Logs tab for errors

### Inference Too Slow?
1. You're on Free (CPU) tier
2. Upgrade to GPU-small in Settings
3. Gets 10x faster

### Still Stuck?
- See: `DEPLOYMENT_GUIDE.md` in project
- HF Docs: https://huggingface.co/docs/hub/spaces

---

## 🎊 FINAL SUMMARY

**Total Time: ~10 minutes**

**Steps:**
1. Create Space on HF (1 min)
2. Upload 6 files (5 min)
3. Wait for auto-build (3 min)
4. Test (1 min)

**Result:**
- Live app at: `https://huggingface.co/spaces/YOUR_USERNAME/sinhala-spelling-correction`
- Public accessible
- Free (or small cost for GPU)
- Shareable with anyone

---

**🚀 GO LIVE IN 10 MINUTES!**

Start here: https://huggingface.co/spaces
