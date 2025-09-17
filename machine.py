from transitions import Machine, State
from game_states import *
from game_components import *




class GameStateMachine:
    
    def __init__(self, *args, **kwargs):
        # Handlers
        self.start_handler = StartStateHandler(self)
        self.playing_handler = PlayingStateHandler(self)
        self.end_handler = EndStateHandler(self)
        self.error_handler = ErrorStateHandler(self)
        self.exit_handler = ExitStateHandler(self)
        self.player_name = player_name
        self.current_room = main_room
        self.inventory = []
        self.health = 100
        self.rooms = rooms 
        
        # States with handler callbacks
        states = [
            State(name='start', on_enter=self.start_handler.on_enter, on_exit=self.start_handler.on_exit),
            State(name='playing', on_enter=self.playing_handler.on_enter, on_exit=self.playing_handler.on_exit),
            State(name='end', on_enter=self.end_handler.on_enter, on_exit=self.end_handler.on_exit),
            State(name='error', on_enter=self.error_handler.on_enter, on_exit=self.error_handler.on_exit),
            State(name='exit', on_enter=self.exit_handler.on_enter, final=True)
        ]
        transitions = [
            {
                'trigger': 'play',
                'source': 'start',
                'dest': 'playing'
            },
            {
                'trigger': 'quit',
                'source': ['start', 'playing'],
                'dest': 'exit'
            },
            {
                'trigger': 'error',
                'source': '*',
                'dest': 'start'
            },
            {
                'trigger': 'end_game',
                'source': 'playing',
                'dest': 'start'
            },
            {
                'trigger': 'end_game',
                'source': 'playing',
                'dest': 'start'
            },
            {
                'trigger':'unlock_treasure_chest',
                'source': 'playing',
                'dest': None,
                'conditions': 'has_key',
                'before': 'unlock_treasure_room'
            },
            {
                'trigger':'win_game',
                'source':'playing',
                'dest':'end',
                'conditions':'has_treasure'
            },
            {
                'trigger':'restart',
                'source':'end',
                'dest':'start',
            },
            {
                'trigger':'quit',
                'source':'end',
                'dest':'exit',
            }
        ]
        
        self.machine = Machine(model=self, states=states, transitions=transitions, initial='start')
    
    def get_state(self):
        return self.state
    
    def set_current_room(self, room):
        self.current_room = room
    
    def get_current_room(self):
        return self.current_room
    
    def add_to_inventory(self, item):
        self.inventory.append(item)
    
    def remove_from_inventory(self, item):
        self.inventory.remove(item)
    
    def has_key(self):
        return "key" in self.inventory
    
    def unlock_treasure_room(self):
        print("You use the key to unlock the treasure room!")
        self.rooms["library"]["exits"]["north"] = "treasure_room"
    
    def validate_move(self, direction):
        current_room = self.get_current_room()
        if not direction in self.rooms[current_room]["exits"]:
            return False
        return True

    def has_treasure(self):
        return "treasure_chest" in self.inventory