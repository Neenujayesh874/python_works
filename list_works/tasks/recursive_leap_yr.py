years=[2005,2004,2008,2010,2024,2028,2024,2005]

leap_year=set()

for yr in years:

    if (yr%100==0 and yr%400==0) or (yr%100!=0 and yr%4==0) and years.count(yr)>1:

        leap_year.add(yr)

print(leap_year)
