🔐 Create Strong Password Hashes

Introduction

This project demonstrates password hashing using Python. It compares three hashing algorithms: MD5, SHA-256 and bcrypt.

Aim

To generate password hashes using different algorithms, compare their execution times and understand why bcrypt is preferred for password storage.

Technologies Used

- Kali Linux
- Python 3
- bcrypt library
- Oracle VirtualBox

Hashing Algorithms

1. MD5

- Generates a 128-bit hash.
- Very fast.
- Not secure for password storage.

2. SHA-256

- Generates a 256-bit hash.
- More secure than MD5 for general hashing.
- Too fast for secure password storage.

3. bcrypt

- Uses a random salt.
- Supports adjustable cost.
- Makes password cracking more difficult by increasing computation time.
- Preferred for password storage.

Project Implementation

1. Created a Python program.
2. Used a fake sample password.
3. Generated MD5 and SHA-256 hashes.
4. Generated a bcrypt hash.
5. Measured the execution time of each algorithm.
6. Compared the results.

Why is bcrypt Better?

bcrypt is preferred because it uses salting and an adjustable cost factor. It makes password guessing slower and helps protect stored passwords against brute-force attacks.

Conclusion

This project helped me understand different password hashing algorithms and their performance. I learned that bcrypt is more suitable for password storage than MD5 and SHA-256.

How to Run

1. Install Python 3.
2. Install bcrypt using "pip install bcrypt".
3. Run the program using "python password_hash.py".

Author

Cybersecurity Learning Project
