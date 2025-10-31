"""
Author: Lerato Mdluli
Description: Console based memory game. Program checks if the numbers or indexes entered by the user match and then flipping the * if they match. The goal is to flip all the *. 
"""
import random

NUM_PAIRS = 3

def get_valid_index(displayed_list): 
    """
    get_valid_index validates if the input is a number between 0 and 5 and displays an appropriate message.
    Params:
        displayed_list(list): contains the * to be flipped. 
    Returns:
        valid number  
    """
    while True:                
        try:
           valid_index = int(input("Enter an index: ")) 
        except ValueError:
            print("Not a number. Try again.")
        else:
            valid_index = int(valid_index)    
            if valid_index < 0 or valid_index > len(displayed_list)-1:           
                print("Invalid index. Try again.")       
            elif displayed_list[valid_index] != '*':
                print("This number has already been matched. Try again.")
            else:
                break
    return valid_index


def main():
    truth_list = []
    for i in range(NUM_PAIRS):
        truth_list.append(i)
        truth_list.append(i) 
    print(truth_list)    
    random.shuffle(truth_list) 
    print(truth_list)     
    
    displayed_list = []
    for elem in truth_list:
        displayed_list.append('*')  

    while "*" in displayed_list:        
        print(displayed_list)     
        index_1 = get_valid_index(displayed_list)  
        index_2 = get_valid_index(displayed_list)
        if index_2 == index_1:
            print("You entered the same index twice. Try again.")
            index_2 = get_valid_index(displayed_list)
        if truth_list[index_1] == truth_list[index_2]:
            displayed_list[index_1] = truth_list[index_1]
            displayed_list[index_2] = truth_list[index_2] 
            print("Match!") 
            if "*" not in displayed_list:
                print(displayed_list)
                print("Congratulations! You win!")                           
        else: 
            print("Value at index "+str(index_1), "is "+str(truth_list[index_1]))
            print("Value at index "+str(index_2), "is "+str(truth_list[index_2]))
            print("No match. Try again.")
            input("Press Enter to continue...") 

if __name__ == '__main__':
    main()
