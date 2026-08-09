import streamlit as st
import pandas as pd
import pickle
import numpy as np

pipe = pickle.load(open('pipe1.pkl', 'rb'))

teams =[ 'Australia',
    'India',
    'Bangladesh',
    'New Zealand',
    'Pakistan',
    'England',
    'West Indies',
    'South Africa',
    'Sri Lanka',
    'Afghanistan']

cities = ['Dubai',
 'Colombo',
 'Auckland',
 'Mirpur',
 'Dhaka',
 'Lahore',
 'Sydney',
 'Lauderhill',
 'Christchurch',
 'Pallekele',
 'Wellington',
 'London',
 'Melbourne',
 'Mount Maunganui',
 'Kandy',
 'Barbados',
 'Abu Dhabi',
 'Kolkata',
 'Southampton',
 'Karachi',
 'Hamilton',
 'Manchester',
 'Gros Islet',
 'Mumbai',
 'St Lucia',
 'Bridgetown',
 'Adelaide',
 'Ahmedabad',
 'Cardiff',
 'Dambulla',
 'Nottingham',
 'Birmingham',
 'Johannesburg',
 'Rawalpindi',
 'Basseterre',
 'Providence',
 'Chattogram',
 'Napier',
 'Hobart',
 'Nagpur',
 'Brisbane',
 'Canberra',
 'Chandigarh',
 'Kingston',
 'Cape Town',
 'Sharjah',
 'Perth',
 'Pune',
 'Rajkot',
 'Tarouba',
 'Bangalore',
 'Sylhet',
 'Delhi',
 'Trinidad']

st.title('Cricket Score Predictor')

col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox('Select batting team', sorted(teams))
with col2:
    bowling_team = st.selectbox('Select bowling team',sorted(teams))
city = st.selectbox('Select city',sorted(cities))
col3,col4,col5 = st.columns(3)
with col3:
    current_score = st.number_input('Current Score')
with col4:
    overs = st.number_input('Overs done(works for over>5)')
with col5:
    wickets = st.number_input('Wicket out')

last_five = st.number_input('Runs Scored in last 5 overs')

if st.button('Predict Score'):
    balls_left =120-(overs*6)
    wickets_left=10 - wickets
    crr = current_score/overs

    input_df = pd.DataFrame(
        {' batting_team':[batting_team],'bowling_team':[bowling_team],' city':[city],'current_score':[current_score],
         'ball_left':[balls_left],'wickets_left':[wickets],'crr':[crr],'last_five':[last_five]})

    result = pipe.predict(input_df)
    st.text(result)