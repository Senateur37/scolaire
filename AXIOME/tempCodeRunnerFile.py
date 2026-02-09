import math

# 1. Fonction cube
def cube(x):
    return x ** 3

# 2. Fonction volumeSphere
def volumeSphere(r):
    return (4 / 3) * math.pi * cube(r)

# 3. Programme principal
if __name__ == "__main__":
    rayon = float(input("Entrez le rayon de la sphère : "))
    volume = volumeSphere(rayon)
    print(f"Le volume de la sphère de rayon {rayon} est {volume:.2f}")