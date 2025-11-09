# %%
# load script
from wals_tree import genealogical_tree
import sys

def main(languages):
    """
    Induces a genealogical tree from a set of languages, based on their typological features.

    Feature and language datasets downloaded from the World Atlas of Language Structures (WALS) database,
    version v2020.4.
    > Dryer, Matthew S. & Haspelmath, Martin (eds.) 2013. The World Atlas of Language Structures Online. Leipzig: Max Planck Institute for Evolutionary Anthropology. (Available online at https://wals.info)

    Parameters
    ----------
    languages : list
        list of language names to analyze the typological features of, see: https://wals.info/languoid

    Author
    -------
    - Adriana Rodríguez Flórez
    - adrirflorez@gmail.com
    - Course: NPFL100 Variability of languages in time and space
    - Version: ÚFAL 24/25; October 2024 
    """
    genealogical_tree(languages)

# %%
# from terminal
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("(!) Run: python main.py <language1> <language2> ... <languageN>\n")
        sys.exit(1)

    languages = sys.argv[1:]
    if len(languages) < 2:
        print("(!) Not enough languages to induce a genealogical tree from.\n")
        sys.exit(1)
    
    languages = list(map(str.capitalize, languages)) # uppercase initials
    main(languages)


# test languages
european = [
    "English", "German", "Dutch", "Swedish", "Danish", "Norwegian",
    "French", "Spanish", "Portuguese", "Italian", "Romanian", "Russian",
    "Polish", "Czech", "Slovak", "Bulgarian", "Greek", "Hungarian",
    "Finnish", "Icelandic", "Latvian", "Lithuanian", "Albanian", 
    "Serbian", "Croatian", "Bosnian"
]
asian = [
    "Mandarin", "Cantonese", "Shanghainese", "Japanese", "Korean", "Hindi",
    "Bengali", "Punjabi", "Urdu", "Marathi", "Thai", "Khmer", "Lao",
    "Vietnamese", "Burmese", "Hmong", "Arabic", "Hebrew", "Amharic", 
    "Telugu", "Tamil", "Gujarati", "Sinhalese", "Pashto", "Farsi", 
    "Malay", "Javanese", "Tagalog"
]
romance = [
    "Asturian", "French", "Spanish", "Portuguese", "Italian", "Romanian", "Galician",
    "Catalan", "Occitan", "Galician", "Ladino", "Sicilian", "Sardinian", "Venetian"
]
slav = [
    "Russian", "Polish", "Czech", "Slovak", "Bulgarian", "Macedonian"
    "Serbian", "Croatian", "Bosnian", "Ukrainian", "Belarusian", "Macedonian", "Slovene"
]

