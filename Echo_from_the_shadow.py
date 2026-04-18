world_map = [
]

SAFE_SPACES = [
]

TILE_TYPES = {
}


def create_player(name):
    player = {
        "name": name,
        "x": 0,
        "y": 0,
        "realm": None,
        "health": None,
        "speed": None,
        "safe": False,
        "zone": None,
        "alive": True
    }
    return player


def move_player(player, direction):
    pass


def is_walkable(x, y):
    pass


def check_realm_boundary(player):
    pass


def get_tile(x, y):
    pass


def take_damage(player, amount):
    pass


def is_dead(player):
    pass


def enter_safe_space(player):
    pass


def exit_safe_space(player):
    pass


def is_safe_space(x, y):
    pass


def print_status(player):
    pass


def game_loop():
    player = create_player("Hero")

    while player["alive"]:
        pass


if __name__ == "__main__":
    game_loop()