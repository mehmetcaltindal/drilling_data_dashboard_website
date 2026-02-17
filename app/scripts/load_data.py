import pickle
import numpy as np
import pandas as pd
from scripts.helper_functions import *



class DrillingDataProcessor:
    def __init__(self):
        self.df_filtered = None

    def load_data(self, file_path, start_time, end_time):
        with open(file_path, 'rb') as f:
            ((df_a1, df_a2, df_a3), (mean_df_a, std_df_a)) = pickle.load(f)
        df = pd.concat([df_a1, df_a2, df_a3], axis=0)
        df = df * std_df_a + mean_df_a  
        df = df.loc[start_time:end_time]
        return df
    
    def load_csvs(self, file, start_time, end_time):

        df = pd.read_csv(file,skiprows=[1])
        df.set_index('TIME',inplace=True)
        df = df.loc[start_time:end_time]

        if 'timestamp' not in df.columns:
            df['timestamp'] = df.index
            df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

        return df

    def drilling_events(self, data):
        df = flag_drilling_events(data, verbose=False, max_start=data['HDEP'].iloc[0], 
                                  thresholdTrip=50, thresholdConnection=20, 
                                  resampling_interval='1s', eps=.000001)
        # return df.loc[(df['drilling']) & ~(df[['trip', 'connections', 'otherNonDrilling']].any(axis=1))]
        
        self.df_filtered = df
        return self.df_filtered
    
    def unit_check(self, file_name, df):
        
        df = df.copy()
      
        first_files = ["file1", "file2", "file3", "file7"]
        
        if file_name in first_files:
                
            if 'SPPAVG' in df.columns:
                df['SPPAVG'] = pd.to_numeric(df['SPPAVG'], errors='coerce') * 10
            
            # if 'WOBAVG' in df.columns:
            #     df['WOBAVG'] = pd.to_numeric(df['WOBAVG'], errors='coerce').fillna(0).clip(lower=0)
                  
            if file_name in ["file1", "file2", "file3"]:
                if 'HKLDAV' in df.columns:
                    df['HKLDAV'] = pd.to_numeric(df['HKLDAV'], errors='coerce') / 10

                if 'FLIAVG' in df.columns:
                    df['FLIAVG'] = pd.to_numeric(df['FLIAVG'], errors='coerce') * 1000
                
                if 'WOBAVG' in df.columns:
                    df['WOBAVG'] = (df['WOBAVG'] / 10).clip(lower=0)
            if file_name == "file7":
                if 'HKLDAV' in df.columns:
                    df['HKLDAV'] = pd.to_numeric(df['HKLDAV'], errors='coerce') / 10000
        
        else:
            # Default / other files
            if 'HKLDAVG-T' in df.columns:
                df['HKLDAVG-T'] = pd.to_numeric(df['HKLDAVG-T'], errors='coerce') / 10000
            
            if 'WOBAVG-T' in df.columns:
                df['WOBAVG-T'] = pd.to_numeric(df['WOBAVG-T'], errors='coerce') / 10000
        
        return df


    def find_column(self, df, *cols,  check_mean=True):
        
        existing_cols = [col for col in cols if col in df.columns]

        if not existing_cols:
            return None

        if check_mean and len(existing_cols) > 1:
            # pick column with largest mean (or we can use another physical constraint)
            a = max(existing_cols, key=lambda c: df[c].abs().mean())
            b = min(existing_cols, key=lambda c: df[c].abs().mean())

            if df[a].mean() < 10000:  # Hard constraint, can be made more robust
                return a
            else:
                return b



        return existing_cols[0]
    

    

    def column_mapping(self, data):
        column_mapping = {
            self.find_column(data, 'HDEP', 'HDEP-T'): 'hdep',
            self.find_column(data, 'HDTV', 'HDTV-T'): 'hdtv',
            self.find_column(data, 'ASMTVD1_T', 'ASMTVD1-T'): 'asmtvd1_t',
            self.find_column(data, 'ASMTVD2_T', 'ASMTVD2-T'): 'asmtvd2_t',
            self.find_column(data, 'ASMTVD3_T', 'ASMTVD3-T'): 'asmtvd3_t',
            self.find_column(data, 'ASMDEP1_T', 'ASMDEP1-T'): 'asmdep1_t',
            self.find_column(data, 'ASMDEP2_T', 'ASMDEP2-T'): 'asmdep2_t',
            self.find_column(data, 'ASMDEP3_T', 'ASMDEP3-T'): 'asmdep3_t',
            self.find_column(data, 'ASMECD1_T', 'ASMECD1-T'): 'asmecd1_t',
            self.find_column(data, 'ASMECD2_T', 'ASMECD2-T'): 'asmecd2_t',
            self.find_column(data, 'ASMECD3_T', 'ASMECD3-T'): 'asmecd3_t',
            self.find_column(data, 'SPPAVG', 'SPPAVG-T'): 'sppavg',
            self.find_column(data, 'ASMPIM1_T', 'ASMPIM1_T_NOV'): 'asmpim1_t',
            self.find_column(data, 'ASMPAM1_T', 'ASMPAM1_T_NOV'): 'asmpam1_t',
            self.find_column(data, 'ASMPAM2_T', 'ASMPAM2_T_NOV'): 'asmpam2_t',
            self.find_column(data, 'ASMPAM3_T', 'ASMPAM3_T_NOV'): 'asmpam3_t',
            self.find_column(data, 'PWPA_T', 'PWPA-T'): 'p_choke',
            self.find_column(data, 'FLIAVG', 'FLIAVG-T'): 'qin',
            self.find_column(data, 'FLOAVG', 'FLOAVG-T'): 'qout',
            self.find_column(data, 'DMIAVG', 'DMIAVG-T'): 'rho_out',
            self.find_column(data, 'DMOAVG', 'DMOAVG-T'): 'rho_in',
            self.find_column(data, 'ROPA', 'ROPAVG-T'): 'rop',
            self.find_column(data, 'TQABAV', 'TQABAVG-T'): 'torque',
            self.find_column(data, 'CTDI_T', 'CTDI-T'): 'inclination',
            self.find_column(data, 'ASMAAZM1_T', 'ASMAAZM1-T'): 'azimuth',
            'drilling': 'drilling',
            'trip': 'trip',
            'connections': 'connections',
            'otherNonDrilling': 'other_non_drilling',
            self.find_column(data, 'HKLDAV', 'HKLDAVG-T'): 'hl',
            self.find_column(data, 'RPMSAVG', 'RPMSAVG-T'): 'rpm',
            self.find_column(data, 'BPOS', 'BPOS-T'): 'bit_position',
            self.find_column(data, 'EWTEMP_T', 'PWTA-T'): 'temp',
            self.find_column(data, 'WOBAVG', 'WOBAVG-T'): 'wob'
        }

        # Remove None keys from mapping
        column_mapping = {k: v for k, v in column_mapping.items() if k is not None}

        # Only rename columns that exist
        existing_mapping = {k: v for k, v in column_mapping.items() if k in data.columns}
        data = data.rename(columns=existing_mapping)
        return data

    def required_columns(self, data):
        required_cols = [
            'timestamp', 'hdep', 'hdtv',
            'asmtvd1_t', 'asmtvd2_t', 'asmtvd3_t',
            'asmdep1_t', 'asmdep2_t', 'asmdep3_t',
            'asmecd1_t', 'asmecd2_t', 'sppavg',
            'asmpim1_t', 'asmpam1_t', 'asmpam2_t',
            'asmpam3_t', 'p_choke', 'qin', 'qout',
            'rho_in', 'rho_out', 'rop', 'torque',
            'inclination', 'azimuth',
            'drilling', 'trip', 'connections', 'other_non_drilling',
            'hl', 'rpm', 'bit_position', 'temp', 'wob'
        ]

        data = data.copy()

        if 'timestamp' not in data.columns:
            data['timestamp'] = data.index

        DEFAULTS = {

            'drilling': 0,
            'trip': 0,
            'connections': 0,
            'other_non_drilling': 0
        }

        for col in required_cols:
            if col not in data.columns:
                data[col] = DEFAULTS.get(col, np.nan)

        df_filtered = data[required_cols]

        df_filtered['timestamp'] = df_filtered['timestamp'].dt.tz_localize(None)

        return df_filtered


