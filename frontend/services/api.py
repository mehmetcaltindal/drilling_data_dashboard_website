import requests
from frontend.config import  SECTION_DATA, TIMEOUT, WELLS_ENDPOINT,SECTIONS_ENDPOINT
import pandas as pd



def well_data(WELL_ENDPOINT=WELLS_ENDPOINT, timeout=TIMEOUT):    

    try:
        response = requests.get(WELL_ENDPOINT, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("Error fetching wells:", e)
        return []

def section_data(well_id, SECTIONS_ENDPOINT=SECTIONS_ENDPOINT, timeout=TIMEOUT):
    
    try:
        response = requests.get(SECTIONS_ENDPOINT.format(well_id=well_id), timeout=timeout)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("Error fetching sections:", e)
        return []


def get_sections_rows(well_id, section_ids=None, timeout=TIMEOUT):
    try:
        
        params = None
        if section_ids:
            params = [("section_ids", sid) for sid in section_ids]

        response = requests.get(SECTION_DATA.format(well_id=well_id), params=params, timeout=timeout)
        response.raise_for_status()
        df = pd.DataFrame(response.json())
        # print(df.head())
        return df

    except Exception as e:
        print("Error fetching section data:", e)
        return None
