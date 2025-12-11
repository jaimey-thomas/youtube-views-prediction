
📺 YouTube Views Prediction – Streamlit App

This project is a Streamlit-based Machine Learning web app that predicts YouTube video view counts using metadata such as likes, dislikes, comment count, category, publish country, and more.
The model is trained using Linear Regression on the YouTube Trending Videos Dataset from Kaggle.

📂 Dataset

Dataset used in this project:
👉 YouTube Trending Videos Dataset
🔗 https://www.kaggle.com/datasets/thedevastator/youtube-trending-videos-dataset

After downloading, place the CSV inside:

data/
   youtube.csv

🛠️ Tech Stack

Python

Streamlit

Pandas

Scikit-learn

LabelEncoder

Linear Regression

🚀 Features

Interactive Streamlit UI

Encodes categorical fields (time_frame, published_day_of_week, publish_country)

Converts boolean columns into integers

Predicts YouTube video views based on:

Category ID

Time Frame

Day of Publish

Country

Likes

Dislikes

Comment Count

Comments Disabled (0/1)

Ratings Disabled (0/1)

Video Error/Removed (0/1)

▶️ Run the App

Install dependencies:

pip install streamlit pandas scikit-learn


Run the Streamlit app:

streamlit run app.py


(Make sure your script is named app.py or update the command accordingly.)

📁 Project Structure
project/
│── app.py
│── data/
│    └── youtube.csv
│── README.md

📈 Model Details

Algorithm: Linear Regression

Train/Test Split: 80/20

LabelEncoding applied to:

time_frame

published_day_of_week

publish_country

Target Variable: views