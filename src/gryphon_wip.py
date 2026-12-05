import random


def Halves():
    
    bird = open('bird.txt', 'r')
    cat = #ADD LIBRARY HERE
    back_half = random.choice(cat)
    front_half = random.choice(bird)
    # import library list of birds and list of felines
    # randomly select on ebird and one cat
    # print as "front half is (bird) back half is (cat)"

def bonuses(cat, bird):
    
    mutations = ["albino", "melanistic", "piebald", "polydactyl", 
                 "reversed halves", "teeth", "extra limbs", "missing limbs", 
                 "multiple tails", "two heads", "whiskers", "dwarfism"]
    half_trait = [cat, bird]
    eye_type = random.choice(half_trait)
    size = random.choice(half_trait)
    tail = random.choice(half_trait)
    ears = random.choice(half_trait)
    # format the print result on these to look better
    # add toggle/user input for number of mutations to roll for