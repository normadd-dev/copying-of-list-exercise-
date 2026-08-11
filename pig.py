import random # import the random module to generate random numbers

def roll(): # function to simulate rolling a die
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll

while True: # loop to get the number of players
    players = input('enter the number of players (2 - 4): ')
    if players.isdigit(): # check if the input is a digit
        players = int(players)
        if 2 <= players <= 4: # check if the number of players is between 2 and 4
            break
        else:
            print('must be between 2 - 4 players.')
    else:
        print('invalid, try again.')
max_score = 20
player_scores= [0 for _ in range(players)] # create a list to hold the scores of each player, initialized to 0

while max(player_scores) < max_score: # loop until one of the players reaches the maximum score
     
     for player_idx in range(players): # loop through each player
        print('\nplayer number', player_idx + 1, 'turn has just started!\n')
        print('your total score is:', player_scores[player_idx],'\n')
        current_score = 0

        while True: # loop for each player's turn
             should_roll = input('would you like to roll (y)? ')
             if should_roll.lower() != 'y': # if the player does not want to roll, exit the loop
                 break

             value = roll()
             if value == 1: # if the player rolls a 1, their turn ends and their current score is reset to 0
                print('you rolled a 1! turn done!')
                break
             else: # if the player rolls a number other than 1, add it to their current score
                current_score += value
                print('you rolled a:', value)

             print('your score is:', current_score)

        player_scores[player_idx] += current_score
        print('your total score is:',player_scores[player_idx])

max_score = max(player_scores) # find the maximum score among all players
winning_idx = player_scores.index(max_score) # find the index of the player with the maximum score
print('player number', winning_idx + 1,
      'is the winner with a score of:', max_score)