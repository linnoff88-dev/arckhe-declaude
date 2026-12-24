#!/usr/bin/env python3
"""declaude: troque de IA sem parar o seu trabalho. Só biblioteca padrão (Python 3.9+).

  python3 declaude.py niveis                     os 7 níveis
  python3 declaude.py nota                       7 perguntas: onde você está preso e o próximo passo
  python3 declaude.py missao --simulado          a missão dos 7 níveis sem conta nenhuma (respostas prontas)
  python3 declaude.py missao                     a mesma missão com as suas IAs (motores.json)
  python3 declaude.py missao --derrubar claude   finge que uma IA caiu e mostra a outra assumindo
Todos aceitam --lang en | es.
"""
import argparse
import copy
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TAREFA_PADRAO = {"pt": "loja", "en": "shop", "es": "tienda"}
SIM = {"s", "sim", "y", "yes", "si", "sí"}
NAO = {"n", "nao", "não", "no"}

T = {
    "sn": {"pt": "[s/n] ", "en": "[y/n] ", "es": "[s/n] "},
    "nota_titulo": {"pt": "Responda s só se você já fez isso de verdade.", "en": "Answer y only if you have really done it.", "es": "Responde s solo si ya lo hiciste de verdad."},
    "nota_nivel": {"pt": "Seu nível em sequência: {n} de 7", "en": "Your level in sequence: {n} of 7", "es": "Tu nivel en secuencia: {n} de 7"},
    "nota_soltos": {"pt": "Você também já faz, fora da ordem: {x}", "en": "You also already do, out of order: {x}", "es": "También ya haces, fuera de orden: {x}"},
    "nota_preso": {"pt": "Onde você está preso agora: {x}", "en": "Where you are locked in now: {x}", "es": "Dónde estás atado ahora: {x}"},
    "nota_passo": {"pt": "Próximo passo: {x}", "en": "Next step: {x}", "es": "Próximo paso: {x}"},
    "nota_kits": {"pt": "Kits grátis que ajudam:", "en": "Free kits that help:", "es": "Kits gratis que ayudan:"},
    "nota_fim": {"pt": "Os 7 níveis marcados. Refaça a missão todo mês: conta, preço e regra mudam.", "en": "All 7 levels checked. Repeat the mission every month: accounts, prices and rules change.", "es": "Los 7 niveles marcados. Repite la misión cada mes: cuentas, precios y reglas cambian."},
    "nota_erro": {"pt": "use 7 letras, s ou n (ex.: ssnnnnn)", "en": "use 7 letters, y or n (e.g. yynnnnn)", "es": "usa 7 letras, s o n (ej.: ssnnnnn)"},
    "simulado": {"pt": "SIMULADO: respostas prontas, nenhuma IA foi chamada. Serve para ver o caminho.", "en": "SIMULATED: canned answers, no AI was called. It shows you the path.", "es": "SIMULADO: respuestas preparadas, no se llamó a ninguna IA. Sirve para ver el camino."},
    "motores": {"pt": "Motores: {x}", "en": "Engines: {x}", "es": "Motores: {x}"},
    "falta": {"pt": "{m}: programa não encontrado neste computador", "en": "{m}: program not found on this computer", "es": "{m}: programa no encontrado en esta computadora"},
    "um_so": {"pt": "Só há {n} motor disponível. Os níveis 3, 5 e 6 pedem dois, de empresas diferentes. Para ver o caminho sem isso: --simulado", "en": "Only {n} engine available. Levels 3, 5 and 6 need two, from different companies. To see the path without them: --simulado", "es": "Solo hay {n} motor disponible. Los niveles 3, 5 y 6 piden dos, de empresas diferentes. Para ver el camino sin eso: --simulado"},
    "certo": {"pt": "certo", "en": "right", "es": "correcto"},
    "errado": {"pt": "errado", "en": "wrong", "es": "incorrecto"},
    "caiu": {"pt": "fora do ar (simulado por você)", "en": "down (simulated by you)", "es": "caído (simulado por ti)"},
    "n1": {"pt": "pedido, dados e respostas estão em arquivos seus: {x}", "en": "request, data and answers are in files of yours: {x}", "es": "el pedido, los datos y las respuestas están en archivos tuyos: {x}"},
    "n2": {"pt": "o mesmo comando chamou {n} motores; nada mudou para você", "en": "the same command called {n} engines; nothing changed for you", "es": "el mismo comando llamó a {n} motores; nada cambió para ti"},
    "n2_nao": {"pt": "só um motor respondeu; não deu para provar a troca", "en": "only one engine answered; the swap could not be proven", "es": "solo respondió un motor; no se pudo probar el cambio"},
    "n3": {"pt": "{a} de {b} motores acertaram a mesma tarefa", "en": "{a} of {b} engines got the same task right", "es": "{a} de {b} motores acertaron la misma tarea"},
    "n4": {"pt": "todos leram a mesma instrução, no seu arquivo pedido.md", "en": "all of them read the same instructions, in your pedido.md file", "es": "todos leyeron la misma instrucción, en tu archivo pedido.md"},
    "n5": {"pt": "{a} parou; {b} assumiu e entregou certo", "en": "{a} stopped; {b} took over and delivered correctly", "es": "{a} se detuvo; {b} tomó el relevo y entregó bien"},
    "n5_nao": {"pt": "nenhum outro motor entregou certo depois da queda", "en": "no other engine delivered correctly after the outage", "es": "ningún otro motor entregó bien después de la caída"},
    "n6": {"pt": "{r} conferiu o trabalho de {a}: aprovou o certo e pegou o erro plantado", "en": "{r} checked {a}'s work: approved the right one and caught the planted error", "es": "{r} revisó el trabajo de {a}: aprobó el correcto y detectó el error plantado"},
    "n6_nao": {"pt": "{r} não serviu de conferente (certo aprovado: {x}; erro pego: {y})", "en": "{r} failed as a checker (right one approved: {x}; error caught: {y})", "es": "{r} no sirvió como revisor (correcto aprobado: {x}; error detectado: {y})"},
    "n6_falta": {"pt": "falta um segundo motor para conferir o primeiro", "en": "a second engine is missing to check the first one", "es": "falta un segundo motor para revisar al primero"},
    "n7_sim": {"pt": "{m} propôs o conserto, o programa testou e você aprovou", "en": "{m} proposed the fix, the program tested it and you approved", "es": "{m} propuso la corrección, el programa la probó y tú aprobaste"},
    "n7_espera": {"pt": "conserto testado e guardado em proposta.json; nada foi aplicado sem o seu sim", "en": "fix tested and saved in proposta.json; nothing was applied without your yes", "es": "corrección probada y guardada en proposta.json; nada se aplicó sin tu sí"},
    "n7_nao": {"pt": "o conserto proposto não passou no teste; nada foi aplicado", "en": "the proposed fix failed the test; nothing was applied", "es": "la corrección propuesta no pasó la prueba; nada se aplicó"},
    "aplicar": {"pt": "O conserto passou no teste. Aplicar em resultado-final.json? ", "en": "The fix passed the test. Apply it to resultado-final.json? ", "es": "La corrección pasó la prueba. ¿Aplicarla en resultado-final.json? "},
    "placar": {"pt": "Provado nesta missão: {n} de 7", "en": "Proven in this mission: {n} of 7", "es": "Probado en esta misión: {n} de 7"},
    "placar_sim": {"pt": "Caminho simulado: {n} de 7 níveis percorridos, nenhum provado", "en": "Simulated path: {n} of 7 levels walked through, none proven", "es": "Camino simulado: {n} de 7 niveles recorridos, ninguno probado"},
    "limite": {"pt": "Isto prova uma tarefa pequena, não a sua operação inteira. Para provar a sua, crie uma pasta em tarefas/.", "en": "This proves one small task, not your whole operation. To prove yours, create a folder in tarefas/.", "es": "Esto prueba una tarea pequeña, no toda tu operación. Para probar la tuya, crea una carpeta en tarefas/."},
    "existe": {"pt": "a pasta {x} já existe; escolha outra com --saida", "en": "folder {x} already exists; choose another one with --saida", "es": "la carpeta {x} ya existe; elige otra con --saida"},
    "sem_certo": {"pt": "nenhum motor acertou a tarefa; não há trabalho certo para conferir", "en": "no engine got the task right; there is no correct work to check", "es": "ningún motor acertó la tarea; no hay trabajo correcto para revisar"},
}

