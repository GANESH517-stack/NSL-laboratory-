
keyMatrix = [[0] * 3 for i in range(3)]
messageVector = [[0] for i in range(3)]
cipherMatrix = [[0] for i in range(3)]

def getKeyMatrix(key):
    k = 0
    for i in range(3):
        for j in range(3):
            keyMatrix[i][j] = ord(key[k]) % 65
            k += 1

def encrypt(messageVector):
    for i in range(3):
        for j in range(1):
            cipherMatrix[i][j] = 0
            for x in range(3):
                cipherMatrix[i][j] += keyMatrix[i][x] * messageVector[x][j]
            cipherMatrix[i][j] = cipherMatrix[i][j] % 26

def HillCipher(message, key):
    if len(key) != 9:
        print("Key must be exactly 9 characters for a 3x3 Hill cipher.")
        return

    if len(message) != 3:
        print("Message must be exactly 3 characters for a 3x3 Hill cipher.")
        return

    getKeyMatrix(key)

    for i in range(3):
        messageVector[i][0] = ord(message[i]) % 65

    encrypt(messageVector)

    CipherText = []

    for i in range(3):
        CipherText.append(chr(cipherMatrix[i][0] + 65))

    print("Ciphertext:", "".join(CipherText))

def main():
    message = "ACT"
    key = "GYBNQKURP"

    print("Plaintext:", message)
    print("Key:", key)

    HillCipher(message, key)

if __name__ == "__main__":
    main()
