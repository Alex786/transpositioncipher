''' tranpositioncipher.py '''

def encrpyt(plainText):
    evenChars = plainText[::2]
    oddChars = plainText[1::2]
    
    cipherText = oddChars + evenChars
    return cipherText

def main():
    message = 'Connecticut Shoreline'
    encrpytedMessage = encrpyt(message)
    print(message)
    print(encrpytedMessage)

main()