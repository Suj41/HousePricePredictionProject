import joblib
import os
import pandas as pd

MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'model.pkl')
model = joblib.load(MODEL_PATH)

def predict_price(cleaned_data):
    # Map form field names → exact column names the model was trained on
    input_dict = {
        'Address':  cleaned_data['address'],
        'City':     cleaned_data['city'],
        'Bedroom':  cleaned_data['bedrooms'],
        'Bathroom': cleaned_data['bathrooms'],
        'Floors':   cleaned_data['floors'],
        'Parking':  cleaned_data['parking'],
        'Face':     cleaned_data['face'],
        'Area':     cleaned_data['area'],
    }
    df = pd.DataFrame([input_dict])
    return model.predict(df)[0]