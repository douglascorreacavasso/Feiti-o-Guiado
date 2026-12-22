"""Bancada do leitor nativo com JSON sintético e armazenamento em memória."""
import io,json
from unittest.mock import patch
from feitico_v2 import catalogo,grafo_feitico
from feitico_v2.revisao_catalogo_r09 import RevisaoCatalogo,ACT

def roda():
    g=grafo_feitico.abrir(":memory:")
    try:
        m=RevisaoCatalogo(g,opt_in=True)
        prefer={"manual":"fonte","ficha":"ano","indice":"referencia"}
        for i,p in enumerate(prefer):
            for j in range(6):assert m.observar(f"sint-{i}-{j}",p,prefer[p])
        assert not m.observar("sint-0-0","manual","fonte")
        base_count=g.con.execute("SELECT COUNT(*) FROM gep_episodios").fetchone()[0]
        rows=[]
        for i in range(18):
            c=list(prefer)[i%3]
            b={"tipo":"referencia_bibliografica","fonte":"" if i%4 else "Ficha inventada","ano":None if i%4!=1 else 2001,"referencia":"" if i%4!=2 else f"reserva-{i}"}
            # Família de fonte e textos inéditos na reserva; texto não bibliográfico é ignorado.
            arr=[{"tipo":"outro","texto":"sentinela sem avaliação"},b]
            raw=json.dumps(arr)
            files={"/sint/catalogo.json":raw}
            def fake_open(p,mode="r",encoding=None):
                if mode!="r":raise AssertionError("escrita não autorizada")
                return io.StringIO(files[p])
            with patch.object(catalogo.os.path,"exists",lambda p:p in files),patch.object(catalogo,"open",fake_open,create=True):
                v=m.diagnosticar("/sint/catalogo.json",c)["relatorios"][0]
                assert RevisaoCatalogo(g).diagnosticar("/sint/catalogo.json",c)["relatorios"][0]["absteve"]
            assert raw==files["/sint/catalogo.json"] and set(v["ordem"])==set(v["baseline"]) and v["baseline"]
            wanted=prefer[c] if prefer[c] in v["baseline"] else v["baseline"][0]
            rows.append({"contexto":c,"esperado":wanted,**v})
        assert g.con.execute("SELECT COUNT(*) FROM gep_episodios").fetchone()[0]==base_count==54
        print(json.dumps({"treino":18,"reserva":18,"episodios":base_count,"arestas":g.con.execute("SELECT COUNT(*) FROM gep_arestas").fetchone()[0],
            "baseline":sum(x["baseline"][0]==x["esperado"] for x in rows),
            "candidato":sum(x["ordem"][0]==x["esperado"] for x in rows),"regraInformada":18,
            "abstencoes":sum(x["absteve"] for x in rows),"rows":rows},indent=2,ensure_ascii=False))
    finally:g.fechar()
if __name__=="__main__":roda()
