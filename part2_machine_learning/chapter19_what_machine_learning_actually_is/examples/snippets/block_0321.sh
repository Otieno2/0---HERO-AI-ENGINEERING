pip download -r requirements.txt -d wheels/
# later, offline:
pip install --no-index --find-links wheels/ -r requirements.txt
