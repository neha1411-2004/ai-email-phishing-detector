from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample dataset (NLP)
emails = [
    "Win money now",
    "Claim your prize",
    "Urgent login to your bank",
    "Hello how are you",
    "Meeting at 5pm",
    "Project update attached"
]

labels = [1, 1, 1, 0, 0, 0]  # 1 = phishing, 0 = safe

# NLP vectorization
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

# ML model
model = MultinomialNB()
model.fit(X, labels)

# User input
msg = input("Enter email/message: ")

msg_vector = vectorizer.transform([msg])
prediction = model.predict(msg_vector)

if prediction[0] == 1:
    print("⚠️ Phishing Message Detected")
else:
    print("✅ Safe Message")