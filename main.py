import pandas as pd
from PIL import Image
import time

import weakness_calc as w
import hud
import funcs as f

old_pokemon = ""


def main():
	global old_pokemon
	effectiveness_lists = [[], [], [], [], []]
	f.make_screenshot()
	text = f.ocr_image(Image.open("scr_ed.png"))
	if not text:
		return
	cleaned_text = f.clean_text(text)
	pokemon_de = f.find_pokemon(cleaned_text)
	if pokemon_de == old_pokemon:
		return
	
	if not cleaned_text:
		return
	
	try:
		pokemon_en = f.translate(pokemon_de)
		# pokemon_en = find_pokemon(pokemon_en)
	except (ValueError, IndexError):
		print("Pokémon nicht gefunden.", cleaned_text, pokemon_de)
		return

	types = f.get_types(pokemon_en)
	weakness = f.get_weakness(types)
	weakness = w.convert_num_to_type(weakness)
	effectiveness_lists = f.get_lists_by_effectiveness(weakness)
	
	# print(f"Pokémon: {pokemon_de}, Typen: {types}")
	# print("4x:", effectiveness_lists[0])
	# print("2x:", effectiveness_lists[1])
	# print("½x:", effectiveness_lists[2])
	# print("¼x:", effectiveness_lists[3])
	# print("0x:", effectiveness_lists[4])
	
	hud.update_labels(effectiveness_lists[0], effectiveness_lists[1], effectiveness_lists[2],
	                  effectiveness_lists[3], effectiveness_lists[4], pokemon_de, types)

	old_pokemon = pokemon_de
	return

if __name__ == "__main__":
	
	while True:
		main()
		time.sleep(10)