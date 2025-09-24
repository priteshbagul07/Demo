from PIL import Image
import numpy as np

#load image
img = Image.open("C:\\Users\\Jayu\\OneDrive\\Desktop\\Images\\CEP Project Image(Future scope).jpg") #Use your Image file
arr = np.array(img)

#Key for Encryption
key = 200

#-----ENCRYPTION-----
#Substitution: XOR with key
encrypted_arr = arr^key

#save encryption image
encrypted_img = Image.fromarray(encrypted_arr)
encrypted_img.save("Encrypted.png")
print("Image encrypted Successfully!")

#-----DECRYPTION-----
#XOR again with same key(reverse it)
decrypted_arr = encrypted_arr^key

#save decrypted image 
decrypted_img = Image.fromarray(decrypted_arr)
decrypted_img.save("decrypted.png")
print("Image Decrypted Successfully!")