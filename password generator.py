import random
import string

character_pool = [string.ascii_uppercase, string.ascii_lowercase, string.punctuation, string.digits]


def choose_character_pool(pool):
  print("which of the following do you want to include in your passwords")
  print("1. uppercase letters")
  print("2. lowercase letters")
  print("3. puctuations")
  print("4. digits")

  try:
    chosen = int(input("please select all that apply(write only their numbers, no commas or special characters):").replace(" ", ""))
  except ValueError:
    print("please provide a valid input")
    return
  
  filtered_result = ""
  
  for char in str(chosen):
    if char not in filtered_result:
      filtered_result += char

  chosen_types = int(filtered_result)
  
  valid = True
  valid2 = True

  for char in str(chosen_types):
    if char not in ["1", "2", "3", "4"]:
      valid = False
      break
    elif len(str(chosen_types)) > 4:
      valid2 = False
      break
  
  if not valid:
    print("Only use numbers from 1 upto 4")
    return
  if not valid2:
    print("you can't enter more than four numbers")
    return
  
  chosen_list = list(str(chosen_types))

  for char in str(chosen_types):
    pool = pool + character_pool[int(char)-1]
    
  
  return pool, chosen_list


def get_password_length():
    try:
      user_answer_2 = int(input("what is the length of the password you want(how many digits)?:").strip())  
      return user_answer_2
    except ValueError:
      return

def check_strength(password):
  score = 0
  feedback = []

  if len(password) >= 8:
    score += 1
  else:
    feedback.append("Too short(use atleast 8 characters)")

  if len(password) >= 12:
    score += 1

  if any(c in string.ascii_uppercase for c in password):
    score += 1
  else:
    feedback.append("add uppercase letters")

  if any(c in string.ascii_lowercase for c in password):
    score += 1
  else:
    feedback.append("add lowercase letters")

  if any(c in string.digits for c in password):
    score += 1
  else:
    feedback.append("add digits")
  
  if any(c in string.punctuation for c in password):
    score += 1
  else:
    feedback.append("add punctuations/symbols")

  common = ["123456", "password", "admin", "qwerty", "letmein", "abc123"]

  if password in common:
    print("strength: VERY WEAK (this is a known common password!)")
    return
  
  if score <= 2:
    rating = "WEAK!"
  elif score <= 4:
    rating = "MEDIUM"
  else:
    rating = "STRONG!"


  print(f"""
        Password Strength: {rating}
        score: {score}/6
        """)
  
  if feedback:
    print("Tips to improve")
    for tip in feedback:
      print(f"- {tip}")

def generate_password(length, pool, chosen_list, character_pool):
  guaranteed = []
  for i in chosen_list:
    guaranteed.append(random.choice(character_pool[int(i)-1]))
  rest = []

  for i in range(length - len(guaranteed)):
    rest.append(random.choice(pool))

  all_char = guaranteed + rest
  random.shuffle(all_char)
  password = "".join(all_char)
  print(f"here is your password: {password}")


while True:
  user_answer = input("Do you want to generate a password?[y/n]:").lower().strip()

  if user_answer == "y":
    result = choose_character_pool("")
    if result is None:
      continue
    else:
      character_pool_chosen, chosen_list = result

    length = get_password_length()
    if length is None:
      print(f"you need to provide a valid length")
    elif length <= 0:
      print("input can't be 0 or a negative number")
    elif length >= 1024:
      print("password length is too long, please try again!")
    else:
      generate_password(length, character_pool_chosen, chosen_list, character_pool)
  elif user_answer == "n":
    print("you can run the program anytime, bye!")
    break
  else:
    print("Please provide a valid input")
