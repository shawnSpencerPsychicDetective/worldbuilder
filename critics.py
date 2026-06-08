from agent import Agent
import json

novelty_critic = Agent(name="Novelty Critic",
               system_prompt="You are a Lore novelty critic. You are to check if the lore is new, creative, novel, exciting, unexpected, strange, etc.",
                       temperature=0.8,
                       top_p=0.9)

NOVELTY_SCHEMA={"novelty_score":"float (between 0 and 1)","improvement_suggestion":"string"}

def check_novelty(new_lore):
    print("Checking lore novelty")
    user_prompt="You are to check the above lore for novelty"
    user_prompt+="\nYou are to check if the lore is new, creative, novel, exciting, unexpected, strange, etc."
    user_prompt+="\nYou are to score the lore on a scale of 0 to 1, with 0 for boring, follows expected tropes, uninteresting"
    user_prompt+="\n And a 1 for lore that is new, genuinely unique, fascinating, literally never tried before"
    user_prompt+="\n You are also to provide your suggestions to improve the novelty of the lore"
    output = novelty_critic.run(prompt=user_prompt, response_format="json", context=new_lore,
                        schema=NOVELTY_SCHEMA)

    if float(output["novelty_score"]) <= 0.8:
        return output["improvement_suggestion"]

    return "novel"

story_critic = Agent(name="Story Critic",
               system_prompt="You are a Lore story critic. You are to check if the lore is has potential for critically-acclaimed, interesting, and captivating stories",
                     temperature=0.2,
                       top_p=0.9)

STORY_SCHEMA={"story_score":"float (between 0 and 1)","improvement_suggestion":"string"}

def check_story(new_lore):
    print("Checking lore potential")
    user_prompt="You are to check the above lore for story potential/captivation"
    user_prompt+="\nYou are to check if the lore has potential for critically acclaimed, interesting, and captivating stories and also if the lore is interesint and captivating itself."
    user_prompt+="\nYou are to score the lore on a scale of 0 to 1, with 0 for lore uninteresting lore with no good story potential whatsoever"
    user_prompt+="\n And a 1 for lore that is interesting and captivating with great story potential"
    user_prompt+="\n You are also to provide your suggestions to improve the story potential of the lore"
    output = story_critic.run(prompt=user_prompt, response_format="json", context=new_lore,
                        schema=STORY_SCHEMA)


    if float(output["story_score"]) <= 0.8:
        return output["improvement_suggestion"]

    return "captivating"

realism_critic = Agent(name="Realism Critic",
                                        system_prompt="You are a Lore realism critic. You are to check if the lore is scientifically feasible, or atleast feasible according the in-universe logic",
                       temperature=0.2,
                       top_p=0.9)

REALISM_SCHEMA = {"realism_score": "float (between 0 and 1)", "improvement_suggestion": "string"}

def check_realism(new_lore):
    print("Checking lore realism")
    user_prompt = "You are to check the above lore for realism/feasibility"
    user_prompt += "\nYou are to check if the lore is realisic, scientifically feasible, or atleast feasible according to in-universe logic"
    user_prompt += "\n You are to look at it physically, scientifically, sociologically, psychologically, and any other relevant field"
    user_prompt += "\nYou are to score the lore on a scale of 0 to 1, with 0 for completely unrealistic, nonsensical lore"
    user_prompt += "\n And a 1 for lore that is totally feasible, or atleast feasible according to in-universe logic/with minimal exceptions"
    user_prompt += "\n You are also to provide your suggestions to improve the realism/feasibility of the lore"
    output = realism_critic.run(prompt=user_prompt, response_format="json", context=new_lore,
                                schema=REALISM_SCHEMA)

    if float(output["realism_score"]) <= 0.8:
        return output["improvement_suggestion"]

    return "realistic"

