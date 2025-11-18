# Q)  Write a python program to implement Lemmatization using NLTK [5]

import nltk
from nltk.stem import WordNetLemmatizer

# Ensure necessary resources are available
nltk.download('punkt_tab')
nltk.download('punkt')
nltk.download('wordnet')

text = "studies studying studied"

# Tokenize the text
tokenized_text = nltk.word_tokenize(text)
print("Tokenized text:", tokenized_text)

# Initialize the lemmatizer
lemmatizer = WordNetLemmatizer()

# Lemmatize tokens
print("Lemmatized tokens:")
for token in tokenized_text:
    print(lemmatizer.lemmatize(token)) 


________________________________________________________________________________
# Q) Write a Program to Implement Tower of Hanoi using Python [16,23]

def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n - 1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, auxiliary, target, source)

if __name__ == "__main__":
    # Define the number of disks and the tower names
    num_disks = int(input("Enter the number of disks: "))
    source_tower = "Source"
    target_tower = "Target"
    auxiliary_tower = "Auxiliary"

    # Run Tower of Hanoi algorithm
    tower_of_hanoi(num_disks, source_tower, target_tower, auxiliary_tower)
