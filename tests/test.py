import unittest
import sys
import os

# Add the parent directory to sys.path so imports work
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import weakness_calc as w
import funcs as f


class Test_pokemon_names(unittest.TestCase):
	def test_deoxys(self):
		en_pkmn = "Deoxys"
		de_pkmn = f.find_pokemon(en_pkmn)
		self.assertEqual(de_pkmn, "deoxys")
		types = f.get_types(en_pkmn)
		weakness = f.get_weakness(types)
		weakness = w.convert_num_to_type(weakness)
		effectiveness_lists = f.get_lists_by_effectiveness(weakness)
		self.assertEqual([[], ["bug", "ghost", "dark"], ["fight", "psycho"], [], []], effectiveness_lists)


unittest.main(argv=['first-arg-is-ignored'], exit=False)