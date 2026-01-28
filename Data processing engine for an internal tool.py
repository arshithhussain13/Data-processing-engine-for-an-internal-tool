class Transaction:
    def _init_(self):
        self.user_balance = {}
        
    def validate_transaction(self, tx):
        
        if not all( i in tx for i in ("user_id", "amount", "type")):
            return False
            
        try:
            int(tx["amount"])
            
        except ValueError:
            return False
        
        if tx["type"] not in ("credit","debit"):
            return False
        
        return True
        
    def process_transaction(self, tx):
        user_id = tx["user_id"]
        amount = int(tx["amount"])
        
        if user_id not in self.user_balance:
            self.user_balance[user_id] = 0
            
        if tx["type"] == "credit":
            self.user_balance[user_id] += amount
        else:
            self.user_balance[user_id] -= amount
            
    def process_all(self, tx):
        
        for tx in transactions:
            if self.validate_transaction(tx):
                self.process_transaction(tx)
                
    def get_higher_balance(self):
        for user_id, balance in self.user_balance.items():
             if balance > 1000:
                 return user_id, balance
                   
transactions = [
    {"user_id": 1, "amount": "1200", "type": "credit"},
    {"user_id": 2, "amount": "-500", "type": "debit"},
    {"user_id": 1, "amount": "abc", "type": "credit"},
    {"user_id": 3, "amount": "700", "type": "credit"},
]

processor = Transaction()
processor.process_all(transactions)