import pandas as pd
import os
#rawDataFilePath = "../../data/rawData/ct/Stop_Activity_ST.xlsx"
rawDataFilePath = "../../data/rawData/ct/Stop_Activity.xlsx"

# st: 3 sheets, ct: 6 sheets. 
excelSheetNum = 0
isValidExcelSheet = True
totalBoardingCount = 0
totalAlightingCount = 0
while (isValidExcelSheet):
  # OPERATION_DATE  ROUTE_ID DIRECTION  TRIP_ID  VEHICLE_ID SCHED_DEPTIME ACT_ARRTIME ACT_DEPTIME  STOP_ORDER_NBR  STOP_ID  STOP  BOARDINGS  ALIGHTINGS
  try:
    print("reading page {0}".format(excelSheetNum))
    df = pd.read_excel(rawDataFilePath, sheet_name=excelSheetNum)
    
    sheetBoardings = df["BOARDINGS"].sum()
    print("sheet boardings: {0}".format(sheetBoardings))
    totalBoardingCount += sheetBoardings

    sheetAlightings = df["ALIGHTINGS"].sum()
    print("sheet Alightings: {0}".format(sheetAlightings))
    totalAlightingCount += sheetAlightings
    

    excelSheetNum += 1
  except:
    isValidExcelSheet = False

print("done")
print("totalBoardings: {0}".format(totalBoardingCount))
print("totalalightings: {0}".format(totalAlightingCount))


# df = pd.read_excel(rawDataFilePath, sheet_name=8)
# print(df.count())
# print(df.head(10))
# print(df.dtypes)