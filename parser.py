def parse_pgn(file_path):
    game_data = {}

    with open(file_path, "r") as file:
        for line in file:

            if line.startswith("[White]"):
                game_data["white"] = line.split('"')[1]

            elif line.startswith("[Black]"):
                game_data["black"] = line.split('"')[1]

            elif line.startswith("[Result]"):
                game_data["result"] = line.split('"')[1]

            elif line.startswith("[Opening]"):
                game_data["opening"] = line.split('"')[1]

    return game_data