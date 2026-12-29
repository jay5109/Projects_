Name: Jeremy Perez (jperez64)
Module Info: Module 8 Assignment - Linear Feedback Shift Registers
	     Due 03/22/2026 at 11: 59 PM EST

Approach

-lfsr.py:

Initialized the class LFSR. The __init__ constructor has 2 arguments (seed, and tap).  Within the constructor, created two instances variables, self.state for “seed” and accepts str-type values and self.tap for “tap” which accepts int-type values. Defined the step method with parameter (self) to use previous instance variables. The variable leftmost holds the value in index 0 from the seed string passed to self.state. 
 
The variable tap_bit subtracts the tap value from the total index count in self.state then access the index of the string and converts the data type from str to int. For the new bit, compared both int values in leftmost and tap_bit using the XOR operator. This will return “1” if the values are different and “0” if both values are the same and stored in the variable new_bit. Lastly sliced the self.state string from index 1 and onward to drop the leftmost value. Then concatenated the new bit as a string at the end, stored into self.state and returned the new bit as an int.
 
Defined the __str__ method with parameter self to return self.state as strings. The main() method has a list in “lfsrs” with 5 instances for the class LFSR. To print the outputs after performing the step() method and the new_bit, a for loop iterates through each object in the list, printing the results. The dunder method __name__  is used to perform the main()exclusively on the class LFSR when importing to another module.
 
-image_encrypter.py:

Imported the classes LFSR from module lfsr and Image from the Pillow module. Initialized the class ImageEncrypter. The __init__ constructer has 2 arguments (lfsr and filename). Two instances variables, self.lfsr for “lfsr” and self.file_name for “file_name”. The open_image() method uses Image.open() method to open the image in file_name and saved into self.filename.
 
The pixelate() method invokes the open_image method and converts the image to “RGB” mode and stored to self.file_name. Then used load() method to access pixels using (x,y) coordinates and stored to self.img_arrays. 
The encrypt() method is used to encrypt the image by calling the pixelate() method, finding the width and height each of pixel and storing into (width, height). Used nest for loops for the width and height  to iterates through each pixel. Then stored the red,green, blue color coordinates into corresponding variables R, G, B. 
 
To generate random 8-bit numbers, created initial variables lfsr_R, lfsr_G, lfsr_B with value 0 and a for loop to run 8 times. Shifting 1 bit to left using bitwise operator (<<) and the .step() method from the class LFSR, adding a 0 or 1 at the end. The results are stored into lfsr_R, lfsr_G, lfsr_B. then used the XOR operator to compare the values of R, G,B to lfsr_R , lfsr_G, lfsr_B and the stored results into corresponding variables encrypted_R, encrypted_G, encrypted_B. Lastly, returned self.img_arrays as a tuple with the encrypted 2D array. The save_img() method uses .save() method to modify the image in self.file_name.  
 
The main() method, refers class LFSR and passes the instance ('10011010', 5) in the variable lfsr. The variable encrypter, refers to the class ImageEncrypter and passes instance lfsr and the image name ‘football.png’ from my directory. Then calls the functions encrypt() and save.images() to encrypt and save the encrypted image to my directory as “football_encryted.png”.
 
To decrypt the image, referred to class LFSR and passes the instance ('10011010', 5) in the variable lfsr2. The variable decrypter, refers to the class ImageEncrypter and pass instance lfsr2 and the image “football_encryted.png”. Then calls the functions encrypt() and save.images() to decrypt and save the decrypted image to my directory as “football_decryted.png”. The dunder __name__ method is used to perform the main() exclusively on the class ImageEncrypter.

Known Bugs: N/a

References: 

	- Bitwise Operators: 
	https://realpython.com/python-operators-expressions/#bitwise-operators-and-	expressions-in-python

	- Python Pixel Access:
	https://www.youtube.com/watch?v=5cZ05LGAGIg

 
 
 
 
