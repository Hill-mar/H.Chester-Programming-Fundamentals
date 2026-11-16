# Author: Hilmar Chester
# Date: November 16, 2026
# Description: Organizes, displays, and analyzes a movie collection.
# Tier: Intermediate Level
#
# BASE Test results :
# 1.
# Your Movie Collection
# ===========================================================================================
# No. | Movie Title                        | Year | Genres                           | Rating
# -------------------------------------------------------------------------------------------
# 1   | The Odyssey                        | 2026 | Action / Adventure               |   9.40
# 2   | A Quiet Place                      | 2020 | Drama / Horror / Sci-Fi          |   8.40
# 3   | The Wolf of Wall Street            | 2013 | Crime / Comedy                   |   9.50
# 4   | Ready Player One                   | 2018 | Sci-Fi / Action                  |   8.30
# 5   | Norbit                             | 2007 | Comedy / Romance                 |   7.20

#2
# ===========================================================================================
# No. | Movie Title                        | Year | Genres                           | Rating
# -------------------------------------------------------------------------------------------
# 1   | Norbit                             | 2007 | Comedy / Romance                 |   7.20
# 2   | The Wolf of Wall Street            | 2013 | Crime / Comedy                   |   9.50
# 3   | Passengers                         | 2016 | Adventure / Drama / Romance      |   9.50
# 4   | Pirates of the Caribbean           | 2017 | Action / Adventure / Fantasy     |   8.40
# 5   | Ready Player One                   | 2018 | Sci-Fi / Action                  |   8.30
# 6   | A Quiet Place                      | 2020 | Drama / Horror / Sci-Fi          |   8.40
# 7   | The Odyssey                        | 2026 | Action / Adventure               |   9.40

# Top 3 Rated Movies
# ===========================================================================================
# No. | Movie Title                        | Year | Genres                           | Rating
# -------------------------------------------------------------------------------------------
# 1   | The Wolf of Wall Street            | 2013 | Crime / Comedy                   |   9.50
# 2   | Passengers                         | 2016 | Adventure / Drama / Romance      |   9.50
# 3   | The Odyssey                        | 2026 | Action / Adventure               |   9.40

# Collection average rating: 8.67

#==================== INTERMEDIATE Test results ==========================:
#Scenario1.
# Genres in the collection:
# Action / Adventure / Comedy / Crime / Drama / Fantasy / Horror / Romance / Sci-Fi

# Enter a genre to filter by: drama

# Movies in the drama Genre
# ===========================================================================================
# No. | Movie Title                        | Year | Genres                           | Rating
# -------------------------------------------------------------------------------------------
# 1   | Passengers                         | 2016 | Adventure / Drama / Romance      |   9.50
# 2   | A Quiet Place                      | 2020 | Drama / Horror / Sci-Fi          |   8.40

#Scenario 2
# Genres in the collection:
# Action / Adventure / Comedy / Crime / Drama / Fantasy / Horror / Romance / Sci-Fi

# Enter a genre to filter by: western
# No movies match the genre 'western'.


#Scenario 3.
# 1   | Norbit                             | 2007 | Comedy / Romance                 |   7.20
# Would you like to update a movie rating? (yes/no): yes
# Enter the movie title: norbit
# Enter the new rating: 8.2
# The rating for 'norbit' was updated.

# Collection After Rating Update
# ===========================================================================================
# No. | Movie Title                        | Year | Genres                           | Rating
# -------------------------------------------------------------------------------------------
# 1   | Norbit                             | 2007 | Comedy / Romance                 |   8.20
# 2   | The Wolf of Wall Street            | 2013 | Crime / Comedy                   |   9.50
# 3   | Passengers                         | 2016 | Adventure / Drama / Romance      |   9.50
# 4   | Pirates of the Caribbean           | 2017 | Action / Adventure / Fantasy     |   8.40
# 5   | Ready Player One                   | 2018 | Sci-Fi / Action                  |   8.30
# 6   | A Quiet Place                      | 2020 | Drama / Horror / Sci-Fi          |   8.40
# 7   | The Odyssey                        | 2026 | Action / Adventure               |   9.40

