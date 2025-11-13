from operator import itemgetter

def leggi_estrazioni(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:

        lista_estrazioni = []
        for line in f:
            campi = line.rstrip().split()
            #print(campi)
            estrazione = {'data': campi[0],
                          'ruota': campi[1],
                          'numeri': campi[2:]}
            lista_estrazioni.append(estrazione)

    return lista_estrazioni

def ruote_disponibili(l_estrazioni):
    insieme_ruote = set()

    for estrazione in l_estrazioni:
        insieme_ruote.add(estrazione['ruota'])

    return insieme_ruote


def trova_occorrenze(l_estrazioni, ruota1, ruota2):

    diz_occorrenze = {}
    for estrazione1 in l_estrazioni:
        if estrazione1['ruota'] == ruota1.upper():
            for estrazione2 in l_estrazioni:
                if estrazione2['ruota'] == ruota2.upper() and estrazione2['data'] == estrazione1['data']:
                    for numero1 in estrazione1['numeri']:
                        if numero1 in estrazione2['numeri']:
                            print(f"Numero comune {numero1:>2} in data {estrazione1['data']}")
                            if numero1 in diz_occorrenze.keys():
                                diz_occorrenze[numero1] += 1
                            else:
                                diz_occorrenze[numero1] = 1

    #print(diz_occorrenze)

    lista_occorrenze = []
    for key in diz_occorrenze.keys():

        occorrenza = {'numero': key,
                      'occorrenza': diz_occorrenze[key]}
        lista_occorrenze.append(occorrenza)

    return lista_occorrenze

def stampa(l_occorrenze):

    print("\nNUMERO    FREQUENZA")
    print("------    ---------")
    for x in sorted(l_occorrenze, key=itemgetter('occorrenza'), reverse=True):
        print(f"{x['numero']:>6} {x['occorrenza']:>12}")



def main():
    lista_estrazioni = leggi_estrazioni('storico01-oggi.txt')
    insieme_ruote = ruote_disponibili(lista_estrazioni)

    print("Ruote disponibili: ", end="")
    for ruota in insieme_ruote:
        print(ruota, end=' ')

    print()

    ruota1 = input("inserisci la prima ruota: ")
    ruota2 = input("inserisci la seconda ruota: ")
    print()
    lista_occorrenze = trova_occorrenze(lista_estrazioni, ruota1, ruota2)
    stampa(lista_occorrenze)

main()
