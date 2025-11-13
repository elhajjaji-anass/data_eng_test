import pandas as pd 

def load_data(): 

    result  = pd.export_to('s3://data-eng-interviews/results/AnassELHAJJAJI/')
    return result