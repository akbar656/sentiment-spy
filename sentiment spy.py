import colorama
from colorama import Fore, Style
from textblob import TextBlob

##initialize colorama for colored output
colorama.init()

print(f"{Fore.CYAN} Welocome to Sentiment Spy: {Style.RESET_ALL} ")

user_name= input(f"{Fore.MAGENTA}Please enter your name {Style.RESET_ALL}").strip()

if not user_name:
    user_name = "Mystery Agent"

conversation_history = {}

print(f"\n{Fore.CYAN}Hello. Agent {user_name}!")
print(f"Type a sentence and i will analyze your sentence with Tetblob and show you the sentence")

print(f"Type {Fore.YELLOW}'reset'{Fore.CYAN},{Fore.YELLOW}'history'{Fore.CYAN}," f"or {Fore.YELLOW}'exit'{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_name = input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()
    if not user_name:
        print(f"{Fore.RED} please enter some text or a valid command.{Style.RESET_ALL}")
        continue


    if user_name.lower() =="exit":
        print(f"\n{Fore.BLUE} Exiting sentiment Spy. Farewell Agent {user_name}! {Style.RESET_ALL}")
        break
    elif user_name.lower()=="reset":
        conversation_history.clear()
        print(f"{Fore.CYAN} all conversation history cleared {Style.RESET_ALL}")
        continue

    elif user_input.lower{}=="history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation yet. {Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} conversation history: {Style.RESET_ALL}")
            for idx, (text, polarity, sentiment_type) in enumerate(conversation_history,start=1):
                if sentiment_type== "positive"     
                color = Fore.GREEN
                emoji = "😊" 
            

    
  
 