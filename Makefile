install:
	pip install -r requirements.txt

format:
	black .

lint:
	black --check .
	flake8 .

scrape:
	python -m gamescout.scraper

clean:
	python -m gamescout.clean

load:
	python -m gamescout.database

run:
	python -m gamescout.main

test:
	pytest

pipeline:
	make scrape
	make clean
	make load

