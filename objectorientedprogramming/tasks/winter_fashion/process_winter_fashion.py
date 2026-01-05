import csv

class WinterDataSet:

    def __init__(self):
        
        file_path="objectorientedprogramming\\winter_fashion\\Winter_Fashion_Trends_Dataset.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def total_records(self):

        print(len(self.data))

    def unique_brands(self):

        uniq_brands={p.get("Brand") for p in self.data}

        print(uniq_brands)

    def trending_products_brands(self):

        trending={p.get("Brand") for p in self.data if p.get("Trend_Status")=="Trending"}

        print(trending)

    def gender_wise_product_count(self):

        all_genders=[p.get("Gender") for p in self.data]

        gwpc={g:all_genders.count(g) for g in all_genders}

        print(gwpc)

    def mango_brand_cats(self):

        mango_cats=[p.get("Category") for p in self.data if p.get("Brand")=="Mango"]

        print(mango_cats)

    def highest_price_product(self):

        all_prices=[float(p.get("Price(USD)")) for p in self.data]

        max_price=max(all_prices)

        highest_price_pro=[p for p in self.data if float(p.get("Price(USD)"))==max_price]

        print(highest_price_pro)

    def high_rating(self):

        high_rated_products=[p for p in self.data if float(p.get("Customer_Rating"))>=5.0]

        print(high_rated_products)

    def products_winter_2025(self):

        winter_2025_pros=[(p.get("Brand"),p.get("Category")) for p in self.data if p.get("Season")=="Winter 2025"]

        print(winter_2025_pros)

    def brandwise_avg_popularity_score(self):

        all_brands=[p.get("Brand") for p in self.data]

        brandwise_count={b:all_brands.count(b) for b in all_brands}

        brand_popularity_score={}

        brand_avg_ps={}

        for p in self.data:

            brand=p.get("Brand")

            popularity=float(p.get("Popularity_Score"))

            if brand in brand_popularity_score:

                brand_popularity_score[brand]+=popularity

            else:

                brand_popularity_score[brand]=1

        for k in brand_popularity_score.keys():

            brand_avg_ps[k]=round(brand_popularity_score[k]/brandwise_count[k],2)

        print(brand_avg_ps)

    def brand_emerging_count(self):

        brand_emerging_c={}

        for p in self.data:

            brand=p.get("Brand")

            trend=p.get("Trend_Status")

            if trend=="Emerging":

                if brand in brand_emerging_c:

                    brand_emerging_c[brand]+=1

                else:

                    brand_emerging_c[brand]=1

        print(brand_emerging_c)

winter_fashion_instance=WinterDataSet()

winter_fashion_instance.total_records()

winter_fashion_instance.unique_brands()

winter_fashion_instance.trending_products_brands()

winter_fashion_instance.gender_wise_product_count()

winter_fashion_instance.mango_brand_cats()

winter_fashion_instance.highest_price_product()

winter_fashion_instance.high_rating()

winter_fashion_instance.products_winter_2025()

winter_fashion_instance.brandwise_avg_popularity_score()

winter_fashion_instance.brand_emerging_count()