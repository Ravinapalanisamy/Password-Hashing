import hashlib
import bcrypt
import time

password = b"Demo12345"

start = time.time()
print("MD5:", hashlib.md5(password).hexdigest())
print("MD5 time:", time.time() - start)

start = time.time()
print("SHA256:", hashlib.sha256(password).hexdigest())
print("SHA256 time:", time.time() - start)

start = time.time()
hashed = bcrypt.hashpw(password, bcrypt.gensalt())
print("Bcrypt:", hashed.decode())
print("Bcrypt time:", time.time() - start)

print("\nBcrypt is better for passwords because it is slow and secure.")
