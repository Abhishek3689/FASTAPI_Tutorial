from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from typing import List,Optional,Annotated,Literal
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,root_mean_squared_error
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,MinMaxScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
import joblib



app=FastAPI()



df=sns.load_dataset('tips')
model=LinearRegression()
num_col=['total_bill', 'size']
cat_col=['sex', 'smoker', 'day', 'time']

num_pipeline=Pipeline([
    ("imputer",SimpleImputer(strategy='median')),
    ('scaling',StandardScaler())
])
cat_pipeline=Pipeline([
    ("imputer",SimpleImputer(strategy='most_frequent')),
    ("encoding",OneHotEncoder())
])

preprocessor=ColumnTransformer([
    ("numerical_procesor",num_pipeline,num_col),
    ("categorical_processor",cat_pipeline,cat_col)
])

model_pipeline=Pipeline([
    ("transformer",preprocessor),
    ("Linear_model",model)
])
X=df.drop('tip',axis=1)
y=df['tip']

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=56)

X_train_1=preprocessor.fit_transform(X_train)
X_test_1=preprocessor.transform(X_test)

# model.fit(X_train_1,y_train)
# y_pred=model.predict(X_test_1)
print("Training Started ")
model_pipeline.fit(X_train,y_train)
y_pred=model_pipeline.predict(X_test)

score=r2_score(y_test,y_pred)

print("R2 Score :",score)

joblib.dump(model_pipeline,"model.joblib")
print("model Saved")


