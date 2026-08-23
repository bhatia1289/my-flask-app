from flask import Flask, request, jsonify, render_template
import pandas as pd
import pickle
import os
from flask_restx import Api, Resource, fields
app = Flask(__name__)

# configure swagger ui
api = Api(app, title="Flask Api Documentation", description="test your apis here", doc="/docs")

#create namespace
hello_ns = api.namespace("Hello", description="Hello", path="/hello")
user_ns = api.namespace("User", description = "User CRUD operations", path = "/user")
pred_ns = api.namespace("Prediction", description = "prediction operations" , path = "/predict")

#create class or your namespace

@hello_ns.route('/')
class Hello(Resource):
    def get(self):
        return {"msg": "Hello world"}
  
#crud operations for user application
@user_ns.route('/')
class User(Resource):
    def get(self):
        pass
    
    def post(self):
        pass
    
    def put(self):
        pass
    
    def delete(self):
        pass  
    
    
pred_ns.model("PredictionInput",{ "gestation":fields.List(fields.Float, required=True),
        "parity": fields.List(fields.Integer, required=True),
        "age": fields.List(fields.Float, required=True),
        "height": fields.List(fields.Float, required=True),
        "weight": fields.List(fields.Float, required=True),
        "smoke": fields.List(fields.Float, required=True)
        })
    
#predition api docs
@pred_ns.route("/")
class Prediction(Resource):
    def post(self):
        pass
#define endpoint

def get_cleaned_data(form_data):
    gestation = float(form_data['gestation'])
    parity = int(form_data['parity'])
    age = float(form_data['age'])
    height = float(form_data['height'])
    weight = float(form_data['weight'])
    smoke = float(form_data['smoke'])
    
    cleaned_data = { "gestation": [gestation],
        "parity": [parity],
        "age": [age],
        "height": [height],
        "weight": [weight],
        "smoke": [smoke]
        }
    
    return cleaned_data

@app.route('/', methods=['GET'])
def home():
    return render_template("predict.html")

@app.route('/hello', methods=['GET'])
def hello():
    return "hello world"



@app.route('/predict', methods =['POST'])
def get_prediction():
    #get data from user
    baby_data_form = request.form
    baby_data_cleaned = get_cleaned_data(baby_data_form)
    
    #convert into dataframe
    baby_df = pd.DataFrame(baby_data_cleaned)
    
    #load machine learning model
    with open('model.pkl','rb') as obj:
        model = pickle.load(obj)
        
    #make predictions
    prediction = model.predict(baby_df)
    prediction = round(float(prediction[0]),2)
    
    #return response in json format
    response = {"prediction": prediction}
    return render_template("predict.html", prediction = prediction)
    
if __name__ == '__main__':
    app.run(debug=True)