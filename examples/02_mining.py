"""
Example 2: Mining - Proof of Work demonstration
"""
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.block import Block

print("\n" + "="*80)
print("EXAMPLE 2: Mining Blocks (Proof of Work)")
print("="*80)

difficulties = [2, 3, 4]

for difficulty in difficulties:
    print(f"\n🔨 Mining with difficulty {difficulty} (leading zeros required)...")
    
    data = f"Block with difficulty {difficulty}"
    block = Block(
        index=1,
        data=data,
        previous_hash="0" * 64
    )
    
    start_time = time.time()
    iterations = block.mine(difficulty=difficulty)
    elapsed = time.time() - start_time
    
    print(f"  ✓ Block mined!")
    print(f"    Hash: {block.hash}")
    print(f"    Nonce: {block.nonce}")
    print(f"    Iterations: {iterations:,}")
    print(f"    Time: {elapsed:.2f}s")
    print(f"    Avg iterations/sec: {iterations/elapsed:,.0f}")

print("\n" + "="*80 + "\n")
