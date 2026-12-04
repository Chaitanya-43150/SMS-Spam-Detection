# SMS Spam Detection

A Machine Learning project that classifies SMS messages as **Spam** or **Ham (Not Spam)**.

## Project Overview
This project uses Natural Language Processing (NLP) and machine learning to identify spam messages.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Naive Bayes
- Logistic Regression
- Streamlit

## Machine Learning Models
- Multinomial Naive Bayes
- Logistic Regression
- Balanced Logistic Regression

## Best Model
Balanced Logistic Regression achieved:
- Accuracy: 97%
- Spam Precision: 88%
- Spam Recall: 92%
- Spam F1-score: 90%

## Dataset
UCI SMS Spam Collection Dataset.

## How to Run

1. Clone this repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Run the Streamlit application:

   `streamlit run app.py`

## Application
Enter an SMS message to check whether it is Spam or Ham.