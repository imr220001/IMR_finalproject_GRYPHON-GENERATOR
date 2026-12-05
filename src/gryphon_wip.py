import random


def Halves():
    
    bird = open('bird.txt', 'r')
    cat = #ADD LIBRARY HERE
    cat_half = random.choice(cat)
    bird_half = random.choice(bird)
    # import library list of birds and list of felines
    # randomly select on ebird and one cat
    # print as "front half is (bird) back half is (cat)"

def bonuses(cat_half, bird_half):
    
    mutations = ["albino", "melanistic", "piebald", "polydactyl", 
                 "reversed halves", "teeth", "extra limbs", "missing limbs", 
                 "multiple tails", "two heads", "whiskers", "dwarfism"]
    half = [cat_half, bird_half]
    eye_type = random.choice(half)
    size = random.choice(half)
    tail = random.choice(half)
    ears = random.choice(half)
    # format the print result on these to look better
    # add toggle/user input for number of mutations to roll for

def mutant_toggle():
    # add if key input m return random choice mutation