teen_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "abreviação da palavra verdade",
            "BISCOITAR": "postar algo apenas para chamar a atenção",
            "HATER": "pessoa que está constantemente criticando os outros",
            "VLW": "abreviação da palavra valeu"
            }

word = input('Digite uma palavra que você não conhece (em letras maiúsculas): ')
if word in teen_dict.keys():
    print(teen_dict[word])
else:
    print('Palavra não encontrada')
    
