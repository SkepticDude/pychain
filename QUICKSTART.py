#!/usr/bin/env python3
"""
🚀 QUICK START GUIDE
PyChain - Generic Blockchain Implementation

Run any of these from the project root:
"""

# ============================================================================
# OPTION 1: Run Individual Examples (Recommended for Learning)
# ============================================================================

"""
cd examples

# Learn blocks and tampering detection
python 01_block_creation.py

# Learn mining (Proof of Work)
python 02_mining.py

# Learn validation and security
python 03_validation.py

# See complete workflow
python 04_complete_demo.py
"""

# ============================================================================
# OPTION 2: Use as a Library
# ============================================================================

from src.block import Block
from src.blockchain import Blockchain
import time

# Create blockchain
blockchain = Blockchain(difficulty=3)

# Create and mine a block
print("⛏️  Mining block...")
start = time.time()
block = blockchain.create_block({"sender": "Alice", "receiver": "Bob", "amount": 50})
iterations = block.mine(difficulty=3)
elapsed = time.time() - start

print(f"✓ Block mined in {elapsed:.2f}s ({iterations:,} iterations)")

# Add to blockchain
blockchain.add_block(block)

# Display
blockchain.display_chain()

# Validate
print("🔍 Chain valid?", blockchain.is_chain_valid())

# ============================================================================
# OPTION 3: Experiment with Data Types
# ============================================================================

"""
# Blocks accept ANY data type:

# Dictionary (transactions)
data = {"from": "Alice", "to": "Bob", "amount": 10}
block = Block(1, data, prev_hash)

# List (multiple records)
data = [{"id": 1, "value": 100}, {"id": 2, "value": 200}]
block = Block(1, data, prev_hash)

# String (messages)
data = "Important message"
block = Block(1, data, prev_hash)

# Nested structures
data = {
    "records": [1, 2, 3],
    "metadata": {"timestamp": 123, "author": "Alice"}
}
block = Block(1, data, prev_hash)
"""

# ============================================================================
# Key Classes & Methods
# ============================================================================

"""
BLOCK:
  Block(index, data, previous_hash, nonce=0, timestamp=None)
    .hash                    # Current block hash
    .get_hash()             # Recalculate hash
    .mine(difficulty)       # Perform Proof of Work
    .is_valid()             # Check if tampered

BLOCKCHAIN:
  Blockchain(difficulty=4)
    .chain                  # List of blocks
    .last_block             # Most recent block
    .add_block(block, verify_pow=False)  # Add with validation
    .is_chain_valid()       # Validate entire chain
    .display_chain(verbose=False)  # Print chain
"""

# ============================================================================
# Difficulty Explained
# ============================================================================

"""
Difficulty = number of leading zeros required in hash

Difficulty 2: 00...     (easy,     ~49 iterations)
Difficulty 3: 000...    (medium,   ~237 iterations)
Difficulty 4: 0000...   (hard,     ~201,375 iterations / ~1 sec)
Difficulty 5: 00000...  (very hard, ~3M iterations / ~30 secs)

Higher difficulty = more work to mine = more security!
"""

# ============================================================================
# Common Tasks
# ============================================================================

"""
# Create blockchain with custom difficulty
blockchain = Blockchain(difficulty=4)

# Mine a block with progress
block = Block(1, "My data", blockchain.last_block.hash)
iterations = block.mine(difficulty=4)
print(f"Took {iterations:,} attempts to mine")

# Add with Proof of Work verification
blockchain.add_block(block, verify_pow=True)

# Check if data was tampered
block.data = "Hacked!"
print(block.is_valid())  # False - tampering detected!

# Validate entire chain
valid = blockchain.is_chain_valid()
print(f"Chain secure: {valid}")

# View chain details
blockchain.display_chain(verbose=True)
"""

print("\n✅ Ready to experiment! Check examples/ folder for full examples.")
