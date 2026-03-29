import pandas as pd
import numpy as np
import csv
import pygame

# -------------------| Colors |--------------------
white = (255,255,255)
grey = (180,180,180)
red = (255,0,0)
green =  (0,255,0)
black =  (0,0,0)
yellow = (255,255,0)
# -------------------------------------------------


# -------------------| File Management |--------------------
file_path = "/Users/oscarsieben/Downloads/python/Ai/Wordle/data/wordle.csv"
data_file = pd.read_csv(file_path)
# -------------------------------------------------


# -------------------| Goal Word  |--------------------
#                      selection
rng = np.random.default_rng()
goal_word_stuck = rng.choice(data_file.iloc[:,0],1,replace=False)
goal_word = goal_word_stuck[0]
print(goal_word)
# ---------------------------------------------------------------


# ---------------------| AI |-------------------------------
yellow_letters = []
grey_letters = []
frontier = data_file['word'].to_numpy(dtype=str)
frontier2 = [frontier]
guess = rng.choice(frontier)

print(guess)


for item in frontier:
    if grey_letters in frontier2:
        np.delete(item)
        print(item)




for char in guess:
    if char in goal_word:
        #print(f"Contains: {char}")
        yellow_letters.append(char)
    if char not in goal_word:
        #print(f"Doesn't contain: {char}")
        grey_letters.append(char)
print(f"Contains: {yellow_letters}")
print(f"Doesn't contain: {grey_letters}")
# -------------------------------------------------