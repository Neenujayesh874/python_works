import csv

class IndianFood:

    def __init__(self):

        file_path="objectorientedprogramming\\tasks\\indian_food\\indian_food.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def food_count(self):

        print(len(self.data))

    def first_five(self):

        print(self.data[:5])

    def no_maida_foods(self):

        no_maida=[f.get("name") for f in self.data if "Maida flour" not in f.get("ingredients")]

        print(no_maida)

    def milk_foods(self):

        milk=[f.get("name") for f in self.data if "Milk" in f.get("ingredients")]

        print(milk)

    def diet_count(self):

        all_diets=[f.get("diet") for f in self.data]

        diet_count={d:all_diets.count(d) for d in all_diets}

        print(diet_count)

    def non_veg(self):

        non_veg=[f.get("name") for f in self.data if f.get("diet")=="non vegetarian"]

        print(non_veg)

    def high_prep_time(self):

        preps=[int(f.get("prep_time")) for f in self.data]

        high_prep=max(preps)

        high_prep_food=[(f.get("name"),f.get("prep_time")) for f in self.data if int(f.get("prep_time"))==high_prep]

        print(high_prep_food)

    def low_prep_time(self):

        preps=[int(f.get("prep_time")) for f in self.data if int(f.get("prep_time"))!=-1]

        low_prep=min(preps)

        low_prep_food=[(f.get("name"),f.get("prep_time")) for f in self.data if int(f.get("prep_time"))==low_prep]

        print(low_prep_food)

    def cook_time_thirty(self):

        thirty=[f.get("name") for f in self.data if int(f.get("cook_time"))==30]

        print(thirty)

    def prep_cook_less_than_thirty(self):

        foods=[f.get("name") for f in self.data if int(f.get("cook_time"))+int(f.get("prep_time"))<30]

        print(foods)

    def high_prep_cook_time(self):

        time_sum=[int(f.get("cook_time"))+int(f.get("prep_time")) for f in self.data]

        highest=max(time_sum)

        highest_time=[f.get("name") for f in self.data if int(f.get("cook_time"))+int(f.get("prep_time"))==highest]

        print(highest_time)

    def all_flavours(self):

        all_flav={f.get("flavor_profile") for f in self.data if f.get("flavor_profile")!="-1"}

        print(all_flav)

    def flav_count(self):

        all_flavs=[f.get("flavor_profile") for f in self.data if f.get("flavor_profile")!="-1"]

        flavor_count={p:all_flavs.count(p) for p in all_flavs}

        print(flavor_count)

    def all_courses(self):

        all_courses={f.get("course") for f in self.data}

        print(all_courses)

    def non_veg_main_course(self):

        nvmc=[f.get("name") for f in self.data if f.get("diet")=="non vegetarian" and f.get("course")=="main course"]

        print(nvmc)

    def maharashtra_sweets(self):

        foods=[f.get("name") for f in self.data if f.get("state")=="Maharashtra" and f.get("flavor_profile")=="sweet"]

        print(foods)

    def region_food_count(self):

        regions=[f.get("region") for f in self.data if f.get("region").isalpha()]

        region_food_c={r:regions.count(r) for r in regions}

        print(region_food_c)

    def kerala_foods(self):

        kerala_food=[f.get("name") for f in self.data if f.get("state")=="Kerala"]

        print(kerala_food)

    def jaggery_foods(self):

        jaggery=[f.get("name") for f in self.data if "jaggery" in f.get("ingredients")]

        print(jaggery)

    def srt_cook_time(self):

        srt=sorted(self.data,key=lambda f:f.get("cook_time"))

        srt_foods=[f.get("name") for f in srt]

        print(srt_foods)

solution_instance=IndianFood()

solution_instance.food_count()

solution_instance.first_five()

solution_instance.no_maida_foods()

solution_instance.milk_foods()

solution_instance.diet_count()

solution_instance.non_veg()

solution_instance.high_prep_time()

solution_instance.low_prep_time()

solution_instance.cook_time_thirty()

solution_instance.prep_cook_less_than_thirty()

solution_instance.high_prep_cook_time()

solution_instance.all_flavours()

solution_instance.flav_count()

solution_instance.all_courses()

solution_instance.non_veg_main_course()

solution_instance.maharashtra_sweets()

solution_instance.region_food_count()

solution_instance.kerala_foods()

solution_instance.jaggery_foods()

solution_instance.srt_cook_time()