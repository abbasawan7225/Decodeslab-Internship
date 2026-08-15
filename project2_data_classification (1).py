"""
====================================================================
DecodeLabs | Artificial Intelligence Industrial Training Kit
Project 2: Data Classification Using AI
Batch: 2026
====================================================================

Goal:
Build a basic classification model using a small dataset.

Key Requirements:
- Load and understand a dataset
- Split data into training and testing sets
- Apply a simple classification algorithm

Key Skills:
Data handling, supervised learning basics, model training

Following the "Master Blueprint: IPO Framework" from the kit:
    INPUT   -> Iris Domain + Feature Scaling
    PROCESS -> Train-Test Split + KNN Algorithm
    OUTPUT  -> Confusion Matrix + F1 Score
====================================================================
"""

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
)

# ====================================================================
# INPUT STAGE
# ====================================================================

# --------------------------------------------------------------
# 1. RAW MATERIAL: The Iris Benchmark
#    - 150 samples (balanced: 50 per class)
#    - 3 classes: Setosa, Versicolor, Virginica
#    - 4 dimensions/features: sepal length, sepal width,
#      petal length, petal width (all in cm)
# --------------------------------------------------------------
iris = load_iris()

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target
df["species_name"] = df["species"].map(dict(enumerate(iris.target_names)))

print("=" * 65)
print("STEP 1: LOAD AND UNDERSTAND THE DATASET")
print("=" * 65)
print(f"\nSamples : {df.shape[0]}  (Balanced)")
print(f"Classes : {df['species'].nunique()}")
print(f"Features: {len(iris.feature_names)}")
print("\nFirst 5 rows:\n", df.head())
print("\nSamples per class:\n", df["species_name"].value_counts())
print("\nMissing values:\n", df.isnull().sum().sum(), "(should be 0)")

# Keep X as a DataFrame (not a plain numpy array) so scikit-learn
# remembers the column/feature names. This matters later when we
# scale a brand-new sample -- it avoids a "feature names mismatch"
# warning from StandardScaler.
X = df[iris.feature_names]
y = df["species"]

# --------------------------------------------------------------
# 2. THE GATEKEEPER RULE: Scaling
#    KNN measures distance between points, so features must be
#    on the same scale (mean = 0, variance = 1). Otherwise a
#    feature with a bigger numeric range would unfairly dominate
#    the distance calculation.
# --------------------------------------------------------------
scaler = StandardScaler()

# ====================================================================
# PROCESS STAGE
# ====================================================================

print("\n" + "=" * 65)
print("STEP 2: SPLIT DATA INTO TRAINING AND TESTING SETS")
print("=" * 65)

# --------------------------------------------------------------
# 3. STRUCTURAL INTEGRITY: The Split
#    80% Training set (pattern recognition)
#    20% Test set (validation, locked away, never used in training)
#    random_state fixes the shuffle so results are reproducible.
#    stratify=y keeps the class balance equal in both sets.
# --------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining set: {X_train.shape[0]} samples")
print(f"Test set    : {X_test.shape[0]} samples")

# Fit the scaler ONLY on training data, then apply it to both sets
# (this avoids "leaking" information from the test set).
# Using .set_output(transform="pandas") keeps the scaled arrays as
# DataFrames with the original column names attached.
scaler.set_output(transform="pandas")
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n" + "=" * 65)
print("STEP 3: APPLY A SIMPLE CLASSIFICATION ALGORITHM (KNN)")
print("=" * 65)

# --------------------------------------------------------------
# 4. THE ALGORITHM: K-Nearest Neighbors
#    Proximity Principle: similar things exist close together.
#    For a new point, KNN looks at its K closest neighbors in the
#    training data and assigns the majority class among them.
#    K=5 is a solid, commonly used default (avoids the noise of
#    K=1 and the over-generalization of a very large K).
#
#    Workflow (scikit-learn):
#       model = KNeighborsClassifier(n_neighbors=5)  -> INSTANTIATE
#       model.fit(X_train, y_train)                  -> FIT
#       predictions = model.predict(X_test)           -> PREDICT
# --------------------------------------------------------------
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train_scaled, y_train)

predictions = model.predict(X_test_scaled)

print("\nModel trained successfully using K-Nearest Neighbors (K=5).")

# ====================================================================
# OUTPUT STAGE
# ====================================================================

print("\n" + "=" * 65)
print("STEP 4: OUTPUT VALIDATION")
print("=" * 65)

# --------------------------------------------------------------
# 5. Accuracy alone can be misleading on imbalanced data
#    ("Accuracy Mirage"), so we also check the Confusion Matrix
#    and F1 Score for a deeper, more honest evaluation.
# --------------------------------------------------------------
accuracy = accuracy_score(y_test, predictions)
print(f"\nOverall Accuracy: {accuracy:.2%}")

# --------------------------------------------------------------
# 6. THE DIAGNOSTIC TOOL: Confusion Matrix
#    Rows = actual class, Columns = predicted class.
#    Diagonal values = correct predictions (TP/TN).
#    Off-diagonal values = mistakes (FP = false alarm,
#    FN = missed detection).
# --------------------------------------------------------------
print("\nConfusion Matrix (rows = actual, columns = predicted):")
cm = confusion_matrix(y_test, predictions)
cm_df = pd.DataFrame(
    cm, index=iris.target_names, columns=iris.target_names
)
print(cm_df)

# --------------------------------------------------------------
# 7. STRATEGIC TRADE-OFFS: Precision, Recall, F1 Score
#    F1 Score = harmonic mean of Precision and Recall.
#    A single balanced number that penalizes models which sacrifice
#    one metric heavily to boost the other.
# --------------------------------------------------------------
print("\nClassification Report (Precision / Recall / F1 Score):")
print(classification_report(y_test, predictions, target_names=iris.target_names))

# --------------------------------------------------------------
# 8. BONUS: Predict a brand-new, unseen flower sample
#    (demonstrates the trained model being used in the real world)
#
#    FIX: the new sample is now built as a DataFrame with the same
#    column names the scaler was fitted on. Passing a plain list
#    here (as the original code did) works, but sklearn raises a
#    UserWarning ("X does not have valid feature names") because
#    the scaler was fitted on named columns. Wrapping it in a
#    DataFrame removes that warning and is the more correct approach.
# --------------------------------------------------------------
print("=" * 65)
print("BONUS: PREDICT A NEW, UNSEEN SAMPLE")
print("=" * 65)

new_sample = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],  # sepal_len, sepal_wid, petal_len, petal_wid
    columns=iris.feature_names,
)
new_sample_scaled = scaler.transform(new_sample)
predicted_class = model.predict(new_sample_scaled)[0]
predicted_species = iris.target_names[predicted_class]

print(f"\nNew sample measurements: {new_sample.iloc[0].tolist()}")
print(f"Predicted species: {predicted_species}")

print("\nPipeline complete: Load -> Scale -> Split -> Train (KNN) -> Evaluate -> Predict.")
