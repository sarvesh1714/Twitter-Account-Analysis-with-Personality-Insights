import os
from flask import Flask, render_template, request, jsonify
import requests
import random
import json
from transformers import pipeline
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from tweetclaw_import import parse_tweetclaw_export


nltk.download('vader_lexicon')

app = Flask(__name__)

class UserDataGenerator:
    def __init__(self):
        # Language models for data generation
        self.text_generator = pipeline('text-generation', model='gpt2')
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
    
    def generate_tweet_data(self, username):
        """Generate realistic simulated tweet data"""
        tweets = []
        interests = ['technology', 'travel', 'politics', 'sports', 'music']
        
        for _ in range(20):  
            prompt = f"Tweet by {username}: "  
            generated_text = self.text_generator(
                prompt,
                max_length=50, 
                num_return_sequences=1,
                truncation=True,  
                pad_token_id=self.text_generator.tokenizer.eos_token_id  
            )[0]['generated_text']
            
            # Analyze sentiment
            sentiment = self.sentiment_analyzer.polarity_scores(generated_text)
            
            tweet = {
                'text': generated_text,
                'sentiment': {
                    'positive': sentiment['pos'],
                    'negative': sentiment['neg'],
                    'neutral': sentiment['neu']
                },
                'interest': random.choice(interests)
            }
            tweets.append(tweet)
        
        return tweets

    def analyze_tweet_texts(self, texts):
        """Analyze imported tweet text without generating synthetic examples"""
        tweets = []
        for text in texts:
            sentiment = self.sentiment_analyzer.polarity_scores(text)
            tweets.append({
                'text': text,
                'sentiment': {
                    'positive': sentiment['pos'],
                    'negative': sentiment['neg'],
                    'neutral': sentiment['neu']
                },
                'interest': 'imported'
            })

        return tweets

    def analyze_personality(self, tweets):
        """Basic personality insight generation"""
        # Analyze tweet characteristics
        sentiment_scores = [tweet['sentiment'] for tweet in tweets]
        interests = [tweet['interest'] for tweet in tweets]
        
        # Personality trait simulation
        personality_traits = {
            'openness': random.uniform(0, 1),
            'conscientiousness': random.uniform(0, 1),
            'extraversion': random.uniform(0, 1),
            'agreeableness': random.uniform(0, 1),
            'neuroticism': random.uniform(0, 1)
        }
        
        # Interest analysis
        top_interests = sorted(
            set(interests), 
            key=lambda x: interests.count(x), 
            reverse=True
        )[:3]
        
        # Sentiment analysis
        avg_sentiment = {
            'positive': sum(s['positive'] for s in sentiment_scores) / len(sentiment_scores),
            'negative': sum(s['negative'] for s in sentiment_scores) / len(sentiment_scores),
            'neutral': sum(s['neutral'] for s in sentiment_scores) / len(sentiment_scores)
        }
        
        return {
            'personality_traits': personality_traits,
            'top_interests': top_interests,
            'sentiment_profile': avg_sentiment
        }
    
    def generate_engagement_suggestions(self, personality_insights):
        """Generate social media engagement suggestions"""
        suggestions = []
        traits = personality_insights['personality_traits']
        interests = personality_insights['top_interests']
        
        # Extraversion-based suggestions
        if traits['extraversion'] > 0.7:
            suggestions.append("Consider hosting live discussions or Twitter spaces about your interests.")
        
        # Openness-based suggestions
        if traits['openness'] > 0.6:
            suggestions.append("Engage with diverse content and share unique perspectives.")
        
        # Interest-based suggestions
        for interest in interests:
            if interest == 'technology':
                suggestions.append("Follow tech innovation hashtags and join tech discussion groups.")
            elif interest == 'travel':
                suggestions.append("Share travel tips and connect with travel communities.")
            elif interest == 'politics':
                suggestions.append("Participate in constructive political discussions.")
            elif interest == 'sports':
                suggestions.append("Engage with sports fan communities and live event discussions.")
            elif interest == 'music':
                suggestions.append("Share playlist recommendations and connect with music enthusiasts.")
        
        return suggestions

# Initialize user data generator
user_data_generator = UserDataGenerator()

@app.route('/', methods=['GET'])
def index():
    """Main landing page"""
    # Generate sample usernames for demonstration
    sample_usernames = [
        'sarvesh_hajare', 'samarth_21140', 'null5h4rk', 
        'blu3_wh4le', 'bhairav_nath18'
    ]
    return render_template('index.html', usernames=sample_usernames)

@app.route('/analyze', methods=['POST'])
def analyze_account():
    """Analyze Twitter account based on username"""
    username = request.form.get('username')
    tweetclaw_export = request.files.get('tweetclaw_export')

    try:
        # Prefer reviewed local exports when supplied, otherwise keep demo data.
        if tweetclaw_export and tweetclaw_export.filename:
            tweet_texts = parse_tweetclaw_export(
                tweetclaw_export.read(),
                tweetclaw_export.filename
            )
            if not tweet_texts:
                raise ValueError("No tweet text found in the uploaded TweetClaw export.")
            tweets = user_data_generator.analyze_tweet_texts(tweet_texts)
        else:
            tweets = user_data_generator.generate_tweet_data(username)
        
        # Perform personality insights
        personality_insights = user_data_generator.analyze_personality(tweets)
        
        # Generate engagement suggestions
        engagement_suggestions = user_data_generator.generate_engagement_suggestions(personality_insights)
        
        return render_template('results.html', 
            username=username,
            tweets=tweets,
            personality=personality_insights,
            suggestions=engagement_suggestions
        )
    
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/about')
def about():
    return render_template('about.html', developers='developers')


# Error Handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', error="Page not found"), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('error.html', error="Internal server error"), 500

if __name__ == '__main__':
    app.run(debug=True)
