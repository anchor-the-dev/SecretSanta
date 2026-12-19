from neonize.client import NewClient
from neonize.events import ConnectedEv
from neonize.utils import build_jid

from people import people

client = NewClient("session.db")  


m = people(seed=1)


@client.event(ConnectedEv)
def on_connected(client: NewClient, event: ConnectedEv):  
    for i in m.get_pairs():

        jid = build_jid(i[0]["number"])  
        client.send_message(jid, f"Cs {i[1]["name"]}")  

client.connect()
