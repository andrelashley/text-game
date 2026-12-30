

label start:
    "You are awaken in a cold, dark dungeon. The air is damp 
    and smells of stone and rusted iron."
    "A single torch flickers on the wall, revealing three paths ahead."
    menu:
        "which way will you go?"
        "Take the left passage":
            jump left_path
        "Take the right passage":
            jump right_path
        "Go straight ahead":
            jump straight_path


label left_path:
    "You move quietly down the left passage. The walls narrow until you can barely squeeze through."
    "Suddenly, the ground gives way beneath you!"
    "You fall into a pit filled with bones."
    menu:
        "Try to climb out?"
        "Yes":
            "You claw at the wall, but it's too smooth. Your hands hurt."
            "The torch above flickers one last time before darkness consumes you."
            jump game_over
        "No":
            "You have perished."
            jump game_over

label right_path:
    "You take the right corridor. It twists and descends deeper underground."
    "The air grows colder."
    "At the end of the hall stands a massive stone door carved with a dragon."
    menu:
        "What do you do"
        "Push the door open":
            "The door creaks open to reveal a sleeping dragon atop a pile of gold."
            "Its eye opens slowly as it sniffs the air."
            "Before you can move, it exhales a blast of flame."
            "You are consumed by fire."
            jump game_over
        "Turn back":
            "You retreat quietly, but the floor beneath you collapses."
            "You tumble into darkness."
            jump game_over

label straight_path:
    "The corridor continues straight for what feels like forever."
    "You notice carvings on the walls -- strange runes glowing faintly."
    "A faint sound of rushing water echoes from ahead."
    menu:
        "Follow the sound or examine the runes"
        "Examine the runes":
            "As you touch the glowing symbols, they flare bright blue!"
            "A surge of magic courses through your body -- then everything goes silent."
            "You have been turned to stone."
            jump game_over
        "Follow the sound":
            "You move toward the echoing water and discover an underground river."
            "A rickety wooden bridge crosses the swift current."
            menu:
                "What will you do?"
                "Cross the bridge":
                    jump treasure_room
                "Look for another way around":
                    "You wander along the bank, but the path leads to a dead end."
                    "You try to find your way back, but the tunnels all look the same."
                    "You walk in circles until your torch burns out and you're lost forever."
                    jump game_over

label treasure_room:
    "You cross the bridge carefully -- it holds!"
    "On the far side, you find a small chamber filled with treasure and a stairway leading up."
    "You climb the stairs and see daylight at the top."
    "You've escaped the dungeon with riches beyond imagining!"
    return

label game_over:
    "game over"
    return
