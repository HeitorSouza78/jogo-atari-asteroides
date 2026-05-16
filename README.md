# 🎮 Jogo Atari — Asteroides

Um jogo arcade 2D estilo Atari desenvolvido em Python com Pygame, onde o jogador controla uma nave e deve destruir os asteroides que caem na tela.

## 🕹️ Como Jogar

- **Mover**: setas do teclado (← →) ou teclas A/D
- **Atirar**: barra de espaço
- **Objetivo**: destruir o máximo de asteroides sem ser atingido ou deixar algum passar

## 📈 Sistema de Pontuação

- +10 pontos por asteroide destruído
- A dificuldade aumenta progressivamente conforme a pontuação

## 🗂️ Estrutura do Projeto

```
jogo-atari/
├── game.py       # Loop principal do jogo
├── settings.py   # Configurações e constantes
└── sprites.py    # Classes de sprites (Player, Asteroid, Bullet)
```

## 🚀 Como Executar

```bash
pip install pygame
python jogo-atari/game.py
```

## 🛠️ Tecnologias

- Python 3.x
- Pygame
