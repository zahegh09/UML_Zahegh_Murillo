print ("Bienvenido")
print ("Tenemos dispoibibles los siguientes eventos")
print ("Festival de pop")
festival_pop = 50000
print ("Concierto de Miguel")
concierto_mig = 60000
print ("Concierto de Maluma")
concierto_mal = 100000
print ("Festival extremo")
festival_extr = 80000
print ("Evento de disfraces")
event_dis = 40000
val_fin = 0
finalizar_compra = str(input("si desea continuar escriba continuar o si desea finalizar escriba si")).capitalize
while (finalizar_compra != "Si"):
    print ("si deseas mas info de alguno de los anteriores escribe el nombre del evento")
    evento = str(input("ingrese el evento que este interesdo")).capitalize()
    print (evento)
    match evento:
        case "Concierto de Miguel":
            print ("este evento se realizara el 02/05/2026")
            print ("con un costo de entrada de 60 mil pesos colombianos")
            print ("se realizara en el estadio movistar arena a las 7pm")
            print ("a continuacion ingrese la cantidad de voletas que desea comprar")
            cant_vol = int(input("ingrese la cantidad de voletas"))
            valor_even= cant_vol * concierto_mal
            val_fin = val_fin + valor_even
            print ("su compra total es de:", val_fin ,"desea seguir con otro evento o desea finalizar su compra")
            finalizar_compra = str(input("Si desea finalizar escriba si"))
        case "Festival de pop":
            print ("este evento se realizara el 04/02/2026")
            print ("con un costo de entrada de 50 mil pesos colombianos")
            print ("se realizara en el estadio movistar arena a las 8pm")
            print ("a continuacion ingrese la cantidad de voletas que desea comprar")
            cant_vol = int(input("ingrese la cantidad de voletas"))
            valor_even= cant_vol * concierto_mal
            val_fin = val_fin + valor_even
            print ("su compra total es de:", val_fin ,"desea seguir con otro evento o desea finalizar su compra")
            finalizar_compra = str(input("Si desea finalizar escriba si"))
        case "Concierto de maluma":
            print ("este evento se realizara el 14/02/2026")
            print ("con un costo de entrada de 100 mil pesos colombianos")
            print ("se realizara en el estadio movistar arena a las 10pm")
            print ("a continuacion ingrese la cantidad de voletas que desea comprar")
            cant_vol = int(input("ingrese la cantidad de voletas"))
            valor_even= cant_vol * concierto_mal
            val_fin = val_fin + valor_even
            print ("su compra total es de:", val_fin ,"desea seguir con otro evento o desea finalizar su compra")
            finalizar_compra = str(input("Si desea finalizar escriba si"))
        case "Festival extremo":
            print ("este evento se realizara el 31/10/2026")
            print ("con un costo de entrada de 80 mil pesos colombianos")
            print ("se realizara en el estadio movistar arena a las 12pm")
            print ("a continuacion ingrese la cantidad de voletas que desea comprar")
            cant_vol = int(input("ingrese la cantidad de voletas"))
            valor_even= cant_vol * concierto_mal
            val_fin = val_fin + valor_even
            print ("su compra es de:", val_fin ,"desea seguir con otro evento o desea finalizar su compra")
            finalizar_compra = str(input("Si desea finalizar escriba si"))
        case "Evento disfraces":
            print ("este evento se realizara el 31/10/2026")
            print ("con un costo de entrada de 40 mil pesos colombianos")
            print ("se realizara en el estadio movistar arena a las 5pm")
            print ("a continuacion ingrese la cantidad de voletas que desea comprar")
            cant_vol = int(input("ingrese la cantidad de voletas"))
            valor_even= cant_vol * concierto_mal
            val_fin = val_fin + valor_even
            print ("su compra es de:", val_fin ,"desea seguir con otro evento o desea finalizar su compra")
            finalizar_compra = str(input("Si desea finalizar escriba si"))
print ("Su compra total fue de:", val_fin ,"nos vemos pronto")
