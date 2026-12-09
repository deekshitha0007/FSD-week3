def unique_(sentence):

    sentence=sentence.lower()

    for i in sentence:

        if i == "!.,": 

            sentence = sentence.replace(i, "")


    words=sentence.split()

    unique= set(words)

    return sorted(unique)


sentence=input("Enter a sentence: ")

if sentence.strip()== "":

    print("Enter a valid sentence")

else:

    result=unique_(sentence)

    print("the unique words are: ")

    for i in result:

        print(i)