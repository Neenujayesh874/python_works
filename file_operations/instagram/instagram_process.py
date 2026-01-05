file_path="file_operations\\instagram\\Instagram_Analytics.csv"

fr=open(file_path,"r")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]


"""count total no. of posts"""

#print(len(data))


"""print traffic source of first 10 posts"""

first_ten=data[:10]

first_ten_ts=[p.get("traffic_source") for p in first_ten]

#print(first_ten_ts)


"""print all unique content categories"""

unique_cat={p.get("content_category") for p in data}

#print(unique_cat)


"""print count of posts in each content categories"""

cont_cat=[p.get("content_category")for p in data]

cat_pcount={c:cont_cat.count(c) for c in cont_cat}

#print(cat_pcount)


"""count of reel posts"""

reels=[p for p in data if p.get("media_type")=="Reel"]

#print(len(reels))


"""find the post with highest likes"""

post_likes={p.get("post_id"):int(p.get("likes")) for p in data}

max_likes=max(post_likes.values())

post_max_likes=[(k,v) for k,v in post_likes.items() if v==max_likes]

#print(post_max_likes)


"""print count of posts coming from External traffic source"""

ext_ts_posts=[p.get("post_id") for p in data if p.get("traffic_source")=="External"]

#print(len(ext_ts_posts))


"""find posts with both likes>=100k and comments>=10k"""

like_coments=[p.get("post_id") for p in data if int(p.get("likes"))>=100000 and int(p.get("comments"))>=10000]

#print(like_coments)


"""find post with the lowest reach"""

post_reach={p.get("post_id"):int(p.get("reach")) for p in data}

min_reach=min(post_reach.values())

min_reach_post=[(k,v) for k,v in post_reach.items() if v==min_reach]

#print(min_reach_post)


"""print top 5 posts by engagement rate"""

srt_er=sorted(data,key=lambda p:float(p.get("engagement_rate")))

#print(srt_er[:5])


"""find average impressions of each content category"""

cat_impr={}

cats_count={}

for p in data:

    cc=p.get("content_category")

    impr=int(p.get("impressions"))

    if cc in cat_impr:

        cat_impr[cc]+=impr

        cats_count[cc]+=1

    else:

        cat_impr[cc]=impr

        cats_count[cc]=1

#print(cat_impr)

#print(cats_count)

cat_impr_avg={}

for k in cat_impr.keys():

    cat_impr_avg[k]=cat_impr[k]/cats_count[k]

#print(cat_impr_avg)


"""print all posts that gained more than or equal to 1000 followers"""

high_fg=[p.get("post_id") for p in data if int(p.get("followers_gained"))>=1000]

#print(high_fg)