📊 Twitter Account Analysis with Personality Insights

This project analyzes Twitter data using Natural Language Processing (NLP) to extract sentiment, personality traits, and engagement insights. It applies Big Five personality profiling with Hugging Face models to understand user behavior from tweet text. Tweets are collected using Tweepy, processed with Python, and insights are presented through an interactive Streamlit dashboard.


🚀 Features

Twitter data collection using Tweepy

Sentiment analysis on tweets using NLP

Big Five personality profiling from text

Engagement analysis (likes, retweets, replies)

Interactive Streamlit dashboard for visualization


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



▶️ How to Run

Clone the repository

git clone https://github.com/your-username/twitter-personality-analysis.git


Install dependencies

pip install -r requirements.txt


Add your Twitter API keys

Run the Streamlit app

streamlit run app.py
