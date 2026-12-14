"""Game tebak angka 1-100."""
import random
def main():
    target=random.randint(1,100); percobaan=0
    print("Tebak angka 1-100!")
    while True:
        tebakan=int(input("Tebakanmu: ")); percobaan+=1
        if tebakan<target: print("Terlalu kecil.")
        elif tebakan>target: print("Terlalu besar.")
        else: print(f"Betul! {target} dalam {percobaan} percobaan."); break
if __name__=="__main__": main()
