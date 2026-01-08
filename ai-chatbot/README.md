# Practical 3: AI Chatbot with Custom Knowledge

## 📋 Objective
Build an AI chatbot that can answer questions from both custom uploaded data (company FAQ) and general world knowledge.

## 🎯 Task Requirements
- ✅ Create chatbot using AI technology
- ✅ Upload custom knowledge base (FAQ document)
- ✅ Configure for hybrid responses (custom + general knowledge)
- ✅ Provide working chatbot interface and screenshots

---

## 🚀 Quick Start (Local Solution)

### 1. Install Dependencies

```bash
cd ai-chatbot/local
pip install -r requirements.txt
```

**Note**: First run will download the embedding model (~80MB). Requires internet connection for initial setup.

### 2. Run the Chatbot

```bash
python chatbot_local.py
```

The chatbot will:
- Load the TechFlow Solutions FAQ knowledge base
- Create embeddings and vector store
- Launch a web interface at `http://127.0.0.1:7860`

### 3. Open Your Browser

Navigate to `http://127.0.0.1:7860` to interact with the chatbot.

---

## 💡 How It Works

### RAG (Retrieval Augmented Generation) Architecture

```
User Question
     ↓
[Embedding Model] → Convert question to vector
     ↓
[Vector Database] → Find similar content from FAQ
     ↓
[Retrieved Context] → Relevant FAQ sections
     ↓
[Response Generator] → Generate answer using context
     ↓
User Answer
```

### Hybrid Knowledge System

**Custom Knowledge (TechFlow FAQ)**:
- Pricing plans and billing
- Account management
- Features and integrations
- Support information
- Security and compliance

**General Knowledge**:
- Technology concepts (AI, cloud computing, etc.)
- Business topics
- General world knowledge

---

## 📊 Features

### ✅ Implemented Features

1. **Custom Knowledge Base**
   - 10,000+ word TechFlow Solutions FAQ
   - Covers all major topics: pricing, features, support, security
   - Automatically indexed and searchable

2. **Semantic Search**
   - Uses sentence transformers for embeddings
   - Finds relevant information even with different wording
   - Returns top 3 most relevant passages

3. **Hybrid Responses**
   - Answers TechFlow-specific questions from FAQ
   - Handles general knowledge questions
   - Clearly indicates source of information

4. **Web Interface**
   - Clean, modern Gradio UI
   - Chat history
   - Example questions
   - Real-time responses

5. **Local & Private**
   - Runs completely on your machine
   - No data sent to external servers (except initial model download)
   - No API keys required for basic functionality

---

## 🧪 Testing the Chatbot

### Custom Knowledge Questions

Try asking:
- "What pricing plans do you offer?"
- "How do I reset my password?"
- "Do you have a mobile app?"
- "What are your support hours?"
- "Is my data secure?"

**Expected**: Detailed answers from the TechFlow FAQ with source attribution.

### General Knowledge Questions

Try asking:
- "What is artificial intelligence?"
- "Explain cloud computing"
- "What is machine learning?"

**Expected**: General knowledge answers with note that it's not from TechFlow docs.

### Test Questions

See [demo_questions.md](demo_questions.md) for a comprehensive list of test questions.

---

## 📁 Project Structure

```
ai-chatbot/
├── data/
│   └── company_faq.txt          # TechFlow Solutions FAQ (10,000+ words)
├── local/
│   ├── chatbot_local.py         # Main chatbot application
│   ├── requirements.txt         # Python dependencies
│   └── embeddings/              # Vector database (created on first run)
├── azure/
│   └── setup_guide.md           # Azure AI Studio setup guide
├── demo_questions.md            # Test questions
└── README.md                    # This file
```

---

## 🔧 Technical Details

### Technology Stack

- **LangChain**: RAG framework
- **ChromaDB**: Vector database for embeddings
- **Sentence Transformers**: Local embedding model (all-MiniLM-L6-v2)
- **Gradio**: Web UI framework
- **Python 3.8+**: Runtime environment

### Knowledge Base Processing

1. **Text Splitting**: FAQ split into 1000-character chunks with 200-character overlap
2. **Embedding**: Each chunk converted to 384-dimensional vector
3. **Indexing**: Vectors stored in ChromaDB for fast similarity search
4. **Retrieval**: Top-k similar chunks retrieved for each question

### Response Generation

- **Custom Knowledge**: Uses retrieved context from FAQ
- **General Knowledge**: Falls back to predefined responses or general knowledge
- **Source Attribution**: Clearly indicates whether answer is from FAQ or general knowledge

---

## 🎨 Azure AI Studio Solution (Optional)

For the Azure implementation, see [azure/setup_guide.md](azure/setup_guide.md).

### Steps:
1. Create Azure AI Studio resource
2. Create new chatbot project
3. Upload `data/company_faq.txt` as knowledge base
4. Configure chatbot settings
5. Test and deploy
6. Capture screenshots

---

## 📸 Screenshots & Deliverables

### Required Deliverables

1. **Working Chatbot** ✅
   - Local: `http://127.0.0.1:7860`
   - Azure: (when configured)

2. **Screenshots** (to be captured):
   - [ ] Chatbot interface
   - [ ] Custom knowledge question + response
   - [ ] General knowledge question + response
   - [ ] Chat history showing both types

3. **Custom Knowledge Base** ✅
   - [company_faq.txt](data/company_faq.txt)

4. **Documentation** ✅
   - This README
   - Demo questions
   - Setup guide

---

## 🐛 Troubleshooting

### Model Download Issues

If embedding model download fails:
```bash
# Set HuggingFace cache directory
set HF_HOME=C:\Users\username\.cache\huggingface
python chatbot_local.py
```

### Port Already in Use

If port 7860 is busy:
```python
# Edit chatbot_local.py, change port:
demo.launch(server_port=7861)  # Use different port
```

### Import Errors

Ensure all dependencies are installed:
```bash
pip install --upgrade langchain langchain-community chromadb sentence-transformers gradio
```

### Slow Performance

- First run is slower (downloads model + creates embeddings)
- Subsequent runs are faster (uses cached embeddings)
- Consider using GPU for faster embedding creation

---

## 🔄 Extending the Chatbot

### Add More Documents

```python
# Add PDFs, Word docs, or more text files to data/
# Modify chatbot_local.py to load multiple files
```

### Improve Responses

```python
# Add OpenAI API key for better responses:
# Set environment variable: OPENAI_API_KEY=your_key
# Uncomment OpenAI LLM in chatbot_local.py
```

### Custom Styling

```python
# Modify Gradio theme in chatbot_local.py:
demo = gr.Blocks(theme=gr.themes.Glass())  # Try different themes
```

---

## 📚 Additional Resources

- **LangChain Documentation**: https://python.langchain.com/
- **Gradio Documentation**: https://www.gradio.app/docs/
- **ChromaDB Documentation**: https://docs.trychroma.com/
- **Azure AI Studio**: https://azure.microsoft.com/en-us/products/ai-studio

---

## ✅ Practical Requirements Met

| Requirement | Status | Implementation |
|-------------|--------|----------------|
| Create chatbot | ✅ Complete | Local RAG chatbot with Gradio UI |
| Upload custom data | ✅ Complete | TechFlow FAQ (10,000+ words) |
| Answer custom questions | ✅ Complete | RAG retrieval from FAQ |
| Answer general questions | ✅ Complete | General knowledge responses |
| Working chatbot link | ✅ Complete | http://127.0.0.1:7860 |
| Screenshots | ⏳ Pending | To be captured during testing |

---

**Last Updated**: December 2024

For questions or issues, refer to the troubleshooting section or check the demo_questions.md for testing guidance.
