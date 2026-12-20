'''
Created on Dec 19, 2026

@author: genesisduran
'''
import random


national = []
with open("Pokemon.txt", "r") as file:
    for line in file:
        newline = line.replace(",", " ")
        national.append(newline)
pokemon = random.randint(0,len(national))
pokeline = national[pokemon]
guessing_arr = pokeline.split()
def gen():
    generation = guessing_arr[2]
    gen_guess = 0
    wrong_gens = []

    while gen_guess != generation:
        gen_guess = input("Guess a generation: ")
        print("\n")
        if gen_guess != generation:
            print("OOPS! Wrong Generation.")
            wrong_gens.append(gen_guess)
            print("Wrong Generations Guessed:")
            for i in range(len(wrong_gens)):
                print(wrong_gens[i])
    print("Yes! It is Gen", generation)
    return(gen_guess)

def types():
    type1 = guessing_arr[3]
    type2 = guessing_arr[4]
    type_guess = ""
    wrong_types = []
    while type_guess != type1 or type_guess != type2:
        type_guess = input("Guess a type: ")
        print("\n")
        if type_guess == type1 or type_guess == type2:
            print("Yes! It is a" , type_guess, " type!")
            break
        elif type_guess != type1 or type_guess != type2:
            print("OOPS! Wrong Type.")
            wrong_types.append(type_guess)
            print("Wrong Types Guessed:")
            for i in range(len(wrong_types)):
                print(wrong_types[i])
    return(type_guess)
    print("\n")
    print("Yes! It's a", type_guess , " type!")
    print("\n")
def Dual():
    try:
        int(guessing_arr[4])
        print("\n")
        print("This is not a dual type.")
        print("\n")
        dual = False
    except ValueError:
        print("\n")
        print(f"This is a dual type!")
        print("\n")
        dual = True
    return dual
def POKEMON(guess, wrong_Pokemon):
    Pokename = guessing_arr[1]
    
    if guess == Pokename:
        print("You guessed the Pokemon!")
        return True
    else:
        print("OOPS! That is wrong.")
        wrong_Pokemon.append(guess)
        print("Wrong Pokemon Guessed:")
        for pokemon in wrong_Pokemon:
            print(pokemon)
        return False
        
def evolves():
    number = int(guessing_arr[-1])
    if number == 0:
        print("This Pokemon does not evolve!")
    elif number == 1:
        print("This Pokemon has two stages in it's evolution line!") 
    elif number == 2:
        print("This Pokemon has three stages in it's evolution line!")
def start(generation=None, type_guess=None, dual=None, cloud=None):
    cloud = False
    wrong_Pokemon = []
    
    while not cloud:
        print("What would you like to guess from this pokemon?\n")
        guessing = int(input("1: Generation  2: Type  3: Dual-type Bool  4: Pokemon Name  5:Evolution\n"))
        if guessing == 1:
            gen()
        elif guessing == 2:
            types()
        elif guessing == 3:
            Dual()
        elif guessing == 4:
            guess = input("Guess the Pokemon's name: ")
            cloud = POKEMON(guess, wrong_Pokemon)
        elif guessing == 5:
            evolves()
                
    

start()