# Scenario 4.
# Would you like to update a movie rating? (yes/no): yes
# Enter the movie title: Shrek
# Enter the new rating: 6.3
# No movie titled 'Shrek' was found.

#Scenario 5.
# Genre Statistics
# ==================================================
# Genre                     Average Rating    Count
# --------------------------------------------------
# Crime                               9.50        1
# Adventure                           9.10        3
# Drama                               8.95        2
# Comedy                              8.85        2
# Romance                             8.85        2
# Action                              8.70        3
# Fantasy                             8.40        1
# Horror                              8.40        1
# Sci-Fi                              8.35        2

def create_movie(title, year, genres, rating):
    """Create and return a dictionary containing one movie's information."""
    movie = {
        "title": title,
        "year": year,
        "genres": genres,
        "rating": rating
    }
    return movie


def display_movies(movies, heading):
    """Display movies in a simple table with aligned columns."""
    print(f"\n{heading}")
    print("=" * 91)
    print(
        f"{'No.':<3} | {'Movie Title':<34} | {'Year':>4} | "
        f"{'Genres':<32} | {'Rating':>6}"
    )
    print("-" * 91)

    if not movies:
        print("No movies in this collection.")
        return

    for number, movie in enumerate(movies, start=1):
        genres_text = " / ".join(movie["genres"])
        print(
            f"{number:<3} | {movie['title']:<34} | {movie['year']:>4} | "
            f"{genres_text:<32} | {movie['rating']:>6.2f}"
        )


def find_top_rated(movies, n):
    """Return a new list containing the n highest-rated movies."""
    sorted_by_rating = sorted(
        movies,
        key=lambda movie: movie["rating"],
        reverse=True
    )
    return sorted_by_rating[:n]


def get_average_rating(movies):
    """Calculate the average movie rating using a loop and accumulator."""
    if not movies:
        return 0.0

    total_rating = 0.0

    for movie in movies:
        total_rating += movie["rating"]

    return round(total_rating / len(movies), 2)


def filter_by_genre(movies, genre):
    """Return movies containing the requested genre, ignoring case."""
    matching_movies = []
    target_genre = genre.lower()

    for movie in movies:
        for movie_genre in movie["genres"]:
            if movie_genre.lower() == target_genre:
                matching_movies.append(movie)
                break

    return matching_movies


def update_rating(movies, title, new_rating):
    """Update a matching movie's rating and report success as a boolean."""
    target_title = title.lower()

    for movie in movies:
        if movie["title"].lower() == target_title:
            movie["rating"] = new_rating
            return True

    return False


def get_genre_stats(movies):
    """Return genre, average rating, and movie count tuples."""
    unique_genres = []

    for movie in movies:
        for genre in movie["genres"]:
            if genre not in unique_genres:
                unique_genres.append(genre)

    genre_stats = []

    for genre in unique_genres:
        ratings_for_genre = []

        for movie in movies:
            for movie_genre in movie["genres"]:
                if movie_genre == genre:
                    ratings_for_genre.append(movie["rating"])
                    break

        total_rating = 0.0
        for rating in ratings_for_genre:
            total_rating += rating

        if ratings_for_genre:
            average_rating = round(
                total_rating / len(ratings_for_genre), 2
            )
            genre_stats.append(
                (genre, average_rating, len(ratings_for_genre))
            )

    genre_stats.sort(key=lambda item: item[1], reverse=True)
    return genre_stats


def sort_movies(movies, sort_key, reverse=False):
    """Return movies sorted by title, year, or rating without changing input."""
    if sort_key not in ("title", "year", "rating"):
        return movies[:]

    return sorted(movies, key=lambda movie: movie[sort_key], reverse=reverse)


