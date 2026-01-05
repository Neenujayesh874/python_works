file_path="file_operations\\movies\\movies.csv"

fr=open(file_path,"r")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]


first_five=data[:5]

#print("first five rows=",first_five)


#print("no. of movie records=",len(data))


# year=int(input("enter year:"))

# movie_in_year=[m.get("Film") for m in data if int(m.get("Year"))==year]

# print(movie_in_year)


movie_rating={m.get("Film"):int(m.get("Audience score %")) for m in data}

max_rating=max(movie_rating.values())

highest_rating_movies=[(k,v) for k,v in movie_rating.items() if v==max_rating]

#print(highest_rating_movies)


# genre=input("enter genre:")

# movie_of_genre=[m.get("Film") for m in data if m.get("Genre")==genre]

# print(movie_of_genre)


all_genres=[m.get("Genre") for m in data]

genre_mcount={g:all_genres.count(g) for g in all_genres}

#print(genre_mcount)


srt_rating=sorted(data,key=lambda m:int(m.get("Audience score %")),reverse=True)

#print(srt_rating)