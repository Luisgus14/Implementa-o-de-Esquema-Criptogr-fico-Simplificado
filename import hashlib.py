import hashlib
import time
import copy

def gen(seed: str) -> list[int]:
    tamanho_alvo = 4 * len(seed)
    hash_obj = hashlib.sha256(seed.encode())
    hash_hex = hash_obj.hexdigest()
    bin_str = bin(int(hash_hex, 16))[2:].zfill(256)
    chave_bin = (bin_str * (tamanho_alvo // 256 + 1))[:tamanho_alvo]
    return [int(b) for b in chave_bin]

def enc(k: list[int], m: list[int]) -> list[int]:
    if len(k) != len(m):
        raise ValueError("K e M devem ter o mesmo tamanho")
    
    cifra = []
    last_bit = 0
    
    for bit_k, bit_m in zip(k, m):
        novo_bit = bit_m ^ bit_k ^ last_bit
        cifra.append(novo_bit)
        last_bit = novo_bit
        
    shift = sum(k) % len(m)
    if shift == 0: shift = 1
    cifra = cifra[shift:] + cifra[:shift]
    
    return cifra

def calcular_diferenca_bits(lista1, lista2):
    return sum(1 for a, b in zip(lista1, lista2) if a != b)

def executar_testes():
    seed_original = "facom-ufu"
    m_original = [0, 1] * 18
    
    start = time.perf_counter()
    k = gen(seed_original)
    c = enc(k, m_original)
    end = time.perf_counter()
    
    m_modificada = copy.deepcopy(m_original)
    m_modificada[0] = 1 if m_modificada[0] == 0 else 0
    c_modificada = enc(k, m_modificada)
    
    seed_modificada = "facom-ufv"
    k_modificada = gen(seed_modificada)
    c_confusao = enc(k_modificada, m_original)
    
    print(f"Tempo: {(end - start)*1000:.4f} ms")
    print(f"Difusao (M): {calcular_diferenca_bits(c, c_modificada)} bits")
    print(f"Confusao (Seed): {calcular_diferenca_bits(c, c_confusao)} bits")

if __name__ == "__main__":
    executar_testes()