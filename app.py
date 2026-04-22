from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput  
from model.predict import predict_output, model, MODEL_VERSION
    
#creating app object
app = FastAPI()

MODEL_VERSION = '1.0.0'

@app.get('/')
def home():
    return {'message' : 'Insurance Premium Prediction API'}

#used in AWS when they gets the status OK it will be successfully deployed
@app.get('/health')
def health_check():
    return{
        'status': 'OK',
        'model_version' : MODEL_VERSION,
        'model_loaded' : model is not None 
    }

@app.post('/predict')
def predict_premium(data:UserInput):
    user_input = {
        'age_group' : data.age_group,
        'city_tier' : data.city_tier,
        'occupation' : data.occupation,
        'income_lpa' : data.income_lpa,
        'lifestyle_risk' : data.lifestyle_risk,
        'bmi' : data.calc_bmi
    }
    try: #we are using try and except method because it depends on other files 
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={'predicted_category' : prediction})

    except Exception as e:
        return JSONResponse(status_code=500, content=str(e)) #status_code = 500 means Internal Server Error
