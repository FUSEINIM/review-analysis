"""
Sentiment Analysis using HuggingFace Transformers (Local Solution)
This script analyzes customer reviews using a pre-trained sentiment model.
No cloud services or API keys required.
"""

import pandas as pd
from transformers import pipeline
from tabulate import tabulate
import os

def analyze_sentiment_local(csv_path="data/reviews.csv", output_path="output/sentiment_results.csv"):
    """
    Analyze sentiment of customer reviews using a local transformer model.
    
    Args:
        csv_path: Path to the CSV file containing reviews
        output_path: Path to save the results CSV
    
    Returns:
        DataFrame with reviews and their sentiment classifications
    """
    
    print("[*] Loading sentiment analysis model...")
    print("    (First run will download the model - this may take a few minutes)\n")
    
    # Load pre-trained sentiment analysis pipeline
    # Using cardiffnlp model which supports positive, neutral, and negative
    sentiment_pipeline = pipeline(
        "sentiment-analysis",
        model="cardiffnlp/twitter-roberta-base-sentiment-latest",
        max_length=512,
        truncation=True
    )
    
    print("[+] Model loaded successfully!\n")
    
    # Read reviews from CSV
    print(f"[>] Reading reviews from: {csv_path}")
    df = pd.read_csv(csv_path)
    print(f"    Found {len(df)} reviews\n")
    
    # Analyze sentiment for each review
    print("[>] Analyzing sentiments...\n")
    sentiments = []
    confidence_scores = []
    
    for idx, review in enumerate(df["review"], 1):
        result = sentiment_pipeline(review)[0]
        
        # Map labels to standard format
        label_map = {
            "positive": "Positive",
            "neutral": "Neutral", 
            "negative": "Negative"
        }
        
        sentiment = label_map.get(result["label"].lower(), result["label"])
        confidence = round(result["score"] * 100, 2)
        
        sentiments.append(sentiment)
        confidence_scores.append(confidence)
        
        print(f"   [{idx}/10] {sentiment} ({confidence}%)")
    
    # Add results to dataframe
    df["sentiment"] = sentiments
    df["confidence"] = confidence_scores
    
    # Display results as markdown table
    print("\n" + "="*80)
    print("[#] SENTIMENT ANALYSIS RESULTS")
    print("="*80 + "\n")
    
    # Create display table
    table_data = []
    for _, row in df.iterrows():
        table_data.append([
            row["id"],
            row["review"][:60] + "..." if len(row["review"]) > 60 else row["review"],
            row["sentiment"],
            f"{row['confidence']}%"
        ])
    
    print(tabulate(
        table_data,
        headers=["ID", "Review", "Sentiment", "Confidence"],
        tablefmt="grid",
        maxcolwidths=[5, 60, 12, 12]
    ))
    
    # Save to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"\n[+] Results saved to: {output_path}")
    
    # Summary statistics
    print("\n" + "="*80)
    print("[#] SUMMARY")
    print("="*80)
    sentiment_counts = df["sentiment"].value_counts()
    for sentiment, count in sentiment_counts.items():
        percentage = (count / len(df)) * 100
        print(f"    {sentiment}: {count} reviews ({percentage:.1f}%)")
    
    return df


if __name__ == "__main__":
    # Run the analysis
    results = analyze_sentiment_local()
    
    print("\n[+] Analysis complete!")
    print("\nNext steps:")
    print("    1. Review the results table above")
    print("    2. Check output/sentiment_results.csv for the full data")
    print("    3. (Optional) Set up Azure Text Analytics for comparison")
