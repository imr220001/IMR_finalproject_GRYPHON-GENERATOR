import random
import keyboard

def main():
    
    birdhalf = find_halves("bird.txt")
    bird_half = pick_halves(birdhalf)
    cathalf = find_halves("cat.txt")
    cat_half = pick_halves(cathalf)
    print(f"Your gryphon has the front half of a {bird_half} and the back half of a {cat_half}!")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"Its eyes are from the {random.choice([cat_half, bird_half])} half, with a {random.choice([cat_half, bird_half])}'s tail.")
    print(f"it has {random.choice([cat_half, bird_half])} ears.")
    print(f"it's the size of a {random.choice([cat_half, bird_half])}!")

    mutant_toggle()
    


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
        elif keyboard.read_key() == "esc":
            return False

    
if __name__ == "__main__":
    main()

