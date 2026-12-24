import joblib 
from fastapi  import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
from typing import Literal


model = joblib.load('Mental_Health_Model.pkl')

app =  FastAPI()
top_countries = ['India','Other','United States','United Kingdom','Canada','Brazil','Nigeria','Germany','Pakistan','Philippines']

# fisrt pydentic model
class StudentsData(BaseModel):
    age                     : int  = Field(...,ge=10, le=100)
    gender                  : Literal['Male','Female']
    country                 : str
    academic_level          : Literal['Graduate', 'High School', 'Undergraduate', 'Postgraduate']
    most_used_platform      : Literal['YouTube', 'X', 'Instagram', 'TikTok', 'WhatsApp', 'Facebook','Snapchat']
    avg_daily_hours         : float = Field(..., ge=0 , le=24)
    daily_unlocks           : int   = Field(..., ge=0)
    study_hours             : float=Field(..., ge=0 , le=24)
    physical_activity_hours : float=Field(..., ge=0 , le=24)
    sleep_hours_per_night   : float=Field(..., ge=0 , le=24)
    stress_level            : Literal['Moderate', 'High', 'Low']

class PredictionResponse(BaseModel):
    predicted_mental_health_score:int


@app.get('/')
def greet():
    return('Welcome')



@app.post('/predict' , response_model = PredictionResponse)
def predict(data:StudentsData):
    country_group = data.country if data.country in top_countries else "Other"
    input_row = pd.DataFrame([{
        'Age'                        :data.age,
        'Gender'                     :data.gender,
        'Academic_Level'             :data.academic_level,
        'Most_Used_Platform'         :data.most_used_platform,
        'Avg_Daily_Usage_Hours'      :data.avg_daily_hours,
        'Daily_Unlocks'              :data.daily_unlocks,
        'Study_Hours'                :data.study_hours,
        'Physical_Activity_Hours'    :data.physical_activity_hours,
        'Sleep_Hours_Per_Night'      :data.sleep_hours_per_night,
        'Stress_Level'               :data.stress_level,
        'Country'                    :country_group
    }])
    prediction = model.predict(input_row)[0]
    return PredictionResponse(predicted_mental_health_score=round(int(prediction)))
