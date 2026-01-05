file_path="file_operations\\movies\\movies.csv"

fr=open(file_path,"r")

next(fr)

movie_ratings={}

for line in fr:

    line=line.rstrip("\n")

    movie_elements=line.split(",")

    name=movie_elements[0]

    rating=movie_elements[3]

    movie_ratings[name]=rating

highest_rating=max(movie_ratings.values())

print(highest_rating)

for k,v in movie_ratings.items():

    if v==highest_rating:

        print(k)