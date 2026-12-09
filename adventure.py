"""A small choose-your-own-adventure game."""


def choose(prompt, options):
    while True:
        print(f"\n{prompt}")
        for number, description in options.items():
            print(f"{number}. {description}")

        choice = input("> ").strip()
        if choice in options:
            return choice
        print("Please choose one of the listed numbers.")


def play():
    print("THE LOST MAP")
    print("You find an old map leading to a hidden mountain treasure.")
    route = choose("At the edge of the woods, where do you go?", {
        "1": "Follow a trail into the forest",
        "2": "Enter a cave beneath the mountain",
    })

    if route == "1":
        print("\nYou walk beneath tall pines and reach a rushing river.")
        crossing = choose("How will you cross?", {
            "1": "Step carefully across a fallen log",
            "2": "Follow the river upstream",
        })
        if crossing == "1":
            print("\nYou cross safely and find the treasure under an ancient oak. You win!")
        else:
            print("\nThe river leads you to a quiet village where you share your map. Adventure over!")
    else:
        print("\nInside the cave, a lantern reveals two tunnels.")
        tunnel = choose("Which tunnel do you explore?", {
            "1": "Take the passage glowing with blue crystals",
            "2": "Take the narrow passage with fresh footprints",
        })
        if tunnel == "1":
            print("\nThe crystals light your way to a chest of treasure. You win!")
        else:
            print("\nYou meet a friendly mountain goat and follow it safely outside. Adventure over!")


if __name__ == "__main__":
    play()
