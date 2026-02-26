import random

# Character pool that matches the style I used
base_chars = (
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    "ŁŘKČĎŇŤŽŚĆŹĄĘÓŁŃŚŹŻ"   # common Slavic diacritics
    "řčďťňľščžýáéíóúů"      # lowercase versions
    "xZqWpTřKčnFďmBřxPqVŤjHćsLřYwEžtGŇkMďřPzQřXćvNbJŤřfRčkLmWŇtYřPqVćjHď"
)

def generate_gibberish_wall(length=2000, repeat_blocks=8):
    # Build one dense "block" like the one I used
    block = ''.join(random.choice(base_chars) for _ in range(120))
    
    # Repeat and slightly mutate the block to make it feel chaotic
    wall = ""
    for i in range(repeat_blocks):
        mutated = "".join(
            c if random.random() > 0.15 else random.choice(base_chars)
            for c in block
        )
        wall += mutated + ("\n" if i % 3 == 0 else "")  # occasional line break for visual wall effect
    
    # Trim or extend to exact length
    wall = wall[:length]
    return wall

# === USAGE ===
if __name__ == "__main__":
    print("=== GIBBERISH WALL GENERATED ===\n")
    print(generate_gibberish_wall(length=5000, repeat_blocks=12))
    print("\n=== END OF WALL ===")
