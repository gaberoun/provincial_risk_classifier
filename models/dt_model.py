# IMPORT PACKAGES
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix, classification_report
from mlxtend.feature_selection import SequentialFeatureSelector as SFS


# LOADING DATASET
df = pd.read_csv("../data/master.csv")
df.head()


# PREPROCESSING
feature_cols = ['cropland_flooded', 'total_area_flooded',
                'perc_cropland_flooded', 'perc_total_area_flooded',
                'pop_exposed']

X = df[feature_cols]
y = df['risk_score']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)


# BUILDING THE DECISION TREE MODEL

# Create a classifier
clf = DecisionTreeClassifier(criterion="entropy", random_state=42)

# Create a pipeline
clf_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ('feature_selection', SFS(clf, k_features=5, forward=True)),
    ('classifier', DecisionTreeClassifier(random_state=42))
])

# Cross-validation strategy
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(clf_pipeline, X_train, y_train, cv=cv, scoring='accuracy')

# Check baseline scores
print("Scores for each fold:", scores)
print("Average accuracy:", scores.mean())

# Hyperparameter Tuning
param_grid = {
    'classifier__max_depth': [3, 5, 7],
    'classifier__min_samples_split': [2, 5, 10],
    'classifier__min_samples_leaf': [1, 2, 5],
    'classifier__criterion': ['gini', 'entropy']
}

grid_search = GridSearchCV(clf_pipeline, param_grid, cv=cv, scoring='accuracy')
grid_search.fit(X_train, y_train)
print("Best Hyperparameters:", grid_search.best_params_)
print(f"Best CV Score: {grid_search.best_score_:.4f}")


# MODEL ACCURACY
best_model = grid_search.best_estimator_
test_accuracy = best_model.score(X_test, y_test)
print(f"Test Set Accuracy: {test_accuracy:.4f}")

y_pred = best_model.predict(X_test)

# Confusion matrix and metrics
cm = confusion_matrix(y_test, y_pred, labels=[1, 2, 3])

ax = plt.subplot()
sns.heatmap(cm, annot=True, fmt="d")

ax.set_xlabel('Prediction')
ax.set_ylabel('Target')
ax.set_title('Confusion Matrix')
ax.xaxis.set_ticklabels([1, 2, 3])
ax.yaxis.set_ticklabels([1, 2, 3])

plt.show()

print(classification_report(y_test, y_pred))