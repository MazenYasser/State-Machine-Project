from machine import GameStateMachine

def main():
    game = GameStateMachine()
    print("🏰 DUNGEON ADVENTURE 🏰")
    print("=" * 50)
    
    while (current_state := game.get_state()) != 'exit':
        command = input(f"\n[{current_state}] > ").strip().lower()
        
        if current_state == "start":
            if command == "play":
                game.play()
            elif command == "quit":
                game.quit()
            else:
                print("Available commands: play, quit")
        
        
        elif current_state == "playing":
            if command == "quit":
                game.quit()
            else:
                game.playing_handler.handle_command(command)
        
        elif current_state == "end":
            game.end_handler.handle_command(command)

if __name__ == "__main__":
    main()

