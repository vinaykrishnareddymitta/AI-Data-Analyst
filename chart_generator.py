import matplotlib.pyplot as plt



def create_chart(df):


    column=df.columns[0]


    values=df.columns[1]



    plt.bar(
        df[column],
        df[values]
    )


    path="reports/chart.png"


    plt.savefig(path)


    return path