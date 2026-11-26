eingabe = input("Bitte Wort eingeben: ").strip().lower()

grosses_emoji = """
     🟡🟡🟡🟡🟡     
   🟡🟡🟡🟡🟡🟡🟡   
  🟡🟡⚫🟡🟡🟡⚫🟡🟡  
 🟡🟡🟡🟡🟡🟡🟡🟡🟡🟡 
 🟡🟡🟡🟡🟡🟡🟡🟡🟡🟡 
 🟡🟡⚫🟡🟡🟡🟡⚫🟡🟡 
  🟡🟡⚫⚫⚫⚫⚫🟡🟡  
   🟡🟡🟡🟡🟡🟡🟡   
     🟡🟡🟡🟡🟡     
"""

if eingabe == "verity":
    print(grosses_emoji)
else:
    print("Falsches Wort!")