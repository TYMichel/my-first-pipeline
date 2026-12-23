# this script re-create fred score from their Ascii code. 

import csv
import pandas as pd
import math as m
import numpy as np
# Recreate the phred score from one read. 

with open("phred-scores-test-2.txt", mode="r", newline="\n", encoding="utf-8") as file:
    scores = csv.reader(file)

    for score in scores : 
        print(score)
        break

def phred_score_letter(score):
    """ take an encoded score and transform it into a phred score 
        score is a letter"""

    # phred_score = -10 * log10(proba_false)
    # ascii_phred = ord( chr(phred_score)) - 33

    real_ascii = ord(score) - 33
    real_score = chr(real_ascii)
    return(ord(real_score))

print("score : \n")
print(phred_score_letter("*"))

assert phred_score_letter("*") == 9

print("All test passed !")


df = pd.read_csv("phred-scores-test-2.txt")
print(df.head())
print(df.info())

def phred_score_list(list_scores):
    """ Returns the original phred score for every read of the list"""

    scores = list(list_scores)

    df = pd.DataFrame(scores)
    df = df.map(phred_score_letter)

    return(df.to_numpy().squeeze())

scores_df = pd.read_csv("phred-scores-test-2.txt", header=None)
scores_df_100 = scores_df.iloc[:100, 0]
scores_df_phred = scores_df_100.map(phred_score_list)

scores_df_phred.to_csv("phred-scores-test-2-100-decoded.txt",
                 sep="\n",
                 index=False, 
                 header=None)


print("types de données ")
print(scores_df_phred.dtypes)

# Calcul du score moyen par read. 

scores_df_phred = pd.read_csv("./numerical-phred-scores-all.txt", header=None)

# This step takes a lot of time. So I save the data and load it 

#scores_df_phred = scores_df.map(phred_score_list)
#scores_df_phred.to_csv("numerical-phred-scores-all.txt", sep=" ", index=False, header=False)

# le chargement des données implique la gestion du formatage

scores_df_phred[0] = scores_df_phred[0].apply(lambda x : np.fromstring(x.strip('[]'), sep=" ", dtype=int))

print("Scores phred numériques")
print(scores_df_phred.head())

first_cell = scores_df_phred.iloc[0, 0]
print(type(first_cell))

print("Scores phred numériques avec longeur de read : ")
scores_df_phred[1] = scores_df_phred[0].apply(len)

print(scores_df_phred.head())
print(scores_df_phred.dtypes)

print("longeur minimale")
min_len = scores_df_phred[1].min()
print(min_len)