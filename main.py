PLACEHOLDER = "[name]"


with open ("./Input/Names/invited_names.txt") as names_file:
    names = names_file.readlines()
#When you open a file that does not exist, pyhton actually make sthat file for you 
with open ("./Input/Letters/starting_letter.txt") as letter_file:
    letter = letter_file.read()
    # print(letter)
    for name in names:
        persons_name = name.strip()
        new_letter = letter.replace(PLACEHOLDER, persons_name)
        with open(f"./Output/ReadyToSend/letter_for{persons_name}.docx", mode = "w") as completed_letter:
            completed_letter.write(new_letter)
    
