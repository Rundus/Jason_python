import spaceToolsLib as stl
import datetime as dt
# get the data
data_dict = stl.loadDictFromFile('C:\Data\ACESII\L2\low\ACESII_36364_l2_langmuir_fixed.cdf')

# convert datetimes to TT2000 - seconds since january 1st, 2000

Epoch_T0 = stl.EpochTo_T0_Rocket(InputEpoch=data_dict['Epoch'][0],T0=dt.datetime(2022,11,20,17,20))
print(Epoch_T0)



