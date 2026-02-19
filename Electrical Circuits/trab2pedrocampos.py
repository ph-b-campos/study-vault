#reaproveitando o código do trabalho 1: 
import numpy as np
from matplotlib import pyplot
#Vamos definir classes para ajudar na organizaçao do códgio

#análise simples

class Resistor():
    def __init__(self,elementos):
        R = elementos.split(' ')
        self.identificacao = R[0]
        self.origem  = int(R[1])
        self.destino = int(R[2])
        self.valor   = float(R[3])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.origem] += 1/self.valor
        MG[self.origem,self.destino] += -1/self.valor
        MG[self.destino,self.destino] += +1/self.valor
        MG[self.destino,self.origem] += -1/self.valor
        return MG
class Capacitor():
    def __init__(self,elementos):
        C = elementos.split(' ')
        self.identificacao = C[0]
        self.origem  = int(C[1])
        self.destino = int(C[2])
        self.valor   = float(C[3])
    def adicionar_estampa(self,MG,freq):
        MG[self.origem,self.origem] += 1j*freq*self.valor
        MG[self.origem,self.destino] += -1j*freq*self.valor
        MG[self.destino,self.destino] += 1j*freq*self.valor
        MG[self.destino,self.origem] += -1j*freq*self.valor
        return MG
class Indutor():
    def __init__(self,elementos):
        C = elementos.split(' ')
        self.identificacao = C[0]
        self.origem  = int(C[1])
        self.destino = int(C[2])
        self.valor   = float(C[3])
        self.kvl = int(C[4])
    def adicionar_estampa(self,MG,frequencia):
        MG[self.origem,self.kvl] += 1
        MG[self.destino,self.kvl] -= 1
        MG[self.kvl,self.origem] -= 1
        MG[self.kvl,self.destino] += 1
        MG[self.kvl,self.kvl] += 1j*frequencia*self.valor
        return MG
class Transformador():
    def __init__(self,elementos):
        C = elementos.split(' ')
        self.identificacao = C[0]
        self.e1destino  = int(C[1])
        self.e1origem = int(C[2])
        self.e2destino  = int(C[3])
        self.e2origem = int(C[4])
        self.valore1   = float(C[5])
        self.valore2   = float(C[6])
        self.M = float(C[7])
        self.kvl1 = int(C[8])
        self.kvl2 = int(C[9])
    def adicionar_estampa(self,MG,frequencia):
        MG[self.e1origem,self.kvl1] += 1
        MG[self.e1destino,self.kvl1] -= 1
        MG[self.e2destino,self.kvl2] -= 1
        MG[self.e2origem,self.kvl2] += 1
        MG[self.kvl1,self.e1origem] -= 1
        MG[self.kvl1,self.e1destino] += 1
        MG[self.kvl2,self.e2origem] -= 1
        MG[self.kvl2,self.e2destino] += 1
        MG[self.kvl1,self.kvl1] += 1j*frequencia*self.valore1
        MG[self.kvl1,self.kvl2] += 1j*frequencia*self.M
        MG[self.kvl2,self.kvl1] += 1j*frequencia*self.M
        MG[self.kvl2,self.kvl2] += 1j*frequencia*self.valore2

        return MG
class FCIDC():
    def __init__(self,elementos,tipo):
        I = elementos.split(' ')
        self.identificacao = I[0]
        self.origem  = int(I[1])
        self.destino = int(I[2])
        if tipo == 'AC':
            self.valor = 0
        else:
            self.valor   = float(I[4])
    def adicionar_estampa(self,I):
        I[self.origem,0] += -1*self.valor
        I[self.destino,0] += self.valor
        return I
class FCIAC():
    def __init__(self,elementos, tipo):
        I = elementos.split(' ')
        self.identificacao = I[0]
        self.origem  = int(I[1])
        self.destino = int(I[2])
        if tipo == 'DC':
            self.valor = 0
        else:
            self.valor   = float(I[4])
        
        self.fase   = np.pi*float(I[5])/180
    def adicionar_estampa(self,I):
        I[self.origem] -=  self.valor*np.exp(1j*self.fase)
        I[self.destino] += self.valor*np.exp(1j*self.fase)
        return I
