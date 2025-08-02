import multiprocessing 
import time

def minhaFunc():
    nome = multiprocessing.current_process().name
    print('Nome do processo inicial = ', nome)
    time.sleep(3)
    print('Nome do processo de saida = ', nome)
    
    
process_with_name = multiprocessing.Process(name = 'meu processo', target = minhaFunc)
process_with_default_name = multiprocessing.Process(target = minhaFunc)

process_with_name.start()
process_with_default_name.start()

process_with_name.join()
process_with_default_name.join()

def minhaFuncao():
    print('Inciando funcao')
    for i in range (0,10):
        print('-->', i)
        time.sleep(1)
    print('Função finalizada')
p = multiprocessing.Process(target = minhaFuncao)
print('Processo antes da execução:', p, p.is_alive())
p.start()
print('Processo em execução: ', p, p.is_alive())
p.terminate()
print('Processo terminado: ', p,p.is_alive())
p.join()
print('Processo finalizado', p, p.is_alive())
print("codigo de saida do processo: ", p.exitcode)


class meuProcesso(multiprocessing.Process):
    def run(self):
        print('chamado metodo run em ', self.name)
        
for i in range(10):
    processo = meuProcesso()
    processo.start()
    processo.join()