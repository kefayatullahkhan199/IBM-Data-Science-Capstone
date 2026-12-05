import pandas as pd
import sqlite3
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import folium
from folium.plugins import MarkerCluster
p=Path('outputs');p.mkdir(exist_ok=True)
d=pd.read_csv('data/dataset_part_2.csv')
d['Year']=pd.to_datetime(d.Date).dt.year
print(d.groupby('LaunchSite').Class.agg(['size','sum','mean']))
print(d.groupby('Orbit').Class.agg(['size','mean']))
print(d.groupby('Year').Class.mean())
for col in ['Orbit','LaunchSite','Year']:
    d.groupby(col).Class.mean().plot(kind='line' if col=='Year' else 'bar',ylim=(0,1),title='Landing success by '+col)
    plt.tight_layout();plt.savefig(p/f'{col}.png');plt.close()
for col in ['LaunchSite','Orbit']:
    for x in ['FlightNumber','PayloadMass']:
        for y,g in d.groupby('Class'):
            plt.scatter(g[x],g[col],label=str(y),alpha=.7)
        plt.legend();plt.xlabel(x);plt.tight_layout();plt.savefig(p/f'{x}_{col}.png');plt.close()
with sqlite3.connect(p/'launches.db') as con:
    d.to_sql('launches',con,if_exists='replace',index=False)
    for i,q in enumerate(["SELECT LaunchSite,COUNT(*) AS n, AVG(Class) AS rate FROM launches GROUP BY LaunchSite","SELECT Orbit, AVG(PayloadMass) AS mean_payload, MAX(PayloadMass) AS max_payload FROM launches GROUP BY Orbit","SELECT Outcome,COUNT(*) AS n FROM launches GROUP BY Outcome ORDER BY n DESC","SELECT Year,COUNT(*) AS n,AVG(Class) AS rate FROM launches GROUP BY Year","SELECT FlightNumber,Date,PayloadMass,LaunchSite FROM launches ORDER BY PayloadMass DESC LIMIT 10"]):
        pd.read_sql_query(q,con).to_csv(p/f'sql_{i+1}.csv',index=False)
m=folium.Map(location=[30,-100],zoom_start=4)
for site,g in d.groupby('LaunchSite'):
    folium.Marker([g.Latitude.iloc[0],g.Longitude.iloc[0]],tooltip=site).add_to(m)
    cluster=MarkerCluster(name=site).add_to(m)
    for row in g.itertuples():
        folium.CircleMarker([row.Latitude,row.Longitude],radius=5,color='green' if row.Class else 'red',popup=str(row.Date)).add_to(cluster)
folium.LayerControl().add_to(m);m.save(p/'launch_map.html')
num=['FlightNumber','PayloadMass','Flights','Block']
cat=['Orbit','LaunchSite','GridFins','Reused','Legs']
X=d[num+cat];y=d.Class
a,b,c,e=train_test_split(X,y,test_size=.2,random_state=2,stratify=y)
pre=ColumnTransformer([('num',StandardScaler(),num),('cat',OneHotEncoder(handle_unknown='ignore'),cat)])
models=[('LR',LogisticRegression(max_iter=2000),{'model__C':[.01,.1,1,10]}),('SVM',SVC(),{'model__C':[.1,1,10],'model__kernel':['rbf','linear','sigmoid']}),('Tree',DecisionTreeClassifier(random_state=2),{'model__max_depth':[2,3,4,5,None]}),('KNN',KNeighborsClassifier(),{'model__n_neighbors':[3,5,7,9]})]
results=[]
for name,model,grid in models:
    s=GridSearchCV(Pipeline([('pre',pre),('model',model)]),grid,cv=5);s.fit(a,c)
    pred=s.predict(b)
    results.append({'model':name,'cv_accuracy':s.best_score_,'test_accuracy':accuracy_score(e,pred),'confusion':str(confusion_matrix(e,pred).tolist()),'params':str(s.best_params_)})
pd.DataFrame(results).to_csv(p/'models.csv',index=False)
print(pd.DataFrame(results))
