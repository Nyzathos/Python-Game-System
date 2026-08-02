import pygame
import time
import random
pygame.init()



#Variables used for the game and game menu screen
current_screen = "menu"
running = True
current_game = None



#Using the fonts that I like for the text
font = pygame.font.SysFont("Times New Roman", 60)
font_games = pygame.font.SysFont("Times New Roman", 35)
T_Colour = (255, 255, 255)



# Setting up the screen size and title
screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
pygame.display.set_caption("Game System")



def draw_text(text, font, T_Colour, x, y): #It is used to draw text on the screen for the game menu
    img = font.render(text, True, T_Colour)
    screen.blit(img, (x, y))



def return_to_menu(): #A function used to return to the game menu
    global current_game, running, screen
    current_game = None
    running = True
    screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    pygame.display.set_caption("Game System")



def won_tic_tac_toe(markers): #Assining the winning conditions for tic tac toe

    # Horizontal
    if markers[0][0] == markers[0][1] == markers[0][2] != 0:
        return markers[0][0]
    if markers[1][0] == markers[1][1] == markers[1][2] != 0:
        return markers[1][0]
    if markers[2][0] == markers[2][1] == markers[2][2] != 0:
        return markers[2][0]

    # Vertical
    if markers[0][0] == markers[1][0] == markers[2][0] != 0:
        return markers[0][0]
    if markers[0][1] == markers[1][1] == markers[2][1] != 0:
        return markers[0][1]
    if markers[0][2] == markers[1][2] == markers[2][2] != 0:
        return markers[0][2]

    # Diagonal
    if markers[0][0] == markers[1][1] == markers[2][2] != 0:
        return markers[0][0]
    if markers[0][2] == markers[1][1] == markers[2][0] != 0:
        return markers[0][2]
    return 0



