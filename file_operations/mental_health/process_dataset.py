file_path="file_operations\\mental_health\\mental_health_social_media_dataset.csv"

fr=open(file_path,"r")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]

# person_name,age,date,gender,platform,daily_screen_time_min,social_media_time_min,
# negative_interactions_count,positive_interactions_count,sleep_hours,physical_activity_min,
# anxiety_level,stress_level,mood_level,mental_state


"""count how many users are in the dataset"""

print("no.of users=",len(data))

print()


"""count how many users are stressed"""

stressed=[p for p in data if p.get("mental_state")=="Stressed"]

print("no. of stressed users=",len(stressed))

print()


"""find the user with maximum daily screen time"""

screen_times=[int(p.get("daily_screen_time_min")) for p in data]

max_screen_time=max(screen_times)

print("max screen time=",max_screen_time)

max_screen_time_user=[p.get("person_name") for p in data if int(p.get("daily_screen_time_min"))==max_screen_time]

print("user with max daily screen time=",max_screen_time_user)

print()


"""print all unique platforms"""

unique_platforms={p.get("platform") for p in data}

print("unique platforms=",unique_platforms)

print()


"""count how many users are on each platform"""

platforms=[p.get("platform") for p in data]

platform_users_count={pl:platforms.count(pl) for pl in platforms}

print("count of users in each platforms=",platform_users_count)

print()


"""find the youngest and oldest users"""

all_ages=[int(p.get("age")) for p in data]

min_age=min(all_ages)

max_age=max(all_ages)

youngest=[p.get("person_name") for p in data if int(p.get("age"))==min_age]

oldest=[p.get("person_name") for p in data if int(p.get("age"))==max_age]

print("youngest users=",youngest)

print("oldest users=",oldest)

print()


"""compute average sleep for:users with screen time > 300 and users with screen time < 300"""

sleep_low_screentime=[float(p.get("sleep_hours")) for p in data if int(p.get("daily_screen_time_min"))<300]

avg_sleep_low_screentime=sum(sleep_low_screentime)/len(sleep_low_screentime)

print("average sleep for users with screen time < 300=",round(avg_sleep_low_screentime,2))

sleep_high_screentime=[float(p.get("sleep_hours")) for p in data if int(p.get("daily_screen_time_min"))>300]

avg_sleep_high_screentime=sum(sleep_high_screentime)/len(sleep_high_screentime)

print("average sleep for users with screen time > 300=",round(avg_sleep_high_screentime,2))

print()


"""compute gender-wise average stress levels"""

gc={}

gender_stresslevel={}

for p in data:

    gender=p.get("gender")

    stress=int(p.get("stress_level"))

    if gender in gender_stresslevel:

        gender_stresslevel[gender]+=stress

        gc[gender]+=1

    else:

        gender_stresslevel[gender]=stress

        gc[gender]=1

#print(gc)

#print(gender_stresslevel)

gender_avg_stress={}

for k in gc.keys():

    gender_avg_stress[k]=round((gender_stresslevel[k]/gc[k]),2)

print("gender wise avg stress levels=",gender_avg_stress)

print()


"""find count of users whose negative interactions count equal to positive interactions count"""

users=[p.get("person_name") for p in data if int(p.get("positive_interactions_count"))==int(p.get("negative_interactions_count"))]

print("count of users whose negative interactions count equal to positive interactions count=",len(users))

print()


"""find top 5 users with highest social media time min"""

srt=sorted(data,key=lambda p:int(p.get("social_media_time_min")),reverse=True)

first_five_srtd=srt[:5]

users_high_smt=[p.get("person_name") for p in first_five_srtd]

print("top 5 users with highest social media time min=",users_high_smt)