REVISAR = {
    "pt": "Você confere o trabalho de outra IA. Compare a RESPOSTA com as REGRAS e os DADOS, refazendo cada conta. Não conserte nada. Responda só APROVADO se tudo estiver certo, ou REPROVADO: e o erro em uma frase.",
    "en": "You are checking another AI's work. Compare the ANSWER with the RULES and the DATA, redoing every sum. Do not fix anything. Reply only APROVADO if everything is right, or REPROVADO: and the error in one sentence.",
    "es": "Revisas el trabajo de otra IA. Compara la RESPUESTA con las REGLAS y los DATOS, rehaciendo cada cuenta. No corrijas nada. Responde solo APROVADO si todo está bien, o REPROVADO: y el error en una frase.",
}
CONSERTAR = {
    "pt": "A RESPOSTA abaixo foi reprovada na conferência. Refaça seguindo as REGRAS e os DADOS e devolva só o JSON corrigido.",
    "en": "The ANSWER below failed the check. Redo it following the RULES and the DATA and return only the corrected JSON.",
    "es": "La RESPUESTA de abajo fue reprobada en la revisión. Rehazla siguiendo las REGLAS y los DATOS y devuelve solo el JSON corregido.",
}


def t(chave, lang, **kw):
    return T[chave][lang].format(**kw)


