
def toLowerCase(plain):
    return plain.lower()

def removeSpaces(plain):
    return ''.join(plain.split())

def generateKeyTable(key):
    keyT = [['' for i in range(5)] for j in range(5)]
    dicty = {chr(i + 97): 0 for i in range(26)}

    for i in range(len(key)):
        if key[i] != 'j':
            dicty[key[i]] = 2

    dicty['j'] = 1

    i, j, k = 0, 0, 0

    while k < len(key):
        if dicty[key[k]] == 2:
            dicty[key[k]] -= 1
            keyT[i][j] = key[k]
            j += 1

            if j == 5:
                i += 1
                j = 0

        k += 1

    for k in dicty.keys():
        if dicty[k] == 0:
            keyT[i][j] = k
            j += 1

            if j == 5:
                i += 1
                j = 0

    return keyT

def search(keyT, a, b):
    arr = [0, 0, 0, 0]

    if a == 'j':
        a = 'i'
    elif b == 'j':
        b = 'i'

    for i in range(5):
        for j in range(5):
            if keyT[i][j] == a:
                arr[0], arr[1] = i, j
            elif keyT[i][j] == b:
                arr[2], arr[3] = i, j

    return arr

def mod5(a):
    return a % 5

def decrypt(cipher_text, keyT):
    ps = len(cipher_text)
    i = 0
    decrypted_text = ""

    while i < ps:
        a = search(keyT, cipher_text[i], cipher_text[i + 1])

        if a[0] == a[2]:
            decrypted_text += keyT[a[0]][mod5(a[1] - 1)] + keyT[a[0]][mod5(a[3] - 1)]

        elif a[1] == a[3]:
            decrypted_text += keyT[mod5(a[0] - 1)][a[1]] + keyT[mod5(a[2] - 1)][a[1]]

        else:
            decrypted_text += keyT[a[0]][a[3]] + keyT[a[2]][a[1]]

        i += 2

    return decrypted_text

def decryptByPlayfairCipher(cipher_text, key):
    key = removeSpaces(toLowerCase(key))
    cipher_text = removeSpaces(toLowerCase(cipher_text))
    keyT = generateKeyTable(key)

    return decrypt(cipher_text, keyT)

if __name__ == '__main__':
    cipher_text = "gatlmzclrqtx"
    key = "Monarchy"

    print("Key text:", key)
    print("Cipher text:", cipher_text)

    deciphered_text = decryptByPlayfairCipher(cipher_text, key)

    print("Deciphered text:", deciphered_text)
