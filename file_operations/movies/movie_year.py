file_path="file_operations\\movies\\movies.csv"

fr=open(file_path,"r")

year=input("enter year: ")

for line in fr:

    line=line.rstrip("\n")

    movie_elements=line.split(",")

    if movie_elements[7]==year:

        print(movie_elements[0]+"\n")
