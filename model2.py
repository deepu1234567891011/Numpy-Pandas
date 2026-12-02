import pandas as pd
from sklearn.tree import DecisionTreeClassifier
data={
    "attendance":[95,90,80,85,75,70,65],
    "internal_marks":[90,85,80,75,70,65,0],
    "result":['pass','pass','pass','pass','pass','pass','Fail']
}
df=pd.DataFrame(data)
print(df)
# process x,y
x=df[["attendance","internal_marks"]]
y=df[["result"]]
# fit a model
model=DecisionTreeClassifier()
model.fit(x,y)
print("model learned")
# predict a model
new_student=[[60,0]]
print("new studnet result:",model.predict(new_student))