import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load dataset
df = pd.read_csv('ecommerce_delivery_dataset.csv')

# 2. Clean data
if 'Order_ID' in df.columns:
    df.drop(columns=['Order_ID'], inplace=True)

df = df.dropna(subset=['Delivery_Delayed'])

X = df.drop(columns=['Delivery_Delayed'])
y = df['Delivery_Delayed'].astype(int)

num_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
cat_cols = X.select_dtypes(include=['object']).columns.tolist()

# 3. Pipelines
num_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

cat_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', num_pipeline, num_cols),
    ('cat', cat_pipeline, cat_cols)
])

# 4. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 5. Train Model
full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

full_pipeline.fit(X_train, y_train)

# 6. Evaluate
y_pred = full_pipeline.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))

# 7. Save model
joblib.dump(full_pipeline, 'delivery_delay_pipeline.pkl')
print("Brain saved inside 'delivery_delay_pipeline.pkl'!")