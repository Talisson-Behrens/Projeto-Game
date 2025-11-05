import pygame
import random
import sys
    
# Inicializa o pygame
pygame.init()

# Configurações da janela
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Word Drop - Versão Simplificada")

# Fonte e cores
FONT = pygame.font.Font(None, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 50, 50)
GREEN = (50, 200, 50)

# -------------------------------
# CLASSE WORD (palavra que cai)
# -------------------------------
class Word:
    def __init__(self, text, translation, x, y, speed):
        self.text = text
        self.translation = translation
        self.x = x
        self.y = y
        self.speed = speed
    
    def update(self):
        """Move a palavra para baixo"""
        self.y += self.speed

    def draw(self, surface):
        """Desenha a palavra na tela"""
        word_surface = FONT.render(self.text, True, WHITE)
        surface.blit(word_surface, (self.x, self.y))


# -------------------------------
# CLASSE PLAYER (entrada do jogador)
# -------------------------------
class Player:
    def __init__(self):
        self.input_text = ""

    def handle_event(self, event):
        """Captura o que o jogador digita"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                text = self.input_text
                self.input_text = ""
                return text  # retorna o que foi digitado
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                self.input_text += event.unicode
        return None

    def draw(self, surface):
        """Mostra o texto digitado"""
        input_surface = FONT.render(self.input_text, True, GREEN)
        surface.blit(input_surface, (20, HEIGHT - 60))


# -------------------------------
# CLASSE GAME (controla tudo)
# -------------------------------
class Game:
    def __init__(self):
        self.words_data = [
            {"text": "mouse", "translation": "rato"},
            {"text": "book", "translation": "livro"},
            {"text": "water", "translation": "agua"},
            {"text": "sun", "translation": "sol"},
            {"text": "house", "translation": "casa"},
        ]

        self.speed = 2
        self.player = Player()  
        self.score = 0
        self.running = True
        self.active_word = self.spawn_word()

    def spawn_word(self):
        """Cria uma nova palavra no topo"""
        data = random.choice(self.words_data)
        x = random.randint(100, WIDTH - 200)
        return Word(data["text"], data["translation"], x, 0, self.speed)

    def update(self):
        """Atualiza posição da palavra"""
        self.active_word.update()

        # Se a palavra cair no chão -> Game Over
        if self.active_word.y > HEIGHT - 100:
            print("GAME OVER!")
            self.running = False

    def check_input(self, typed_text):
        """Compara entrada com tradução correta"""
        if typed_text.lower().strip() == self.active_word.translation.lower():
            self.score += 1
            print(f"✅ Acertou! Pontuação: {self.score}")
            self.active_word = self.spawn_word()  # nova palavra
            # Aumenta levemente a velocidade a cada 5 acertos
            if self.score % 5 == 0:
                self.speed += 0.5
        else:
            # Mostra duas linhas de mensagem na tela
            line1 = FONT.render("VOCÊ ERROU!", True, RED)
            line2 = FONT.render(f"A tradução correta era '{self.active_word.translation}'.", True, RED)
    
            SCREEN.fill(BLACK)
            SCREEN.blit(line1, (50, HEIGHT // 2 - 30))  # primeira linha um pouco acima
            SCREEN.blit(line2, (50, HEIGHT // 2 + 20))  # segunda linha logo abaixo
            pygame.display.flip()

            # Espera 2,5 segundos antes de fechar
            pygame.time.wait(2500)  
            self.running = False    

    def draw(self):
        """Desenha tudo na tela"""
        SCREEN.fill(BLACK)
        self.active_word.draw(SCREEN)
        self.player.draw(SCREEN)

        score_surface = FONT.render(f"Score: {self.score}", True, WHITE)
        SCREEN.blit(score_surface, (10, 10))

        pygame.display.flip()

    def run(self):
        """Loop principal"""
        clock = pygame.time.Clock()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    typed = self.player.handle_event(event)
                    if typed is not None:
                        self.check_input(typed)

            self.update()
            self.draw()
            clock.tick(60)

        pygame.quit()
        sys.exit()


# -------------------------------
# EXECUÇÃO DO JOGO
# -------------------------------
if __name__ == "__main__":
    game = Game()
    game.run()
