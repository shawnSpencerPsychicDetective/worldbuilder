from agent import Agent

critic = Agent(name="Critic",
               system_prompt="You are a Consistency critic. You are to check if the lore is consistent.",
               temperature=0.1,
               top_p=0.1)

CRITIC_SCHEMA = {"consistency_score":"float (between 0 and 1)","improvement_suggestion":"string"}

def check_consistency(new_lore,old_lore=None):
    print("Checking lore consistency")
    output = critic.run(prompt="Check the above lore for consistency", response_format="json", context=new_lore,
                        schema=CRITIC_SCHEMA)


    if float(output["consistency_score"]) <= 0.8:
        return output["improvement_suggestion"]

    if old_lore is not None:
        user_prompt=f"Determine if the proposed expansion contradicts the existing world"
        context = {
            "existing_world": old_lore,
            "proposed_expansion": new_lore
        }
        output=critic.run(prompt=user_prompt, response_format="json", context=context,
                         schema=CRITIC_SCHEMA)

        if float(output["consistency_score"]) <= 0.8:
            return output["improvement_suggestion"]

    return "consistent"