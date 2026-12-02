import pandas as pd
from sklearn.tree import DecisionTreeClassifier
data={
    "budget":[100,150,20,30,200,250,300,350],
    "trailer_views":[80,90,10,15,95,100,11,120],
    "result":["HIT","HIT","FLOP","FLOP","HIT","HIT","HIT","HIT"]
}
df=pd.DataFrame(data)
print(df)
# processx,y
x=df[["budget","trailer_views"]]
y=df[["result"]]
# fit data
model=DecisionTreeClassifier()
model.fit(x,y)
print("model trained!!")
# predict
new_movie=[[240,120]]
new_movie1=[[40,20]]
print("new movie result:",model.predict(new_movie))
print("new movie result: ",model.predict(new_movie1))
