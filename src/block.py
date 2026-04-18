import time
from .utils import calculate_hash, is_valid_hash


class Block:
    """
    A generic block that can store any type of data.
    Supports Proof of Work mining.
    """
    
    def __init__(self, index, data, previous_hash, nonce=0, timestamp=None):
        """
        Args:
            index: Block position in the chain
            data: Any serializable data (list, dict, string, etc.)
            previous_hash: Hash of the previous block
            nonce: Number used for mining (Proof of Work)
            timestamp: Block creation time (auto-generated if None)
        """
        self.index = index
        self.timestamp = timestamp if timestamp is not None else time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.get_hash()

    def get_hash(self):
        """Calculates the hash of the block contents."""
        data = {
            'index': self.index,
            'timestamp': self.timestamp,
            'data': self.data,
            'previous_hash': self.previous_hash,
            'nonce': self.nonce
        }
        return calculate_hash(data)

    def mine(self, difficulty=4):
        """
        Performs Proof of Work by incrementing nonce until hash meets difficulty.
        
        Args:
            difficulty: Number of leading zeros required in hash
            
        Returns:
            Number of iterations (attempts) to mine the block
        """
        iterations = 0
        while not is_valid_hash(self.hash, difficulty):
            self.nonce += 1
            self.hash = self.get_hash()
            iterations += 1
        return iterations

    def is_valid(self):
        """Validates the block by recalculating its hash."""
        return self.hash == self.get_hash()

    def __repr__(self):
        return f"Block(#{self.index}, nonce={self.nonce}, hash={self.hash[:8]}...)"