class FCTc():
    def __init__(self,elementos):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        self.positivo = int(G[3])
        self.negativo = int(G[4])
        self.valor   = float(G[5])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.positivo] += self.valor
        MG[self.origem,self.negativo] -= self.valor
        MG[self.destino,self.positivo] -= self.valor
        MG[self.destino,self.negativo] += self.valor
        return MG
#anlálise modificada
class FCCc():
    def __init__(self,elementos):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        self.positivo = int(G[3])
        self.negativo = int(G[4])
        self.valor   = float(G[5])
        self.kvl = int(G[6])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.kvl] += self.valor
        MG[self.destino,self.kvl] -= self.valor
        MG[self.positivo,self.kvl] += 1
        MG[self.negativo,self.kvl] -= 1
        MG[self.kvl,self.negativo] += 1
        MG[self.kvl,self.positivo] -= 1
        return MG        
class FTIDC():
    def __init__(self,elementos,tipo):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        if tipo == 'AC':
            self.valor = 0
        else:
            self.valor   = float(G[4])
        self.kvl = int(G[5])
    def adicionar_estampaI(self,I):
        I[self.kvl] -= self.valor
        return I
    def adicionar_estampa(self,MG):
        MG[self.origem,self.kvl] += 1
        MG[self.destino,self.kvl] -= 1
        MG[self.kvl,self.destino] += 1
        MG[self.kvl,self.origem] -= 1    
        return MG 
class FTIAC():
    def __init__(self,elementos,tipo):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        if tipo == 'DC':
            self.valor = 0
            self.fase   = 0 
        else:
            self.valor   = float(G[4])
            self.fase   = np.pi*float(G[5])/180
        self.kvl = int(G[6])
        
    def adicionar_estampaI(self,I):
        I[self.kvl] -= self.valor*np.exp(1j*self.fase)
        return I
    def adicionar_estampa(self,MG):
        MG[self.origem,self.kvl] += 1
        MG[self.destino,self.kvl] -= 1
        MG[self.kvl,self.destino] += 1
        MG[self.kvl,self.origem] -= 1    
        return MG 
class FTTc():
    def __init__(self,elementos):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        self.positivo = int(G[3])
        self.negativo = int(G[4])
        self.valor   = int(G[5])
        self.kvl = int(G[6])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.kvl] += 1
        MG[self.destino,self.kvl] -= 1
        MG[self.kvl,self.destino] += 1
        MG[self.kvl,self.origem] -= 1   
        MG[self.kvl,self.positivo] += self.valor 
        MG[self.kvl,self.negativo] -= self.valor 
        return MG 
class FTCc():
    def __init__(self,elementos):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        self.positivo = int(G[3])
        self.negativo = int(G[4])
        self.valor   = float(G[5])
        self.kvl1 = int(G[6])
        self.kvl2 = int(G[7])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.kvl2] += 1
        MG[self.destino,self.kvl2] -= 1
        MG[self.positivo,self.kvl1] += 1
        MG[self.negativo,self.kvl1] -= 1    
        MG[self.kvl2,self.kvl1] += self.valor
        MG[self.kvl1,self.negativo] += 1
        MG[self.kvl1,self.positivo] -= 1
        MG[self.kvl2,self.destino] += 1
        MG[self.kvl2,self.origem] -= 1   
        return MG            
def main(netlist,tipo,ndesejados,parametros):
    
#Parte 1: leitura da Netlist
    
    with open(netlist, 'r') as arquivo:
        linhas = []
        for linha in arquivo:
            linha = linha.strip()  # Remover linhas em branco
            if linha and not linha.startswith('*'):  # Remover comentários
                linhas.append(linha)
