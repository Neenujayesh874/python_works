import csv

class Toyota:

    def __init__(self):

        file_path="objectorientedprogramming\\toyota\\toyota.csv"

        fr=open(file_path,"r")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def total_cars(self):

        print(len(self.data))

    def model_cars_count(self):

        all_models=[c.get("model") for c in self.data]

        models_count={m:all_models.count(m) for m in all_models}

        print(models_count)

    def unique_models(self):

        models={c.get("model") for c in self.data}

        print(models)

    def most_expensive(self):

        price=[int(c.get("price")) for c in self.data]

        max_price=max(price)

        most_expensive=[c for c in self.data if int(c.get("price"))==max_price]

        print(most_expensive)

    def least_expensive(self):

        price=[int(c.get("price")) for c in self.data]

        min_price=min(price)

        least_expensive=[c for c in self.data if int(c.get("price"))==min_price]

        print(least_expensive)

    def hybrid_count(self):

        hybrid=[c for c in self.data if c.get("fuelType")=="Hybrid"]

        print(len(hybrid))

    def highest_mileage(self):

        mileages=[int(c.get("mileage")) for c in self.data]

        max_mileage=max(mileages)

        highest_mileage_car=[c for c in self.data if int(c.get("mileage"))==max_mileage]

        print(highest_mileage_car)

    def transmission_count(self):

        transmission_types=[c.get("transmission") for c in self.data]

        transmission_types_count={t:transmission_types.count(t) for t in transmission_types}

        print(transmission_types_count)

    def year_with_highest_car_count(self):

        years=[c.get("year") for c in self.data]

        year_car_count={y:years.count(y) for y in years}

        max_count=max(year_car_count.values())

        years_with_highest_car_count=[k for k,v in year_car_count.items() if v==max_count]

        print(years_with_highest_car_count)

    def max_engine_size_car(self):

        engine_sizes=[float(c.get("engineSize")) for c in self.data]

        max_engine_size=max(engine_sizes)

        cars_max_engine_size=[c for c in self.data if float(c.get("engineSize"))==max_engine_size]

        print(cars_max_engine_size)

    def model_avg_price(self):

        models_count={}

        models_price_sum={}

        for c in self.data:

            model=c.get("model")

            price=int(c.get("price"))

            if model in models_price_sum:

                models_price_sum[model]+=price

                models_count[model]+=1

            else:

                models_price_sum[model]=price

                models_count[model]=1

        models_price_avg={}
            
        for k in models_price_sum.keys():

            models_price_avg[k]=round(models_price_sum[k]/models_count[k],2)

        print(models_price_avg)


toyota_instance=Toyota()

toyota_instance.total_cars()

toyota_instance.model_cars_count()

toyota_instance.unique_models()

toyota_instance.most_expensive()

toyota_instance.least_expensive()

toyota_instance.hybrid_count()

toyota_instance.highest_mileage()

toyota_instance.transmission_count()

toyota_instance.year_with_highest_car_count()

toyota_instance.max_engine_size_car()

toyota_instance.model_avg_price()
