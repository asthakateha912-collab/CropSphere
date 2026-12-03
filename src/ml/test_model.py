import joblib

model = joblib.load("crop_recommendation_model.pkl")

print("Model loaded successfully!")


input_data = [[90, 42, 43, 20.8, 82, 6.5, 202]]

prediction = model.predict(input_data)

print("Predicted Crop:", prediction[0])