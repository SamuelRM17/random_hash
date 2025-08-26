import secrets

def generateRandomHash():
    for i in range(0,1000,1):
        random_hash = secrets.token_hex(16) 
        print(random_hash)
        if random_hash[0] == '0':
            if random_hash[1] == '0':
                print("Found: " + random_hash)
                return random_hash
    print("Not found")
    return 0

generateRandomHash()