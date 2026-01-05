file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\words.txt"

fr=open(file_path,"r")

result=[]

for line in fr:

    line=line.rstrip("\n")

    word=line.replace(" ","")

    result.append(word)

print(result)