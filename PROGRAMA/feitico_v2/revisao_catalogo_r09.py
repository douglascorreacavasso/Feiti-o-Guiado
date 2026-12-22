"""Organização opt-in de referências. Não abre, interpreta ou gera conteúdo guiado."""
import re
import unicodedata
from . import catalogo

CTX=("manual","ficha","indice")
ACT=("fonte","ano","referencia")
O="simulacao_propria"
def token(s):
    return unicodedata.normalize("NFKC",s.strip()).casefold()
class RevisaoCatalogo:
    def __init__(self,grafo,opt_in=False):
        self.g=grafo
        self.opt_in=opt_in is True
        self.vistos=set()
    def observar(self,id_sintetico,contexto,alvo):
        if not self.opt_in:return False
        if contexto not in CTX or alvo not in ACT or not re.fullmatch(r"sint-[0-9-]{1,20}",id_sintetico):
            raise ValueError("Episódio sintético inválido")
        if id_sintetico in self.vistos or len(self.vistos)>=120:return False
        # O GEP guarda o resultado de cada alternativa com proveniência sintética.
        # Textos bibliográficos e títulos não são inscritos no grafo.
        for a in ACT:
            n=self.g.no("bib_r09_"+contexto,"contexto bibliográfico: "+contexto,camada="bibliografia_r09",origem=O)
            p=self.g.no("bib_ac_r09_"+a,"revisar campo: "+a,camada="bibliografia_r09",origem=O)
            self.g.aresta(n,p,"coativacao",.5,origem=O)
            eid=self.g.episodio(entrada="bib-r09 "+id_sintetico+" "+contexto+" "+a,nos=[n,p],origem=O)
            self.g.feedback(eid, float(a==alvo),origem=O)
        self.vistos.add(id_sintetico)
        return True
    def diagnosticar(self,caminho,contexto):
        linhas=catalogo.ler(caminho)
        validos=[x for x in linhas if isinstance(x,dict) and x.get("tipo")=="referencia_bibliografica"]
        seen=set()
        out=[]
        for x in validos:
            rid=x.get("referencia")
            key=token(rid) if isinstance(rid,str) and rid.strip() else None
            sinais=[]
            if not isinstance(x.get("fonte"),str) or not x["fonte"].strip():sinais.append("fonte")
            ano=x.get("ano")
            if type(ano) is not int or not 1<=ano<=2100:sinais.append("ano")
            if key is None or key in seen:sinais.append("referencia")
            if key is not None:seen.add(key)
            out.append(sinais)
        return {"linhas":len(linhas),"bibliograficas":len(validos),"relatorios":[self._priorizar(xs,contexto) for xs in out]}
    def _priorizar(self,xs,ctx):
        base=[a for a in ACT if a in xs]
        if not self.opt_in or ctx not in CTX or len(base)<2:return {"ordem":base,"baseline":base,"absteve":True}
        scores={}
        for a in base:
            e=self.g.con.execute("SELECT sucessos,falhas FROM gep_arestas WHERE de=? AND para=?",("feitico:bib_r09_"+ctx,"feitico:bib_ac_r09_"+a)).fetchone()
            if not e or sum(e)<4:return {"ordem":base,"baseline":base,"absteve":True}
            scores[a]=(e[0]+1)/(sum(e)+2)
        ordem=sorted(base,key=lambda a:-scores[a])
        adota=ordem!=base and scores[ordem[0]]-scores[ordem[1]]>=.25
        return {"ordem":ordem if adota else base,"baseline":base,"absteve":not adota}
