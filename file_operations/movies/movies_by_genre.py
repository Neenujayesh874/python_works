file_path="file_operations\\movies\\movies.csv"

fr=open(file_path,"r")

next(fr)

user_genre=input("enter genre: ")

for line in fr:

    line=line.rstrip("\n")

    movie_elements=line.split(",")

    if movie_elements[1]==user_genre:

        print(movie_elements[0])
