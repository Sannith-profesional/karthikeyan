try:
 num_lines=0 
 num_words=0
 num_char=0 
 with open("names.txt", "r") as file:
  for line in file: 
      num_lines +=1 
      num_char += len(line)
      num_words += len(line.split()) 
  print(f"Lines: {num_lines}") 
  print(f"Characters: {num_char}") 
  print(f"Words: {num_words}") 
except FileNotFoundError: print("File not found ") 
except Exception as e: print("An error occured: ", e)
