"""
Example 4: Complete Blockchain Demo - Everything Together
"""
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.block import Block
from src.blockchain import Blockchain

print("\n" + "="*80)
print("EXAMPLE 4: Complete Blockchain Workflow")
print("="*80)

# Initialize blockchain with difficulty=3
blockchain = Blockchain()
blockchain.difficulty = 3

print(f"\n✓ Blockchain initialized with difficulty {blockchain.difficulty}")
print(f"  Genesis block created")

# Add some blocks with mining
print(f"\n🔨 Mining Block #1...")
start = time.time()
block1 = blockchain.create_block({"message": "First data block", "user": "Alice"})
iterations1 = block1.mine(difficulty=3)
time1 = time.time() - start

print(f"  ✓ Mined! (nonce={block1.nonce}, iterations={iterations1:,}, time={time1:.2f}s)")
blockchain.add_block(block1)

# Add second block
print(f"\n🔨 Mining Block #2...")
start = time.time()
block2 = blockchain.create_block({"message": "Second data block", "user": "Bob"})
iterations2 = block2.mine(difficulty=3)
time2 = time.time() - start

print(f"  ✓ Mined! (nonce={block2.nonce}, iterations={iterations2:,}, time={time2:.2f}s)")
blockchain.add_block(block2)

# Display full chain
blockchain.display_chain()

# Validate chain
print("🔍 Validating blockchain...")
if blockchain.is_chain_valid():
    print("  ✓ Blockchain is valid!\n")
else:
    print("  ❌ Blockchain is corrupted!\n")

print("="*80 + "\n")
