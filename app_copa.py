import streamlit as st
import pandas as pd
import numpy as np
import math
import json
import os

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Central Copa 2026 Pro", layout="wide")

# --- CONFIGURAÇÃO DE CAMINHOS SEGUROS ---
PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_BANCO_DADOS = os.path.join(PASTA_PROJETO, "dados_copa_2026.json")

codigos_paises = {
    "Mexico": "mx", "Africa do Sul": "za", "Coreia do Sul": "kr", "Republica Tcheca": "cz",
    "Canada": "ca", "Bosnia": "ba", "Catar": "qa", "Suica": "ch",
    "Brasil": "br", "Marrocos": "ma", "Haiti": "ht", "Escocia": "gb-sct",
    "Estados Unidos": "us", "Paraguai": "py", "Australia": "au", "Turquia": "tr",
    "Alemanha": "de", "Curacao": "cw", "Costa do Marfim": "ci", "Equador": "ec",
    "Holanda": "nl", "Japao": "jp", "Suecia": "se", "Tunisia": "tn",
    "Belgica": "be", "Egito": "eg", "Iran": "ir", "Nova Zelandia": "nz",
    "Espanha": "es", "Cabo Verde": "cv", "Arabia Saudita": "sa", "Uruguai": "uy",
    "Franca": "fr", "Senegal": "sn", "Iraque": "iq", "Noruega": "no",
    "Argentina": "ar", "Algeria": "dz", "Austria": "at", "Jordania": "jo",
    "Portugal": "pt", "RD Congo": "cd", "Uzbequistao": "uz", "Colombia": "co",
    "Inglaterra": "gb-eng", "Croacia": "hr", "Gana": "gh", "Panama": "pa"
}

def mostrar_time_com_bandeira(time):
    st.markdown(f"⚽ **{time}**")

# --- FUNÇÕES DE SALVAMENTO E CARREGAMENTO ---
def carregar_dados_salvos():
    dados_padrao = {
        "dados_times": {k: 1600 for k in codigos_paises.keys()},
        "historico_placar_real": {}
    }
    original_elos = {
        "Mexico": 1820, "Africa do Sul": 1650, "Coreia do Sul": 1780, "Republica Tcheca": 1775,
        "Canada": 1740, "Bosnia": 1680, "Catar": 1610, "Suica": 1845,
        "Brasil": 2010, "Marrocos": 1910, "Haiti": 1450, "Escocia": 1760,
        "Estados Unidos": 1835, "Paraguai": 1720, "Australia": 1730, "Turquia": 1810,
        "Alemanha": 1960, "Curacao": 1420, "Costa do Marfim": 1770, "Equador": 1840,
        "Holanda": 1970, "Japao": 1920, "Suecia": 1800, "Tunisia": 1670,
        "Belgica": 1950, "Egito": 1765, "Iran": 1755, "Nova Zelandia": 1580,
        "Espanha": 2040, "Cabo Verde": 1640, "Arabia Saudita": 1625, "Uruguai": 1935,
        "Franca": 2060, "Senegal": 1815, "Iraque": 1630, "Noruega": 1790,
        "Argentina": 2120, "Algeria": 1750, "Austria": 1825, "Jordania": 1600,
        "Portugal": 2005, "RD Congo": 1660, "Uzbequistao": 1645, "Colombia": 1940,
        "Inglaterra": 2030, "Croacia": 1900, "Gana": 1690, "Panama": 1665
    }
    dados_padrao["dados_times"].update(original_elos)
    
    if os.path.exists(ARQUIVO_BANCO_DADOS):
        try:
            with open(ARQUIVO_BANCO_DADOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return dados_padrao
    return dados_padrao

def salvar_dados_no_disco():
    dados_para_salvar = {
        "dados_times": dict(st.session_state.dados_times),
        "historico_placar_real": dict(st.session_state.historico_placar_real)
    }
    try:
        with open(ARQUIVO_BANCO_DADOS, "w", encoding="utf-8") as f:
            json.dump(dados_para_salvar, f, indent=4, ensure_ascii=False)
    except Exception as e:
        st.error(f"Erro ao gravar arquivo físico: {e}")

# Inicializa as variáveis de dados no State
if 'banco_dados' not in st.session_state:
    st.session_state.banco_dados = carregar_dados_salvos()
    st.session_state.dados_times = st.session_state.banco_dados["dados_times"]
    st.session_state.historico_placar_real = st.session_state.banco_dados["historico_placar_real"]

st.title("🏆 Central de Estatísticas e Controle - Copa 2026")

# --- GERAÇÃO DINÂMICA DO CALENDÁRIO ---
tabela_base = []
grupos_copa = {
    "Grupo A": ["Mexico", "Africa do Sul", "Coreia do Sul", "Republica Tcheca"],
    "Grupo B": ["Canada", "Bosnia", "Catar", "Suica"],
    "Grupo C": ["Brasil", "Marrocos", "Haiti", "Escocia"],
    "Grupo D": ["Estados Unidos", "Paraguai", "Australia", "Turquia"],
    "Grupo E": ["Alemanha", "Curacao", "Costa do Marfim", "Equador"],
    "Grupo F": ["Holanda", "Japao", "Suecia", "Tunisia"],
    "Grupo G": ["Belgica", "Egito", "Iran", "Nova Zelandia"],
    "Grupo H": ["Espanha", "Cabo Verde", "Arabia Saudita", "Uruguai"],
    "Grupo I": ["Franca", "Senegal", "Iraque", "Noruega"],
    "Grupo J": ["Argentina", "Algeria", "Austria", "Jordania"],
    "Grupo K": ["Portugal", "RD Congo", "Uzbequistao", "Colombia"],
    "Grupo L": ["Inglaterra", "Croacia", "Gana", "Panama"]
}

for grp, times in grupos_copa.items():
    offset = ord(grp[-1]) - ord('A')
    dia_r1, dia_r2, dia_r3 = 11 + (offset % 4), 16 + (offset % 4), 21 + (offset % 4)
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r1}/06/2026", "T1": times[0], "T2": times[1]})
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r1}/06/2026", "T1": times[2], "T2": times[3]})
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r2}/06/2026", "T1": times[0], "T2": times[2]})
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r2}/06/2026", "T1": times[1], "T2": times[3]})
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r3}/06/2026", "T1": times[3], "T2": times[0]})
    tabela_base.append({"Fase": "Fase de Grupos", "Chave": grp, "Data": f"{dia_r3}/06/2026", "T1": times[1], "T2": times[2]})

