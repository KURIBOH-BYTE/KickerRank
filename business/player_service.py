from business.departments import DEPARTMENTS, is_valid_department
from business.dtos import to_player_dto
from business.errors import BusinessError, NotFoundError
from persistence.data_access import PlayerRepository
from persistence.entities import Player

MAX_NAME_LENGTH = 50


class PlayerService:
    def __init__(self, session):
        self.session = session
        self.players = PlayerRepository(session)

    def ranking(self):
        result = []
        for player in self.players.all_by_elo():
            result.append(to_player_dto(player))
        return result

    def create_player(self, first_name, last_name, department):
        first_name = first_name.strip()
        last_name = last_name.strip()

        check_name(first_name, "First name")
        check_name(last_name, "Last name")
        check_department(department)
        check_name_is_free(self.players, first_name, last_name)

        player = self.players.add(Player(first_name=first_name, last_name=last_name, department=department))
        self.session.commit()
        return to_player_dto(player)

    def all_players(self):
        result = []
        for player in self.players.all_by_name():
            result.append(to_player_dto(player))
        return result

    def update_player(self, player_id, first_name, last_name, department, active):
        player = self.players.find(player_id)
        if player is None:
            raise NotFoundError("This player does not exist.")

        first_name = first_name.strip()
        last_name = last_name.strip()
        check_name(first_name, "First name")
        check_name(last_name, "Last name")
        check_department(department)
        check_name_is_free(self.players, first_name, last_name, except_player=player)

        player.first_name = first_name
        player.last_name = last_name
        player.department = department
        player.active = active
        self.session.commit()
        return to_player_dto(player)


def check_name(name, label):
    if not name:
        raise BusinessError(f"{label} must not be empty.")
    if len(name) > MAX_NAME_LENGTH:
        raise BusinessError(f"{label} is too long (max. {MAX_NAME_LENGTH} characters).")


def check_department(department):
    if not is_valid_department(department):
        raise BusinessError(f"Unknown department. Allowed: {', '.join(DEPARTMENTS)}.")


def check_name_is_free(players, first_name, last_name, except_player=None):
    existing = players.find_by_name(first_name, last_name)
    if existing is None or existing is except_player:
        return
    if existing.active:
        raise BusinessError(f"A player named {first_name} {last_name} already exists.")
    raise BusinessError(f"An inactive player named {first_name} {last_name} already exists. "
                        "Activate them under Edit player.")
