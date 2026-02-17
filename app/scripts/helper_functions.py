import pandas as pd
import numpy as np

def flag_drilling_events(df2,verbose=False,max_start=0.,thresholdTrip = 50, thresholdConnection = 20,resampling_interval='1s',eps=.000001):
    
    
    df = df2.copy()
    skip_first_stand = True

    iStartDrilling = -1
    iDrillingPeriods = []
    drillingPeriods = []
    drilling = np.full((len(df.index)), 0)
    iStand = np.full((len(df.index)), -99)
    trip = np.full((len(df.index)), 0)
    connection = np.full((len(df.index)), 0)
    connectionIndex = np.full((len(df.index)), -99)
    tripIndex = np.full((len(df.index)), -99)
    otherNonDrilling = np.full((len(df.index)), 0)
    
    if 'HDEP-T' in df :
    
        df['HDEP'] = df['HDEP-T']
        
    if 'DEP-T' in df :
    
        df['DEP'] = df['DEP-T']
        
    if 'DEPTH_BIT' in df:
        df['BPOS'] = df['DEPTH_BIT']

    # Skips the first part of the well which may have constant inconsistent values 
    indices = np.where(df.HDEP.values <= max_start)[0]
    if len(indices) > 0:
        istart = indices[0]  # first valid index
    else:
        istart = 0  # or handle missing case
    print('Start drill recorded: Index {} Time {}'.format(istart+1,df.index[istart+1]))

    for i in range(istart+2,len(df)):
        if df.HDEP.values[i] > (df.HDEP.values[i-1]+eps): # Drilling
            drilling[i] = 1
            if iStartDrilling < 0: # First drilling period
                iStartDrilling = i - 1; 
                tStartDrilling = df.index[i - 1]
            elif drilling[i-1] == 0: # was not drilling previously
                iStartDrilling = i - 1; 
                tStartDrilling = df.index[i - 1]  
            elif i == (len(df) - 1): # Reached the end of data in a drilling period
                iLastDrilling = i; 
                tLastDrilling = df.index[i]
                iDrillingPeriods.append((iStartDrilling,iLastDrilling))
                drillingPeriods.append((tStartDrilling,tLastDrilling))

        else: # Not drilling
            if drilling[i-1] == 1: # Was drilling and stopped
                iLastDrilling = i-1; 
                tLastDrilling = df.index[i-1]
                iDrillingPeriods.append((iStartDrilling,iLastDrilling))
                drillingPeriods.append((tStartDrilling,tLastDrilling))
            
    
    nDrillPeriods = len(drillingPeriods)
    print(nDrillPeriods)
    #First stand
    iStand[iDrillingPeriods[0][0]:(iDrillingPeriods[0][1]+1)] = 0
    current = 0
    currentTrip = 0
    currentConnection = 0
    
    for iPeriod in range(1,nDrillPeriods):
        zmin = df.iloc[iDrillingPeriods[iPeriod-1][1]:(iDrillingPeriods[iPeriod][0]+1)].DEP.min()
        zmax = df.iloc[iDrillingPeriods[iPeriod-1][1]:(iDrillingPeriods[iPeriod][0]+1)].DEP.max()
        bp0 = df.iloc[iDrillingPeriods[iPeriod-1][1]-10:iDrillingPeriods[iPeriod-1][1]].BPOS.mean()
        bp1 = df.iloc[iDrillingPeriods[iPeriod][0]:iDrillingPeriods[iPeriod][0]+10].BPOS.mean()
        
        if zmax - zmin > thresholdTrip:
            trip[iDrillingPeriods[iPeriod-1][1]+1:iDrillingPeriods[iPeriod][0]] = 1
            tripIndex[iDrillingPeriods[iPeriod-1][1]+1:iDrillingPeriods[iPeriod][0]] = currentTrip
            currentTrip += 1
            current +=1
            iStand[iDrillingPeriods[iPeriod][0]:(iDrillingPeriods[iPeriod][1]+1)] = current
            
            if verbose:
                print('Tripping ', currentTrip-1,' from:',(iDrillingPeriods[iPeriod-1][1],iDrillingPeriods[iPeriod][0]-1), current-1, )                
                #print('Drilling from:',(iDrillingPeriods[iPeriod][0],iDrillingPeriods[iPeriod][1]),'  Stand:',current,'  Length drilled:',df.HDEP[iDrillingPeriods[iPeriod][1]]-df.HDEP[iDrillingPeriods[iPeriod][0]])                

        elif bp1-bp0 > thresholdConnection:
            connection[iDrillingPeriods[iPeriod-1][1]+1:iDrillingPeriods[iPeriod][0]] = 1
            connectionIndex[iDrillingPeriods[iPeriod-1][1]+1:iDrillingPeriods[iPeriod][0]] = currentConnection
            current +=1
            currentConnection +=1
            iStand[iDrillingPeriods[iPeriod][0]:(iDrillingPeriods[iPeriod][1]+1)] = current
            if verbose:
                print('Connection ',currentConnection-1,' from:',(iDrillingPeriods[iPeriod-1][1],iDrillingPeriods[iPeriod][0]-1))                
                #print('Drilling from:',(iDrillingPeriods[iPeriod][0],iDrillingPeriods[iPeriod][1]),'  Stand:',current,'  Length drilled:',df.HDEP[iDrillingPeriods[iPeriod][1]]-df.HDEP[iDrillingPeriods[iPeriod][0]])                


        else:
            otherNonDrilling[iDrillingPeriods[iPeriod-1][1]+1:iDrillingPeriods[iPeriod][0]] = True            
            iStand[iDrillingPeriods[iPeriod][0]:(iDrillingPeriods[iPeriod][1]+1)] = current
            #if verbose:
            #    print('Other Non Drilling from:',(iDrillingPeriods[iPeriod-1][1],iDrillingPeriods[iPeriod][0]-1))                
            #    print('Drilling from:',(iDrillingPeriods[iPeriod][0],iDrillingPeriods[iPeriod][1]),'  Stand:',current,'  Length drilled:',df.HDEP[iDrillingPeriods[iPeriod][1]]-df.HDEP[iDrillingPeriods[iPeriod][0]])                

    # Classification after the last drilling period (if any)
    
    if iDrillingPeriods[nDrillPeriods-1][1]< len(df):
        trip[iDrillingPeriods[nDrillPeriods-1][1]+1:] = 1
        tripIndex[iDrillingPeriods[nDrillPeriods-1][1]+1:] = currentTrip
        currentTrip += 1     
        if verbose:
            print('Tripping ', currentTrip-1,' from:',(iDrillingPeriods[nDrillPeriods-1][1],len(df)))                
        
        
    df['drilling'] = drilling
    df['connections'] = connection
    df['trip'] = trip
    df['otherNonDrilling'] = otherNonDrilling
    df['drilling_index'] = iStand
    df['triping_index'] = tripIndex
    df['connection_index'] = connectionIndex
    return df


