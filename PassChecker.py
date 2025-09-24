import re
def check_password_strength(password:str):
#Initialize strength score
 score = 0
 feedback = []

#criteria checks
 if len(password) >= 8:
     score += 1
 else:
     feedback.append("Password should be atleast 8 charcters long.")
 if re.search(r"[a-z]",password):
     score += 1
 else:
     feedback.append("Add at least one lowercase letter.")
 if re.search(r"[0-9]",password):
     score += 1
 else:
     feedback.append("Add at least one number.")
 if re.search(r"[A-Za-z0-9]",password):
     score += 1
 else:
     feedback.append("Add at least one special charcater (e.g., !,@,#,$,).")
    
#strength levels
 if score == 5:
     strength = "Strong Password."
 elif score == 4:
     strength = "Good." 
 elif score == 3:
     strength = "Fair."
 else:
     strength = "Weak Password."
 return strength,feedback

#Example usage
 if__name__=="__main__"
pwd = input("Enter your Password:")
strength,suggestions = check_password_strength(pwd)
print("\nPassword Strength:",strength)
if suggestions:
     print("Suggestions to improve:")
     for s in suggestions:
         print("-",s)