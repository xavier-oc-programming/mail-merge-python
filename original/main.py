from pathlib import Path

BASE = Path(__file__).parent

#TODO: Create a letter using starting_letter.txt
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".

#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

# Read the starting letter template
with open(BASE / "Input" / "Letters" / "starting_letter.txt", "r") as letter_file:
    letter_contents = letter_file.read()

# Read the list of names
with open(BASE / "Input" / "Names" / "invited_names.txt", "r") as names_file:
    names = names_file.readlines()


# Generate letters for each name
for name in names:
    stripped_name = name.strip()  # Remove leading/trailing whitespace
    personalized_letter  = letter_contents.replace("[name]", stripped_name)

    # Save the personalized letter
    output_path = BASE / "Output" / "ReadyToSend" / f'letter_for_{stripped_name}'
    with open(output_path, "w") as output_file:
        output_file.write(personalized_letter)

# print("Mail merge complete! Letters saved in ReadyToSend folder.")
