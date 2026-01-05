years=[2021,1999,1920,2024,1852,1991,2026,2000,2023,2016,2009]

for yr in years:

    if (yr%100==0 and yr%400==0) or (yr%100!=0 and yr%4==0):

        print(yr)

