# Ajuste-manual-vs-autAjuste Manual vs Ajuste Automático de Parâmetros PID
📌 Sobre o Projeto

Este projeto apresenta uma análise comparativa entre dois métodos de sintonia de controladores PID:

Ajuste manual (empírico);
Ajuste automático utilizando o algoritmo de Evolução Diferencial (Differential Evolution).

O estudo foi realizado através da simulação computacional de um forno industrial de segunda ordem, avaliando o desempenho dos controladores frente à resposta ao degrau e à rejeição de perturbações.

O método automático foi desenvolvido para minimizar o índice de desempenho ITAE (Integral of Time-weighted Absolute Error), buscando obter respostas mais rápidas, estáveis e robustas.

📷 Resultado Geral
<p align="center">

<img width="949" height="545" alt="image" src="https://github.com/user-attachments/assets/8c1c2c70-089a-48cc-a616-3f4f7c992696" />
<img width="994" height="467" alt="image" src="https://github.com/user-attachments/assets/10ada365-a514-4635-bae4-175ce5db15a3" />

</p>
🎯 Objetivos
Comparar o desempenho entre a sintonia manual e automática de controladores PID;
Demonstrar a aplicação do algoritmo de Evolução Diferencial na otimização dos ganhos;
Avaliar a rejeição de perturbações em um processo térmico;
Analisar a influência do índice ITAE na qualidade do controle.
⚙️ Tecnologias Utilizadas
Python
NumPy
Matplotlib
SciPy
Control Systems Library
Visual Studio Codeom-tico-de-par-metros-PID
