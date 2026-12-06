# Member 3 Full Name

from Magtoto import Playlist
from Ramos import Song

def input_song(label):
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print(f"{label} cannot be empty. Please try again.")


def main():
    playlist = Playlist()

    while True:
        print("\n--- Playlist Menu ---")
        print("add     - Add a new song")
        print("get     - Get a song by title")
        print("get all - Display all songs")
        print("remove  - Remove a song by title")
        print("count   - Show total number of songs")
        print("exit    - Exit the program")

        action = input("\nWhat would you like to do? ").strip().lower()

        if action == "add":
            title = input_song("Title")
            artist = input_song("Artist")
            album = input_song("Album")
            duration = input_song("Duration")
            language = input_song("Language")

            song = Song(title, artist, album, duration, language)
            playlist.add(song)
            print(f'Added "{song}" to the playlist.')

        elif action == "get":
            title = input_song("Enter title to search")
            found = playlist.getBy(title)
            if found:
                print(f"Found: {found}")
                print(
                    f"Details -> Title: {found.title}, Artist: {found.artist}, "
                    f"Album: {found.album}, Duration: {found.duration}, "
                    f"Language: {found.language}"
                )
            else:
                print(f'No song found with title "{title}".')

        elif action == "get all":
            songs = playlist.getAll()
            if not songs:
                print("The playlist is empty.")
            else:
                print("Songs in playlist:")
                for song in songs:
                    print(song)

        elif action == "remove":
            title = input_song("Enter title to remove")
            if playlist.removeBy(title):
                print(f'Removed song with title "{title}".')
            else:
                print(f'No song found with title "{title}".')

        elif action == "count":
            print(f"Total songs: {playlist.count()}")

        elif action == "exit":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please try again and choose between the options.")


if __name__ == "__main__":
    main()
