
def win(Player1, Player2):
  if(Player1 == Player2):
    print("Tie between both Player1 and Player2")
  elif(Player1 == "rock" and Player2 == "scissors" or Player2 == "paper"):
    print("Player1 wins and Player2 lose")
  elif(Player1 == "paper" and Player2 == "rock" or Player2 == "scissors"):
    print("Player2 wins and Player1 lose")
  elif(Player1 == "scissors" and Player2 == "rock"):
    print("Player2 wins and Player1 lose")
  else:
    print("Player1 wins and Player2 lose")
win(Player1, Player2)