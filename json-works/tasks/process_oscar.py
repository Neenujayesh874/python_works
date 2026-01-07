from json import load

class Oscar:

    def __init__(self):
        
        file_path="json-works\\tasks\\oscar-best-picture-award-winners.json"

        fr=open(file_path,"r",encoding="utf-8")

        self.data=load(fr)


#Create a new list that contains only the movie titles from the dataset.
    def movie_titles(self):

        movie_titles=[m.get("name") for m in self.data]

        print(movie_titles)

#Create a list that contains the movie title and release year for each Oscar-winning film.
    def title_ryear(self):

        lst=[(m.get("name"),m.get("released_year")) for m in self.data]

        print(lst)

#Get all movies that were released before the year 2000.
    def movie_before_2000(self):

        movies=[m.get("name") for m in self.data if int(m.get("released_year"))<2000]

        print(movies)

#Find all movies whose runtime is greater than 150 minutes.
    def runtime_grt_150(self):

        movies=[m.get("name") for m in self.data if m.get("duration")>"150 min"]

        print(movies)

#Create a list of movies where the director name starts with the letter “S”
    def director_s(self):

        movies=[m.get("name") for m in self.data if m.get("directors")[0].startswith("S")]

        print(movies)

#Count the total number of Oscar-winning movies in the dataset.
    def total_count(self):

        print(len(self.data))

#Find the earliest released movie in the dataset.
    def earliest_released(self):

        ryear=[int(m.get("released_year")) for m in self.data]

        min_yr=min(ryear)

        earliest=[m.get("name") for m in self.data if int(m.get("released_year"))==min_yr]

        print(earliest)

#Check whether all movies in the dataset have a valid release year (greater than 1900).
    def valid_release_yr(self):

        valid="True"

        for m in self.data:

            if int(m.get("released_year"))<1900:

                valid="False"

                break

        print(valid)

#Find all movies that were released after 2015 and won the Oscar.
    def movie_after_2015(self):

        movies=[m.get("name") for m in self.data if int(m.get("released_year"))>2015]

        print(movies)

    def m(self):
        
        movies=[(m.get("name"),len(m.get("directors"))) for m in self.data]

        print(movies)



oscar_instance=Oscar()

oscar_instance.movie_titles()

oscar_instance.title_ryear()

oscar_instance.movie_before_2000()

oscar_instance.runtime_grt_150()

oscar_instance.director_s()

oscar_instance.total_count()

oscar_instance.earliest_released()

oscar_instance.valid_release_yr()

oscar_instance.movie_after_2015()
