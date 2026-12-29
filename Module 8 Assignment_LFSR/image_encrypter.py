from lfsr import LFSR # imports my LFSR class from lfsr.py to use in the class ImageEncrypter
from PIL import Image

class ImageEncrypter:
    def __init__(self, lfsr: LFSR, file_name: str):
        # Creates the following instance variables 
        self.lfsr = lfsr            
        self.file_name = file_name 
    
    # Opens the image in ‘file_name'
    def open_image(self):
        self.file_name = Image.open(self.file_name)
        return self.file_name
    
    # Calls open_image() and converts the image to RGB 2D array.
    def pixelate(self):
        self.file_name=self.open_image().convert("RGB") 
        self.img_arrays = self.file_name.load()
    
    # Encrpyts the 2D array by pixelating the image
    def encrypt(self):
        self.pixelate()
        # Captures the image's size
        width, height = self.file_name.size
        
        for x in range (width):
            for y in range(height):
                R,G, B = self.img_arrays[x,y]
                
            # Generates 8-bit numbers using the step() function from LSFR class
                lfsr_R = 0
                lfsr_G = 0
                lfsr_B = 0
                for rn in range(8):
                    lfsr_R = (lfsr_R << 1) + self.lfsr.step()   # Shifts one bit to the left and applies step() method
                    lfsr_G = (lfsr_G << 1) + self.lfsr.step()
                    lfsr_B = (lfsr_B << 1) + self.lfsr.step()
                
                #Used the XOR " ^ " operator to channel each with new LFSR value
                encrypted_R = R ^ lfsr_R
                encrypted_G = G ^ lfsr_G
                encrypted_B = B ^ lfsr_B
                
                self.img_arrays[x,y] = (encrypted_R, encrypted_G, encrypted_B)
        # Returns the encrypted 2D array as a tuple.
        return self.img_arrays
    
    
    # Converts pixelated image as an image.
    def save_image(self, file_name: str):
        self.file_name.save(file_name)
    
# Main method invokes ImageEncrypter and encrypts/decrypts the image and saves the result to a file to directory.
def main():
    #Encrypts the image
    lfsr = LFSR ("10011010", 5)
    encrypter = ImageEncrypter(lfsr,"football.png") 
    encrypter.encrypt()
    encrypter.save_image("football_encrypted.png")
        
    # Decrypts the image
    lfsr2 = LFSR("10011010", 5)
    decrypter= ImageEncrypter(lfsr2, "football_encrypted.png")
    decrypter.encrypt()   
    decrypter.save_image("football_decrypted.png")

if __name__ == '__main__':
    main()