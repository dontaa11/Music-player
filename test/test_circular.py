
import unittest

from song import Song
from circular_linked_list import Playlist


class TestCircularPlaylist(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist()

        self.songA = Song(1, "A", "Artist A", "Album A", 180)
        self.songB = Song(2, "B", "Artist B", "Album B", 200)
        self.songC = Song(3, "C", "Artist C", "Album C", 220)

    def test_add_song(self):
        self.playlist.add_song(self.songA)

        self.assertIs(self.playlist.tail.next, self.playlist.head)

    def test_circular_navigation(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertEqual(self.playlist.next_song().id, 2)
        self.assertEqual(self.playlist.next_song().id, 1)

    def test_insert_at_middle(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC, 1)

        self.assertEqual(self.playlist.head.next.song.id, 3)
        self.assertIs(self.playlist.tail.next, self.playlist.head)

    def test_delete_song(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        self.assertTrue(self.playlist.delete_song(2))
        self.assertEqual(self.playlist.size, 2)
        self.assertIs(self.playlist.tail.next, self.playlist.head)

    def test_delete_current(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        self.playlist.next_song()
        self.playlist.delete_song(2)

        self.assertEqual(self.playlist.current.song.id, 3)

    def test_delete_last_song(self):
        self.playlist.add_song(self.songA)

        self.assertTrue(self.playlist.delete_song(1))

        self.assertIsNone(self.playlist.head)
        self.assertIsNone(self.playlist.tail)
        self.assertIsNone(self.playlist.current)
        self.assertEqual(self.playlist.size, 0)

    def test_reverse_playlist(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)
        self.playlist.add_song(self.songC)

        self.playlist.reverse_playlist()

        self.assertEqual(self.playlist.head.song.id, 3)
        self.assertEqual(self.playlist.tail.song.id, 1)
        self.assertIs(self.playlist.tail.next, self.playlist.head)

    def test_total_duration(self):
        self.playlist.add_song(self.songA)
        self.playlist.add_song(self.songB)

        self.assertEqual(self.playlist.total_duration(), 380)


if __name__ == "__main__":
    unittest.main()

