import math

def risolvi_ellissoidi(file_input):
    print(f"{'ELLISSOIDE':<15} {'a [m]':<12} {'inv_alpha':<15} {'c [m]':<15} {'e^2':<12} {'e^2_prime':<12}")
    print("-" * 85)
    
    with open(file_input, 'r') as f:
        # Salta l'intestazione
        next(f)
        for line in f:
            parts = line.split()
            if not parts: continue
            
            nome = parts[0]
            a = float(parts[1])
            inv_alpha = float(parts[2])
            
            alpha = 1.0 / inv_alpha
            c = a * (1.0 - alpha)
            e2 = 2 * alpha - alpha**2
            e2_prime = e2 / (1.0 - e2)
            
            print(f"{nome:<15} {a:<12.1f} {inv_alpha:<15.9f} {c:<15.4f} {e2:<12.10f} {e2_prime:<12.10f}")

if __name__ == '__main__':
    risolvi_ellissoidi('lab2/values.txt')