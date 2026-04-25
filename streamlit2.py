# # layout :
# import streamlit as st

# st.sidebar.title("Sidebar")

# name = st.sidebar.text_input("Enter your name")

# st.write("Hello", name)


# # create column :

# col1, col2, col3, col4, col5 = st.tabs(["home","about","contact","histoy","hire"])

# with col1:
#     st.write("----- Column")

# with col2:
#     st.write("===== Column")

# with col3:
#     st.write("--- test  ")

# with col4:
#     st.write("--- test  ")
# with col5:
#     st.write("--- test  ")



# # create sliders :

# slide1 = st.slider("python",1,10,5)
# slide2 = st.slider("java",2,15,10)






#create model
from sklearn.linear_model import LinearRegression
import numpy as np
import joblib
import streamlit as st


# Sample Data
X = np.array([[1], [2], [3], [4], [5]])   # number
y = np.array([10, 20, 30, 40, 50])        # Output

# Train Model
model = LinearRegression()
model.fit(X, y)

# Save Model
joblib.dump(model, "model.pkl")

value = st.number_input("Enter value")

if st.button("Predict"):
    result = model.predict([[value]])
    st.write("Prediction:", result)
    