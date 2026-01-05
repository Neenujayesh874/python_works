file_path="file_operations\\movies\\movies.csv"

top_rated_path="file_operations\\movies\\top_rated.csv"

fr=open(file_path,"r")

next(fr)

fw=open(top_rated_path,"w")

for line in fr:

    line=line.rstrip("\n")

    movie_element=line.split(",")

    if float(movie_element[4])>8.0:

        fw.write(movie_element[0]+"\n")
