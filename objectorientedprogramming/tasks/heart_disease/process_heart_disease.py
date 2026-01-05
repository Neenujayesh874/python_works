import csv

class HeartDiseasePrediction:

    def __init__(self):

        file_path="objectorientedprogramming\\tasks\\heart_disease\\Heart_Disease_Prediction.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def total_count(self):

        print(len(self.data))

    def most_freq_age(self):

        ages=[int(p.get("Age")) for p in self.data]

        ages_count={a:ages.count(a) for a in ages}

        most_freq_age_c=max(ages_count.values())

        most_freq_age=[k for k,v in ages_count.items() if v==most_freq_age_c]

        print(most_freq_age)

    def high_bp_count(self):

        high_bp=[p for p in self.data if int(p.get("BP"))>200]

        print(len(high_bp))


heart_disease_instance=HeartDiseasePrediction()

heart_disease_instance.total_count()

heart_disease_instance.most_freq_age()

heart_disease_instance.high_bp_count()

