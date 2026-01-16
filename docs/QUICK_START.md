# Quick Reference Guide

> **For absolute beginners**: This is your fast-track guide to understanding and running the project.

---

## 🚀 I Just Want to Run It!

```bash
# Step 1: Train the AI model (one-time, takes 2 minutes)
cd ml
pip install -r requirements.txt
python train_model.py

# Step 2: Start the backend server
cd ../backend
pip install -r requirements.txt
uvicorn main:app --reload

# Step 3: Install Chrome extension
# Open Chrome → chrome://extensions/
# Enable "Developer mode" (top-right)
# Click "Load unpacked" → Select extension/ folder
#Done!
```

---

## ❓ Common Questions

### "What is this project?"
An AI that detects fake job postings automatically as you browse job sites.

### "Do I need to know ML/AI?"
No! The ML model is already designed. You can contribute to the extension, docs, or testing.

### "What if I don't know Python/JavaScript?"
You can still contribute! Try:
- Improving documentation
- Testing on different job sites
- Creating demo screenshots/GIFs
- Reporting bugs

### "How do I contribute?"
1. Fork the repo
2. Pick a "good-first-issue" from Issues tab
3. Make your changes
4. Submit a Pull Request
We'll guide you through it!

---

## 🏗️ Project Structure (Simple Explanation)

```
dataset/        ← Training data (job postings with labels)
ml/             ← AI training code (run once to create model)
models/         ← Trained AI model (created automatically)
backend/        ← API server (sends predictions to extension)
extension/      ← Chrome extension (what users see)
docs/           ← Guides and documentation
```

---

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'sklearn'"
```bash
pip install -r ml/requirements.txt
```

### "Model files not found"
You forgot to train the model! Run:
```bash
cd ml
python train_model.py
```

### "Badge doesn't appear on job posting"
1. Check if backend is running: http://localhost:8000/health
2. Check browser console for errors (F12)
3. Try refreshing the page

### "API returns 404"
Make sure you're running from the `backend/` directory:
```bash
cd backend
uvicorn main:app --reload
```

---

## 📚 Learning Resources

**New to Python?**
- [Python.org Tutorial](https://docs.python.org/3/tutorial/)
- [Codecademy Python](https://www.codecademy.com/learn/learn-python-3)

**New to JavaScript?**
- [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
- [JavaScript.info](https://javascript.info/)

**New to Chrome Extensions?**
- [Official Chrome Extension Docs](https://developer.chrome.com/docs/extensions/)
- [Extension Tutorial](https://developer.chrome.com/docs/extensions/mv3/getstarted/)

**New to Git/GitHub?**
- [GitHub Hello World](https://guides.github.com/activities/hello-world/)
- [First Contributions](https://github.com/firstcontributions/first-contributions)

---

## 🎯 Next Steps

1. ✅ **Got it running?** Star the repo and share with friends!
2. ✅ **Want to contribute?** Check out [CONTRIBUTING.md](../CONTRIBUTING.md)
3. ✅ **Found a bug?** Report it in [Issues](https://github.com/yourusername/fake-job-detector/issues)
4. ✅ **Have questions?** Ask in [Discussions](https://github.com/yourusername/fake-job-detector/discussions)

---

**Remember**: Every expert was once a beginner. Don't be afraid to ask questions! 🚀
