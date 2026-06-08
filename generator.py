from agent import Agent

aspects=[
    "religion",
    "politics",
    "economy",
    "daily_life",
    "geography",
    "history",
    "technology",
    "culture",
    "demographics",
    "other"
]

GENERATOR_SCHEMA = {
    "summary": "string",

    "new_lore_entry": "string",

    "new_facts": {
        "locations": {},
        "factions": {},
        "religions": {},
        "history": {},
        "technology": {},
        "cultures": {},
        "events": {}
    },

    "new_open_threads": ["<LIST OF STRINGS!>"]
}

gen=Agent(name="Generator", system_prompt="You are a worldbuilder. You generate lore.",
          temperature=0.7, top_p=0.8)

def generate_lore(aspect,old_lore=None, seed=None):
    if old_lore is None:
        user_prompt=f"Generate lore"
        if seed:
            print(f"Generating initial lore based on the phrase: {seed}")
            user_prompt=f"Given the phrase: {seed}. {user_prompt}"
        if aspect!="other":
            user_prompt+=f" with a focus on {aspect}"
        new_lore=gen.run(prompt=user_prompt,
                response_format="json",
                schema=GENERATOR_SCHEMA)

    else:
        print(f"Expanding on the {aspect} of the universe")
        user_prompt = f"Expand on the lore"
        if seed:
            user_prompt = f"Given the Phrase: {seed}. {user_prompt}"
        if aspect != "other":
            user_prompt += f" with a focus on {aspect}"
        new_lore=gen.run(prompt=user_prompt,context=old_lore,
                response_format="json",
                schema=GENERATOR_SCHEMA)

    return new_lore

def regenerate_lore(lore,feedback):
    print(f"Regenerating Lore based on feedback: {feedback}")
    user_prompt = f"Improve the lore entry based on the following feedback: {feedback}"
    new_lore = gen.run(prompt=user_prompt, context=lore,
                       response_format="json",
                       schema=GENERATOR_SCHEMA)
    return new_lore