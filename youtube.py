import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

st.title(" YouTube Views Prediction ")


df = pd.read_csv("C:/Users/SAMSUNG/Desktop/ml_project/youtube.csv")


drop_cols = ["index","video_id","title","channel_title","tags","trending_date","publish_date"]
df = df.drop(columns=drop_cols)


le_time = LabelEncoder()
le_day = LabelEncoder()
le_country = LabelEncoder()

df["time_frame"] = le_time.fit_transform(df["time_frame"])
df["published_day_of_week"] = le_day.fit_transform(df["published_day_of_week"])
df["publish_country"] = le_country.fit_transform(df["publish_country"])

df["comments_disabled"] = df["comments_disabled"].astype(int)
df["ratings_disabled"] = df["ratings_disabled"].astype(int)
df["video_error_or_removed"] = df["video_error_or_removed"].astype(int)

X = df.drop("views", axis=1)
y = df["views"]


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

st.subheader("Enter Video Details for Prediction")

category_id = st.number_input("Category ID", 1, 50, 10)
time_frame = st.selectbox("Time Frame", le_time.classes_)
published_day = st.selectbox("Day Published", le_day.classes_)
country = st.selectbox("Publish Country", le_country.classes_)
likes = st.number_input("Likes", 0, 100000000, 10000)
dislikes = st.number_input("Dislikes", 0, 10000000, 500)
comment_count = st.number_input("Comment Count", 0, 10000000, 1000)
comments_disabled = st.selectbox("Comments Disabled?", [0,1])
ratings_disabled = st.selectbox("Ratings Disabled?", [0,1])
video_removed = st.selectbox("Video Error/Removed?", [0,1])


input_data = pd.DataFrame({
    "category_id":[category_id],
    "time_frame":[le_time.transform([time_frame])[0]],
    "published_day_of_week":[le_day.transform([published_day])[0]],
    "publish_country":[le_country.transform([country])[0]],
    "likes":[likes],
    "dislikes":[dislikes],
    "comment_count":[comment_count],
    "comments_disabled":[comments_disabled],
    "ratings_disabled":[ratings_disabled],
    "video_error_or_removed":[video_removed]
})


if st.button("Show Predicted Views"):
    prediction = model.predict(input_data)[0]
    st.success(f" Predicted Views: {int(prediction):,}")
