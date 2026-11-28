def determine_winner(result):
    if result == "1-0":
        return "White"

    elif result == "0-1":
        return "Black"

    return "Draw"