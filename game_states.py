from transitions import State
from abc import ABC, abstractmethod
from game_components import *


class BaseStateHandler(ABC):
    def __init__(self, game):
        self.game = game
    
    @abstractmethod
    def on_enter(self):
        pass
    
    @abstractmethod
    def on_exit(self):
        pass


class StartStateHandler(BaseStateHandler):
    
    def on_enter(self):
        print("Welcome Back!")
    
    def on_exit(self):
        pass

class PlayingStateHandler(BaseStateHandler):
    
    def show_room_info(self, room):
        print(f"{rooms[room].get("description")}")
        print(f"You can see: {rooms[room].get("items")}")
        print(f"Your Inventory: {self.game.inventory}")
    
    def handle_command(self, command: str):
        parts = command.lower().strip().split()
        if not parts:
            self.show_room_info(self.game.current_room)
            return
        
        action = parts[0]
        
        if action == "go":
            direction = parts[1] if len(parts) > 1 else ""
            self.move_player(direction)
        elif action == "take":
            item = parts[1] if len(parts) > 1 else ""
            self.take_item(item)
        else:
            print(f"I don't understand '{command}'. Type 'help' for available commands.")

    def on_enter(self):
        entrance: dict = self.game.rooms.get("entrance")
        print("Game Started! You are now exploring...\n")
        print(f"{entrance.get("description")}")
        print(f"You can see: {entrance.get("items")}")
        print(f"Your Inventory: {self.game.inventory}")
    
    def on_exit(self):
        pass
    
    def move_player(self, direction):
        current_room = self.game.get_current_room()
        if self.game.get_current_room() == "library" and direction == "north":
            if not self.game.unlock_treasure_chest():
                print("Treasure room is locked, you need a key!")
                return
        
        if self.game.validate_move(direction):
            destination = rooms[current_room]["exits"][direction]
        else:
            print("This is a dead end.")
            return
        
        self.game.set_current_room(destination)
        print(f"You moved {direction} to the {destination}.")
        self.show_room_info(destination)
        
        
        
    
    def take_item(self, item):
        current_room = self.game.get_current_room()
        self.game.add_to_inventory(item)
        rooms[current_room]["items"].remove(item)
        print(f"You pickup the {item}.")
        if item == "treasure_chest":
            try:
                self.game.win_game()
            except:
                print("Why are we here? Something is wrong.")
        


class EndStateHandler(BaseStateHandler):
    
    def on_enter(self):
        print("Game Over!")
        
    def handle_command(self, command):
        if command == "restart":
            self.game.restart()
        elif command == "quit":
            self.game.quit()
        else:
            print("Available commands: restart, quit")

    def on_exit(self):
        pass


class ExitStateHandler(BaseStateHandler):
        
    def on_enter(self):
        print("Inside Exit state")
    
    def on_exit(self):
        pass

        
        
class ErrorStateHandler(BaseStateHandler):
    
    def on_enter(self):
        print("Inside error state")
    
    def on_exit(self):
        print("Going back to start.")

