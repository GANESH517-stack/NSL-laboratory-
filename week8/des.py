
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import binascii

key = b'12345678'
data = b'Hello, DES!'

cipher = DES.new(key, DES.MODE_CBC)

padded_data = pad(data, DES.block_size)

encrypted_data = cipher.encrypt(padded_data)

print("Encrypted:", binascii.hexlify(encrypted_data))

decipher = DES.new(key, DES.MODE_CBC, cipher.iv)

decrypted_data = unpad(
    decipher.decrypt(encrypted_data),
    DES.block_size
)

print("Decrypted:", decrypted_data.decode())
