import joblib

# Load your model
model = joblib.load("gym_model.pkl")

# Print the features the model was trained on
print("Number of features expected:", model.n_features_in_)
print("Feature names:", model.feature_names_in_)
