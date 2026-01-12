#EscapeRoom.py






def room(correct_answer, room_number, user_answer, losses):
    
    if user_answer == correct_answer:
        if room_number == 5:
            print()
            print("You escaped Room 5.")
            return True
        else:
            print()
            print(f"You escaped Room {room_number}.  You are now entering Room {room_number + 1}")
            return True
    
    else:
        return False
        
    

#game instructions


print("There are 5 rooms you need to escape to win.  You'll answer riddles to escape each room.  You have 3 wrong answers before you get trapped forever!")



counter = 1
wrongs = 0

riddles = ["What gets wetter the more it dries?", 
           "What has keys but can’t open locks?", 
           "I have cities but no houses, forests but no trees, and rivers but no water. What am I?", 
           "What can travel around the world while staying in one corner?",
           "What number is the only one whose letters are in alphabetical order?"]

answers = ["towel", "piano", "map", "stamp", "forty"]

while counter <= 5:
    print(riddles[counter-1])
    answer = input("Enter your answer:")
    answer = answer.lower()
    if room(answers[counter-1], counter, answer, wrongs) == False:
        wrongs = wrongs + 1
        print
    else:
        counter = counter + 1
    if wrongs == 3:
        break
    

if wrongs == 3:
    print("You have three wrong answers.  You are trapped forever!")
    
    
else:
    print("You win!!")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    