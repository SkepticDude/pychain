# PyChain - Generic Blockchain Implementation

A clean, modular blockchain implementation that demonstrates core concepts: block creation, mining (Proof of Work), validation, and security.

## Project Structure

```
pychain/
├── src/                          # Core library code
│   ├── __init__.py
│   ├── block.py                 # Block class with mining support
│   ├── blockchain.py            # Blockchain class with validation
│   └── utils.py                 # Utility functions (hashing, PoW validation)
│
├── examples/                     # Runnable examples
│   ├── 01_block_creation.py     # Learn: Creating blocks & tampering detection
│   ├── 02_mining.py             # Learn: Mining with Proof of Work
│   ├── 03_validation.py         # Learn: Blockchain validation & security
│   └── 04_complete_demo.py      # Learn: Full workflow together
│
└── blockchain.json              # Persistent blockchain storage
```

## Key Features

### 1. **Generic Data**

- Blocks can store any type of data (dict, list, string, etc.)
- Not limited to transactions - use for any blockchain use case

### 2. **Mining (Proof of Work)**

```python
block = Block(index=1, data="My data", previous_hash="abc...")
iterations = block.mine(difficulty=4)  # Mine with configurable difficulty
```

### 3. **Validation**

- Block integrity checking
- Hash chain verification
- Full blockchain validation
- Tampering detection

### 4. **Persistent Storage**

- Automatically saves blockchain to JSON
- Loads from disk on restart
- Prevents data loss between runs

## Getting Started

### Run Individual Examples

Each example is independent and focuses on a specific concept:

```bash
cd examples

# Example 1: Understand block creation and tampering detection
python 01_block_creation.py

# Example 2: See how mining works (Proof of Work)
python 02_mining.py

# Example 3: Explore blockchain validation and security
python 03_validation.py

# Example 4: Complete workflow - everything together
python 04_complete_demo.py
```

### Use as a Library

```python
from src.blockchain import Blockchain
from src.block import Block

# Create blockchain
blockchain = Blockchain(difficulty=3)

# Create and mine a block
block = Block(index=1, data="Hello", previous_hash=blockchain.last_block.hash)
block.mine(difficulty=3)

# Add to blockchain
blockchain.add_block(block)

# Validate
blockchain.is_chain_valid()
```

## Classes Overview

### `Block`

- **Parameters**: `index`, `data`, `previous_hash`, `nonce`, `timestamp`
- **Methods**:
  - `get_hash()` - Calculate block hash
  - `mine(difficulty)` - Perform Proof of Work
  - `is_valid()` - Verify block hasn't been tampered with

### `Blockchain`

- **Parameters**: `chain_file`, `difficulty`
- **Methods**:
  - `add_block(block, verify_pow)` - Add block with validation
  - `is_chain_valid()` - Validate entire chain
  - `display_chain(verbose)` - Print blockchain
  - `_save_chain()` / `_load_chain()` - Persistence

## Understanding Difficulty

Difficulty controls how hard mining is:

```python
# Difficulty 2: ~49 iterations (very easy)
# Difficulty 3: ~237 iterations (easy)
# Difficulty 4: ~201,375 iterations (takes ~1 second)
```

Higher difficulty = more leading zeros required in hash = more work to mine

## Explore Further

1. **Increase Mining Difficulty**: Change `difficulty=4` in examples to see impact
2. **Try Different Data Types**: Use lists, nested dicts, or custom objects
3. **Modify Blocks**: Edit data between mining and adding to see validation
4. **Extend the Code**: Add signatures, timestamps, or transaction pools

---

All blocks are cryptographically linked. Tampering with any block invalidates the entire chain! 🔒
