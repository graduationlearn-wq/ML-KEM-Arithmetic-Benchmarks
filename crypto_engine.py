import numpy as np

def text_to_binary_packets(text):
    return [format(ord(char), '08b') for char in text]

def reverse_bits(binary_packet):
    return binary_packet[::-1]

def generate_logistic_sequence(x0, r, length):
    sequence = np.zeros(length)
    sequence[0] = x0
    for i in range(1, length):
        sequence[i] = r * sequence[i-1] * (1 - sequence[i-1])
    return sequence

def chaotic_encrypt(image_matrix, secret_key):
    flat_matrix = image_matrix.flatten()
    length = len(flat_matrix)
    
    chaos_seq = generate_logistic_sequence(secret_key, r=3.9999, length=length)
    
    sort_indices = np.argsort(chaos_seq)
    scrambled_flat = flat_matrix[sort_indices]
    
    xor_mask = np.uint8(chaos_seq * 255)
    encrypted_flat = np.bitwise_xor(scrambled_flat, xor_mask)
    
    return encrypted_flat.reshape(image_matrix.shape)

def chaotic_decrypt(encrypted_matrix, secret_key):
    flat_encrypted = encrypted_matrix.flatten()
    length = len(flat_encrypted)
    
    chaos_seq = generate_logistic_sequence(secret_key, r=3.9999, length=length)
    
    xor_mask = np.uint8(chaos_seq * 255)
    scrambled_flat = np.bitwise_xor(flat_encrypted, xor_mask)
    
    sort_indices = np.argsort(chaos_seq)
    unscrambled_flat = np.zeros_like(scrambled_flat)
    unscrambled_flat[sort_indices] = scrambled_flat
    
    return unscrambled_flat.reshape(encrypted_matrix.shape)

def matrix_to_text(decrypted_matrix):
    flat_pixels = decrypted_matrix.flatten()
    reversed_packets = [format(pixel, '08b') for pixel in flat_pixels]
    normal_packets = [packet[::-1] for packet in reversed_packets]
    
    chars = []
    for packet in normal_packets:
        if packet == '00000000': 
            continue 
        chars.append(chr(int(packet, 2)))
        
    return "".join(chars)