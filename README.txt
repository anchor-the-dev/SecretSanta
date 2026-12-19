Simple whatsapp SecretSanta 

Setup:
  python3 -m venv .venv
  source .venv/bin/activate

  pip install -r requirements.txt
  cp example.env .env

Edit .env:
  python3 groups.py
  # log in with QR code from mobile app
  # find the id of your group and add it to .env 
  

Usage:
  # create an empty data file
  touch people.jsonl

  # run the server of your group anyone can register   
  python3 server.py 

  python3 send.py 
  # to everyone who is registered is sent message to who are they giving gift 
