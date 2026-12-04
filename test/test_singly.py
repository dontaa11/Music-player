
import unittest

from song import Song
from singly_linked_list import Playlist


class TestSinglyPlaylist(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist()

        self.songA = Song(1, "A", "Artist A", "Album A", 180)
        self.songB = Song(2, "B", "Artist B", "Album B", 200)
        self.songC = Song(3, "C", "Artist C", "Album C", 220)

    def test_add_song(self):
        self.assertTrue(self.playlist.add_song(self.songA))
        self.assertEqual(self.playlist.size, 1)

    def test_add_at_position(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC, 1)

        self.assertEqual(self.playlist.head.song.id, 1)
        self.assertEqual(self.playlist.head.next.song.id, 3)

    def test_duplicate_id(self):
        self.playlist.add_song(self.songA)

        duplicate = Song(1, "Different", "Artist", "Album", 200)

        self.assertFalse(self.playlist.add_song(duplicate))
        self.assertEqual(self.playlist.size, 1)

    def test_invalid_duration(self):
        invalid = Song(4, "D", "Artist", "Album", 0)

        self.assertFalse(self.playlist.add_song(invalid))
        self.assertEqual(self.playlist.size, 0)

    def test_invalid_position(self):
        self.assertFalse(self.playlist.add_song(self.songA, 2))
        self.assertEqual(self.playlist.size, 0)

    def test_delete_song(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertTrue(self.playlist.delete_song(1))
        self.assertEqual(self.playlist.head.song.id, 2)

    def test_navigation_boundary(self):
        self.playlist.add_song(self.songA)

        self.assertIsNone(self.playlist.next_song())
        self.assertEqual(self.playlist.current.song.id, 1)

    def test_reverse_playlist(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        current = self.playlist.current

        self.playlist.reverse_playlist()

        self.assertEqual(self.playlist.head.song.id, 3)
        self.assertEqual(self.playlist.tail.song.id, 1)
        self.assertIs(self.playlist.current, current)

    def test_total_duration(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertEqual(self.playlist.total_duration(), 380)


if __name__ == "__main__":
    unittest.main()

