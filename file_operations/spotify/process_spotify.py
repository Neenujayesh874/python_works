file_path="file_operations\\spotify\\spotify_data.csv"

fr=open(file_path,"r",encoding="utf-8")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]

#print(data)


first_five=data[:5]

first_five_tracks=[t.get("track_name") for t in first_five]

#print(first_five_tracks)


#print("total number of tracks=",len(data))


artist_names={t.get("artist_name") for t in data}

#print(artist_names)


explicit_songs=[t for t in data if t.get("explicit")=="TRUE"]

#print("count of explicit tracks=",len(explicit_songs))


popular_tracks=[t.get("track_name") for t in data if int(t.get("track_popularity"))>50]

#print(popular_tracks)


popularity=[int(t.get("track_popularity")) for t in data]

highest_popularity=max(popularity)

most_popular_track=[t.get("track_name") for t in data if int(t.get("track_popularity"))==highest_popularity]

#print("most popular track:",most_popular_track)


avg_track_popularity=sum(popularity)/len(popularity)

#print("average popularity=",avg_track_popularity)


albums=[t.get("album_name") for t in data]

album_tracks_count={alb:albums.count(alb) for alb in albums}

#print(album_tracks_count)


#artist_name=input("enter artist name:")

#artist_song=[t.get("track_name") for t in data if t.get("artist_name")==artist_name]

#print(artist_song)


track_duration=[float(t.get("track_duration_min")) for t in data]

max_track_dur=max(track_duration)

longest_track=[t.get("track_name") for t in data if float(t.get("track_duration_min"))==max_track_dur]

#print(longest_track)


artist_followers={t.get("artist_name"):int(t.get("artist_followers")) for t in data}

srt_artist_followers=sorted(artist_followers,key=artist_followers.get)

print(srt_artist_followers[-6:-1])


explicit_popularity=[int(t.get("track_popularity")) for t in data if t.get("explicit")=="TRUE"]

avg_explicit_popularity=sum(explicit_popularity)/len(explicit_popularity)

#print("average explicit popularity=",avg_explicit_popularity)

non_explicit_popularity=[int(t.get("track_popularity")) for t in data if t.get("explicit")=="FALSE"]

avg_non_explicit_popularity=sum(non_explicit_popularity)/len(non_explicit_popularity)

#print("average non-explicit popularity=",avg_non_explicit_popularity)


artist_genres=[t.get("artist_genres") for t in data]

genres_tracks={g:artist_genres.count(g) for g in artist_genres}

#print(genres_tracks)
