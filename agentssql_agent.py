from model import ask_ai



def generate_sql(
question,
columns
):


    prompt=f"""

You are SQL expert.

Create SQL query.

Columns:

{columns}


Question:

{question}


Return only SQL.

"""


    return ask_ai(prompt)