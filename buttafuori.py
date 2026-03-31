import threading
import time
import random

ingressi=30
persone=100
probabilitaVip=0.1
buttafuori = threading.Semaphore(ingressi)
# lock - acquire
# unlock release
buttafuori.release()
buttafuori.acquire()
buttafuori._value

lock=threading.Lock() #variabile per sincronizzare le entrate
vipInCoda=0 #VIP che aspettano di entrare


def azione(id,vip=False):
    global vipInCoda
    if vip:

        with lock:
            vipInCoda+=1
            print(f"l'invitato {id} è un VIP")
        
        with buttafuori:
            with lock:
                vipInCoda-=1
            lavoro = random.uniform(2,6)
            print(f"VIP {id} entrato, rimmarrà {lavoro:.2f} secondi")
            time.sleep(lavoro)
            print(f"Il VIP {id} ha è uscito")

    else:
        #aspetta che tutti i VIP abbiano finito
        while True:
            with lock:
                if vipInCoda==0:
                    break
            time.sleep() #aspetta e ricontrolla
        
        with buttafuori:
            lavoro = random.uniform(0.5, 5)
            print(f" Ospite {id} è entrato, resterà {lavoro:.2f} secondi")
            time.sleep(lavoro)
            print(f" Ospite {id} è uscito")


threads = []
for i in range(persone):
    vip= random.random() < probabilitaVip
    thread = threading.Thread(target=azione, args=(i,vip))
    threads.append(thread)
    thread.start()


for i in range(persone):
    threads[i].join()

print("Discoteca chiusa. Alla prossima!")