# The collection starts with exactly five pre-loaded movie dictionaries.
movies = [
    {
        "title": "The Odyssey",
        "year": 2026,
        "genres": ["Action", "Adventure"],
        "rating": 9.4
    },
    {
        "title": "A Quiet Place",
        "year": 2020,
        "genres": ["Drama", "Horror", "Sci-Fi"],
        "rating": 8.4
    },
    {
        "title": "The Wolf of Wall Street",
        "year": 2013,
        "genres": ["Crime", "Comedy"],
        "rating": 9.5
    },
    {
        "title": "Ready Player One",
        "year": 2018,
        "genres": ["Sci-Fi", "Action"],
        "rating": 8.3
    },
    {
        "title": "Norbit",
        "year": 2007,
        "genres": ["Comedy", "Romance"],
        "rating": 7.2
    }
]


# Show the five movies that were loaded at the start.
display_movies(movies, "Your Movie Collection")

# Ask the user to add two movies to the collection.
for movie_number in range(2):
    print(f"\n--- Enter Movie {movie_number + 1} ---")

    title = input("Movie title: ")
    year = int(input("Release year: "))
    genres_input = input("Genres (separate multiple genres with commas): ")
    genres = [genre.strip() for genre in genres_input.split(",")]
    rating = float(input("Rating: "))

    new_movie = create_movie(title, year, genres, rating)

    # Store the rating to two decimal places in the new movie dictionary.
    new_movie["rating"] = round(new_movie["rating"], 2)
    movies.append(new_movie)

# Sort the full collection from oldest to newest and display it.
movies.sort(key=lambda movie: movie["year"])
display_movies(movies, "All Movies Sorted by Year")

# Display the three highest-rated movies without changing the collection order.
top_movies = find_top_rated(movies, 3)
display_movies(top_movies, "Top 3 Rated Movies")

# Calculate and display the average rating for the full collection.
average_rating = get_average_rating(movies)
print(f"\nCollection average rating: {average_rating:.2f}")

# Build and display a sorted list of unique genres directly from the movies.
unique_genres = []
for movie in movies:
    for key, value in movie.items():
        if key == "genres":
            for genre in value:
                if genre not in unique_genres:
                    unique_genres.append(genre)

unique_genres.sort()
print("\nGenres in the collection:")
print(" / ".join(unique_genres))

# Filter the collection by a genre entered by the user.
genre_to_find = input("\nEnter a genre to filter by: ")
genre_matches = filter_by_genre(movies, genre_to_find)

if genre_matches:
    display_movies(genre_matches, f"Movies in the {genre_to_find} Genre")
else:
    print(f"No movies match the genre '{genre_to_find}'.")

# Optionally update one movie's rating.
update_choice = input("\nWould you like to update a movie rating? (yes/no): ")

if update_choice.strip().lower() == "yes":
    title_to_update = input("Enter the movie title: ")
    replacement_rating = float(input("Enter the new rating: "))

    if update_rating(movies, title_to_update, replacement_rating):
        print(f"The rating for '{title_to_update}' was updated.")
        display_movies(movies, "Collection After Rating Update")
    else:
        print(f"No movie titled '{title_to_update}' was found.")

# Display average rating and movie count for every genre.
genre_statistics = get_genre_stats(movies)
print("\nGenre Statistics")
print("=" * 50)
print(f"{'Genre':<24} {'Average Rating':>15} {'Count':>8}")
print("-" * 50)

for genre, average, count in genre_statistics:
    print(f"{genre:<24} {average:>15.2f} {count:>8}")

# Let the user choose a separate sorted view of the collection.
sort_key = input("\nSort by title, year, or rating: ").strip().lower()
sort_direction = input("Order (ascending/descending): ").strip().lower()
reverse_order = sort_direction == "descending"

sorted_movies = sort_movies(movies, sort_key, reverse_order)
display_movies(
    sorted_movies,
    f"Movies Sorted by {sort_key.title()} ({sort_direction})"
)
