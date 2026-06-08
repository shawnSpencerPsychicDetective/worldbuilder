from generator import generate_lore
from lore_improvement import *
import random
ASPECTS=["Religion","Politics","Economy","Daily Life","Geography","History","Technology",
         "Culture","Demographics","Other"]
def build_lore(old_lore=None,seed=None):
    lore=generate_lore(aspect=random.choice(ASPECTS),old_lore=old_lore,seed=seed)
    lore=improve(lore)
    lore=enforce_consistency(new_lore=lore,old_lore=old_lore)
    return lore