t1_condicional = "Ucrania" if "Ucrania" in st.session_state.dados_times else "Escocia"

fases_finais = [
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "28/06/2026", "T1": "Argentina", "T2": "Suica"},
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "28/06/2026", "T1": "Brasil", "T2": "Turquia"},
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "29/06/2026", "T1": "Franca", "T2": t1_condicional},
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "29/06/2026", "T1": "Alemanha", "T2": "Coreia do Sul"},
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "30/06/2026", "T1": "Espanha", "T2": "Australia"},
    {"Fase": "Mata-Mata", "Chave": "16-avos de Final", "Data": "30/06/2026", "T1": "Holanda", "T2": "Marrocos"},
    {"Fase": "Mata-Mata", "Chave": "Oitavas de Final", "Data": "04/07/2026", "T1": "Brasil", "T2": "Alemanha"},
    {"Fase": "Mata-Mata", "Chave": "Grande Final", "Data": "19/07/2026", "T1": "Brasil", "T2": "Argentina"}
]
tabela_base.extend(fases_finais)
df_calendario = pd.DataFrame(tabela_base)

def funcao_poisson(k, lam):
    return (lam**k * math.exp(-lam)) / math.factorial(k)

def calcular_ajuste_elo(g1, g2):
    if g1 > g2: return 25, -25
    elif g2 > g1: return -25, 25
    else: return 5, 5

aba_confrontos, aba_inserir, aba_ranking, aba_monte_carlo = st.tabs([
    "📅 Calendário por Grupos", "⚽ Inserir/Alterar Resultados", "📈 Ranking de Força Elo", "🎲 Simulação de Título"
])

