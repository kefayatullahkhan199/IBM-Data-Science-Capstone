import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
d=pd.read_csv('data/dataset_part_2.csv')
app=Dash(__name__)
app.layout=html.Div([html.H1('SpaceX Falcon 9 landing analysis'),dcc.Dropdown(id='site',options=[{'label':x,'value':x} for x in ['All']+sorted(d.LaunchSite.unique())],value='All'),dcc.RangeSlider(id='payload',min=0,max=16000,step=100,value=[0,16000]),dcc.Graph(id='pie'),dcc.Graph(id='scatter')])
@app.callback(Output('pie','figure'),Output('scatter','figure'),Input('site','value'),Input('payload','value'))
def update(site,bounds):
    f=d if site=='All' else d[d.LaunchSite==site]
    f=f[f.PayloadMass.between(*bounds)].copy()
    f['Landing']=f.Class.map({0:'Not successful',1:'Successful'})
    return px.pie(f,names='Landing',title='Landing outcomes'),px.scatter(f,x='PayloadMass',y='Class',color='Landing',hover_data=['LaunchSite','Block'])
if __name__=='__main__':
    app.run(debug=False)
