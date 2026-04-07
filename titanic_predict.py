

import numpy as np
import pickle
import streamlit as st


loaded_model = pickle.load(open('titanic_survive.sav', 'rb'))
# creating a function for Prediction

def titanic(input_data):
    

    # changing the input_data to numpy array
    input_data_as_numpy_array = np.asarray(input_data)

    # reshape the array as we are predicting for one instance
    input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)

    prediction = loaded_model.predict(input_data_reshaped)
    print(prediction)

    if (prediction[0] == 1):
      return 'The person is survived'
    else:
      return 'The person is not survived'
  
    
  
def main():
    
    
    # giving a title
    st.title('titanic survial')
    
    
    # getting the input data from the user
    
    
    pclass = st.number_input('pclass (1,2,3)')
    sex = st.number_input('Gender')
    age = st.number_input('age')
    fare = st.number_input('fare of the ticket in dollar')
    embarked = st.number_input('station u reached ( 0 1 2)')
    
    
    
    # code for Prediction
    diagnosis = ''
    
    # creating a button for Prediction
    
    if st.button('check survived or not'):
        diagnosis = titanic([pclass,sex,age,fare,embarked])
        
        
    st.success(diagnosis)
    
    
    
    
    
if __name__ == '__main__':
    main()
    
    
    
    
    
    
    
    
    
    
    
    
  
    
  