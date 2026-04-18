import hashlib
import json


def calculate_hash(block_data):
    """
    Returns a SHA-256 hash of the provided dictionary.
    """
    block_string = json.dumps(block_data, sort_keys=True).encode()
    return hashlib.sha256(block_string).hexdigest()


def is_valid_hash(hash_value, difficulty=4):
    """
    Validates if a hash meets the difficulty requirement (leading zeros).
    difficulty: number of leading zeros required
    """
    return hash_value.startswith('0' * difficulty)
