all_users={"sachin","dravid","laxman","ganguly","sreenath","zaheer","dhoni","yuvi","kaif"}

sachin_friends={"dravid","laxman","ganguly"}

frnd_suggestions=all_users.difference(sachin_friends)

frnd_suggestions.remove("sachin")

print(frnd_suggestions)

dhoni_friends={"dravid","laxman","yuvi","kaif"}

mutual_frnds=sachin_friends.intersection(dhoni_friends)

print(mutual_frnds)