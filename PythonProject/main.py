import requests
import tkinter as tk
from tkinter import messagebox

base_url = "https://pokeapi.co/api/v2/"


def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    print(response)

    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f"Failed to get pokemon info for {response.status_code}")
        return None


def run_search():
    user_input = entry.get()
    pokemon_info = get_pokemon_info(user_input)

    if pokemon_info:
        lbl_name.config(text=f"Name: {pokemon_info['name']}")
        lbl_id.config(text=f"Id: {pokemon_info['id']}")
        lbl_height.config(text=f"Height: {pokemon_info['weight']}")
    else:
        messagebox.showerror("Error", "Pokemon not found!")


root = tk.Tk()
root.title("Pokedex API")
root.geometry("300x200")

tk.Label(root, text="Enter pokemon name:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

btn = tk.Button(root, text="Search", command=run_search)
btn.pack(pady=10)

lbl_name = tk.Label(root, text="Name: ")
lbl_name.pack()

lbl_id = tk.Label(root, text="Id: ")
lbl_id.pack()

lbl_height = tk.Label(root, text="Height: ")
lbl_height.pack()

root.mainloop()
