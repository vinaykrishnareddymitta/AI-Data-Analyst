from model import ask_ai



def analyze(data,question):


    prompt=f"""

You are data analyst.


Dataset:

{data}


Question:

{question}


Give insights.

"""


    return ask_ai(prompt)