import csv

class DogBreeds:

    def __init__(self):
        
        file_path="objectorientedprogramming\\tasks\\dog_breeds\\dog_breeds_dataset.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def breed_count(self):

        print(len(self.data))

    def first_five_breeds(self):

        first_five=self.data[:5]

        first_five_breeds=[b.get("Breed") for b in first_five]

        print(first_five_breeds)

    def breeds_from_france(self):

        breeds_france=[b.get("Breed") for b in self.data if b.get("Country of Origin")=="France"]

        print(breeds_france)

    def brown_breeds(self):

        brown=[b.get("Breed") for b in self.data if "Brown" in b.get("Fur Color")]

        print(brown)

    def tallest_breed(self):

        heights_upper_lim=[int(b.get("Height (in)").split("-")[1]) for b in self.data]

        max_height=max(heights_upper_lim)

        print(max_height)

        tallest={b.get("Breed") for b in self.data if int(b.get("Height (in)").split("-")[1])==max_height}

        print(tallest)

    def friendly_breeds(self):

        friendly=[b.get("Breed") for b in self.data if "friendly" in b.get("Character Traits") or "Friendly" in b.get("Character Traits")]

        print(friendly)
        
    def country_breeds_count(self):

        countries=[b.get("Country of Origin") for b in self.data]

        country_breeds={c:countries.count(c) for c in countries}

        print(country_breeds)

    def shortest_longevity(self):

        longevity=[int(b.get("Longevity (yrs)").split("-")[0]) for b in self.data]

        min_longevity=min(longevity)

        print(min_longevity)

        shortest_longevity={b.get("Breed") for b in self.data if int(b.get("Longevity (yrs)").split("-")[0])==min_longevity}

        print(shortest_longevity)

    def breeds_cancer(self):

        cancer_breeds=[b.get("Breed") for b in self.data if "cancer" in b.get("Common Health Problems") or "Cancer" in b.get("Common Health Problems")]

        print(cancer_breeds)


dog_breed_instance=DogBreeds()

dog_breed_instance.breed_count()

dog_breed_instance.first_five_breeds()

dog_breed_instance.breeds_from_france()

dog_breed_instance.brown_breeds()

dog_breed_instance.tallest_breed()

dog_breed_instance.friendly_breeds()

dog_breed_instance.country_breeds_count()

dog_breed_instance.shortest_longevity()

dog_breed_instance.breeds_cancer()