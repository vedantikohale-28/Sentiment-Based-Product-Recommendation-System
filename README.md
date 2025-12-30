\# Sentiment Based Product Recommendation System



\## Project Objective

The objective of this project is to build an end-to-end sentiment-based product recommendation system for an e-commerce platform. The system recommends products to users based on their past ratings and further refines the recommendations using sentiment analysis of product reviews.



\## Problem Statement

E-commerce companies generate a large amount of user reviews and ratings. To improve customer experience and increase sales, it is important to recommend products that users are more likely to purchase. This project combines collaborative filtering and sentiment analysis to generate personalized and high-quality recommendations.



\## Project Workflow

1\. Data Cleaning and Exploratory Data Analysis

2\. Text Preprocessing (lowercasing, stopword removal, lemmatization)

3\. Feature Extraction using TF-IDF Vectorization

4\. Sentiment Analysis Model Building and Evaluation

5\. User-Based Collaborative Filtering Recommendation System

6\. Sentiment-Based Filtering of Recommended Products

7\. Deployment of the Recommendation System using Flask



\## Machine Learning Models Used

Sentiment Analysis Models:

\- Logistic Regression

\- Naive Bayes

\- Random Forest (Selected as final model based on performance)



Recommendation System:

\- User-Based Collaborative Filtering



\## Technologies and Libraries Used

\- Python

\- Pandas, NumPy

\- Scikit-learn

\- Natural Language Processing (NLTK)

\- Flask

\- HTML/CSS



\## Deployment

The project is deployed using Flask. A simple web interface allows the user to:

\- Enter an existing username

\- Submit the request

\- View the top 5 recommended products based on sentiment-adjusted recommendations



\## How to Run the Application

1\. Install required libraries

2\. Navigate to the application folder

3\. Run the Flask app using:

&nbsp;  python app.py

4\. Open browser and go to:

&nbsp;  http://127.0.0.1:5000/



\## Output

The system displays the top 5 products recommended for a user, filtered based on positive sentiment of product reviews.



\## Note

This system works only for existing users and products present in the dataset.





