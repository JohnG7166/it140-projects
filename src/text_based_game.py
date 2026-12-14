# Name: John Granados
# Course: IT-140
# Project Two: Text-Based Adventure Game
# Game: The Enchanted Kingdom

"""A text-based adventure game about collecting six magical items."""


def show_instructions():
    """Display the game objective and the commands the player can use."""
    print("\nTHE ENCHANTED KINGDOM")
    print("Collect all 6 magical items before entering the Dark Throne Room.")
    print("If you enter the Dark Throne Room before collecting everything, you lose.")
    print("\nMovement commands: go north, go south, go east, go west")
    print("Item command: get item name")
    print("Example: get silver key")
    print("Type quit to stop playing.\n")


def show_status(current_room, inventory, rooms):
    """Show the player's location, collected items, and any item in the room."""
    print("\n------------------------------")
    print("You are in the", current_room)
    print("Inventory:", inventory)

    room_item = rooms[current_room].get("item")
    if room_item and room_item not in inventory:
        print("You see:", room_item)
    else:
        print("There is no item to collect here.")

    print("------------------------------")


def main():
    """Run the game until the player wins, loses, or quits."""
    # Each room lists the directions that lead to connected rooms.
    # The connections follow the arrows on the Project One room map.
    rooms = {
        "Enchanted Gates": {
            "north": "Mystical Garden",
            "south": "Crystal Cave"
        },
        "Mystical Garden": {
            "south": "Wizard's Tower",
            "east": "Royal Library",
            "west": "Enchanted Gates",
            "item": "Silver Key"
        },
        "Royal Library": {
            "west": "Mystical Garden",
            "east": "Potion Chamber",
            "south": "Vault",
            "item": "Spell Book"
        },
        "Potion Chamber": {
            "west": "Royal Library",
            "south": "Dark Throne Room",
            "item": "Magic Potion"
        },
        "Crystal Cave": {
            "north": "Enchanted Gates",
            "east": "Wizard's Tower",
            "item": "Pink Crystal"
        },
        "Wizard's Tower": {
            "north": "Mystical Garden",
            "west": "Crystal Cave",
            "east": "Vault",
            "item": "Golden Wand"
        },
        "Vault": {
            "north": "Royal Library",
            "west": "Wizard's Tower",
            "east": "Dark Throne Room",
            "item": "Magic Necklace"
        },
        "Dark Throne Room": {}
    }

    total_items = 6
    current_room = "Enchanted Gates"
    inventory = []

    show_instructions()

    # Continue asking for commands until the player wins, loses, or quits.
    while True:
        # Check the villain room as soon as the player enters it.
        if current_room == "Dark Throne Room":
            if len(inventory) == total_items:
                print("\nCongratulations! You collected all six magical items")
                print("and defeated the villain in the Dark Throne Room!")
                print("Thanks for playing. Hope you enjoyed the game.")
            else:
                print("\nThe villain catches you before you collect all six items!")
                print("GAME OVER! Thanks for playing.")
            break

        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip().lower()

        if command == "quit":
            print("Thanks for playing. Hope you enjoyed the game.")
            break

        # Handle movement commands such as 'go north' or simply 'north'.
        if command.startswith("go "):
            direction = command[3:].strip()
        else:
            direction = command

        if direction in ["north", "south", "east", "west"]:
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("You moved", direction + ".")
            else:
                print("You cannot go that way. Choose a direction shown on the map.")

        # Handle item collection commands.
        elif command.startswith("get "):
            requested_item = command[4:].strip()
            room_item = rooms[current_room].get("item")

            if room_item and requested_item == room_item.lower():
                if room_item not in inventory:
                    inventory.append(room_item)
                    print("You collected the", room_item + "!")
                else:
                    print("You already collected this item.")
            elif room_item:
                print("That is not the item in this room. You see the", room_item + ".")
            else:
                print("There is no item to collect in this room.")

        else:
            print("Invalid command. Enter go north/south/east/west or get item name.")


if __name__ == "__main__":
    main()


