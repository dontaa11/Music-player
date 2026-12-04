
from song import Song
from singly_linked_list import Playlist


def main():
    playlist = Playlist()

    songA = Song(1, "Song A", "Artist A", "Album A", 180)
    songB = Song(2, "Song B", "Artist B", "Album B", 200)
    songC = Song(3, "Song C", "Artist C", "Album C", 220)

    playlist.add_song(songA)
    playlist.add_song(songB)
    playlist.add_song(songC, 1)

    print("Music Playlist")
    print("----------------")

    playlist.display_playlist()

    print("Total duration:", playlist.total_duration())

    print("\nPlaying next song:")

    next_song = playlist.next_song()

    if next_song is not None:
        next_song.display_song()


if __name__ == "__main__":
    main()

