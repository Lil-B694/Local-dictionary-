# multilingual translation dictionary

#1. yoruba Dictionary
yoruba = {
    "bawo ni": "hello / how are you", 
    "e kaaro": "good morning", 
    "e kaasan": "good evening",
    "e ku irole": "good evening",
    "e se": "thank you",
    "jowo": "please", 
    "beeni": "yes",
    "bee ko": "no",
    "omi": "water",
    "ounje": "food",
    "ile": "house",
    "ore": "friend", 
    "ebi": "family",
    "ife": "love",
    "eniyan": "person",
    "obinrin": "woman",
    "okunrin": "man",
    "omo": "child",
}

#efik dictionary
efik = {
    "mokom" : "hello",
    "emedi": "welcome",
    "emesiere": "good morning",
    "idem fo": "how are you",
    "idem mi oson": "i am fine",
    "ekere didie": "what is your name?",
    "enyin mi edi": "my name is",
    "mbok":"please",
    "sosono": "thank you",
    "ofon o": "you are welcome",
    "inin": "sorry",
    "ka di": "goodbye",
    "ikut enyin": "long time no see",
    "enem mi ndi kut fi": "pleased to meet you",
    "daga":"go away",
    "sana mi yak": "leave me alone",
    "mbok nwam mi": "help me",
    "ikan": "fire",
    "tire": "stop",
    "ufan": "friend",
}

# igbo dictionary

igbo = {
    "ndewo": "hello",
    "ututu oma": "good morning",
    "ehihie oma": "good afternoon",
    "mgbede oma": "good evening",
    "daalu": "thank you",
    "biko": "please",
    "ee": "yes",
    "mba": "no",
    "mmiri": "water",
    "nri": "food",
    "ulo": "house",
    "akwukwo":"book",
    "ulo akwukwo": "school",
    "enyi": "friend",
    "ezinulo": "family",
    "ihunanya": "love",
    "mmadu": "person",
    "nwanyi": "woman",
    "nwoke": "man",
    "nwa": "child",
}

#igala dictionary

igala = {
    "eti": "ear",
    "eju": "eye",
    "afu": "sprit",
    "ojo": "God",
    "ere": "leg",
    "ane": "evening",
    "ugba": "plate",
    "aja": "market",
    "egwa": "beans",
    "akpa": "maize",
    "ebra": "dog",
    "ewo": "goat",
    "oko": "farm",
    "eda": "shoe",
    "ate": "bed",
    "odudu": "name",
    "ane": "floor",
    "omi": "water",
    "ogugu": "owl",
}

#MHAGHAVUL DICTIONARY

mwaghavul = {
    "kam": "to teach or learn",
    "cim": "monitor lizard",
    "cilem": "fever",
    "cileng": "leftover food or drink",
    "cin": "to give",
    "dang": "to beg",
    "dar": "good yield",
    "furum": "knee",
    "poo": "mouth",
    "plangdes": "thank you",
    "yit": "eye",
    "baal": "arm/hand",
    "aak": "pregnancy",
    "aar": "to scratch",
    "sul": "to pierce",
    "kun": "three",
    "azeen":"it is true",
    "aas":"egg",
    "dik":"to trik or receive",
    "daas": "brave man",
}

#SELECT LANGUAGE
print("===== TRANSLATION DICTIONARY=====")
print("1. yoruba")
print("2. efik")
print("3. igbo")
print("4. igala")
print("5. mwaghavul")

choice = input("choose a language: ")

if choice =="1":
    dictionary = yoruba
elif choice =="2":
    dictionary = efik
elif choice =="3":
    dictionary = igbo
elif choice =="4":
    dictionary = igala
elif choice =="5":
    dictionary = mwaghavul
else:
    dictionary = None
    print("Invalid language choice!")

#Enter word
if dictionary is not None:
    word = input ("Enter a word to trnaslate: ").lower().strip()

    if word in dictionary:
        print("Translation:", dictionary[word])
    else:
        print("word not found in dictionary!")