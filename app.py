from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load model
model = joblib.load('wine_model.pkl')

# Mapping kelas ke nama
target_names = ["Cultivar 1", "Cultivar 2", "Cultivar 3"]

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    form_data = {}  # biar bisa nampung input user

    if request.method == "POST":
        form_data = request.form.to_dict()  # simpan semua input form

        try:
            features = [
                float(form_data["alcohol"]),
                float(form_data["malic_acid"]),
                float(form_data["ash"]),
                float(form_data["alcalinity_of_ash"]),
                float(form_data["magnesium"]),
                float(form_data["total_phenols"]),
                float(form_data["flavanoids"]),
                float(form_data["nonflavanoid_phenols"]),
                float(form_data["proanthocyanins"]),
                float(form_data["color_intensity"]),
                float(form_data["hue"]),
                float(form_data["od280/od315_of_diluted_wines"]),
                float(form_data["proline"]),
            ]
            features = np.array([features])

            pred_class = int(model.predict(features)[0])
            prediction = target_names[pred_class]

        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction, form_data=form_data)


if __name__ == "__main__":
    app.run(debug=True)
