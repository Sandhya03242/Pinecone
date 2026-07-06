from fastapi import FastAPI
from pymongo import MongoClient

mongo_url="mongodb+srv://s3870172_db_user:QkgdsYXdr4GpOgrG@cluster0.lxcocy9.mongodb.net/?appName=Cluster0"
client=MongoClient(mongo_url)
db=client['sample_mflix']
theaters_collection=db['theaters']



app=FastAPI()
@app.get("/")
def root():
    return {"Message":"Connected to MongoDB Cluster0!"}



# get all movies
@app.get("/theaters")
def get_theater():
    theaters=[]
    for theater in theaters_collection.find():
        theater["_id"]=str(theater["_id"])
        theaters.append(theater)
    return {"theaters":theaters}


@app.get("/theater/city")
def get_theater_city(city:str):
    theaters=[]
    theater_city=theaters_collection.find({"location.address.city":city})
    for t in theater_city:
        t["_id"]=str(t["_id"])
        theaters.append(t)
    return {"theaters":theaters}
    
