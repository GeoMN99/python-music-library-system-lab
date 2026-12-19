# Music Library System

A Python implementation of a `Song` class that models individual tracks while tracking library-wide analytics—total song count, unique genres and artists, and song counts per genre and artist—using class attributes and `@classmethod` methods.

## Visuals

![Passing pytest output for TestSong](assets/test-output.png)

*Replace the image path above with your screenshot showing the passing `pytest` output (and/or `python3 song.py` output).*

## Installation

1. Clone the repository:

   ```bash
   git clone [https://github.com/GeoMN99/python-music-library-system-lab.git](https://github.com/GeoMN99/python-music-library-system-lab.git)
   cd python-music-library-system-lab
   ```

2. Ensure you have **Python 3** and **pytest** installed:

   ```bash
   python3 --version
   pip install pytest
   ```

*(No Node.js or `npm install` step is required for this Python project.)*

## Usage

Run `song.py` directly to execute the sample block and print the aggregated class attributes:

```bash
python3 lib/song.py
```

Expected output:

```text
Count: 5
Genres: ['Rap', 'Pop', 'Rock']
Artists: ['Jay Z', 'Beyonce', 'Nirvana', 'Hall and Oates']
Genre count: {'Rap': 1, 'Pop': 3, 'Rock': 1}
Artist count: {'Jay Z': 1, 'Beyonce': 1, 'Nirvana': 1, 'Hall and Oates': 2}
```

You can also import `Song` into another module or interactive Python session:

```python
from song import Song

track = Song("Halo", "Beyonce", "Pop")
print(track.name, track.artist, track.genre)
print(Song.count)         # 1
print(Song.genre_count)   # {'Pop': 1}
print(Song.artist_count)  # {'Beyonce': 1}
```

## Class Overview

Every time a `Song` instance is initialized via `__init__(self, name, artist, genre)`, it invokes five `@classmethod` helpers through `self` (so subclasses inherit and bind to their own `cls` cleanly):

| Member | Type | Purpose |
| :--- | :--- | :--- |
| `name`, `artist`, `genre` | Instance attrs | Metadata for each song |
| `count` | Class attr (`int`) | Total number of songs created |
| `genres` | Class attr (`list`) | Unique genres recorded |
| `artists` | Class attr (`list`) | Unique artists recorded |
| `genre_count` | Class attr (`dict`) | Number of songs per genre |
| `artist_count` | Class attr (`dict`) | Number of songs per artist |
| `add_song_to_count(cls)` | Class method | Increments `cls.count` by `1` |
| `add_to_genres(cls, genre)` | Class method | Appends `genre` if not already present |
| `add_to_artists(cls, artist)` | Class method | Appends `artist` if not already present |
| `add_to_genre_count(cls, genre)` | Class method | Increments or initializes genre count |
| `add_to_artist_count(cls, artist)` | Class method | Increments or initializes artist count |

*Note: `artist_count` and `add_to_artist_count` use singular `artist` to match the repository's automated test suite.*

## Running Tests

Run the full test suite with `pytest`:

```bash
pytest
```

Run the whole file rather than filtering individual tests with `-k`, because `TestSong` verifies cumulative class-level counts across sequential tests. Sample instances in `song.py` are wrapped inside `if __name__ == "__main__":` so importing `Song` does not pollute class state during test runs.

## Contributing

This repository is a completed curriculum lab. If you extend it locally, create a feature branch, add tests covering any new behavior (such as subclasses of `Song`), and open a Pull Request against `main`.

## Acknowledgments

Adapted from the [learn-co-curriculum/python-music-library-system-lab](https://github.com/learn-co-curriculum/python-music-library-system-lab) exercise.

## License

For educational use.