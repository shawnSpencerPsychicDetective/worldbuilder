import pickle
def create_world():
    WORLD = {"lore_entries": [],
             "locations": {},
             "factions": {},
             "religions": {},
             "history": {},
             "technology": {},
             "cultures": {},
             "events": {},
             "open_threads": []}
    with open("worlds/last_number.bin", "rb") as f:
        number=pickle.load(f)
    number+=1
    with open("worlds/last_number.bin", "wb") as f:
        pickle.dump(number, f)
    number = f"{number:02d}"
    world_file = f"worlds/world_{number}.world"
    with open(world_file, "wb") as f:
        pickle.dump(WORLD, f)
    return f"world_{number}"

def load_world(world_name):
    world_file=f"worlds/{world_name}.world"
    with open(world_file, "rb") as f:
        WORLD = pickle.load(f)
    return WORLD

def update_world(world_name, new_lore):
    WORLD = load_world(world_name)

    # 1. lore entry — only append if it's a real string
    entry = new_lore.get("new_lore_entry")
    if isinstance(entry, str) and entry.strip():
        WORLD["lore_entries"].append(entry)
    else:
        print(f"[WARN] {world_name}: missing new_lore_entry")

    # 2. open threads — must be a list
    threads = new_lore.get("new_open_threads", [])
    if isinstance(threads, list):
        WORLD["open_threads"].extend(threads)
    else:
        print(f"[WARN] {world_name}: new_open_threads not a list")

    # 3. facts — must be a dict
    facts = new_lore.get("new_facts", {})
    if isinstance(facts, dict):
        for key in WORLD.keys():
            if key in ("lore_entries", "open_threads"):
                continue
            for k, v in facts.get(key, {}).items():
                WORLD[key][k] = v

    with open(f"worlds/{world_name}.world", "wb") as f:
        pickle.dump(WORLD, f)
