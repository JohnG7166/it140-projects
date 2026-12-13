"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# Set the player's starting room for the simplified prototype.
current_room = "Great Hall"
# Main gameplay loop
while current_room != "exit":
    print("\nYou are currently in the", current_room)

    command = input("Enter a direction (north, south, east, west) or exit: ").lower()

    if command == "exit":
        current_room = "exit"
        print("Thanks for playing!")

    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
        print("You moved to the", current_room)

    else:
        print("Invalid direction. You cannot go that way.")


# TODO: Run and debug all milestone cases in prototype/README.md.
