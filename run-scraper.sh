. $HOME/.poetry/env
date_back=$(date --date="365 days ago" +"%Y-%m-%d")
poetry run python ./src/scraper -start_date $date_back -county hays -j 'Updegrove, Robert' -o
