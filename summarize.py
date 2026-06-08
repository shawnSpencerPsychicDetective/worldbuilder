from agent import Agent
from world import load_world

schema={"title":"string of less than 20 characters","summary":"string of less than 100 words"}

summarizer=Agent(name="summarizer",system_prompt="Your sole purpose is to summarize & condense lore",
                 temperature=0.1, top_p=0.1)

def summarize(world_name):
    lore=load_world(world_name)
    print("Generating summary")
    prompt="Summarize & Condense the above lore in accordance with the schema"
    prompt+="\nThe title must be whatever you think is the most appropriate name for the universe"
    summary=summarizer.run(prompt=prompt,context=lore,response_format="json",schema=schema)
    return summary