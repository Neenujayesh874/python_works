import csv

class CountryWiseCovid:

    def __init__(self):
        
        file_path="objectorientedprogramming\\tasks\\country_wise_covid\\country_wise_latest_covid.csv"

        fr=open(file_path,"r")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def country_count(self):

        print(len(self.data))

    def max_confirmed(self):

        confirmed=[int(c.get("Confirmed")) for c in self.data]

        highest=max(confirmed)

        print(highest)

    def zero_death_country(self):

        zero_death_c=[c.get("Country/Region") for c in self.data if int(c.get("Deaths"))==0]

        print(zero_death_c)

    def high_active(self):

        high_active=[c.get("Country/Region") for c in self.data if int(c.get("Active"))>50000]

        print(high_active)

    def min_newcases(self):

        newcases=[int(c.get("New cases")) for c in self.data]

        lowest=min(newcases)

        lowest_c=[c.get("Country/Region") for c in self.data if int(c.get("New cases"))==lowest]

        print(lowest_c)

    def new_death_high(self):

        new_death=[c.get("Country/Region") for c in self.data if int(c.get("New deaths"))>100]

        print(new_death)

    def unique_who_regions(self):

        who_regions={c.get("WHO Region") for c in self.data}

        print(who_regions)

    def who_region_count(self):

        who_regions=[c.get("WHO Region") for c in self.data]

        who_regions_c={r:who_regions.count(r) for r in who_regions}

        print(who_regions_c)

    def srt_based_on_deaths(self):

        srt_deaths=sorted(self.data,key=lambda c:c.get("Deaths"),reverse=True)

        srt_contries=[c.get("Country/Region") for c in srt_deaths]

        print(srt_contries)

    def highest_deaths_per_100(self):

        deaths_per_100=[float(c.get("Deaths / 100 Cases")) for c in self.data]

        highest=max(deaths_per_100)

        highest_c=[c.get("Country/Region") for c in self.data if float(c.get("Deaths / 100 Cases"))==highest]

        print(highest_c)

    def min_recovered_per_100_america(self):

        recovered_per_100=[float(c.get("Recovered / 100 Cases")) for c in self.data if c.get("WHO Region")=="Americas"]

        lowest=min(recovered_per_100)

        lowest_c=[c.get("Country/Region")for c in self.data if float(c.get("Recovered / 100 Cases"))==lowest]

        print(lowest_c)

    def south_east_asian_countries(self):

        se_asia_countries=[c.get("Country/Region") for c in self.data if c.get("WHO Region")=="South-East Asia"]

        print(se_asia_countries)

    def countries_starting_n(self):

        countries_n=[c.get("Country/Region") for c in self.data if c.get("Country/Region").startswith("N")]

        print(countries_n)

    def high_conf_last_week(self):

        conf_last_week=[c.get("Country/Region") for c in self.data if int(c.get("Confirmed last week"))>2000000]

        print(conf_last_week)

    def first_five_countries(self):

        first_five=self.data[:5]

        first_five_c=[c.get("Country/Region") for c in first_five]

        print(first_five_c)

    
covid_instance=CountryWiseCovid()

covid_instance.country_count()

covid_instance.max_confirmed()

covid_instance.zero_death_country()

covid_instance.high_active()

covid_instance.min_newcases()

covid_instance.new_death_high()

covid_instance.unique_who_regions()

covid_instance.who_region_count()

covid_instance.srt_based_on_deaths()

covid_instance.highest_deaths_per_100()

covid_instance.min_recovered_per_100_america()

covid_instance.south_east_asian_countries()

covid_instance.countries_starting_n()

covid_instance.high_conf_last_week()

covid_instance.first_five_countries()