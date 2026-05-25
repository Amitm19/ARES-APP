def get_data():
    with open("names.txt") as f:
        data = f.read().splitlines()
    return data