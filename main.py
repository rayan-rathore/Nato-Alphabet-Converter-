
import pandas as pd
#read the .cvs file and stores it into variable "df"
df = pd.read_csv('nato_phonetic_alphabet.csv')

nato_dic = {row["letter"]: row["code"] for (index, row) in df.iterrows()}
print(nato_dic)

while True:
    user_input = input("Enter the word: ").upper()
    try:
        output_words = [nato_dic[char] for char in user_input]
    except KeyError:
        print("Sorry, only letters allowed. Try again.")
    else:
        print(output_words)

        user_choice = input("Do you want to generate for another word? type 'y' or 'n'").lower()
        if user_choice == "n":
            print('Thanks for using this tool!')
            break