#Parte 2:separar os componentes e achar o tamanho da matriz
    
    R = []
    FCI = []
    C = []
    L = []
    K = []
    FCC = []
    FTT = []
    FTI = []
    FTC = []
    FCT = []
    Node_numbers = []
    for ramo in linhas:
        if ramo[0]=='R':
            """separei as informacoes contidas na netlist do ramo
            para pegar o nó de origem e o de chegada"""
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            R.append(ramo)
        elif ramo[0]=='I':
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            FCI.append(ramo)
        elif ramo[0]=='V':
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            FTI.append(ramo)
        elif ramo[0]=='L' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            L.append(ramo)
        elif ramo[0]=='C' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            C.append(ramo)
        elif ramo[0]=='K' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            Node_numbers.append(int(ramo.split(' ')[3]))
            Node_numbers.append(int(ramo.split(' ')[4]))
            K.append(ramo)
        elif ramo[0]=='F' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            Node_numbers.append(int(ramo.split(' ')[3]))
            Node_numbers.append(int(ramo.split(' ')[4]))
            FCC.append(ramo)
        elif ramo[0]=='E' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            Node_numbers.append(int(ramo.split(' ')[3]))
            Node_numbers.append(int(ramo.split(' ')[4]))
            FTT.append(ramo)
        elif ramo[0]=='H' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            Node_numbers.append(int(ramo.split(' ')[3]))
            Node_numbers.append(int(ramo.split(' ')[4]))
            FTC.append(ramo)
        elif ramo[0]=='G' :
            Node_numbers.append(int(ramo.split(' ')[1]))
            Node_numbers.append(int(ramo.split(' ')[2]))
            Node_numbers.append(int(ramo.split(' ')[3]))
            Node_numbers.append(int(ramo.split(' ')[4]))
            FCT.append(ramo)  
        else:
            print('elemento nao suportado !')          
    #componentes que adicionam kvl ao sistema 
    #vamos agora atribuir uma colua à cada componente que adiciona uma kvl
    
    colunakvls = int(max(Node_numbers))+1
    for fonte in range(len(FTI)):        
        FTI[fonte] += ' '+str(colunakvls)
        colunakvls +=1
    for fonte in range(len(FTT)):        
        FTT[fonte] += ' '+str(colunakvls)
        colunakvls +=1
    for fonte in range(len(FTC)):        
        FTC[fonte] += ' '+str(colunakvls)
        colunakvls +=1
        FTC[fonte] += ' '+str(colunakvls)
        colunakvls +=1
    for fonte in range(len(FCC)):        
        FCC[fonte] += ' '+str(colunakvls) 
        colunakvls +=1    
    for indutor in range(len(L)):        
        L[indutor] += ' '+str(colunakvls)
        colunakvls +=1
    for indutor in range(len(K)):        
        K[indutor] += ' '+str(colunakvls)
        colunakvls +=1
        K[indutor] += ' '+str(colunakvls)
        colunakvls +=1  
    Node_numbers = colunakvls

#Parte 3: vou criar os objetos para as classes definidas anteriormente 
    Resistores = []
    FCindependente = []
    FCcorrente = []
    FTtensao = []
    FTindependente = []
    FTcorrente = []
    FCtensao = []
    Capacitores= []
    Indutores = []
    Transformadores = []
    #análise simples 
    for resistor in R:
        resistor = Resistor(resistor)
        Resistores.append(resistor)
    for Fonte in FCT:
        Fonte = FCTc(Fonte)
        FCtensao.append(Fonte)
    for capacitor in C:
        capacitor = Capacitor(capacitor)
        Capacitores.append(capacitor)


    # análise modificada
    for indutor in L:
        indutor = Indutor(indutor)
        Indutores.append(indutor)
    for transformador in K:
        transformador = Transformador(transformador)
        Transformadores.append(transformador)
    for Fonte in FCC: 
        Fonte = FCCc(Fonte)
        FCcorrente.append(Fonte)
    for Fonte in FTT: 
        Fonte = FTTc(Fonte)
        FTtensao.append(Fonte)
    for Fonte in FTC: 
        Fonte = FTCc(Fonte)
        FTcorrente.append(Fonte)
    for fonte in FTI: 
        if fonte.split(' ')[3] == 'DC':    
            fonte = FTIDC(fonte,tipo)
            FTindependente.append(fonte)
        else:
            fonte = FTIAC(fonte,tipo)
            FTindependente.append(fonte)
    for fonte in FCI: 
        if fonte.split(' ')[3] == 'DC':    
            fonte = FCIDC(fonte,tipo)
            FCindependente.append(fonte)
        else:
            fonte = FCIAC(fonte,tipo)
            FCindependente.append(fonte)


