

import requests
import json

def main():
    print("Hello learners!")

    dish_id = dish_fetch(int(input("Ingresa el numero de platillo: ")))

    print("Nombre del platillo: ", dish_id['name'])


def dish_fetch(num):

    respuesta = requests.get(f"https://api-colombia.com/api/v1/TypicalDish/{num}")

    info_platillo = json.loads(respuesta.content)

    return info_platillo


if __name__ == "__main__":
    main()
