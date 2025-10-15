# Quick Start Guide

Get the Thoughtful AI Support Agent running in under 5 minutes!

## 🚀 One-Line Setup

```bash
python setup.py && streamlit run app.py
```

## 📋 Step-by-Step Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `streamlit` - Web UI framework
- `sentence-transformers` - Semantic similarity matching
- `numpy` - Numerical operations
- `torch` - Deep learning framework (required by sentence-transformers)

### 2. Run the Application

**Option A: Web Interface (Recommended)**
```bash
streamlit run app.py
```
Opens in your browser at http://localhost:8501

**Option B: Command Line Interface**
```bash
python cli.py
```
Simple terminal-based chat interface

### 3. Test the Agent

```bash
python test_agent.py
```
Runs comprehensive tests to verify functionality

## 💡 Example Questions to Try

Once running, try asking:

1. **About EVA:**
   - "What does EVA do?"
   - "Tell me about eligibility verification"

2. **About CAM:**
   - "What is the claims processing agent?"
   - "How does CAM work?"

3. **About PHIL:**
   - "What does PHIL do?"
   - "Tell me about payment posting"

4. **General:**
   - "What are the benefits of Thoughtful AI's agents?"
   - "Tell me about Thoughtful AI's agents"

5. **Unrelated (to see fallback):**
   - "What's the weather?"
   - "Tell me a joke"

## 🎯 How It Works

1. **You ask a question** → User types in chat or CLI
2. **AI finds best match** → Uses semantic similarity (not just keywords!)
3. **Shows answer + confidence** → Displays how confident it is (High/Medium/Low)
4. **Graceful fallback** → If question doesn't match, provides helpful guidance

## 📊 Understanding Confidence Scores

- **High (≥70%)**: 🟢 Excellent match - answer is highly relevant
- **Medium (50-70%)**: 🟡 Good match - answer is likely relevant
- **Low (<50%)**: 🔴 Poor match - fallback response provided

## 🔧 Troubleshooting

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "File not found: data.json"
Make sure you're running from the project directory where `data.json` exists.

### Streamlit won't start
```bash
streamlit --version  # Verify installation
streamlit run app.py --server.port 8502  # Try different port
```

### Model download issues
First run downloads ~90MB model from HuggingFace. Requires internet connection.

## 🎨 Features

✅ Semantic search (understands meaning, not just keywords)  
✅ Confidence scoring  
✅ Beautiful web UI with chat history  
✅ CLI alternative for terminal users  
✅ Comprehensive error handling  
✅ Fallback responses for out-of-scope questions  
✅ Clean, maintainable code  

## 📁 Project Structure

```
thoughtful-ai-agent/
│
├── app.py              # Streamlit web interface
├── cli.py              # Command-line interface
├── agent.py            # Core AI agent logic
├── data.json           # Knowledge base (Q&A pairs)
├── test_agent.py       # Test suite
├── setup.py            # Setup script
├── requirements.txt    # Python dependencies
├── README.md           # Full documentation
└── QUICKSTART.md       # This file
```

## 🚢 Deployment Options

### Streamlit Cloud (Easiest)
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy!

### Repl.it
1. Upload files to Repl.it
2. Set run command: `streamlit run app.py`
3. Share the link

### Local Network
```bash
streamlit run app.py --server.address 0.0.0.0
```
Access from other devices on your network.

## 🎓 Next Steps

1. ✅ Run the app and try it out
2. ✅ Read the full README.md for detailed documentation
3. ✅ Run tests with `python test_agent.py`
4. ✅ Customize by editing `data.json` with more Q&A pairs
5. ✅ Adjust similarity threshold in `agent.py` (line 24)

---

**Need help?** Check README.md for full documentation.

