from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open('crop_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        N = float(request.form['N'])
        P = float(request.form['P'])
        K = float(request.form['K'])
        temp = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        rainfall = float(request.form['rainfall'])

        features = np.array([[N, P, K, temp, humidity, rainfall]])
        prediction = model.predict(features)

        return render_template('index.html', result=prediction[0])

    except:
        return render_template('index.html', result="Error in input")

if __name__ == "__main__":
    app.run(debug=True)