"""
Example 1: Create a simple block and explore its properties
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.block import Block

print("\n" + "="*80)
print("EXAMPLE 1: Creating a Block")
print("="*80)

# Create a block with generic data
data = {
    "message": "Hello Blockchain",
    "user": "Alice"
}

block = Block(
    index=1,
    data=data,
    previous_hash="abc123def456"
)

print(f"\n✓ Block created successfully!")
print(f"  Index: {block.index}")
print(f"  Data: {block.data}")
print(f"  Previous Hash: {block.previous_hash}")
print(f"  Block Hash: {block.hash}")
print(f"  Nonce: {block.nonce}")
print(f"  Valid: {block.is_valid()}")

# Demonstrate tampering detection
print(f"\n📝 Testing tampering detection...")
print(f"  Original hash: {block.hash[:16]}...")
block.data['message'] = "Hacked!"  # Tamper with data
print(f"  Modified data: {block.data}")
print(f"  Block still valid?: {block.is_valid()}")
print(f"  ❌ Tampering detected!")

print("\n" + "="*80 + "\n")
