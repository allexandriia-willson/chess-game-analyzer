from parser import parse_pgn
from analyzer import determine_winner

game = parse_pgn("../data/sample_game.pgn")
winner = determine_winner(game["result"])

print("=" * 35)
print("CHESS GAME ANALYZER")
print("=" * 35)

print(f"White: {game['white']}")
print(f"Black: {game['black']}")
print(f"Opening: {game['opening']}")
print(f"Result: {game['result']}")
print()
print(f"Winner: {winner}")