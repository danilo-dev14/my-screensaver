import turtle
import random

# --- 1. CONSTANTES E VARIÁVEIS GLOBAIS ---
WIDTH = 800
HEIGHT = 600

# Variáveis globais de opções
colors = [
    'red', 'orange', 'yellow', 'green', 'cyan', 'purple', 'pink'
]
turn_angle = [0, 90, 180, 270]
length = [20, 30, 40, 50]


# --- 2. CONTROLE DA TELA (MÓDULO 'turtle') ---
turtle.setup(WIDTH, HEIGHT)
turtle.bgcolor('black')
turtle.title('MY SCREENSAVER BETA')
turtle.tracer(0) # Desliga a atualização automática para performance


# --- 3. O PINCEL / A TARTARUGA ('t') ---
t = turtle.Turtle()

t.hideturtle()
t.pensize(2)
t.speed(0)
t.penup()
t.goto(0, 0)
t.pendown()
t.setheading(random.choice(turn_angle))


# --- 4. FUNÇÃO DE ANIMAÇÃO CONTÍNUA ---

def mover_e_desenhar():
    # 1. Escolhe e aplica uma cor aleatória
    t.pencolor(random.choice(colors))

    # 2. Escolhe um comprimento aleatório e avança
    random_length = random.choice(length)
    t.forward(random_length)

    # 3. Decide aleatoriamente se deve virar (30% de chance)
    if random.random() < 0.3:
        t.setheading(random.choice(turn_angle)) 
        
    # 4. Verifica se a tartaruga saiu da tela (Guarda de Borda)
    x, y = t.pos()
    
    # Se saiu do limite horizontal ou vertical
    if abs(x) > WIDTH // 2 or abs(y) > HEIGHT // 2:
        # Move para um novo local aleatório DENTRO da tela para continuar
        t.penup()
        novo_x = random.randint(-WIDTH // 2 + 50, WIDTH // 2 - 50)
        novo_y = random.randint(-HEIGHT // 2 + 50, HEIGHT // 2 - 50)
        t.goto(novo_x, novo_y)
        t.pendown()
        
    # 5. Atualiza a tela (Força a renderização do novo desenho)
    turtle.update()
    
    # 6. CHAMA O PRÓXIMO PASSO!
    # Chama a si mesma novamente após 100 milissegundos (0.1 segundo)
    turtle.ontimer(mover_e_desenhar, 100) # 


# --- 5. INICIALIZAÇÃO E FINALIZAÇÃO ---

# Substitui o loop 'for' fixo. Chama a função pela PRIMEIRA vez para iniciar o ciclo.
turtle.ontimer(mover_e_desenhar, 100)

# Mantém a janela aberta e o programa rodando para a animação.
turtle.mainloop()