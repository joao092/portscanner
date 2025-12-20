import dns.resolver
res = dns.resolver.Resolver()
arquivo = open("/home/kali/wordlist.txt", "r")
subdominios = arquivo.read().splitlines()

alvo = "site.com"

for subdominios in subdominios:

try:
    sub_alvo = subdominio + "." + alvo
    resultado = res.resolve(sub_alvo, "A")
    for ip in resultado:
                print(alvo, "->", ip)
except:
        pass