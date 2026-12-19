class Song:
    """Represents a song and tracks library-wide statistics across instances."""

    # Class attributes shared across all Song instances
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}  # Singular to match the test suite (Song.artist_count)

    def __init__(self, name, artist, genre):
        # Instance attributes unique to each song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update class-level trackers via self so subclasses bind to their own cls
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total number of songs created."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the global list if it is not already recorded."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the global list if they are not already recorded."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment the count for an existing genre, or initialize it at 1."""
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artist_count(cls, artist):
        """Increment the count for an existing artist, or initialize it at 1."""
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1


if __name__ == "__main__":
    # Sample run for manual checks and screenshots; skipped when imported by pytest
    Song("99 Problems", "Jay Z", "Rap")
    Song("Halo", "Beyonce", "Pop")
    Song("Smells Like Teen Spirit", "Nirvana", "Rock")
    Song("Out of Touch", "Hall and Oates", "Pop")
    Song("Sara Smile", "Hall and Oates", "Pop")

    print("Count:", Song.count)
    print("Genres:", Song.genres)
    print("Artists:", Song.artists)
    print("Genre count:", Song.genre_count)
    print("Artist count:", Song.artist_count)