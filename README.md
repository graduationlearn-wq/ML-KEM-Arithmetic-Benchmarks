# ML-KEM-Arithmetic-Benchmarks
Implementation and performance benchmarking of polynomial arithmetic for the ML-KEM (Kyber) Post-Quantum standard.


# Hybrid Post-Quantum Visual Cryptosystem

**A Novel Approach to Data Obfuscation using Visual Cryptography and ML-KEM Key Exchange.**

This repository contains an interactive prototype demonstrating a hybrid cryptographic architecture. It utilizes post-quantum lattice-based cryptography (ML-KEM) to securely negotiate a shared secret, which is then used to dynamically seed a chaotic visual stream cipher for data obfuscation.

## Architecture Pipeline

1. **Phase 1: Key Encapsulation (PQC)** - Simulates an ML-KEM key generation, encapsulation, and decapsulation process.
   - Derives a secure decimal key from the resulting 32-byte shared secret.
2. **Phase 2: Visual Obfuscation**
   - **Packetization & Confusion:** Converts text into 8-bit packets and applies bit-reversal to destroy standard ASCII encoding.
   - **Matrix Mapping:** Maps the bit-reversed packets into a 2D grayscale image matrix (0-255).
   - **Chaotic Scrambling:** Uses a Logistic Map ($r \approx 3.999$) seeded by the ML-KEM key to apply topological confusion (coordinate shuffling) and diffusion (XOR masking) to the matrix.
3. **Phase 3: Verification**
   - Reverses the chaotic mask and bit-reversal to perfectly recover the payload, demonstrating lossless data extraction.

## How to Run the Prototype

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME