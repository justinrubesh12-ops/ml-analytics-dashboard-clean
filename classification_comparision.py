import pandas as pd 
import joblib as jb
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split,RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier,ExtraTreesClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import f1_score,precision_score,recall_score,accuracy_score,confusion_matrix,ConfusionMatrixDisplay








file = r"C:/Users/justin/Downloads/HR_Attrition_With_NaN_And_Duplicates.csv"

df=pd.read_csv(file)

print(f"original dataframe without any modification := \n{df.head(10)}\n\n")




# frist we are goig to drop the duplicate
print("\n\nduplicate col count  := \n\nbefore :",len(df))
old=len(df)
df=df.drop_duplicates()
new=len(df)
total=old-new
print("after :",len(df))
print("duplicate handled :",total)

# so here this file contain the duplicate value 

#we are going to find the nan value 
print("\n\nnan count   := \n\nbefore : ",df.isna().sum().sum())
old2=df.isna().sum().sum()

ag=df["Age"].mean()
yc=df["YearsInCurrentRole"].median()
ya=df["YearsAtCompany"].median()

df=df.fillna({
    "Age":ag,
    "YearsInCurrentRole":yc,
    "YearsAtCompany":ya
})
new2=df.isna().sum().sum()
total2=old2+new2
print("after : ",df.isna().sum().sum())
print("total nan value handles :",total2)

mapping={
    "Yes":1,
    "No":0
}
df["Attrition"]=df["Attrition"].map(mapping)


numeric=[]
categ=[]
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        numeric.append(col)
    else:
        categ.append(col)    

categ.remove("MaritalStatus")
categ.remove("EducationField")
categ.remove("Over18")

df=pd.get_dummies(df,columns=categ,drop_first=True)

bools=[]
others=[]
for col in df.columns:
    if pd.api.types.is_bool_dtype(df[col]):
        bools.append(col)
    else:
        others.append(col)
df[bools]=df[bools].astype(int)

print(f"\n\n\nmodifyed dataframe for prediction\n\n{df.head(10)}")

# now we are going create a target and feture column 
selected_features = [
    "Age",
    "DistanceFromHome",
    "JobSatisfaction",
    "MonthlyIncome",
    "NumCompaniesWorked",
    "OverTime_Yes",
    "PercentSalaryHike",
    "TotalWorkingYears",
    "WorkLifeBalance",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsSinceLastPromotion",
    "YearsWithCurrManager"
]

y=df["Attrition"]
x=df[selected_features]




x_train,x_test,y_train,y_test=train_test_split(x,y,train_size=0.8,random_state=22)


