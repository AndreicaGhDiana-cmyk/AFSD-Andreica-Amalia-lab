import time
import random
import sys

sys.setrecursionlimit(20000)

class Stats:
    def __init__(self):
        self.comparatii =0
        self.mutari = 0
        self.apeluri_recursive = 0
    def reset(self):
        self.comparatii = 0
        self.mutari = 0
        self.apeluri_recursive = 0
def generare_date(dimensiune,tip):
    random.seed(42)
    if tip == "aleator":
        return [random.randint(0,10000) for _ in range(dimensiune)]
    elif tip == "sortat crescator":
        return list(range(dimensiune))
    elif tip == "sorti descrescator":
        return list(range(dimensiune,0,-1))
    elif tip == "valori duplicate":
        return [random.choice([1,10,100]) for _ in range(dimensiune)]
    elif tip == "aproape sortat":
        arr = list(range(dimensiune))
        for _ in range(dimensiune//10):
            idx1, idx2 = random.randint(0, dimensiune-1), random.randint(0, dimensiune-1)
            arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
    return arr


#BUBBLE
def bubble_sort(arr,stats):
    n= len(arr)
    for i in range(n):
        swapped = False
        for j in range(0,n-i-1):
            stats.comparatii += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                stats.mutari += 1
                swapped = True
        if not swapped:
            break

#MERGE
def merge_sort(arr,stats):
    stats.apeluri_recursive+=1
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid],stats)
    right = merge_sort(arr[mid:],stats)
    return merge(left,right,stats)
def merge (left,right,stats):
    result = []
    i=j=0
    while i<len(left) and j<len(right):
        stats.comparatii+=1
        if left[i] < right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
        stats.mutari+=1
    result.extend(left[i:])
    result.extend(right[j:])
    stats.mutari+=(len(left)-i)+(len(right)-j)
    return result

#QUICK
def quick_sort(arr, stats):
    stats.apeluri_recursive += 1
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left =[]
    right =[]
    middle=[]
    for x in arr:
        stats.comparatii +=1
        if x < pivot:
            left.append(x)
        elif x>pivot:
            right.append(x)
        else:
            middle.append(x)
        stats.mutari += 1
    return quick_sort(left, stats)+middle +quick_sort(right, stats)
algoritmi = [
    ("Bubble Sort", bubble_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]
def generare_date(dimensiune,tip):
    random.seed(42)
    if tip == "aleator":
        return [random.randint(0,10000) for _ in range(dimensiune)]
    elif tip == "sortat crescator":
        return list(range(dimensiune))
    elif tip == "sorti descrescator":
        return list(range(dimensiune,0,-1))
    elif tip == "valori duplicate":
        return [random.choice([1,10,100]) for _ in range(dimensiune)]
    elif tip == "aproape sortat":
        arr = list(range(dimensiune))
        for _ in range(dimensiune//10):
            idx1, idx2 = random.randint(0, dimensiune-1), random.randint(0, dimensiune-1)
            arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
        return arr
    return []

def experimente():
    dimensiuni = [100,500,1000,5000]
    tipuri = ["aleator", "sortat crescator", "sortat descrescator","valori duplicate","aproape sortat"]
    stats = Stats()
    print(f"{'Algoritm':<15} | {'Dimensiune':<6} | {'Tip':<20} | {'Timp mediu':<12} | {'Comparatii':<10} | {'Mutari':<10}")
    print("-" * 85)

    for dim in dimensiuni:
        for tip in tipuri:
            lista_originala = generare_date(dim,tip)
            for nume_alg,func_alg in algoritmi:
                timpi = []
                stats.reset()
                for i in range(5):
                    lista_test = lista_originala.copy()
                    start_time = time.perf_counter()
                    rezultat = func_alg(lista_test,stats)
                    end_time = time.perf_counter()
                    timpi.append(end_time - start_time)
                    if i== 0:
                        lista_verificare = rezultat if rezultat is not None else lista_test
                        if lista_verificare !=sorted(lista_originala):
                            print(f"EROARE: {nume_alg} nu a sortat corect")
                timp_mediu = sum(timpi)/ len(timpi)
                print(f"{nume_alg:<15} | {dim:<6} | {tip:<20} | {timp_mediu:.6f}s | {stats.comparatii:<10} | {stats.mutari:<10}")


if __name__ == "__main__":
    experimente()