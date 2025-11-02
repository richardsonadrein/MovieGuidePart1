# Adrein Richardson
# CIS261
# Movie Guide Part 1

def display_menu():
        print("The Movie List Program")
        print()
        print("COMMAND MENU")
        print("list - List all movies")
        print("add - Add a movie")
        print("del - Delete a movie")
        print("exit - Exit program")
        print()

def create_movie_list():
        movies = ["Talk to Me", "Sinners", "Get Out"]
        return movies

def display_movies(movie_list):
        for index, movie in enumerate(movie_list, start=1):
            print(f"{index}. {movie}")

def add_movie(movie_list):
        movie_name = input("Enter a movie name: ")
        movie_list.append(movie_name)
        print(f"'{movie_name}' has been added.")
        print("Updated movie list:", movie_list)
        return movie_list

def delete_movie(movie_list):
        if not movie_list:
            print("There are no movies to delete.")
            return
        print("Current Movies:")
        for i, movie in enumerate(movie_list, 1):
            print(f"{i}. {movie}")
        while True:
            try:
                movie_number = int(input("Enter the number of the movie to delete: "))
                if 1 <= movie_number <= len(movie_list):
                    deleted_movie = movie_list.pop(movie_number - 1)
                    print(f"'{deleted_movie}' has been deleted from the list.")
                    break
                else:
                    print("Invalid number. Please enter a number from the list.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        print("\nUpdated Movie List: ")
        if movie_list:
                for i, movie in enumerate(movie_list, 1):
                    print(f"{i}. {movie}")
                if not movie_list:
                    print("The movie list is now empty.")
                
def main():
        display_menu()
        movies = create_movie_list()
        while True:
            command = input("Command:").lower()
            if command == "list":
                display_movies(movies)
            elif command == "add":
                movies = add_movie(movies)
            elif command == "del":
                movies = delete_movie(movies)
            elif command == "exit":
                print("Goodbye!")
                break
            else:
                print("Not a valid command. Please try again.")

if __name__ == "__main__":
    main()