
##
## Random Forest Classifier on Ames Mutagenicity Dataset with Hyperparameter Tuning
## Dataset ref:Kazius, J., et al. (2005). "Derivation and Validation of Toxicophores for Mutagenicity Prediction." 
## Journal of Medicinal Chemistry 48(1): 312-320.
##  

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.metrics import accuracy_score, classification_report
import pickle, os

# === Step 0: Load the data ===
DATA_CSV = "ames_morganFP.csv"
if not os.path.exists(DATA_CSV):
    raise FileNotFoundError(f"Data file not found at {DATA_CSV}. Please place the CSV in the working directory.")

# === Step 1: Load the data ===
data_path = "ames.csv"
# Read the data and split the combined column into separate columns
df = pd.read_csv(data_path, sep='\t')
# Split the first column into separate columns
all_columns = df.iloc[:,0].str.split(',', expand=True)
# First column is the label (mutagen/nonmutagen)
labels_series = all_columns.iloc[:, 0]
# Convert features to numeric type
features_df = all_columns.iloc[:, 1:].astype(float)

# === Step 2: Extract features and labels ===
labels = labels_series.values  # mutagen/nonmutagen
features = features_df.values  # 1024 ECFP bits

print(f"Labels shape: {labels.shape}")
print(f"Features shape: {features.shape}")

# === Step 3: Split into train/test (70/30) ===
X_train, X_test, y_train, y_test = train_test_split(
    features, labels, test_size=0.3, random_state=42, stratify=labels
)

print(f"Training set: {X_train.shape}, Test set: {X_test.shape}")

# === Step 4: Define parameter grid for RandomizedSearchCV ===
param_dist = {
    'n_estimators': [100, 300, 500],
    'max_depth': [None, 10, 20, 30],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': ['sqrt', 'log2']
}

rf = RandomForestClassifier(random_state=42)

search = RandomizedSearchCV(
    rf,
    param_distributions=param_dist,
    n_iter=20,  # number of random combinations
    cv=5,
    scoring='accuracy',
    n_jobs=-1,
    random_state=42
)

print("Starting hyperparameter search...")
search.fit(X_train, y_train)

print("Best parameters found:", search.best_params_)

# === Step 5: Evaluate the best model on test set ===
best_model = search.best_estimator_
y_pred = best_model.predict(X_test)
print("\nInitial Test Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# === Step 6: Retrain with best params and more trees (e.g., 1000) ===
best_params = search.best_params_
best_params['n_estimators'] = 1000  # Update number of trees
final_rf = RandomForestClassifier(
    **best_params,
    random_state=42,
    n_jobs=-1
)

print("\nTraining final model with 1000 trees...")
final_rf.fit(X_train, y_train)

# Final evaluation
final_pred = final_rf.predict(X_test)
print("\nFinal Test Accuracy:", accuracy_score(y_test, final_pred))

# === Step 7: Save the final model ===
model_path = r"C:\Users\fill-in-folder\XXX.pkcls"
with open(model_path, "wb") as f:
    pickle.dump(final_rf, f)

print("\nFinal model trained and saved successfully at:", model_path)