#Parte 4:Vamos criar as matrizes G e I e definir a faixa de frequencias:
    if tipo =='DC':
        omegas = [0]
        I = np.zeros([Node_numbers,1],dtype='complex_')
        MG = np.zeros([Node_numbers,Node_numbers],dtype='complex_')
#Parte 5: Adicionar as estampas nas matrizes
        for i in range(len(omegas)):
            for resistor in Resistores:
                MG = resistor.adicionar_estampa(MG)
            for Fonte in FCindependente:
                I = Fonte.adicionar_estampa(I)
            for Fonte in FTindependente:
                MG = Fonte.adicionar_estampa(MG) 
                I = Fonte.adicionar_estampaI(I)
            for Fonte in FCcorrente:
                MG = Fonte.adicionar_estampa(MG)    
            for Fonte in FCtensao:
                MG = Fonte.adicionar_estampa(MG)
            for Fonte in FTcorrente:
                MG = Fonte.adicionar_estampa(MG)  
            for Fonte in FTtensao:
                MG = Fonte.adicionar_estampa(MG)      
            for C in Capacitores:
                MG = C.adicionar_estampa(MG,omegas[i])
            for L in Indutores:
                MG = L.adicionar_estampa(MG,omegas[i])
            for K in Transformadores:
                MG = K.adicionar_estampa(MG,omegas[i])
            G = MG[1:,1:]
            I = I[1:,:]
            e = np.linalg.solve(G,I)
            ereturn = []
            for no in ndesejados:
                ereturn.append(e[no-1])
            return np.real(ereturn)
    else:
#definindo as frequencias e quantidade de fases e módulos que teremos
        freq = np.logspace(np.log10(parametros[0]),np.log10(parametros[1]),parametros[2])
        omegas = freq*2*np.pi
        modulos = np.zeros([len(ndesejados),freq.shape[0]])
        fases = np.zeros([len(ndesejados),freq.shape[0]],dtype='complex_')

#Parte 5: Adicionar as estampas nas matrizes
#no caso da AC eu vou repitir o que foi feito na analise DC para cada valor de omega

        for i in range(len(omegas)):
            print(omegas[i])
            MG = np.zeros([Node_numbers,Node_numbers],dtype='complex_')
            I = np.zeros([Node_numbers,1],dtype='complex_')
            for resistor in Resistores:
                MG = resistor.adicionar_estampa(MG)
            for Fonte in FCindependente:
                I = Fonte.adicionar_estampa(I)
            for Fonte in FTindependente:
                MG = Fonte.adicionar_estampa(MG) 
                I = Fonte.adicionar_estampaI(I)
            for Fonte in FCcorrente:
                MG = Fonte.adicionar_estampa(MG)    
            for Fonte in FCtensao:
                MG = Fonte.adicionar_estampa(MG)
            for Fonte in FTcorrente:
                MG = Fonte.adicionar_estampa(MG)  
            for Fonte in FTtensao:
                MG = Fonte.adicionar_estampa(MG)      
            for C in Capacitores:
                MG = C.adicionar_estampa(MG,omegas[i])
            for L in Indutores:
                MG = L.adicionar_estampa(MG,omegas[i])
            for K in Transformadores:
                MG = K.adicionar_estampa(MG,omegas[i])
            MG = MG[1:,1:]
            I = I[1:,:]
            E = np.linalg.solve(MG,I)
            for no in range(len(ndesejados)):
                modulos[no,i] = 20*np.log10(np.abs(E[ndesejados[no]-1][0]))
                fases[no,i] = np.degrees(np.angle(E[ndesejados[no]-1][0]))
        return freq, np.real(modulos), np.real(fases)