models={
    "logistic reg":{
    "model":make_pipeline(StandardScaler(),LogisticRegression()),
    "params":{
        "logisticregression__max_iter":[5000,10000],
        "logisticregression__class_weight":[None,"balanced"],
        "logisticregression__C":[0.1,1,10],
        "logisticregression__tol":[0.01,0.1]
    }
   },
     "svc":{
         "model":make_pipeline(StandardScaler(),SVC()),
         "params":{
         "svc__kernel":["linear","rbf","poly"],
         "svc__class_weight":[None,"balanced"],
         "svc__C":[0.1,1,10],
         "svc__gamma":["scale"],
         "svc__degree":[2]
     }
     },
     "knn clasi":{
         "model":make_pipeline(StandardScaler(),KNeighborsClassifier()),
         "params":{
             "kneighborsclassifier__n_neighbors":[1,3,7,11,13],
             "kneighborsclassifier__weights":["uniform","distance"]
         }
     },
     "desicn tree":{
         "model":DecisionTreeClassifier(random_state=22),
         "params":{
             "criterion": ["gini", "entropy"],
            "max_depth": [3, 5, 10, None],
            "min_samples_split": [2, 4, 6, 10],
            "min_samples_leaf": [1, 2, 4, 6]
         }
     },
     "randm frst":{
         "model":RandomForestClassifier(random_state=22),
         "params":{
             "n_estimators": [50, 100],
            "max_depth": [3, 5, 10, None],
            "min_samples_split": [2, 4, 6],
            "min_samples_leaf": [1, 2, 4]
            }
     },
     "extra frst":{
         "model":ExtraTreesClassifier(random_state=22),
         "params":{
             "n_estimators": [50, 100, 150],
            "max_depth": [3, 5, 10, None],
            "min_samples_split": [2, 4, 6],
            "min_samples_leaf": [1, 2, 4]
         }
     },
     "gausian":{
         "model":GaussianNB(),
         "params":{
             "var_smoothing":[1e-12,1e-11,1e-10,1e-9, 1e-8,1e-7,1e-6,1e-5]
         }
     }
}
result=[]
best_class_score=-999
best_class_model=None
best_class_prediction=None
best_class_params=None
best_train_model=None
for name,info in models.items():
    best_model=info["model"]
    param=info["params"]

    find=RandomizedSearchCV(
        best_model,param,n_iter=5,scoring="f1",cv=3,random_state=22,n_jobs=-1
    )
    find.fit(x_train,y_train)
    model=find.best_estimator_
    prd=model.predict(x_test)
    f1=f1_score(y_test,prd)
    result.append({
        "model":name,
        "prediction":prd[:4],
        "accuracy":round(accuracy_score(y_test,prd),3),
        "precision":round(precision_score(y_test,prd,zero_division=0),3),
        "recall":round(recall_score(y_test,prd),3),
        "f1 score":round(f1_score(y_test,prd),3)
    })
    if f1>best_class_score:
        best_class_score=f1
        best_class_prediction=prd
        best_class_model=name
        best_class_params=find.get_params
        best_train_model=model
jb.dump(best_train_model,"best_attrition_model.pkl")        
results_df=pd.DataFrame(result)   
print(f" each algorithm best combination result := \n\n{results_df}\n")
print(f"\nthe best model score :=\n") 
print(f"best model : {best_class_model}\nbest score = {round(best_class_score,3)}\nbest prediction = {best_class_prediction[:4]}\nbest parameter = {best_class_params}")
 
best_model_df=pd.DataFrame({
    "best_model":[best_class_model],
    "best_score":[round(best_class_score,3)],
    "best_prediction":[best_class_prediction[0:4]],
    "best_parameters":[best_class_params]
})

best_model_df.to_csv("best_model",index=False)
results_df.to_csv("classification_report",index=False)

# for fi score
# plt.figure(figsize=(10,5))
# plt.bar(results_df["model"],results_df["f1 score"])
# plt.xlabel("model")
# plt.ylabel("f1 score")
# plt.ylim(0,0.8)
# plt.show()


# # line chart with comparision of all scores

# plt.figure(figsize=(12,6))

# plt.plot(
#     results_df["model"],
#     results_df["accuracy"],
#     marker="o",
#     linewidth=3,
#     markersize=6,
#     label="Accuracy"

# )
# plt.plot(
#     results_df["model"],
#     results_df["precision"],
#     marker="o",
#     linewidth=3,
#     markersize=6,
#     label="precision"
# )

# plt.plot(
#     results_df["model"],
#     results_df["recall"],
#     marker="o",
#     linewidth=3,
#     markersize=6,
#     label="recall"
# )

# plt.plot(
#     results_df["model"],
#     results_df["f1 score"],
#     marker="o",
#     linewidth=3,
#     markersize=6,
#     label="f1 score"
# )

# plt.title("classification score chart")
# plt.xlabel("model")
# plt.ylabel("scores")

# plt.grid(True)
# plt.legend()
# plt.show()




# # confusion matrix chart 
# cm=confusion_matrix(y_test,best_class_prediction)


# disp=ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=["No Attrition","Attrition"])

# disp.plot()
# plt.title(
#     f"confusion matrix chart - {best_class_model}"
# )
# plt.legend()
# plt.show()