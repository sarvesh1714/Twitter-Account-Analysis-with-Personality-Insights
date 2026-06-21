📊 Twitter Account Analysis with Personality Insights

This project analyzes Twitter data using Natural Language Processing (NLP) to extract sentiment, personality traits, and engagement insights. It applies Big Five personality profiling with Hugging Face models to understand user behavior from tweet text. Tweets are collected using Tweepy, processed with Python, and insights are presented through an interactive Streamlit dashboard.


🚀 Features

Twitter data collection using Tweepy

Sentiment analysis on tweets using NLP

Big Five personality profiling from text

Engagement analysis (likes, retweets, replies)

Interactive Streamlit dashboard for visualization

Optional TweetClaw export upload for reviewed Twitter/X tweet text


🧠 Tech Stack

Language: Python

NLP & ML: Hugging Face Transformers

Data Collection: Tweepy

Dashboard: Streamlit

Libraries: Pandas, NumPy


📂 Data Collection

Tweets are fetched using the Twitter API via Tweepy

Data includes tweet text, engagement metrics, and metadata

Preprocessing includes cleaning text and removing noise


📥 Analyze Reviewed TweetClaw Exports

If you collect Twitter/X posts with an approved OpenClaw workflow, export the
reviewed TweetClaw results as JSON, JSONL, or CSV and upload the file from the
Advanced Options section.

Expected fields:

- JSON or JSONL: `text`, `full_text`, `tweet_text`, `content`, or nested
  `tweet.text`
- CSV: a `text`, `full_text`, `tweet_text`, `content`, or `body` column

This lets the dashboard analyze known tweet text without a live Twitter
authorization step.



▶️ How to Run

Clone the repository

git clone https://github.com/sarvesh1714/Twitter-Account-Analysis-with-Personality-Insights.git


Install dependencies

pip install -r requirements.txt


Add your Twitter API keys

Run the Streamlit app

streamlit run app.py
