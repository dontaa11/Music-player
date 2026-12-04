
# Music Playlist Engine

## Description

A music playlist implementation using three different linked-list
data structures in Python.

The project demonstrates how linked lists can be used to manage
songs and navigate through a playlist.

## Data Structures

1. Singly Linked List
2. Doubly Linked List
3. Circular Singly Linked List

## Song Information

Each song contains:

- ID
- Title
- Artist
- Album
- Duration

Song IDs must be unique within a playlist.
Song duration must be a positive integer.

## Features

- Add songs
- Insert songs at a specific position
- Delete songs
- Search for songs
- Navigate through songs
- Display the playlist
- Calculate total duration
- Reverse the playlist

Backward navigation is supported by the doubly linked list.

## Project Structure

music-playlist/

- main.py
- song.py
- singly_linked_list.py
- doubly_linked_list.py
- circular_linked_list.py
- tests/

## Running the Project

Run the demonstration:

    python main.py

Run all tests:

    python -m unittest discover -s tests -v

## Complexity Comparison

| Operation | Singly | Doubly | Circular |
|---|---:|---:|---:|
| Insert at beginning | O(1) | O(1) | O(1) |
| Insert at end | O(1) | O(1) | O(1) |
| Insert at position | O(n) | O(n) | O(n) |
| Search | O(n) | O(n) | O(n) |
| Delete by ID | O(n) | O(n) | O(n) |
| Next song | O(1) | O(1) | O(1) |
| Previous song | Not supported | O(1) | Not supported |
| Reverse | O(n) | O(n) | O(n) |
| Total duration | O(n) | O(n) | O(n) |

The insertion and deletion complexities include duplicate-ID
validation and searching for the requested position or song.

## Memory

- Singly linked list: one next reference per node.
- Doubly linked list: next and previous references per node.
- Circular singly linked list: one next reference per node,
  with the tail connected to the head.

## Testing

The project uses Python's built-in unittest module.

