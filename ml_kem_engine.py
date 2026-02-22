import os
import hashlib
import secrets

def ml_kem_keygen():
    """Simulates ML-KEM Key Generation."""
    # In reality, this involves generating polynomial matrices and lattice structures
    private_key = os.urandom(32)
    public_key = hashlib.sha3_256(private_key).digest()
    return public_key, private_key

def ml_kem_encapsulate(public_key):
    """Simulates Alice using Bob's Public Key to generate a shared secret and ciphertext."""
    # Alice generates random entropy
    entropy = os.urandom(32)
    
    # The true Shared Secret (Derived from entropy and Public Key)
    shared_secret = hashlib.sha3_256(entropy + public_key).digest()
    
    # The Ciphertext to send to Bob (Simulated encapsulation)
    ciphertext = bytes(a ^ b for a, b in zip(entropy, hashlib.sha3_256(public_key).digest()))
    
    return ciphertext, shared_secret

def ml_kem_decapsulate(private_key, ciphertext):
    """Simulates Bob using his Private Key to unlock the ciphertext and get the secret."""
    # Re-derive the public key from the private key
    public_key = hashlib.sha3_256(private_key).digest()
    
    # Recover the original entropy
    recovered_entropy = bytes(a ^ b for a, b in zip(ciphertext, hashlib.sha3_256(public_key).digest()))
    
    # Re-derive the exact same Shared Secret
    shared_secret = hashlib.sha3_256(recovered_entropy + public_key).digest()
    
    return shared_secret

def derive_chaotic_key(shared_secret):
    """
    THE BRIDGE: Converts a 32-byte Post-Quantum secret into a 
    valid decimal between 0.0 and 1.0 for the Logistic Map.
    """
    # Take the first 8 bytes of the shared secret
    eight_bytes = shared_secret[:8]
    
    # Convert those bytes into a massive integer
    massive_int = int.from_bytes(eight_bytes, 'big')
    
    # Divide by the maximum possible 64-bit value to get a clean float
    max_64_bit = (2**64) - 1
    chaotic_decimal = massive_int / max_64_bit
    
    # Ensure it doesn't hit exactly 0.0 or 1.0 (which breaks chaos math)
    if chaotic_decimal <= 0.0: chaotic_decimal = 0.00001
    if chaotic_decimal >= 1.0: chaotic_decimal = 0.99999
    
    return chaotic_decimal