def get_cats_info(path):
    cats_info = []

    try:
        with open(path, "r", encoding ="utf-8") as file:
            for line in file:
                id, name, age = line.strip().split(",")

           cat = {
               "id": id,
               "name": name,
               "age": age
           }
            cats_info.append(cat)
            return cats_info

    except FileNotFoundError:
        print("File not found")
        return []