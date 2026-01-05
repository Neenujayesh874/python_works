languages=["c","c++","java","asp","django","flask"]


languages.append("python")

print(languages)


languages.insert(2,"javascript")

print(languages)


popped_item=languages.pop(1)

print(popped_item)

print(languages)


languages.remove("java")

print(languages)


pos=languages.index("python")

print(pos)


freq=languages.count("python")

print(freq)


languages.reverse()

print(languages)


languages.sort()

print(languages)

languages.sort(reverse=True)

print(languages)


ammu_fav_colors=["red","yellow","blue"]

appu_fav_colors=ammu_fav_colors.copy()

appu_fav_colors[1]="green"

print("appu fav colors:",appu_fav_colors)

print("ammu fav colors:",ammu_fav_colors)