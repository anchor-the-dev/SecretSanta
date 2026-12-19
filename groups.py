from neonize.client import NewClient
from neonize.events import ConnectedEv

client = NewClient("session.db")


@client.event(ConnectedEv)
def on_connected(client: NewClient, event: ConnectedEv):
    try:
        for group in client.get_joined_groups():
            print(f"{group.GroupName.Name}: {group.JID.User}", flush=True)
    except:
        pass


client.connect()
