import streamlit as st
import pickle

movies = pickle.load(open('movies_list.pkl', 'rb'))

similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_list = movies['title'].values

st.header("Movie Recommander System")


selectvalue = st.selectbox("select movie from dropdown",movies_list)

def recommend(movie_name):
    movies_list = []
    index = movies[movies['title']==movie_name].index[0]
    distance = similarity[index]
    movies_list = sorted(list(enumerate(distance)),reverse=True, key=lambda vector:vector[1])[1:6]
    for i in movies_list:
      movies_list.append(movies.iloc[i[0]].title)
      return movies_list

if st.button("Show Recommend"):
    recommendations = recommend(selectvalue)
    for movie in recommendations:
       st.write(movie)
    
    
