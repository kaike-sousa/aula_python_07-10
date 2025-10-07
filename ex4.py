import json
from pprint import pprint

def pega_dados():
    with open('ano2018.json') as f:
        dados = json.load(f)
    return dados
dados2018 = pega_dados()

'''
Dadas as ids de dois times, id1 e id2, quais foram os dias em que esses times
jogaram um contra o outro? Retorne uma lista com essas datas
'''

def confrontos(dados, id1, id2):
    jogos = dados['fases']['2700']['jogos']['id']
    datas = []
    for id_jogo, info in jogos.items():
        time1 = info['time1']
        time2 = info['time2']
        if (time1 == id1 and time2 == id2) or (time1 == id2 and time2 == id1):
            datas.append(info['data'])

    return datas


import unittest

class TestStringMethods(unittest.TestCase):
    
    
    def test_001_confrontos(self):
        dados = pega_dados()
        self.assertIn('2018-06-13',confrontos(dados,'1','17'))
        self.assertIn('2018-10-27',confrontos(dados,'1','17'))
        self.assertNotIn('2018-10-26',confrontos(dados,'1','17'))
        self.assertIn('2018-08-12',confrontos(dados,'695','6'))
        self.assertIn('2018-11-25',confrontos(dados,'695','6'))
        self.assertNotIn('2018-10-26',confrontos(dados,'695','6'))
        self.assertNotIn('2018-10-27',confrontos(dados,'695','6'))
        
    # as proximas funcoes nao sao testes
    def setUp(self):
        global dados2018
        del dados2018
        return super().setUp()

    def tearDown(self):
        global dados2018
        dados2018 = pega_dados()
        return super().tearDown()

def runTests():
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestStringMethods)
        unittest.TextTestRunner(verbosity=2,failfast=True).run(suite)

def pega_dados():
    with open('ano2018.json') as f:
        dados = json.load(f)
    return dados

dados2018 = pega_dados()

if __name__ == '__main__':
    runTests()