# ==================== ABA 1 ====================
with aba_confrontos:
    st.header("Calendário Oficial e Probabilidades")
    filtro_fase = st.radio("Selecione o momento do campeonato:", ["Fase de Grupos", "Mata-Mata"])
    df_fase = df_calendario[df_calendario["Fase"] == filtro_fase]
    lista_chaves = sorted(df_fase["Chave"].unique())
    selecao_chave = st.selectbox("Escolha qual Grupo ou Fase quer visualizar:", lista_chaves)
    jogos_filtrados = df_fase[df_fase["Chave"] == selecao_chave]
    
    st.markdown("---")
    for idx, jogo in jogos_filtrados.iterrows():
        t1, t2, data = jogo["T1"], jogo["T2"], jogo["Data"]
        elo1 = st.session_state.dados_times[t1]
        elo2 = st.session_state.dados_times[t2]
        
        lambda1 = max(0.4, min(4.0, 1.35 + (elo1 - elo2) / 300))
        lambda2 = max(0.4, min(4.0, 1.35 + (elo2 - elo1) / 300))
        
        matriz = np.zeros((5, 5))
        maior_p, placar_top = 0, "0 x 0"
        for g1 in range(5):
            for g2 in range(5):
                p = funcao_poisson(g1, lambda1) * funcao_poisson(g2, lambda2)
                matriz[g1, g2] = p
                if p > maior_p: maior_p, placar_top = p, f"{g1} x {g2}"
                    
        p_v1 = np.sum(np.tril(matriz, -1))
        p_emp = np.sum(np.diag(matriz))
        p_v2 = np.sum(np.triu(matriz, 1))
        
        col_data, col_t1, col_vs, col_t2, col_pr, col_pl = st.columns([1.5, 2.5, 0.4, 2.5, 3.2, 1.6])
        
        with col_data:
            st.markdown(f"📅 `{data}`")
        with col_t1:
            mostrar_time_com_bandeira(t1)
        with col_vs:
            if str(idx) in st.session_state.historico_placar_real:
                pr = st.session_state.historico_placar_real[str(idx)]
                st.markdown(f"**{pr[0]}x{pr[1]}**")
            else:
                st.markdown("<p style='color:gray;text-align:center;'>vs</p>", unsafe_allow_html=True)
        with col_t2:
            mostrar_time_com_bandeira(t2)
            
        with col_pr:
            if str(idx) in st.session_state.historico_placar_real:
                st.caption(f"Fim — Elo Ajustado")
            else:
                st.markdown(f"V: {p_v1:.0%} | E: {p_emp:.0%} | V: {p_v2:.0%}")
        with col_pl:
            if str(idx) in st.session_state.historico_placar_real:
                st.info("Encerrado")
            else:
                st.success(f"Previsão: {placar_top}")
        
        st.markdown("<hr style='margin: 8px 0; border-color:#262730;'>", unsafe_allow_html=True)