def carregar_niveis():
    return json.loads((RAIZ / "niveis.json").read_text(encoding="utf-8"))


def carregar_motores(caminho):
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    return {k: v for k, v in dados.items() if isinstance(v, dict) and v.get("ativo")}


# ---------- nota ----------

def ler_respostas(texto, lang):
    limpo = texto.strip().lower()
    if len(limpo) != 7 or any(c not in "syn" for c in limpo):
        raise ValueError(t("nota_erro", lang))
    return [c in "sy" for c in limpo]


def avaliar(respostas):
    """Nível = última resposta sim em sequência; os outros sim ficam como soltos."""
    nivel = 0
    for r in respostas:
        if not r:
            break
        nivel += 1
    soltos = [i for i, r in enumerate(respostas) if r and i >= nivel]
    return nivel, soltos


def perguntar(texto, lang):
    while True:
        try:
            r = input(texto + " " + t("sn", lang)).strip().lower()
        except EOFError:
            return False
        if r in SIM:
            return True
        if r in NAO:
            return False


def cmd_nota(a):
    niveis = carregar_niveis()
    if a.respostas:
        try:
            respostas = ler_respostas(a.respostas, a.lang)
        except ValueError as e:
            print(e, file=sys.stderr)
            return 2
    else:
        print(t("nota_titulo", a.lang) + "\n")
        respostas = [perguntar("%s %s. %s" % (n["id"], n["nome"][a.lang], n["pergunta"][a.lang]), a.lang) for n in niveis]
        print()
    nivel, soltos = avaliar(respostas)
    for n, r in zip(niveis, respostas):
        print("  %s %s  %s" % ("[x]" if r else "[ ]", n["id"], n["nome"][a.lang]))
    print("\n" + t("nota_nivel", a.lang, n=nivel))
    if soltos:
        print(t("nota_soltos", a.lang, x=", ".join(niveis[i]["id"] for i in soltos)))
    if nivel == 7:
        print(t("nota_fim", a.lang))
        return 0
    alvo = niveis[nivel]
    print(t("nota_preso", a.lang, x="%s, %s" % (alvo["id"], alvo["nome"][a.lang])))
    print(t("nota_passo", a.lang, x=alvo["passo"][a.lang]))
    print(t("nota_kits", a.lang))
    sufixo = "" if a.lang == "pt" else a.lang + "/"
    for k in alvo["kits"]:
        print("  https://linnoff88-dev.github.io/arckhe-declaude/%s/guia/%s" % (k, sufixo))
    return 0


