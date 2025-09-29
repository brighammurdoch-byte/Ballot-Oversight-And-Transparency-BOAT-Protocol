import requests
import json

#request - request.get(url)
#Keys
word = 'duck'
key_word = "word"
key_score = "score"
search_word = "swerve"

url = 'https://api.datamuse.com/words?ml=' + word

print(url)

request = requests.get(url)

dct_full = json.loads(request.text)

for dictionary in dct_full:
    if dictionary[key_word] == search_word:    
        print(dictionary[key_word] + " has a score of " + str(dictionary[key_score]))