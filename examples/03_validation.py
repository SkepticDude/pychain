"""
Example 3: Blockchain validation - Security checks
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.block import Block
from src.blockchain import Blockchain

print("\n" + "="*80)
print("EXAMPLE 3: Blockchain Validation & Security")
print("="*80)

# Create a simple blockchain
blockchain = Blockchain(chain_file='test_blockchain_validation.json', difficulty=2)

# Clear it for demo
blockchain.chain = []
blockchain._create_genesis_block()

# Add a valid block
print("\n✓ Adding valid block...")
block1 = Block(
    index=1,
    data="Valid data",
    previous_hash=blockchain.last_block.hash
)
block1.mine(difficulty=2)
blockchain.add_block(block1, verify_pow=True)
print("  Block added successfully!")

# Display chain
blockchain.display_chain()

# Validate the entire chain
print("🔍 Validating blockchain...")
is_valid = blockchain.is_chain_valid()
print(f"  Chain valid: {is_valid}\n")

# Attempt to tamper with a block
print("⚠️  TAMPERING: Modifying block #1 data...")
blockchain.chain[1].data = "Tampered data"
print(f"  Data changed to: {blockchain.chain[1].data}")

print("\n🔍 Validating blockchain after tampering...")
is_valid = blockchain.is_chain_valid()
print(f"  Chain valid: {is_valid}")

print("\n" + "="*80 + "\n")

# Clean up
import os
os.remove('test_blockchain_validation.json')
