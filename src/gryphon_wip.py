import random
import keyboard

def main():
    
    birdhalf = find_halves("bird.txt")
    bird_half = pick_halves(birdhalf)
    cathalf = find_halves("cat.txt")
    cat_half = pick_halves(cathalf)
    print(f"Your gryphon has the front half of a {bird_half} and the back half of a {cat_half}!")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
    



def find_halves(filename):
    """opens and reads list of feliform species and list of bird species"""
    # bird = open("bird.txt", 'r', errors="ignore")
    # bird = bird.read()
    # cat = open("cat.txt", 'r')
    # cat = cat.read()
    with open(filename, 'r') as file:
        halves = [line.strip() for line in file if line.strip()]
    return halves

    
def pick_halves(halves):
    return random.choice(halves)        

def bonuses(cat_half, bird_half):
    """collection of bonus features
    randomly selects which half certain traits will come from"""
        
    # half = [cat_half, bird_half]
    eyes = random.choice(cat_half, bird_half)
    size = random.choice(cat_half, bird_half)
    tail = random.choice(cat_half, bird_half)
    ears = random.choice(cat_half, bird_half)

def declare(size, tail, ears, eyes):
    """formats and prints the results into the terminal
    as a series of f strings"""
    
    print(f"Its eyes are from the {eyes} half, with a {tail}'s tail, and {ears} ears.")
    print(f"it's the size of a {size}!")

def mutant_toggle():
    """assorted possible mutations that can be optionally rolled for
    list of mutations and toggle option"""
    mutations = ["albino", "melanistic", "piebald", "polydactyl", "leucistic", "xanthochroism", "diluted", "syndactyl", "wyvern", 
                     "reversed front/back halves", "teeth", "extra limbs", "missing limbs", "erythrism", "bobtail", "tailless", 
                     "bald", "multiple tails", "two heads", "whiskers", "dwarfism", "heterochromia", "bilateral gyandromorph"]
    print("Press the space bar to generate a random extra mutation!")
    while True:
        if keyboard.read_key() == "space":
            mutant = random.choice(mutations)
            print(f"Your gryphon has the following bonus trait: {mutant}!")

    
if __name__ == "__main__":
    main()

