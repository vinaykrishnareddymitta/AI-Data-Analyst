from fastapi import FastAPI,UploadFile,File


from csv_loader import load_csv,get_data

from agents.analysis_agent import analyze

from report import create_report



app=FastAPI()



@app.post("/upload")

async def upload(
file:UploadFile=File(...)
):


    path="uploads/"+file.filename


    with open(path,"wb") as f:

        f.write(
        await file.read()
        )


    preview=load_csv(path)



    return {

    "message":"Dataset uploaded",

    "preview":preview

    }





@app.post("/ask")


def ask(question:str):


    df=get_data()



    result=analyze(
    df.head(20),
    question
    )


    create_report(result)



    return {

    "AI Analysis":

    result

    }