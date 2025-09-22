import hashlib
import time

# Block Class
class Block:
    def _init_(self, index, prev_hash, data):
        self.index = index
        self.prev_hash = prev_hash
        self.timestamp = time.time()
        self.data = data
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        return hashlib.sha256(f"{self.index}{self.prev_hash}{self.timestamp}{self.data}".encode()).hexdigest()

# Blockchain Class
class Blockchain:
    def _init_(self):
        self.chain = [Block(0, "0", "Genesis Block")]

    def add_block(self, data):
        last_hash = self.chain[-1].hash
        self.chain.append(Block(len(self.chain), last_hash, data))

    def is_valid(self):
        for i in range(1, len(self.chain)):
            cur, prev = self.chain[i], self.chain[i-1]
            if cur.hash != cur.calculate_hash() or cur.prev_hash != prev.hash:
                return False
        return True

# Skill System
chain = Blockchain()
skills = {}

def issue(issuer, candidate, skill, level):
    skill_id = hashlib.sha256(f"{candidate}{skill}{time.time()}".encode()).hexdigest()
    data = f"SkillID:{skill_id} → Issuer:{issuer} → Candidate:{candidate} → Skill:{skill} → Level:{level} → Status:Valid"
    chain.add_block(data)
    skills[skill_id] = len(chain.chain) - 1
    print(f"✅ Skill issued: {candidate} - {skill} ({level}) | ID: {skill_id}")

def revoke(skill_id, issuer):
    if skill_id not in skills:
        print("❌ Skill not found")
        return
    idx = skills[skill_id]
    block_data = chain.chain[idx].data
    if f"Issuer:{issuer}" not in block_data:
        print("❌ Not authorized")
        return
    revoked_data = block_data.replace("Status:Valid", "Status:Revoked")
    chain.add_block(revoked_data)
    print(f"⚠ Skill revoked: {block_data.split(' → ')[2].split(':')[1]}")

def verify(skill_id):
    if skill_id not in skills:
        print("❌ Skill not found")
        return
    idx = skills[skill_id]
    status = "Valid"
    for block in chain.chain[idx:]:
        if skill_id in block.data and "Status:Revoked" in block.data:
            status = "Revoked"
    data = chain.chain[idx].data
    print(f"Candidate: {data.split(' → ')[2].split(':')[1]} | Skill: {data.split(' → ')[3].split(':')[1]} | Status: {status}")

def list_all():
    for block in chain.chain[1:]:
        parts = block.data.split(" → ")
        print(f"{parts[2].split(':')[1]} - {parts[3].split(':')[1]} | {parts[5].split(':')[1]}")

# Menu
while True:
    print("\n1.Issue 2.Revoke 3.Verify 4.List 5.Validity 6.Exit")
    choice = input("Option: ").strip()
    if choice == "1":
        issue(input("Issuer: "), input("Candidate: "), input("Skill: "), input("Level: "))
    elif choice == "2":
        revoke(input("Skill ID: "), input("Issuer: "))
    elif choice == "3":
        verify(input("Skill ID: "))
    elif choice == "4":
        list_all()
    elif choice == "5":
        print("Blockchain valid?", chain.is_valid())
    elif choice == "6":
        break
    else:
        print("❌ Invalid option")