player_name = "Mazen"
main_room = "entrance"
inventory = []

rooms = {
    "entrance":{
        "description": "A dimly lit entrance hall, Doors lead north and east.",
        "exits": {"north": "library", "east": "kitchen"},
        "items": ["torch"]
    },
    "library":{
        "description": "Dusty books on shelves, a mysterious key is shining on the desk.",
        "exits": {"south": "entrance"},
        "items": ["key", "book"]
    },
    "kitchen":{
        "description": "An old kitchen with rusty pots, a horrible smell fills the place. A knife is on the tabletop.",
        "exits": {"west": "entrance"},
        "items": ["knife"]
    },
    "treasure_room":{
        "description": "A chamber filled with gold, but there's a lock on the door.",
        "exits": {"south": "library"},
        "items": ["treasure_chest", "gold_coins"]
    }
}