def Tic_Tac_Toe(): # Opens tic tac toe
    global screen
    tic_tac_toe_running = True
    click = False
    pos = []
    player = 1
    winner = 0
    moves = 0
    markers = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]


    screen = pygame.display.set_mode((600, 600), pygame.RESIZABLE)
    pygame.display.set_caption("Tic Tac Toe")


    while tic_tac_toe_running:

        screen.fill((255, 255, 255)) 
        for i in range(3):
            pygame.draw.line(screen, (0, 0, 0), (0, i * 200), (600, i * 200), 10) #Draws the horizontal lines 
            pygame.draw.line(screen, (0, 0, 0), (i * 200, 0), (i * 200, 600), 10) #Draws the vertical lines


        for row in range(3):
            for column in range(3):
                x =  column * 200
                y = row * 200

                
                if markers[row][column] == 1:
                    pygame.draw.line(screen, (0, 255, 0), (x + 20, y + 20), (x + 180, y + 180), 16) #Draws green cross for player 1 ()
                    pygame.draw.line(screen, (0, 255, 0), (x + 180, y + 20), (x + 20, y + 180), 20)

                if markers[row][column] == 2:
                    pygame.draw.circle(screen, (255, 0, 0), (x + 100, y + 100), 90, 16) #Draws red circles for player 2


        # Display the winner
        if winner == 1:
            draw_text("Player 1 Wins!", font_games, (0, 255, 0), 200, 275)

        elif winner == 2:
            draw_text("Player 2 Wins!", font_games, (255, 0, 0), 200, 275)

        elif moves == 9:
            draw_text("Game Draw!", font_games, (0, 0, 255), 200, 275)


        pygame.display.flip() 
        if winner != 0 or moves == 9: #Returns to the game menu after the game is finished after a bit
            time.sleep(2)
            return_to_menu()
            return

        for event in pygame.event.get(): 
                    if event.type == pygame.QUIT: #Checks if x button is clicked and then returns to game menu
                        tic_tac_toe_running = False
                        return_to_menu() 

                    if event.type == pygame.MOUSEBUTTONDOWN and click == False: #The two ifs make sure that the mouse click is only detected once and is not detecting it being a click if it is held down
                        click = True                  

                    if event.type == pygame.MOUSEBUTTONUP and click == True:  
                        click = False
                        pos = pygame.mouse.get_pos() #do a display by commenting the two ifs and backspacing the pos indentation to show how it will count clicks with and without the ifs
                        # print(pos)


                        column = pos[0]
                        row = pos[1]
                        if winner == 0:
                            if markers[row // 200][column // 200] == 0:
                                markers[row // 200][column // 200] = player
                                moves = moves + 1 #counting moves till it reaches 9
                                winner = won_tic_tac_toe(markers) 

                                if winner == 0:
                                    if player == 1: #Just checking which player's turn is it and alternating between them
                                        player = 2

                                    else:
                                        player = 1

        pygame.display.flip()



def Pong(): #Opens pong
    global screen
    pong_running = True
    ball = pygame.Rect(465, 305, 30, 30) #Position of the ball
    player = pygame.Rect(940, 250, 10, 140) #Postion of the player
    opponent = pygame.Rect(10, 250, 10, 140) # Position of the second player/opponent
    player_score = 0
    opponent_score = 0
    Score_font = pygame.font.SysFont("Times New Roman", 30)


    ball_speed_x = 7 * random.choice((1, -1))
    ball_speed_y = 7 * random.choice((1, -1))
    player_speed = 0
    opponent_speed = 7


    screen = pygame.display.set_mode((960, 640), pygame.RESIZABLE)
    pygame.display.set_caption("Pong")


    while pong_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pong_running = False
                return_to_menu()

            if event.type == pygame.KEYDOWN: #Allow the player to move
                if event.key == pygame.K_DOWN:
                    player_speed = player_speed + 7
                if event.key == pygame.K_UP:
                    player_speed = player_speed - 7

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    player_speed = player_speed - 7
                if event.key == pygame.K_UP:
                    player_speed = player_speed + 7


        player.y = player.y + player_speed
        if opponent.top < ball.y: #Makes sure the 'AI' Opponent plays (This is more of a dummy that does one task)
            opponent.top = opponent.top + opponent_speed
        if opponent.bottom > ball.y:
            opponent.bottom = opponent.bottom - opponent_speed
                

        if player.top <= 0: #Makes sure the player doesn't leave the screen
            player.top = 0
        if player.bottom >= 640: 
            player.bottom = 640

        if opponent.top <= 0: #Makes sure the opponent doesn't leave the screen
            opponent.top = 0
        if opponent.bottom >= 640:
            opponent.bottom = 640

        
        ball.x = ball.x + ball_speed_x
        ball.y = ball.y + ball_speed_y
        if ball.top <= 0 or ball.bottom >= 640: #Makes sure the ball doesn't leave the screen from top or bottom (creates like a invis barrier)
            ball_speed_y = ball_speed_y * -1

        if ball.left <= 0:
            ball.center = (480, 320)
            ball_speed_y = ball_speed_y * random.choice((1, -1)) 
            ball_speed_x = ball_speed_x * random.choice((1, -1))
            player_score = player_score + 1 

        if ball.right >= 960: 
            ball.center = (480, 320)
            ball_speed_y = ball_speed_y * random.choice((1, -1)) 
            ball_speed_x = ball_speed_x * random.choice((1, -1))
            opponent_score = opponent_score + 1


        if ball.colliderect(player) and ball_speed_x > 0: #Ball bounces back if hits player
            ball_speed_x = ball_speed_x * -1

        if ball.colliderect(opponent) and ball_speed_x < 0: #Ball bounces back if hits opponent
            ball_speed_x = ball_speed_x * -1


        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (255, 255, 255), player)
        pygame.draw.rect(screen, (255, 255, 255), opponent)
        pygame.draw.ellipse(screen, (255, 255, 255), ball)
        pygame.draw.aaline(screen, (255, 255, 255), (480, 0), (480, 640)) #Draws the vertical line


        if player_score == 5:
            draw_text("Player Wins!", Score_font, (255, 255, 255), 400, 250)
            pygame.display.flip()
            time.sleep(2)
            return_to_menu()
            return
        
        elif opponent_score == 5:
            draw_text("Opponent Wins!", Score_font, (255, 255, 255), 400, 250)
            pygame.display.flip()
            time.sleep(2)
            return_to_menu()
            return


        player_text = Score_font.render(f"{player_score}", False, (255, 255, 255)) #Displays the score of the player
        screen.blit(player_text, (500, 300))
        opponent_text = Score_font.render(f"{opponent_score}", False, (255, 255, 255)) #Displays the score of the opponent
        screen.blit(opponent_text, (445, 300))


        pygame.display.flip()
        pygame.time.Clock().tick(90)  # Limit the frame rate to 90 FPS as without it the tick speed is too high and only the flash would be able to keep up with the ball speed



# A list containing the games that are displayed in the game menu
games = [
    ( "1: Tic Tac Toe", font_games.render("1: Tic Tac Toe", True, T_Colour), font_games.render("1: Tic Tac Toe", True, T_Colour).get_rect(topleft=(50, 200)),),

    ("2: Pong", font_games.render("2: Pong", True, T_Colour), font_games.render("2: Pong", True, T_Colour).get_rect(topleft=(50, 300)),),

    ("3: Quit", font_games.render("3: Quit", True, T_Colour), font_games.render("3: Quit", True, T_Colour).get_rect(topleft=(50, 400)),),
]



def main():
    global running, current_game, screen


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if current_game in ["1: Tic Tac Toe", "2: Pong"]:
                    return_to_menu() #Returns to the game menu when any game is closed
                else:
                    running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                for name, text, rect in games:
                    if rect.collidepoint(event.pos):
                        current_game = name


        if current_game == "1: Tic Tac Toe":
            Tic_Tac_Toe()
        elif current_game == "2: Pong":
            Pong()
        elif current_game == "3: Quit":
            running = False

        else:
            screen.fill((0, 0, 0))
            draw_text("Game Menu:", font, T_Colour, 250, 50) #Fills the game menu with text showing the games and menu
            for name, text, rect in games:
                screen.blit(text, rect)

        pygame.display.flip()


main()





'''
Stuff in Code to improve:
-For the Tic Tac Toe Game we could try and add in a few things being a choice to choose being what the player wants with it being a cross, tick or circle or square
-For the pong game, a timer can be introduced which shows the player when the ball will start to bounce
-Both games can have a score be saved under a score option which will show the player how many times one person or the ai has won
-More games in the future (Snake, Checkers, Sudoku, Hangman, Pacman, A Custom 2D roguelike?)
-Learn how to add in sounds and unique text to make the experience more fun
-A difficulty level for all games like the pong option having a faster speed 
-A pause button to just pause the game whenever
Remember to remove this text as this was just brainstorming for the report and possible future ideas that would be done personally
'''