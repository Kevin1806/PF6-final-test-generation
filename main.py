import json
import requests

def dish_fetch(num):
    try:
        response = requests.get(
            f"https://api-colombia.com/api/v1/TypicalDish/{num}",
            timeout=10
        )

        response.raise_for_status()

        platos_tipicos = response.json()
        return platos_tipicos

    except requests.exceptions.RequestException as error:
        print(f"Error al consultar la API: {error}")
        return None

    except ValueError:
        print("Error: la respuesta de la API no contiene JSON válido.")
        return None

def main():
    while True:
        print("\n--------------------------")
        print(" BUSCADOR DE COMIDAS TÍPICAS")
        print("-----------------------------")
        print("1. Consultar plato por ID")
        print("0. Salir")

        try:
          opcion = int(input("Ingresa el número de plato que deseas buscar: "))
        except ValueError:
           print ("*******Entrada inválida, debes ingresar un número.*******")
           continue

        if opcion == 0:
            print("¡Gracias por visitar los deliciosos sabores de Colombia!")
            break

        elif opcion > 0:
            plato = dish_fetch(opcion)
            if plato is None:
              print("No se encontró el plato. Inténtalo nuevamente.")
              continue
            print("\n--- RESULTADO ---")
            print(f"Plato: {plato['name']}")
            print(f"Descripción: {plato['description']}")
            print(f"Ingredientes: {plato['ingredients']}")
            print(f"Departamento: {plato['department']['name']}")

        else:
            print("Opción inválida. Inténtalo nuevamente.")

if __name__=="__main__":
  main()