
from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None


class Playlist:
    def __init__(self):
        self.head = None
        self.current = None
        self.tail = None
        self.size = 0

    def song_exist(self, song):
        cursor = self.head

        while cursor is not None:
            if cursor.song.id == song.id:
                return True
            cursor = cursor.next

        return False

    def add_song(self, song, pos=None):
        if song.duration <= 0:
            return False

        if self.song_exist(song):
            return False

        if pos is None:
            pos = self.size

        if pos < 0 or pos > self.size:
            return False

        if pos == 0:
            success = self.add_beggining(song)
        elif pos == self.size:
            success = self.add_end(song)
        else:
            success = self.add_at_n_position(song, pos)

        if not success:
            return False

        self.size += 1
        return True

    def add_beggining(self, song):
        node = Node(song)

        node.next = self.head

        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
            self.current = node

        self.head = node

        return True

    def add_at_n_position(self, song, pos):
        node = Node(song)
        cursor = self.head

        for i in range(pos):
            cursor = cursor.next

        previous = cursor.prev

        node.next = cursor
        node.prev = previous

        previous.next = node
        cursor.prev = node

        return True

    def add_end(self, song):
        node = Node(song)

        if self.tail is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        return True

    def search_song(self, song_id):
        cursor = self.head

        while cursor is not None:
            if cursor.song.id == song_id:
                return cursor.song
            cursor = cursor.next

        return None

    def delete_song(self, song_id):
        cursor = self.head

        while cursor is not None:
            if cursor.song.id == song_id:
                break
            cursor = cursor.next

        if cursor is None:
            return False

        previous = cursor.prev
        successor = cursor.next

        if previous is None:
            self.head = successor
        else:
            previous.next = successor

        if successor is None:
            self.tail = previous
        else:
            successor.prev = previous

        if cursor == self.current:
            if successor is not None:
                self.current = successor
            else:
                self.current = previous

        self.size -= 1

        if self.size == 0:
            self.head = None
            self.tail = None
            self.current = None

        return True

    def next_song(self):
        if self.current is None or self.current.next is None:
            return None

        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None or self.current.prev is None:
            return None

        self.current = self.current.prev
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return

        cursor = self.head

        while cursor is not None:
            cursor.song.display_song()
            print("----------------")
            cursor = cursor.next

    def total_duration(self):
        total = 0
        cursor = self.head

        while cursor is not None:
            total += cursor.song.duration
            cursor = cursor.next

        return total

    def reverse_playlist(self):
        cursor = self.head

        while cursor is not None:
            next_node = cursor.next

            cursor.next = cursor.prev
            cursor.prev = next_node

            cursor = next_node

        self.head, self.tail = self.tail, self.head

