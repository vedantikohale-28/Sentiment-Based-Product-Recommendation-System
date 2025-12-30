import pickle
import pandas as pd

# Load saved files
sentiment_model = pickle.load(open('sentiment_model.pkl', 'rb'))
tfidf_vectorizer = pickle.load(open('tfidf_vectorizer.pkl', 'rb'))
user_final_rating = pickle.load(open('user_final_rating.pkl', 'rb'))
df = pickle.load(open('cleaned_data.pkl', 'rb'))


def get_sentiment_recommendations(username):
    """
    Input: username
    Output: list of top 5 recommended products
    """

    if username not in user_final_rating.index:
        return ["User not found"]

    # Step 1: Get top 20 products from recommendation system
    top20_products = (
        user_final_rating.loc[username]
        .sort_values(ascending=False)
        .head(20)
        .index
        .tolist()
    )

    # Step 2: Filter reviews for those products
    df_top20 = df[df['name'].isin(top20_products)].copy()

    # Step 3: Predict sentiment
    X = tfidf_vectorizer.transform(df_top20['cleaned_text'])
    df_top20['predicted_sentiment'] = sentiment_model.predict(X)

    # Step 4: Calculate positive sentiment %
    sentiment_scores = []

    for product in top20_products:
        reviews = df_top20[df_top20['name'] == product]
        if len(reviews) > 0:
            score = (reviews['predicted_sentiment'] == 1).mean()
        else:
            score = 0
        sentiment_scores.append(score)

    # Step 5: Get top 5 products
    result = pd.DataFrame({
        'product': top20_products,
        'sentiment_score': sentiment_scores
    })

    top5 = result.sort_values(
        by='sentiment_score',
        ascending=False
    ).head(5)

    return top5['product'].tolist()
