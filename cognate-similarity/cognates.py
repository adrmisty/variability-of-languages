# [HW2] ÚFAL NPFL100 - Variability of languages in time and space

import sys
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from Levenshtein import distance as leven

DATA_FILE = "./hw2/data/cognet_data.tsv"
RESULTS_DIR = "./hw2/results/"

def load_cognet_data(filter_langs=None):
    """
    Loads cognate data downloaded from the CogNet database
    into a dataframe for easier processing (see: https://github.com/kbatsuren/CogNet).

    The data has the following format, with table-separated values:
        · concept id	A code used by Princeton WordNet 3.0 to represent a meaning (called a synset)
        · language 1	the 3-letter iso code for the first language
        · word 1	a word in the language 1
        · language 2	the 3-letter iso code for the second language
        · word 2	a word in the language 2
        · transliteration 1	a romanized word for the 1st word
        · tranlisteration 2	a romanized word for the 2nd word

    Returns
    -------
    cognet :  pandas DataFrame
        loaded .TSV data from the database
    """
    try:
        cognet = pd.read_csv(DATA_FILE, sep="\t", encoding='utf-8', on_bad_lines='skip')
        if filter_langs is not None:
            filtered_cognet = cognet[
                cognet["lang 1"].isin(filter_langs) & cognet["lang 2"].isin(filter_langs)
            ]
            cognet = filtered_cognet
        return cognet
    except FileNotFoundError:
        print(f"> (!) CogNet data file {DATA_FILE} not found :(")
        sys.exit(1)

def save(similarity_df, outf="cognate_similarity"):
    """
    Saves the computed lexical pairwise similarity and the represented heat map
    into their respective output files, and into a dictionary to access
    their respective paths.

    Parameters
    ----------
    similarity_df : pandas.DataFrame
        computed dataframe for pairwise similarity

    Returns
    -------
    results : dict
        dictionary with keys "file" (dataframe .csv file) and "map" (plotted heat map PNG file).
    """
    csv = RESULTS_DIR + outf + ".csv"
    png = RESULTS_DIR + outf + ".png"

    similarity_df.to_csv(csv)
    plt.savefig(png); plt.close() 

    results = {"file": outf + ".csv", "map": outf + ".png"}
    return results

def plot(names, similarity_df):
    """
    Plots a heatmap of the lexical pairwise similarity between languages with cognates.

    Parameters
    ----------
    names : list
        list of display names for languages
    similarity_df : pandas DataFrame
        dataframe containing pairwise lexical similarity scores

    Returns
    -------
    heat : Axes
        heatmap representing their respective similarity
    """
    similarity_df = similarity_df.rename(index=names, columns=names)

    # dynamic figure size
    n = similarity_df.shape[0]
    fig_width = max(10, n * 0.6)
    fig_height = max(8, n * 0.6)
    heat = plt.figure(figsize=(fig_width, fig_height))

    # color palette for similarity score
    cmap = sns.diverging_palette(220, 20, as_cmap=True)

    sns.heatmap(
        similarity_df,
        annot=True,              
        fmt=".2f",               
        cmap=cmap,               
        linewidths=0.5,          
        linecolor='gray',        
        cbar_kws={'label': 'Similarity score'},
        square=True
    )

    # Improve title and labels
    plt.title("Lexical similarity w.r.t. to cognates between languages", fontsize=16, pad=20)
    plt.xlabel("Languages", fontsize=12)
    plt.ylabel("Languages", fontsize=12)

    plt.xticks(rotation=45, ha="right", fontsize=10)
    plt.yticks(fontsize=10)

    plt.tight_layout()
    plt.show()

    return heat

def leven_distance(word1, word2):
    """
    Computes Levenshtein distance between 2 words (in this case, 2 cognates.

    Parameters
    ----------
    languages : list
        list of alpha 3 codes representing the languages
    similarity_df : pandas DataFrame
        dataframe containing pairwise lexical similarity scores

    Returns
    -------
    heat : Axes
        heatmap representing their respective similarities

    """
    lev_dist = leven(word1, word2)
    max_len = max(len(word1), len(word2))
    return 1 - lev_dist / max_len 

def get_cognates_similarity(languages=None):
    """
    Computes pairwise lexical similarity between languages using cognate data
    downloaded from the CogNet database.

    Parameters
    ----------
    languages : list
        list of alpha-3 codes
        if set to None, cognet data will not be filtered and this similarity will be
        computed comprehensively for all pairs of languages

    Returns
    -------
    similarity : dict
        dictionary containing the path to the file where the similarity matrix data
        has been stored, and the path to the heat map representing said data
    """
    cognet = load_cognet_data(filter_langs=languages)

    similarity_df = pd.DataFrame(index=languages, columns=languages, dtype=float)
    similarity_df[:] = 0.0

    # pairwise, greedy similarity
    for i, lang1 in enumerate(languages.keys()):
        for j, lang2 in enumerate(languages.keys()):

            # do not compute diagonal/lower trig
            if i >= j:
                continue

            subset = cognet[
                (cognet["lang 1"] == lang1) & (cognet["lang 2"] == lang2)
            ]

            # no cognates between the pair
            if subset.empty:
                similarity_df.at[lang1, lang2] = 0.0

            else:
                
                pair_similarities = []

                for _, row in subset.iterrows():
                    # checks for equal/different alphabets
                    word1 = (
                        str(row["translit 1"])
                        if pd.notna(row["translit 1"]) and row["translit 1"]
                        else str(row["word 1"]) if pd.notna(row["word 1"]) else ""
                    )
                    word2 = (
                        str(row["translit 2"])
                        if pd.notna(row["translit 2"]) and row["translit 2"]
                        else str(row["word 2"]) if pd.notna(row["word 2"]) else ""
                    )

                    # existent cognate between the 2 languages
                    if word1 and word2:
                        lexical_sim = leven_distance(word1, word2)
                        pair_similarities.append(lexical_sim)

                avg_similarity = (
                    sum(pair_similarities) / len(pair_similarities)
                    if pair_similarities
                    else 0.0
                )
                similarity_df.at[lang1, lang2] = avg_similarity

    # re-fill the skipped cells
    similarity_df = similarity_df + similarity_df.T.fillna(0)

    return similarity_df
