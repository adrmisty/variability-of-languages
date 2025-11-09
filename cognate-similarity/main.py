from cognates import get_cognates_similarity, plot, save

def main(languages):
    """
    Approximates lexical similarity for a set of test languages,
    based on their respective pairwise similarity scores based on the existence
    of cognates between them.

    Parameters
    ----------
    languages : list
        list of ISO 639-3 alpha-3 codes for languages

    Author
    -------
    - Adriana Rodríguez Flórez
    - adrirflorez@gmail.com
    - Course: NPFL100 Variability of languages in time and space
    - Version: ÚFAL 24/25; December 2024 
    """
    print("\n> Analyzing cognates between languages...")
    print(languages.values())

    cog_similarity = get_cognates_similarity(languages)
    heatmap = plot(languages, cog_similarity)
    results = save(cog_similarity)

    print("\n> Language lexical similarity (based on cognates) computation complete! :D")
    print(f"> Results can be found in: results/{results['file']} and results/{results['map']}")

languages = {
    # germanic
    "eng": "English",
    "deu": "German",
    
    # romance
    "spa": "Spanish",
    "ita": "Italian",
    
    # slav
    "rus": "Russian",
    "ces": "Czech",

    # asian
    "jpn": "Japanese",
    "san": "Sanskrit",
    
    # isolated & others
    "fin": "Finnish",
    "eus": "Euskera",
    "ell": "Greek",
}


if __name__ == "__main__":
    main(languages)