import streamlit as st
import numpy as np
from PIL import Image
import math

from crypto_engine import (
    text_to_binary_packets, reverse_bits, chaotic_encrypt, 
    chaotic_decrypt, matrix_to_text
)
# Import the new Post-Quantum engine
from ml_kem_engine import (
    ml_kem_keygen, ml_kem_encapsulate, ml_kem_decapsulate, derive_chaotic_key
)

st.set_page_config(layout="wide")
st.title("Hybrid Post-Quantum Visual Cryptosystem")
st.write("Combining ML-KEM Key Exchange with Chaotic Visual Data Obfuscation.")
st.divider()

# --- PHASE 1: POST-QUANTUM KEY EXCHANGE ---
st.header("Phase 1: ML-KEM Key Encapsulation (PQC)")
st.write("Securely establish a shared mathematical secret over an unsecure channel.")

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Bob (Receiver)")
    if st.button("1. Generate ML-KEM Keypair"):
        pk, sk = ml_kem_keygen()
        st.session_state['pk'] = pk
        st.session_state['sk'] = sk
        st.success("Keypair generated!")
        st.code(f"Public Key (hex): {pk.hex()[:16]}...", language="text")

with col_b:
    st.subheader("Alice (Sender)")
    if 'pk' in st.session_state:
        if st.button("2. Encapsulate Secret"):
            ctx, shared_secret_alice = ml_kem_encapsulate(st.session_state['pk'])
            st.session_state['ctx'] = ctx
            st.session_state['alice_secret'] = shared_secret_alice
            
            # Derive the decimal key for the visual cipher
            alice_decimal = derive_chaotic_key(shared_secret_alice)
            st.session_state['encryption_key'] = alice_decimal
            
            st.success("Secret encapsulated! Ciphertext sent to Bob.")
            st.code(f"Alice's Derived Decimal Key: {alice_decimal:.8f}", language="text")
    else:
        st.info("Waiting for Bob to generate Public Key...")

st.divider()

# --- PHASE 2: VISUAL ENCRYPTION ---
st.header("Phase 2: Chaotic Visual Encryption")
if 'encryption_key' in st.session_state:
    secret_message = st.text_area("Enter the confidential text to encrypt:", "This data is secured by Post-Quantum math.")
    
    if st.button("3. Encrypt Image Matrix", type="primary"):
        packets = text_to_binary_packets(secret_message)
        reversed_packets = [reverse_bits(p) for p in packets]
        decimal_values = [int(p, 2) for p in reversed_packets]
        
        data_length = len(decimal_values)
        grid_size = math.ceil(math.sqrt(data_length))
        decimal_values.extend([0] * ((grid_size * grid_size) - data_length))
        
        raw_matrix = np.array(decimal_values, dtype=np.uint8).reshape((grid_size, grid_size))
        
        # We use Alice's dynamically derived PQC key!
        encrypted_matrix = chaotic_encrypt(raw_matrix, st.session_state['encryption_key'])
        st.session_state['encrypted_matrix'] = encrypted_matrix
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Raw Bit-Reversed Matrix**")
            st.image(Image.fromarray(raw_matrix).resize((300, 300), Image.Resampling.NEAREST))
        with col2:
            st.write("**Chaotically Encrypted Matrix**")
            st.image(Image.fromarray(encrypted_matrix).resize((300, 300), Image.Resampling.NEAREST))
else:
    st.warning("You must complete the ML-KEM key exchange above before encrypting data.")

st.divider()

# --- PHASE 3: DECRYPTION ---
st.header("Phase 3: Receiver Decapsulation & Decryption")
if st.button("4. Decapsulate & Decrypt"):
    if 'encrypted_matrix' in st.session_state and 'sk' in st.session_state and 'ctx' in st.session_state:
        
        # Bob uses his private key to unlock the ciphertext from Alice
        shared_secret_bob = ml_kem_decapsulate(st.session_state['sk'], st.session_state['ctx'])
        bob_decimal = derive_chaotic_key(shared_secret_bob)
        
        st.success("Bob successfully decapsulated the secret!")
        st.code(f"Bob's Derived Decimal Key: {bob_decimal:.8f}", language="text")
        
        # Bob uses the recovered decimal key to decrypt the visual matrix
        decrypted_matrix = chaotic_decrypt(st.session_state['encrypted_matrix'], bob_decimal)
        recovered_text = matrix_to_text(decrypted_matrix)
        
        st.success("Matrix Decrypted!")
        st.code(recovered_text, language="text")
    else:
        st.error("Missing data. Run the complete pipeline from step 1.")