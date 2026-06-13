import pandas as pd


data=None



def load_csv(path):

    global data


    data=pd.read_csv(path)


    return data.head().to_string()



def get_data():

    return data