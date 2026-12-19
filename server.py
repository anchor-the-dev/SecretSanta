import os

from dotenv import load_dotenv
from neonize.client import NewClient
from neonize.events import GroupInfoEv, MessageEv
from neonize.exc import GetJIDFromStoreError

from people import people

load_dotenv()

client = NewClient("session.db")  




id_skupiny = os.getenv("GROUP_ID")
m = people()
infoo = """Školní SecretSanta\nTake the gift at 22.12. to school"""
@client.event(MessageEv)
def on_message(client: NewClient, event: MessageEv):
  source = event.Info.MessageSource

  if not source.IsGroup:
      return

  if source.Chat.User != id_skupiny:
      return

  group_id = source.Chat.User
  text = event.Message.conversation or event.Message.extendedTextMessage.text

  print("Sender:", source.Sender.User, source.Sender.Server, flush=True)
  print("SenderAlt:", source.SenderAlt.User, source.SenderAlt.Server, flush=True)

  if source.Sender.Server == "s.whatsapp.net" and source.Sender.User:
      number = source.Sender.User
  elif source.SenderAlt.Server == "s.whatsapp.net" and source.SenderAlt.User:
      number = source.SenderAlt.User
  elif source.Sender.Server == "lid":
      try:
          phone = client.get_pn_from_lid(source.Sender)
      except GetJIDFromStoreError as exc:
          print(f"Číslo se nepodařilo vyhledat: {exc}", flush=True)
          return
      if phone.Server != "s.whatsapp.net" or not phone.User:
          print("Telefonní číslo odesílatele není v uloženém mapování.", flush=True)
          return
      number = phone.User
  else:
      print("Telefonní číslo odesílatele není dostupné.", flush=True)
      return

  match text.strip().casefold():
      case "/delete":
          u = m.get(number)
          if u is None:
              client.send_message(source.Chat, """Info:\nUser wasn't registered""")
          else:
              client.send_message(source.Chat, f"""Info:\nUser {u.get("name")} was removed from secretsanta""")
          m.remove(number)
          print("Záznam odesílatele byl odstraněn, pokud existoval.", flush=True)
      case "":
          return
      
      case "/list":
          
          mes = "Registered users:"
          for i in m.read():
              mes = mes + f"\n- {i['name']}"
          client.send_message(source.Chat, mes)

      case "/help":
          client.send_message(source.Chat, f"""Help:\n{infoo}\nType your name to add yourself to secret santa.\nCommands:\n- /delete - removes you from secretsanta\n- /help - shows this message\n- /list - lists all registered users""")

      case x if x.lower().startswith("help:") or x.lower().startswith("info:") or x.lower().startswith("registered users:") or x.lower().startswith("welcome"):
          return

      case x if x.startswith("/"):
          client.send_message(source.Chat, "Invalid command")
          client.send_message(source.Chat, f"""Help:\n{infoo}\nType your name to add yourself to secret santa.\nCommands:\n- /delete - removes you from secretsanta\n- /help - shows this message\n- /list - lists all registered users""")
             
        
      case _:
          if m.get(number) is None:
              client.send_message(source.Chat, """Info:\nYou are now register for secretsanta""")
          else:
              client.send_message(source.Chat, f"""Info:\nYou are renamed to {text}""")
              
          m.create(text, number)
  print(f"{number=}")

  print(f"ID skupiny: {group_id}", flush=True)
  print(f"Odesílatel: {event.Info.Pushname}", flush=True)
  print(f"Zpráva: {text}", flush=True)


@client.event(GroupInfoEv)
def on_group_info(client: NewClient, event: GroupInfoEv):
  # Reaguj jen na svou skupinu.
  if event.JID.User != id_skupiny:
      return

  for member in event.Join:
      print(f"Nový člen: {member.User}@{member.Server}", flush=True)

      client.send_message(event.JID, "Welcome to SecretSanta chat")
      client.send_message(event.JID, f"""Help:\n{infoo}\nType your name to add yourself to secret santa.\nCommands:\n- /delete - removes you from secretsanta\n- /help - shows this message\n- /list - lists all registered users""")


"""
@client.event(ConnectedEv)
def on_connected(client: NewClient, event: ConnectedEv):  
    for i in m.get_pairs():

        jid = build_jid(i[0]["number"])  
        client.send_message(jid, f"Cs {i[1]["name"]}")  
""" 

client.connect()
