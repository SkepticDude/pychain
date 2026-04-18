import json
import os
from .block import Block
from .utils import is_valid_hash


class Blockchain:
    """
    A generic blockchain that stores blocks with any type of data.
    """
    
    CHAIN_FILE = 'blockchain.json'
    
    def __init__(self, chain_file=None, difficulty=4):
        """
        Args:
            chain_file: Path to save/load blockchain (default: blockchain.json)
            difficulty: Mining difficulty (leading zeros required)
        """
        self.chain_file = chain_file or self.CHAIN_FILE
        self.difficulty = difficulty
        self.chain = []
        self._load_or_create_chain()

    def _load_or_create_chain(self):
        """Loads blockchain from file or creates genesis block."""
        if os.path.exists(self.chain_file):
            self._load_chain()
        else:
            self._create_genesis_block()
            self._save_chain()
    
    def _load_chain(self):
        """Loads the blockchain from a JSON file."""
        try:
            with open(self.chain_file, 'r') as f:
                data = json.load(f)
                for block_data in data:
                    block = Block(
                        index=block_data['index'],
                        data=block_data.get('data', []),
                        previous_hash=block_data['previous_hash'],
                        nonce=block_data.get('nonce', 0),
                        timestamp=block_data.get('timestamp')
                    )
                    self.chain.append(block)
        except Exception as e:
            print(f"Error loading blockchain: {e}")
            self._create_genesis_block()
    
    def _save_chain(self):
        """Saves the blockchain to a JSON file."""
        data = []
        for block in self.chain:
            data.append({
                'index': block.index,
                'timestamp': block.timestamp,
                'data': block.data,
                'previous_hash': block.previous_hash,
                'nonce': block.nonce,
                'hash': block.hash
            })
        with open(self.chain_file, 'w') as f:
            json.dump(data, f, indent=2)

    def _create_genesis_block(self):
        """Creates the first block in the chain."""
        genesis_block = Block(0, ["GENESIS"], "0")
        self.chain.append(genesis_block)

    @property
    def last_block(self):
        """Returns the last block in the chain."""
        return self.chain[-1]

    def add_block(self, block, verify_pow=False):
        """
        Adds a block to the chain after verification.
        
        Args:
            block: Block to add
            verify_pow: If True, verifies block was properly mined
            
        Returns:
            True if block added successfully, False otherwise
        """
        # Verify hash chain integrity
        if block.previous_hash != self.last_block.hash:
            print(f"❌ Hash chain broken! Expected {self.last_block.hash[:8]}...")
            return False
        
        # Verify Proof of Work if required
        if verify_pow and not self._is_valid_proof(block):
            print(f"❌ Invalid Proof of Work!")
            return False
        
        # Verify block integrity
        if not block.is_valid():
            print(f"❌ Block data corrupted!")
            return False
        
        self.chain.append(block)
        self._save_chain()
        return True

    def _is_valid_proof(self, block):
        """Checks if block hash meets difficulty requirement."""
        return is_valid_hash(block.hash, self.difficulty)

    def is_chain_valid(self):
        """Validates the entire blockchain."""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            
            # Check current block validity
            if not current.is_valid():
                print(f"Block #{i} has been tampered with!")
                return False
            
            # Check hash chain
            if current.previous_hash != previous.hash:
                print(f"Block #{i} has broken hash chain!")
                return False
        
        return True

    def create_block(self, data):
        """
        Creates a new block with the next sequential index.
        
        Args:
            data: Any data to store in the block
            
        Returns:
            Block: A new block ready to be mined and added
        """
        index = len(self.chain)
        previous_hash = self.last_block.hash
        return Block(index, data, previous_hash)

    def display_chain(self, verbose=False):
        """Displays the blockchain."""
        print("\n" + "="*80)
        print(f"BLOCKCHAIN - Total Blocks: {len(self.chain)}")
        print("="*80)
        
        for block in self.chain:
            print(f"\nBlock #{block.index}")
            print(f"  Timestamp: {block.timestamp:.2f}")
            print(f"  Data: {block.data}")
            print(f"  Nonce: {block.nonce}")
            print(f"  Previous Hash: {block.previous_hash[:16]}...")
            print(f"  Hash: {block.hash}")
            
            if verbose:
                print(f"  Valid: {block.is_valid()}")
        
        print("\n" + "="*80 + "\n")