#Testes
"""print('teste 1:')
print(main('netlistDC1.txt', 'DC', [2], []),'\n\n')

print('teste 2:')

print(main('netlistDC2.txt', 'DC', [2,3,5,7,9,10], []),'\n\n')
print('teste 3:')

print(main('netlistDC3.txt', 'DC', [1,2,3,4,5,6,7], []))
print('teste 4:')

print(main('netlistDC4.txt', 'DC', [2], []))
print('teste 5:','\n')
print(main('netlistDC5.txt', 'DC', [2], []),'\n')
print('teste 6:','\n')
print(main('netlistDC6.txt', 'DC', [3,4,5], []),'\n')"""
"""freqs,modulos,fases = main('netlistAC10.txt','AC',[4,5], [0.01, 500, 1000])

for no in range(len(modulos)):
    pyplot.plot(freqs,fases[no])
pyplot.title('Fase')
pyplot.xscale("log")
pyplot.show()
for no in range(len(modulos)):
    pyplot.plot(freqs,modulos[no])
pyplot.title('Modulo')
pyplot.xscale("log")
pyplot.show()    
"""
"""
freqs,modulos,fases = main('netlistAC5.txt','AC',[3], [0.01, 1000, 1000])
for no in range(len(modulos)):
    pyplot.plot(freqs,fases[no])
    pyplot.title('Fase')
    pyplot.xscale("log")
    pyplot.show()
    pyplot.plot(freqs,modulos[no])
    pyplot.title('Módulo')
    pyplot.xscale("log")
    pyplot.show()
freqs,modulos,fases = main('netlistAC6.txt','AC',[2,5], [0.01, 2e3, 1000])

for no in range(len(modulos)):
    pyplot.plot(freqs,fases[no])
    pyplot.title('Fase')
    pyplot.xscale("log")
    pyplot.show()
    pyplot.plot(freqs,modulos[no])
    pyplot.title('Módulo')
    pyplot.xscale("log")
    pyplot.show()
freqs,modulos,fases = main('netlistAC7.txt','AC',[2,7], [0.01, 100, 1000])

for no in range(len(modulos)):
    pyplot.plot(freqs,fases[no])
    pyplot.title('Fase')
    pyplot.xscale("log")
    pyplot.show()
    pyplot.plot(freqs,modulos[no])
    pyplot.title('Módulo')
    pyplot.xscale("log")
    pyplot.show()
"""
# freqs,modulos,fases = main('./Trabalho2NodalModificadaAC/netlistAC8.txt','AC',[4], [100, 100e3, 100])
#
# for no in range(len(modulos)):
#     pyplot.plot(freqs,fases[no])
#     pyplot.title('Fase')
#     pyplot.xscale("log")
#     pyplot.show()
#     pyplot.plot(freqs,modulos[no])
#     pyplot.title('Módulo')
#     pyplot.xscale("log")
#     pyplot.show()

#main('./netlistAC2.txt','AC',[1], [0.01, 200, 100])

# main('./netlistAC3.txt','AC',[2], [0.01, 100, 100])
#
# main('./netlistAC4.txt','AC',[2,3], [0.01, 500, 1000])
#
# main('./netlistAC5.txt','AC',[3], [0.01, 1000, 1000])
#
# main('./netlistAC6.txt','AC',[2,5], [0.01, 2e3, 1000])
#
# main('./netlistAC7.txt','AC',[2,7], [0.01, 100, 1000])
#
# main('./netlistAC8.txt','AC',[4], [100, 100e3, 100])
#
# main('./netlistAC9.txt','AC',[2,3,4,5,6], [0.01, 100, 1000])
#
# main('./netlistAC10.txt','AC',[4,5], [0.01, 500, 1000])"""