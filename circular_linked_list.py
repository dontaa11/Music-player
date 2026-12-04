
from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.current = None
        self.tail = None
        self.size = 0

    def song_exist(self, song):
        cursor = self.head

        for i in range(self.size):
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

        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            node.next = node
        else:
            node.next = self.head
            self.head = node
            self.tail.next = node

        return True

    def add_at_n_position(self, song, pos):
        node = Node(song)
        previous = self.head

        for i in range(pos - 1):
            previous = previous.next

        node.next = previous.next
        previous.next = node

        return True

    def add_end(self, song):
        node = Node(song)

        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            node.next = node
        else:
            node.next = self.head
            self.tail.next = node
            self.tail = node

        return True

    def search_song(self, song_id):
        cursor = self.head

        for i in range(self.size):
            if cursor.song.id == song_id:
                return cursor.song
            cursor = cursor.next

        return None

    def delete_song(self, song_id):
        if self.head is None:
            return False

        previous = self.tail
        cursor = self.head

        for i in range(self.size):
            if cursor.song.id == song_id:
                break

            previous = cursor
            cursor = cursor.next
        else:
            return False

        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
            self.size = 0
            return True

        successor = cursor.next

        previous.next = successor

        if cursor == self.head:
            self.head = successor

        if cursor == self.tail:
            self.tail = previous

        self.tail.next = self.head

        if cursor == self.current:
            self.current = successor

        self.size -= 1

        return True

    def next_song(self):
        if self.current is None:
            return None

        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return

        cursor = self.head

        for i in range(self.size):
            cursor.song.display_song()
            print("----------------")
            cursor = cursor.next

    def total_duration(self):
        total = 0
        cursor = self.head

        for i in range(self.size):
            total += cursor.song.duration
            cursor = cursor.next

        return total

    def reverse_playlist(self):
        if self.head is None or self.size == 1:
            return

        previous = self.tail
        cursor = self.head
        old_head = self.head

        for i in range(self.size):
            next_node = cursor.next
            cursor.next = previous
            previous = cursor
            cursor = next_node

        self.head = previous
        self.tail = old_head
        self.tail.next = self.head

