import numpy as np
import matplotlib.pyplot as plt
import control as ct
from scipy.optimize import differential_evolution

# ==========================================
# 1. Modelo do Forno Industrial
# G(s) = 1.5 / (50s^2 + 15s + 1)
# ==========================================
num_forno = [1.5]
den_forno = [50, 15, 1]
forno = ct.tf(num_forno, den_forno)

def criar_pid(Kp, Ki, Kd):
    # Retorna a função de transferência do PID: C(s) = (Kd*s^2 + Kp*s + Ki) / s
    return ct.tf([Kd, Kp, Ki], [1, 0])

# ==========================================
# 2. Ajuste Manual Empírico (Conforme Artigo)
# ==========================================
Kp_man, Ki_man, Kd_man = 18.0, 1.5, 0.0
pid_manual = criar_pid(Kp_man, Ki_man, Kd_man)

# ==========================================
# 3. Otimização Automática via Evolução Diferencial
# ==========================================
def funcao_objetivo(params):
    Kp, Ki, Kd = params
    pid = criar_pid(Kp, Ki, Kd)
    sys_malha_fechada = ct.feedback(pid * forno)
    
    # Simula resposta ao degrau
    T_sim = np.linspace(0, 150, 600)
    T, yout = ct.step_response(sys_malha_fechada, T=T_sim)
    
    # Calcula erro (Degrau unitário = 1.0)
    erro = 1.0 - yout
    
    # Calcula ITAE (Corrigido para np.trapezoid)
    itae = np.trapezoid(T * np.abs(erro), T)
    
    # Penalidade severa para instabilidade térmica
    if np.any(yout > 2.0) or np.any(yout < -0.5):
        itae += 5000
        
    return itae

# Limites de busca do algoritmo genético [min, max]
bounds = [(0, 50), (0, 20), (0, 20)]

print("Aguarde... Calculando o Algoritmo de Evolução Diferencial (Pode levar alguns segundos).")
resultado = differential_evolution(funcao_objetivo, bounds, strategy='best1bin', popsize=15, maxiter=40)

Kp_auto, Ki_auto, Kd_auto = resultado.x
pid_auto = criar_pid(Kp_auto, Ki_auto, Kd_auto)

print(f"\nParâmetros Otimizados Encontrados:")
print(f"Kp = {Kp_auto:.2f} | Ki = {Ki_auto:.2f} | Kd = {Kd_auto:.2f}\n")

# ==========================================
# 4. Simulação Final com Perturbação (Abertura da Porta)
# ==========================================
t_sim = np.linspace(0, 150, 1000)
ref = np.ones_like(t_sim)              # Referência (Setpoint)
disturbio = np.zeros_like(t_sim)       
disturbio[t_sim >= 80] = -0.4          # Distúrbio térmico em t=80s

# Construindo as malhas para simular a referência e o distúrbio
sys_man_completo = ct.feedback(pid_manual * forno)
sys_aut_completo = ct.feedback(pid_auto * forno)

sys_man_dist = ct.feedback(forno, pid_manual)
sys_aut_dist = ct.feedback(forno, pid_auto)

# Respostas do PID Manual
_, y_man_ref = ct.forced_response(sys_man_completo, T=t_sim, U=ref)
_, y_man_dist = ct.forced_response(sys_man_dist, T=t_sim, U=disturbio)
y_man = y_man_ref + y_man_dist

# Respostas do PID Automático
_, y_aut_ref = ct.forced_response(sys_aut_completo, T=t_sim, U=ref)
_, y_aut_dist = ct.forced_response(sys_aut_dist, T=t_sim, U=disturbio)
y_aut = y_aut_ref + y_aut_dist

# ==========================================
# 5. Geração dos Gráficos Científicos
# ==========================================

# Gráfico 1: Resposta ao Degrau e Rejeição
plt.figure(figsize=(10, 6))
plt.plot(t_sim, y_man, label=f'Manual (Kp={Kp_man:.1f}, Ki={Ki_man:.1f}, Kd={Kd_man:.1f})', color='tab:blue', linewidth=2)
plt.plot(t_sim, y_aut, label=f'Automático (Kp={Kp_auto:.1f}, Ki={Ki_auto:.1f}, Kd={Kd_auto:.1f})', color='tab:orange', linestyle='--', linewidth=2)
plt.axhline(1.0, color='black', linestyle=':', label='Setpoint Desejado')
plt.axvline(80, color='tab:red', linestyle='-.', label='Perturbação (t = 80s)')
plt.title('Controle de Temperatura do Forno: Resposta e Rejeição de Distúrbio', fontsize=14)
plt.xlabel('Tempo (s)', fontsize=12)
plt.ylabel('Temperatura Normalizada', fontsize=12)
plt.legend(loc='lower right')
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()
plt.show()

# Gráfico 2: Evolução do Erro
plt.figure(figsize=(10, 5))
plt.plot(t_sim, 1.0 - y_man, label='Erro - Manual', color='tab:blue', linewidth=2)
plt.plot(t_sim, 1.0 - y_aut, label='Erro - Automático', color='tab:orange', linestyle='--', linewidth=2)
plt.axhline(0, color='black', linestyle=':')
plt.title('Evolução do Erro de Controle Dinâmico', fontsize=14)
plt.xlabel('Tempo (s)', fontsize=12)
plt.ylabel('Erro (Setpoint - Medição)', fontsize=12)
plt.legend(loc='upper right')
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()
plt.show()