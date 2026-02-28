#Kirjutage programm, mis käib läbi iga tähe sõnes ja prindib selle välja.

""" text = "Python"
for letter in text:
    print(letter) """

#Kirjutage programm, mis prindib sõne tagurpidi (viimasest tähemärgist esimese juurde), nii et iga täht kuvatakse eraldi reale.

""" text = "Hello"
for i in range(4, -1, -1):
    print(text[i]) """

#Kirjutage programm, mis prindib sõne tagurpidi (viimasest tähemärgist esimese juurde), nii et iga täht kuvatakse eraldi reale.
text = "hello"

length = len(text)
print(length)

for letter in range(len(text) - 1, -1, -1):
    print(text[letter])