def cmd_niveis(a):
    for n in carregar_niveis():
        print("%s  %s\n    %s" % (n["id"], n["nome"][a.lang], n["pergunta"][a.lang]))
    return 0


# ---------- missao ----------

def extrair_json(texto):
    """Pega o primeiro objeto JSON da resposta, mesmo com cerca de código ou texto em volta."""
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", texto or ""):
        try:
            obj, _ = dec.raw_decode(texto[m.start():])
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    return None


def chamar(motor, pedido, limite):
    """Uma porta só para qualquer IA: texto entra pela entrada padrão, texto sai pela saída."""
    env = {k: v for k, v in os.environ.items() if k not in motor.get("remover_env", [])}
    inicio = time.time()
    with tempfile.TemporaryDirectory() as pasta:  # pasta vazia: o motor não enxerga os seus arquivos
        try:
            p = subprocess.run(motor["comando"], input=pedido, text=True, encoding="utf-8", errors="replace",
                               capture_output=True, timeout=limite, env=env, cwd=pasta)
            saida, erro = p.stdout, "" if p.returncode == 0 else "saiu com código %s" % p.returncode
        except subprocess.TimeoutExpired:
            saida, erro = "", "passou de %s s" % limite
        except OSError as e:
            saida, erro = "", type(e).__name__
    return saida, erro, round(time.time() - inicio, 1)


def estragar(certo):
    """Planta um erro: soma 10 no último número do resultado certo."""
    ruim = copy.deepcopy(certo)

    def achar(no):
        ultimo = None
        pares = no.items() if isinstance(no, dict) else enumerate(no) if isinstance(no, list) else ()
        for k, v in pares:
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                ultimo = (no, k)
            else:
                ultimo = achar(v) or ultimo
        return ultimo

    alvo = achar(ruim)
    if alvo is None:
        raise ValueError("o gabarito precisa ter pelo menos um número")
    alvo[0][alvo[1]] += 10
    return ruim


class Simulador:
    """Respostas prontas, para ver o caminho sem conta nenhuma."""

    def __init__(self, gabarito):
        self.certo = json.dumps(gabarito, ensure_ascii=False)

    def __call__(self, nome, etapa, pedido):
        if etapa == "revisar-certo":
            return "APROVADO", "", 0.0
        if etapa == "revisar-erro":
            return "REPROVADO: a soma não fecha.", "", 0.0
        return self.certo, "", 0.0


