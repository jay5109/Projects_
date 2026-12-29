class LFSR:
    def __init__(self, seed: str, tap: int):
        # create instance variables state for "seed" and tap for "tap"
        self.state = seed  
        self.tap = tap
    
    # step method executes one LFSR iteration and returns new (rightmost) bit as an integer
    def step(self):
        leftmost = int(self.state[0]) 
        tap_bit = int(self.state[len(self.state) - self.tap]) 
        
        # XOR (" ^ ")compares both int values and returns 1 if they are different, 0 if the same.
        new_bit = leftmost ^ tap_bit  
        
        # slices from everything starting at index 1 and adds new bit to the right
        self.state = self.state[1:] + str(new_bit) 
        
        return int(new_bit)
    
    # Bits are displayed as strings from self.state 
    def __str__(self): 
        return self.state
        
def main():
    # Passes 5 references to the class LFSR for seed and tap.
    lfsrs = [                   
        LFSR("0110100111", 2),  
        LFSR("0100110010", 8),
        LFSR("1001011101", 5),
        LFSR("0001001100", 1),
        LFSR("1010011101", 7)
    ]
    # Prints the output after performing step() and the new bit.
    for l in lfsrs:
        new_bit = l.step()
        print(l, new_bit)
        

# Prevents main() from running when importing the class LFSR to another module.
if __name__ == "__main__":
    main() 
    
