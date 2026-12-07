import random
import keyboard

def main():
    
    Halves()
    bonuses()
    declare()
    mutant_toggle()

def Halves():
    """opens and reads list of feliform species and list of bird species
    randomly selects one choice from each list"""
    bird = open('bird.txt', 'r')
    cat = open('cat.txt', 'r')
    cat_half = random.choice(cat)
    bird_half = random.choice(bird)
    bird.close()
    cat.close()

def bonuses(cat_half, bird_half):
    """collection of bonus features
    randomly selects which half certain traits will come from"""
        
    half = [cat_half, bird_half]
    eye_type = random.choice(half)
    size = random.choice(half)
    tail = random.choice(half)
    ears = random.choice(half)

def declare(bird_half, cat_half, size, tail, ears, eye_type):
    print(f"Your gryphon has the front half of a {bird_half} and the back half of a {cat_half}!")
    print(f"Its eyes are from the {eye_type} half, with a {tail}'s tail, and {ears} ears.")
    print(f"it's the size of a {size}!")

def mutant_toggle():
    """assorted possible mutations that can be optionally rolled for
    list of mutations and toggle option"""
    mutations = ["albino", "melanistic", "piebald", "polydactyly", "leucistic", "xanthochroism", "diluted", "syndactyly", 
                     "reversed halves", "teeth", "extra limbs", "missing limbs", "erythrism", "bobtail", "tailless", "bald",
                     "multiple tails", "two heads", "whiskers", "dwarfism", "heterochromia", "bilateral gyandromorph"]
    print("Press the space bar to generate a random extra mutation!")
    while True:
        if keyboard.read_key() == "space":
            mutant = random.choice(mutations)
            print(f"Your gryphon has the bonus trait of being/having {mutant}!")

    
if __name__ == "__main__":
    main()