# ==================== ABA 2 ====================
with aba_inserir:
    st.header("Gerenciador de Jogos e Correções")
    
    def extrair_data_sort(d_str):
        p = d_str.split('/')
        return int(p[2]), int(p[1]), int(p[0])
    
    datas_ordenadas = sorted(df_calendario["Data"].unique(), key=extrair_data_sort)
    data_selecionada = st.selectbox("Escolha o Dia da Copa:", datas_ordenadas, index=0)
    
    st.markdown(f"### Jogos agendados para o dia: {data_selecionada}")
    jogos_do_dia = df_calendario[df_calendario["Data"] == data_selecionada]
    
    for idx, jogo in jogos_do_dia.iterrows():
        t1, t2, chave = jogo["T1"], jogo["T2"], jogo["Chave"]
        idx_str = str(idx)
        
        ja_salvo = idx_str in st.session_state.historico_placar_real
        val_padrao_g1 = st.session_state.historico_placar_real[idx_str][0] if ja_salvo else 0
        val_padrao_g2 = st.session_state.historico_placar_real[idx_str][1] if ja_salvo else 0
        
        with st.container():
            col_info_t1, col_g1, col_x, col_g2, col_info_t2, col_btn, col_undo = st.columns([2.0, 1.0, 0.4, 1.0, 2.0, 1.5, 1.2])
            
            with col_info_t1:
                mostrar_time_com_bandeira(t1)
            with col_g1:
                gols_t1 = st.number_input(f"G1_{idx}", min_value=0, value=val_padrao_g1, step=1, key=f"g1_{idx}", label_visibility="collapsed")
            with col_x:
                st.markdown("<p style='text-align:center; font-size:12pt; margin-top:4px;'>X</p>", unsafe_allow_html=True)
            with col_g2:
                gols_t2 = st.number_input(f"G2_{idx}", min_value=0, value=val_padrao_g2, step=1, key=f"g2_{idx}", label_visibility="collapsed")
            with col_info_t2:
                mostrar_time_com_bandeira(t2)
                
            with col_btn:
                label_botao = "Atualizar" if ja_salvo else "Salvar"
                if st.button(label_botao, key=f"btn_{idx}", use_container_width=True):
                    if ja_salvo:
                        g1_velho, g2_velho = st.session_state.historico_placar_real[idx_str]
                        e1_antigo, e2_antigo = calcular_ajuste_elo(g1_velho, g2_velho)
                        st.session_state.dados_times[t1] -= e1_antigo
                        st.session_state.dados_times[t2] -= e2_antigo
                    
                    st.session_state.historico_placar_real[idx_str] = [gols_t1, gols_t2]
                    e1_novo, e2_novo = calcular_ajuste_elo(gols_t1, gols_t2)
                    st.session_state.dados_times[t1] += e1_novo
                    st.session_state.dados_times[t2] += e2_novo
                    
                    salvar_dados_no_disco()
                    st.rerun()
            
            with col_undo:
                if ja_salvo:
                    if st.button("Limpar", key=f"und_{idx}", use_container_width=True):
                        g1_velho, g2_velho = st.session_state.historico_placar_real[idx_str]
                        e1_antigo, e2_antigo = calcular_ajuste_elo(g1_velho, g2_velho)
                        st.session_state.dados_times[t1] -= e1_antigo
                        st.session_state.dados_times[t2] -= e2_antigo
                        
                        del st.session_state.historico_placar_real[idx_str]
                        salvar_dados_no_disco()
                        st.rerun()
        
        st.markdown("<hr style='margin: 4px 0; border-color:#262730;'>", unsafe_allow_html=True)

# ==================== ABA 3 ====================
with aba_ranking:
    st.header("Ranking de Força Geral (Elo)")
    st.markdown("---")
    
    dados_ordenados = sorted(st.session_state.dados_times.items(), key=lambda x: x[1], reverse=True)
    
    col_rk1, col_rk2 = st.columns(2)
    with col_rk1:
        for i, (time, elo) in enumerate(dados_ordenados[:24], 1):
            col_pos, col_tm, col_el = st.columns([0.2, 0.5, 0.3])
            col_pos.markdown(f"**{i}°**")
            with col_tm: mostrar_time_com_bandeira(time)
            col_el.markdown(f"`Elo {elo}`")
            st.markdown("<hr style='margin:2px 0; border-color:#262730;'>", unsafe_allow_html=True)
            
    with col_rk2:
        for i, (time, elo) in enumerate(dados_ordenados[24:], 25):
            col_pos, col_tm, col_el = st.columns([0.2, 0.5, 0.3])
            col_pos.markdown(f"**{i}°**")
            with col_tm: mostrar_time_com_bandeira(time)
            col_el.markdown(f"`Elo {elo}`")
            st.markdown("<hr style='margin:2px 0; border-color:#262730;'>", unsafe_allow_html=True)

# ==================== ABA 4 ====================
with aba_monte_carlo:
    st.header("Simulação do Campeão (Monte Carlo)")
    if st.button("Rodar 10.000 Simulações"):
        tms = list(st.session_state.dados_times.keys())
        els = np.array(list(st.session_state.dados_times.values()))
        chances = {t: 0 for t in tms}
        for _ in range(10000):
            p_c = np.exp(els / 110) / np.sum(np.exp(els / 110))
            chances[np.random.choice(tms, p=p_c)] += 1
            
        dados_simulacao = sorted(chances.items(), key=lambda x: x[1], reverse=True)
        
        st.markdown("### 🏆 Top 20 Candidatos ao Título:")
        for idx, (t, qtd) in enumerate(dados_simulacao[:20], 1):
            porcentagem = qtd / 10000
            col_pos, col_tm, col_porc = st.columns([0.2, 0.5, 0.3])
            col_pos.markdown(f"**{idx}°**")
            with col_tm: mostrar_time_com_bandeira(t)
            col_porc.markdown(f"**{porcentagem:.2%}** de chance")