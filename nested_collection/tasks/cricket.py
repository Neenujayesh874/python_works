team = {
"player1": {"name": "Rohit", "role": "Batsman"},
"player2": {"name": "Bumrah", "role": "Bowler"}
}

for p in team:

    if team[p]["name"]=="Bumrah":

        print(team[p]["role"])


team["player1"]["matches"]=250

print(team)


for p in team:

    if team[p]["name"]=="Bumrah":

        del (team[p]["role"])

print(team)

