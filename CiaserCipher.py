def encrypt(text,shift):
  result = ""
  for char in text :
    if char.isalpha(): #only shifts alphabets
        start = ord('A') if char.isupper() else ord('a')
        #shift and wrap around alphabet
        result += chr((ord(char) - start + shift) % 26 + start)
    else:
        result += char #keep spaces / punctuation same 
  return result        
def decrypt(text,shift):
    return encrypt(text,-shift) #just reverse the shift
#----Main Program----
message = input("enter your message: ")
shift = int(input("enter shift value: "))

encrypted = encrypt(message,shift)
print("Encrypted message:",encrypted)

decrypted = decrypt(message,shift)
print("Decrypted message: ",decrypted)
        