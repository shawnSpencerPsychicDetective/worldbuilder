from generator import *
from critics import *
from consistency import check_consistency

def improve_novelty(lore):
    count=3
    while count>0:
        novelty=check_novelty(lore)
        if novelty=="novel":
            break
        lore=regenerate_lore(lore,novelty)
        count-=1
    return lore

def improve_realism(lore):
    count=3
    while count>0:
        realism=check_realism(lore)
        if realism=="realistic":
            break
        lore=regenerate_lore(lore,realism)
        count-=1
    return lore

def improve_potential(lore):
    count=3
    while count>0:
        story=check_story(lore)
        if story=="captivating":
            break
        lore=regenerate_lore(lore,story)
        count-=1
    return lore

def improve(lore):
    lore=improve_novelty(lore)
    lore=improve_potential(lore)
    lore=improve_realism(lore)
    return lore

def enforce_consistency(new_lore,old_lore=None):
    count=5
    lore=new_lore
    while count>0:
        consistency=check_consistency(lore,old_lore)
        if consistency=="consistent":
            break
        lore=regenerate_lore(new_lore,consistency)
        count-=1
    return lore