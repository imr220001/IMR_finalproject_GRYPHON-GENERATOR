import random

def main():
    j

def Halves():
    """opens and reads list of feliform species and list of bird species
    randomly selects one choice from each list"""
    bird = open('bird.txt', 'r')
    cat = open('cat.txt', 'r')
    cat_half = random.choice(cat)
    bird_half = random.choice(bird)

def bonuses(cat_half, bird_half):
    
    mutations = ["albino", "melanistic", "piebald", "polydactyl", 
                 "reversed halves", "teeth", "extra limbs", "missing limbs", 
                 "multiple tails", "two heads", "whiskers", "dwarfism"]
    half = [cat_half, bird_half]
    eye_type = random.choice(half)
    size = random.choice(half)
    tail = random.choice(half)
    ears = random.choice(half)

def declare(bird_half, cat_half, size, tail, ears, eye_type):
    print(f"Your gryphon has the front half of a {bird_half} and the back half of a {cat_half}!")
    print(f"Its eyes are from the {eye_type} half, with a {tail}'s tail, and {ears} ears.")
    print(f"it's the size of a {size}!")


if __name__ == "__main__":
    main()
    
def mutant_toggle():
    # add if key input m return random choice mutation
    u