def missao(pasta, tarefa, motores, lang, derrubar=None, simulado=False, limite=180, aprovar=None):
    """Roda uma tarefa pelos 7 níveis. Devolve {N1..N7: (provado, frase)} e grava tudo em arquivos."""
    pasta.mkdir(parents=True)
    for f in ("pedido.md", "entrada.txt", "gabarito.json"):
        shutil.copy2(tarefa / f, pasta / f)
    regras = (pasta / "pedido.md").read_text(encoding="utf-8")
    dados = (pasta / "entrada.txt").read_text(encoding="utf-8")
    gabarito = json.loads((pasta / "gabarito.json").read_text(encoding="utf-8"))
    sim = Simulador(gabarito) if simulado else None
    registro = []

    def pedir(nome, etapa, texto):
        saida, erro, seg = sim(nome, etapa, texto) if sim else chamar(motores[nome], texto, limite)
        registro.append({"etapa": etapa, "motor": nome, "segundos": seg, "erro": erro, "simulado": simulado})
        with open(pasta / "registro.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(registro[-1], ensure_ascii=False) + "\n")
        (pasta / ("%s-%s.txt" % (etapa, nome))).write_text(saida, encoding="utf-8")
        return saida, erro

    base = "%s\n\n--- DADOS ---\n%s" % (regras, dados)
    com_resposta = "%s\n\n--- REGRAS ---\n%s\n\n--- DADOS ---\n%s\n\n--- RESPOSTA ---\n%s"
    res = {}

    # N3: a mesma tarefa em todos os motores ligados, com o mesmo conferidor
    respostas = {}
    for nome in motores:
        saida, erro = pedir(nome, "tarefa", base)
        obj = extrair_json(saida)
        respostas[nome] = {"obj": obj, "certo": not erro and obj == gabarito, "respondeu": not erro and bool(saida.strip())}
        print("  %-14s %s" % (nome, t("certo" if respostas[nome]["certo"] else "errado", lang) + (" (%s)" % erro if erro else "")))
    certos = [n for n in motores if respostas[n]["certo"]]
    responderam = [n for n in motores if respostas[n]["respondeu"]]

    res["N1"] = (all((pasta / f).exists() for f in ("pedido.md", "entrada.txt", "registro.jsonl")), t("n1", lang, x=pasta))
    res["N2"] = (len(responderam) >= 2, t("n2", lang, n=len(responderam)) if len(responderam) >= 2 else t("n2_nao", lang))
    res["N3"] = (len(certos) >= 2, t("n3", lang, a=len(certos), b=len(motores)))
    res["N4"] = (len(certos) >= 2, t("n4", lang) if len(certos) >= 2 else t("n3", lang, a=len(certos), b=len(motores)))

    # N5: a primeira IA da fila cai e a próxima refaz o pedido a partir dos arquivos
    caiu = derrubar or next(iter(motores))
    print("  %-14s %s" % (caiu, t("caiu", lang)))
    assumiu = None
    for nome in motores:
        if nome == caiu:
            registro.append({"etapa": "fila", "motor": nome, "erro": "derrubado de propósito"})
            continue
        saida, erro = pedir(nome, "fila", base)
        if not erro and extrair_json(saida) == gabarito:
            assumiu = nome
            break
    res["N5"] = (bool(assumiu), t("n5", lang, a=caiu, b=assumiu) if assumiu else t("n5_nao", lang))

    # N6: outra IA confere; o erro plantado mostra se o conferente está acordado
    errado = estragar(gabarito)
    if not certos:
        res["N6"] = (False, t("sem_certo", lang))
    elif len(motores) < 2:
        res["N6"] = (False, t("n6_falta", lang))
    else:
        autor = certos[0]
        revisor = next((n for n in certos if n != autor), None) or next(n for n in motores if n != autor)
        veredito = {}
        for etapa, obj in (("revisar-certo", respostas[autor]["obj"]), ("revisar-erro", errado)):
            saida, erro = pedir(revisor, etapa, com_resposta % (REVISAR[lang], regras, dados, json.dumps(obj, ensure_ascii=False)))
            primeira = "" if erro else saida.strip().lstrip("*# ").upper()
            veredito[etapa] = "aprovado" if primeira.startswith("APROVADO") else "reprovado" if primeira.startswith("REPROVADO") else "?"
        ok_certo, ok_erro = veredito["revisar-certo"] == "aprovado", veredito["revisar-erro"] == "reprovado"
        sim_nao = lambda b: {"pt": ("não", "sim"), "en": ("no", "yes"), "es": ("no", "sí")}[lang][b]
        res["N6"] = (ok_certo and ok_erro, t("n6", lang, r=revisor, a=autor) if ok_certo and ok_erro
                     else t("n6_nao", lang, r=revisor, x=sim_nao(ok_certo), y=sim_nao(ok_erro)))

    # N7: a IA propõe, o programa testa, a pessoa decide
    consertador = assumiu or (certos[0] if certos else next(iter(motores)))
    saida, erro = pedir(consertador, "consertar", com_resposta % (CONSERTAR[lang], regras, dados, json.dumps(errado, ensure_ascii=False)))
    proposta = extrair_json(saida)
    if erro or proposta != gabarito:
        res["N7"] = (False, t("n7_nao", lang))
    else:
        texto = json.dumps(proposta, ensure_ascii=False, indent=2)
        (pasta / "proposta.json").write_text(texto, encoding="utf-8")
        if aprovar and aprovar():
            (pasta / "resultado-final.json").write_text(texto, encoding="utf-8")
            res["N7"] = (True, t("n7_sim", lang, m=consertador))
        else:
            res["N7"] = (True, t("n7_espera", lang))

    (pasta / "relatorio.json").write_text(json.dumps(
        {"data": datetime.datetime.now().isoformat(timespec="seconds"), "simulado": simulado, "tarefa": tarefa.name,
         "motores": list(motores), "derrubado": caiu,
         "niveis": {k: {"percorrido": v[0], "provado": v[0] and not simulado, "frase": v[1]} for k, v in sorted(res.items())}, "chamadas": registro},
        ensure_ascii=False, indent=2), encoding="utf-8")
    return dict(sorted(res.items()))


def cmd_missao(a):
    tarefa = RAIZ / "tarefas" / (a.tarefa or TAREFA_PADRAO[a.lang])
    if not (tarefa / "gabarito.json").exists():
        print("tarefas/%s: pedido.md, entrada.txt, gabarito.json?" % tarefa.name, file=sys.stderr)
        return 2
    motores = carregar_motores(a.motores)
    if a.simulado:
        print(t("simulado", a.lang))
    else:
        for m in [m for m in motores if not shutil.which(motores[m]["comando"][0])]:
            print(t("falta", a.lang, m=m))
            del motores[m]
    if a.derrubar and a.derrubar not in motores:
        print(t("falta", a.lang, m=a.derrubar), file=sys.stderr)
        return 2
    if len(motores) < 2:
        print(t("um_so", a.lang, n=len(motores)), file=sys.stderr)
        return 2
    pasta = Path(a.saida or "minha-ia/" + datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")).expanduser()
    if pasta.exists():
        print(t("existe", a.lang, x=pasta), file=sys.stderr)
        return 2
    print(t("motores", a.lang, x=", ".join(motores)) + "\n")
    pode = sys.stdin.isatty()
    res = missao(pasta, tarefa, motores, a.lang, a.derrubar, a.simulado, a.limite,
                 (lambda: perguntar(t("aplicar", a.lang), a.lang)) if pode else None)
    print()
    nomes = {n["id"]: n["nome"][a.lang] for n in carregar_niveis()}
    for k, (ok, frase) in res.items():
        print("%s %s  %s: %s" % ("[x]" if ok else "[ ]", k, nomes[k], frase))
    total = sum(ok for ok, _ in res.values())
    print("\n" + t("placar_sim" if a.simulado else "placar", a.lang, n=total))
    print(t("simulado" if a.simulado else "limite", a.lang))
    return 0 if total == 7 else 1


def main(argv=None):
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--lang", choices=["pt", "en", "es"], default="pt")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("niveis", parents=[comum]).set_defaults(f=cmd_niveis)
    n = sub.add_parser("nota", parents=[comum])
    n.add_argument("--respostas", help="7 letras, ex.: ssnnnnn")
    n.set_defaults(f=cmd_nota)
    m = sub.add_parser("missao", parents=[comum])
    m.add_argument("--simulado", action="store_true")
    m.add_argument("--derrubar", metavar="MOTOR")
    m.add_argument("--tarefa", help="pasta dentro de tarefas/")
    m.add_argument("--saida", help="pasta nova para os arquivos da missão")
    m.add_argument("--motores", default=str(RAIZ / "motores.json"))
    m.add_argument("--limite", type=int, default=180, help="segundos por chamada")
    m.set_defaults(f=cmd_missao)
    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
