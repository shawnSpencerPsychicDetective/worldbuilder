from build import build_lore
from world import *

def build_world(iterations=3, world_name=None, seed=None):
    if world_name is None:
        world_name=create_world()
        print(f"{world_name} created")
        lore=build_lore(seed=seed)
        update_world(world_name, lore)
    else:
        lore=load_world(world_name)
    for i in range(iterations):
        new_lore=build_lore(old_lore=lore)
        update_world(world_name,new_lore)
        lore=load_world(world_name)