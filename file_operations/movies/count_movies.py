file_path="file_operations\\movies\\movies.csv"

fr=open(file_path,"r")

count=0

for line in fr:

    count+=1

count_excluding_header=count-1

print(count_excluding_header)