
import unittest

from song import Song
from doubly_linked_list import Playlist


class TestDoublyPlaylist(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist()

        self.songA = Song(1, "A", "Artist A", "Album A", 180)
        self.songB = Song(2, "B", "Artist B", "Album B", 200)
        self.songC = Song(3, "C", "Artist C", "Album C", 220)

    def test_add_song(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertEqual(self.playlist.size, 2)
        self.assertIs(self.playlist.head.next, self.playlist.tail)
        self.assertIs(self.playlist.tail.prev, self.playlist.head)

    def test_previous_song(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertEqual(self.playlist.next_song().id, 2)
        self.assertEqual(self.playlist.previous_song().id, 1)

    def test_previous_boundary(self):
        self.playlist.add_song(self.songA)

        self.assertIsNone(self.playlist.previous_song())
        self.assertEqual(self.playlist.current.song.id, 1)

    def test_delete_current(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        self.playlist.next_song()
        self.playlist.delete_song(2)

        self.assertEqual(self.playlist.current.song.id, 3)

    def test_reverse_playlist(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        current = self.playlist.current

        self.playlist.reverse_playlist()

        self.assertEqual(self.playlist.head.song.id, 3)
        self.assertEqual(self.playlist.tail.song.id, 1)
        self.assertIs(self.playlist.current, current)

        self.assertIs(self.playlist.head.prev, None)
        self.assertIs(self.playlist.tail.next, None)

    def test_duplicate_id(self):
        self.playlist.add_song(self.songA)

        duplicate = Song(1, "Other", "Artist", "Album", 150)

        self.assertFalse(self.playlist.add_song(duplicate))


if __name__ == "__main__":
    unittest.main()

