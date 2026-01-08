# Practical 2: Sentiment Analysis on User Feedback

## 📋 Objective
Assess the use of AI text analytics by performing sentiment analysis on customer reviews using Python and machine learning models.

## 🎯 Task Requirements
- ✅ Dataset of 10 short customer reviews
- ✅ Sentiment analysis (Positive, Neutral, Negative)
- ✅ Table showing each review and its sentiment result

## 🚀 Quick Start (Local Solution)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First run will download the sentiment model (~500MB). Requires internet connection for initial setup only.

### 2. Run the Analysis

```bash
cd sentiment-analysis
python sentiment_local.py
```

### 3. View Results

The script will:
- Display a formatted table in the console
- Save results to `output/sentiment_results.csv`
- Show summary statistics

## 📊 Expected Output

```
╔════╦══════════════════════════════════════════════════════════╦════════════╦═════════════╗
║ ID ║ Review                                                   ║ Sentiment  ║ Confidence  ║
╠════╬══════════════════════════════════════════════════════════╬════════════╬═════════════╣
║  1 ║ This product exceeded my expectations! Fast delivery...  ║ Positive   ║ 98.5%       ║
║  2 ║ Terrible experience. The app crashes constantly...       ║ Negative   ║ 99.2%       ║
║  3 ║ It's okay, nothing special. Does what it's supposed...   ║ Neutral    ║ 87.3%       ║
...
```

## 🛠️ Technical Details

### Local Solution (Current)
- **Model**: `cardiffnlp/twitter-roberta-base-sentiment-latest`
- **Framework**: HuggingFace Transformers
- **Requirements**: Python 3.8+, ~2GB RAM
- **Advantages**: 
  - No API keys needed
  - Works offline (after initial download)
  - Free and unlimited usage
  - Supports 3 sentiment classes

### Azure Solution (Optional)
Coming soon - requires Azure Cognitive Services account.

## 📁 Project Structure

```
sentiment-analysis/
├── data/
│   └── reviews.csv              # Input: 10 customer reviews
├── output/
│   └── sentiment_results.csv    # Output: Analysis results
├── sentiment_local.py           # Main script (local solution)
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🔧 Troubleshooting

### Model Download Issues
If the model download fails:
```bash
# Set HuggingFace cache directory
set HF_HOME=C:\Users\username\.cache\huggingface
python sentiment_local.py
```

### Memory Issues
If you encounter memory errors, the script automatically truncates long reviews to 512 tokens.

### Import Errors
Ensure all dependencies are installed:
```bash
pip install --upgrade transformers torch pandas tabulate
```

## 📝 Dataset Details

The `reviews.csv` contains 10 diverse customer reviews:
- **Positive**: Reviews expressing satisfaction, praise
- **Neutral**: Balanced or factual reviews
- **Negative**: Reviews expressing dissatisfaction, complaints

Each review is analyzed independently with a confidence score.

## 🎓 Learning Outcomes

This practical demonstrates:
1. ✅ Using pre-trained AI models for text analytics
2. ✅ Sentiment classification (multi-class)
3. ✅ Data processing with pandas
4. ✅ Result presentation and interpretation
5. ✅ Understanding confidence scores in ML predictions

## 📈 Next Steps

1. **Experiment**: Try adding your own reviews to `data/reviews.csv`
2. **Compare**: Set up Azure Text Analytics to compare results
3. **Visualize**: Create charts showing sentiment distribution
4. **Extend**: Add more advanced features (aspect-based sentiment, emotion detection)

## 📚 References

- [HuggingFace Transformers](https://huggingface.co/docs/transformers)
- [Cardiff NLP Sentiment Model](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest)
- [Azure Text Analytics](https://azure.microsoft.com/en-us/services/cognitive-services/text-analytics/)
