

import pandas as pd 
import matplotlib.pyplot as plt  
import seaborn as sns  




ratings = pd.read_csv('u.data', sep='\t', names=['user_id', 'movie_id', 'rating', 'timestamp'])

movies = pd.read_csv('u.item', sep='|', encoding='latin-1', usecols=[0,1], names=['movie_id','title'])


data = pd.merge(ratings, movies, on='movie_id')


print("First 5 rows of data:")
print(data.head())

print("\nData info:")
print(data.info())

print("\nCheck for missing values:")
print(data.isnull().sum())



movie_ratings = data.groupby('title')['rating'].mean()

rating_counts = data.groupby('title')['rating'].count()


ratings_summary = pd.DataFrame({'average_rating': movie_ratings, 'num_ratings': rating_counts})

print("\nTop 10 movies by average rating:")
print(ratings_summary.sort_values('average_rating', ascending=False).head(10))

print("\nTop 10 most rated movies:")
print(ratings_summary.sort_values('num_ratings', ascending=False).head(10))


plt.figure(figsize=(10,6))
sns.histplot(data['rating'], bins=5, kde=False)
plt.title('Distribution of Movie Ratings')
plt.xlabel('Rating')
plt.ylabel('Count')
plt.show()

plt.figure(figsize=(10,6))
sns.scatterplot(x='num_ratings', y='average_rating', data=ratings_summary)
plt.title('Number of Ratings vs Average Rating')
plt.xlabel('Number of Ratings')
plt.ylabel('Average Rating')
plt.show()

top_movies = ratings_summary[ratings_summary['num_ratings']>=50].sort_values('average_rating', ascending=False)
print("\nTop 10 recommended movies for a user:")
print(top_movies.head(10))



