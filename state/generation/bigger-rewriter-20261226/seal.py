# locks a check file with a fresh key, so that it can go to the page through the public repo without anybody reading it (texts by living writers); prints the key once   python3 seal.py IN.json OUT.bin
import os, sys, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k = AESGCM.generate_key(bit_length=256); n = os.urandom(12); open(sys.argv[2], 'wb').write(n + AESGCM(k).encrypt(n, open(sys.argv[1], 'rb').read(), None)); print(base64.b64encode(k).decode())
