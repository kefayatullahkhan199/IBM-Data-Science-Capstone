import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
p=Path('outputs');p.mkdir(exist_ok=True)
url='https://api.spacexdata.com/v4/launches/past'
r=requests.get(url,timeout=60);r.raise_for_status()
d=pd.json_normalize(r.json())
d.to_csv(p/'api_raw.csv',index=False)
url='https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches'
r=requests.get(url,headers={'User-Agent':'EducationalDataScienceProject/1.0'},timeout=60);r.raise_for_status()
soup=BeautifulSoup(r.text,'html.parser')
for i,t in enumerate(soup.select('table.wikitable')):
    pd.read_html(str(t))[0].to_csv(p/f'wiki_{i}.csv',index=False)
