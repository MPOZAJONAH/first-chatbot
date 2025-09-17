import nltk 
from nltk.chat.util import Chat, reflections 

#Define some some simple conversation pairs (patterns and responses)
pairs = [
    [
        r"hi|hello|hey",
        ["hello!"]
    ],
   [
        r"What is your name?",
        ["I'm a chatbot built with NLTK.", "You can call me NLTK Bot."]
    ],
   [
        r"How are you?",
        ["Am all good and you?"]
    ],
   [
        r"quit|bye",
        ["Bye! Take Care.", "Goodbye!"]
    ],
   [
        r"(.*)",
        ["I'm not sure i understand.", "Can you rephrase that?"]
    ]
]
#Create the chatbot
def nltk_chatbot():
    print("Hi! I'm your NLTK chatbot. Type 'bye' to exit.")
    chatbot = Chat(pairs,reflections)
    chatbot.converse()

# Run the chatbot
nltk_chatbot() 


