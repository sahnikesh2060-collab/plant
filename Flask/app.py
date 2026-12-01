from flask import Flask, render_template, request
from PIL import UnidentifiedImageError
from model import predict_image
import utils

app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        file = request.files.get('file')
        if not file or not file.filename:
            return render_template(
                'index.html',
                status=400,
                res='Please select a plant leaf image.',
            ), 400

        try:
            prediction = predict_image(file.read())
        except (UnidentifiedImageError, OSError, ValueError):
            return render_template(
                'index.html',
                status=400,
                res='The uploaded file is not a valid image.',
            ), 400

        result = utils.disease_dic.get(prediction)
        if result is None:
            return render_template(
                'index.html',
                status=500,
                res='The model returned an unknown disease class.',
            ), 500

        return render_template('display.html', status=200, result=result)

    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)
