import pandas as pd
import numpy as np
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity
import sys

# in ./data/ directory from: wals-v2020.4
FEATURES_FILE = "./data/features.csv"
VALUES_FILE = "./data/values.csv"
LANGUAGES_FILE = "./data/languages.csv"


## ---- AUXILIARY functions

def find(lang_names, wals : pd.DataFrame):
    """
    Checks whether a set of languages exists in a data frame containing WALS data,
    and selects them and their respective data.

    Parameters
    ----------
    languages : list
        list of language names, in English
    wals : pd.DataFrame
        df containing language and feature-values information

    Returns
    ----------
    selected : pd.DataFrame
        selection of languages and their related data from the WALS database
    """
    # wals df has 2 cols: Name_x (feature) and Name_y (language)
    selected = wals[wals['Name_y'].isin(lang_names)]

    if selected.empty:
        print("(!) No data found for the requested languages\n")
        sys.exit(-1)
    
    return selected

def load_from_wals(lang_names):
    """
    Loads WALS data of languages (https://wals.info) and the values of their observed features.

    The following data is loaded:
    - features: identification and description of each WALS feature,
    - values: per-language value of each defined feature,
    - languages: identification and description of all WALS languages,

    and is unified into a merged data structure.

    Parameters
    ----------
    lang_names : list
        list of language names, in English

    Returns
    ----------
    langs_data : pd.DataFrame
        dataframe containing unified information of languages and the respective values of observed features
    """
    # load data & rename ID columns
    languoid = pd.read_csv(LANGUAGES_FILE).rename(columns={"ID": "Language_ID"})
    features = pd.read_csv(FEATURES_FILE).rename(columns={"ID": "Feature_ID"})
    values = pd.read_csv(VALUES_FILE)

    feature_values = values.merge(features, left_on="Parameter_ID", right_on="Feature_ID", how="left")
    typology = feature_values.merge(languoid, on="Language_ID", how="left")

    langs_data = find(lang_names, typology)
    return langs_data

def cluster(langs_data : pd.DataFrame):
    """
    Given a set of languages and their respective features and values, perform hierarchical clustering.

    Parameters
    ----------
    languages : DataFrame
        selection of languages and their related data from the WALS database

    Returns
    ----------
    hierarchy : ndarray
        hierarchical clustering encoded as a linkage matrix (see: https://docs.scipy.org/doc/scipy/reference/cluster.hierarchy.html)
    features : ndarray
        values of features of selected languages as a matrix
    """
    # matrix of language-features/values
    lang_features = langs_data.pivot_table(index="Name_y", columns="Feature_ID", values="Value", aggfunc="first").fillna(0)

    # matrix of distances between languages
    distances = 1 - cosine_similarity(lang_features)

    # matrix for hierarchical clustering
    hierarchy = linkage(distances, method="average")

    return hierarchy, lang_features

def induce_tree(langs_data):
    """
    Induces and plots an induced typological tree for a set of languages.

    Parameters
    ----------
    langs_data : DataFrame
        selection of languages and their related data from the WALS database
    """
    # compute distances between languages
    # & perform hierarchical clustering
    hierarchy, features = cluster(langs_data)

    # plot hierarchical language clusters as a dendrogram (genealog. tree!)
    plt.figure(figsize=(12, 8))
    dendrogram(hierarchy, labels=features.index, leaf_rotation=90, leaf_font_size=12)
    plt.title("(Induced) Genealogical Tree")

    plt.xlabel("Languages")
    plt.ylabel("Distance")
    plt.show()


## ---- MAIN function

def genealogical_tree(languages_names):
    """
    Given a set of languages, induce a genealogical tree based on
    their typological features and their values.

    Parameters
    ----------
    languages_names : list
        list of language names, in English
    """

    # 1. load all required datasets from WALS
    # and select languages
    languages_data = load_from_wals(languages_names)

    # 2. generate a genealogical tree
    # from clustered language data
    # based on typological features 
    induce_tree(languages_data)
