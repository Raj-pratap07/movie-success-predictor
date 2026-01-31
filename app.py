import streamlit as st
import pickle
import pandas as pd

# Load pipeline (NOT model)
model = pickle.load(open("movie_success_pipeline.pkl", "rb"))

st.title("🎬 Movie Success Predictor")

popularity = st.number_input("Popularity Score", 0.0, 500.0, 100.0)
runtime = st.number_input("Runtime (minutes)", 30.0, 300.0, 120.0)
num_cast = st.number_input("Number of Cast Members", 1, 200, 20)
num_genres = st.number_input("Number of Genres", 1, 10, 3)

if st.button("Predict Success"):
    input_data = pd.DataFrame([[popularity, runtime, num_cast, num_genres]],
                              columns=['popularity','runtime','num_cast','num_genres'])
    
    prediction = model.predict(input_data)[0]
    
    if prediction == 1:
        st.success("This movie is likely to be a HIT 🎉")
    else:
        st.error("This movie may FLOP 💀")
 