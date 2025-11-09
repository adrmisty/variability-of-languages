# Adriana R. Flórez (adrirflorez@gmail.com / @rodrigad)
# Dec 6, 2024
# ÚFAL - NPFL100, Variability of languages in time and space

# Makefile

DATA_URL = https://github.com/kbatsuren/CogNet/raw/refs/heads/master/CogNet-v2.0.zip
DATA_ZIP = data/cognet_data.zip
DATA_FILE = data/cognet_data.tsv

.PHONY: all clean

all: setup download extract run

setup:
	pip install pandas numpy matplotlib seaborn python-Levenshtein

download:
	mkdir -p data
	wget -O $(DATA_ZIP) $(DATA_URL)

extract: $(DATA_ZIP)
	unzip -j $(DATA_ZIP) "*.tsv" -d data/
	mv data/*.tsv $(DATA_FILE)

run:
	python main.py

clean:
	rm -f $(DATA_FILE) $(DATA_ZIP)
