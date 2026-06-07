from fastapi import FastAPI,Path,HTTPException,Query
import json
app=FastAPI()



def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)

    return data 

@app.get("/")
def hello():
    return {
        "message":"patients data management system",
    }

#########################################

@app.get("/view")
def view():
    data=load_data()
    return data

#########################################

@app.get("/patient/{patient_id}")
def view_patient(patient_id:str=Path(...,description="Id of the patient in the db",example="P001")):
    #load all the patients
    data=load_data()
    
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="patient not found")

#########################################

@app.get("/sort")
def sort_patients(sort_by:str=Query(...,description="sort on the basis of height ,weight or bmi"),order:str=Query("asc",description="sort by asc or desc order")):
    valid_fields=["height","weight","bmi"]
    valid_order=["asc","desc"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'Not under sorting condition {valid_fields}')
    

    if order not in valid_order:
        raise HTTPException(status_code=400,detail=f'This is wrong order {order}')
    

    if order=="asc":
        bool_val=False
    else:
        bool_val=True
    data=load_data()
    sorted_data=sorted(data.values(), key=lambda x: x.get(sort_by,0), reverse=bool_val)
    return sorted_data

#########################################
@app.get("/about")
def function1():
    return {
        "message":"Our mission is to promote health awareness and make healthcare data more accessible, organized, and useful for both healthcare professionals and individuals. We believe that technology can play a significant role in improving health monitoring and supporting informed healthcare decisions."
    }

#########################################

@app.get("/contact")
def function1():
    return "Thank you for using our platform and being a part of our journey toward smarter healthcare management."