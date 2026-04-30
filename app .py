import streamlit as st
import numpy as np

model = pickle.load(open('iris_model.pk1','rb'))

st.tittle('Iris Prediction and visualization')

petal_length = st.slider("petal Length",1.0,7.0,4.0)
petal_width = st.slider("petal Width",0.1,2.5,1.0)

petal_length = st.slider("petal Length",1.0,7.0,4.0)
petal_width = st.slider("petal Width",0.1,2.5,1.0)

input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
prediction =model.predict(input_data)

species = ['setosa','Versicolor','Verginica']

st.header('Prediction')
st.success(species[prediction[0]])