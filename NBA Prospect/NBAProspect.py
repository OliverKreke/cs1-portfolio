###NBAProspect

"""This program will evaluate a basketball player based on his statistics"""

print("Welcome to the NBA Draft Prospect Evaluator!")

position = input("What position did you play? Choose guard, forward, or center:")
position = position.lower()


if position == "guard": #this is the code for guards only
    
    ppg = float(input("How many points per game did you average?"))
    assists = float(input("How many assists per game did you average?"))
    tpp = float(input("What was your three-point percentage?"))

    if ppg >= 18:
        if assists >= 6:
            if tpp >= 38:
                print("Scouting Result: Lottery Pick")
            if tpp < 38:
                print("Scouting Result: First Round Prospect")
        if assists < 6:
                print("Scouting Result: Scoring Specialist")
                
    if ppg < 18:
        if assists >= 7:
            print("Scouting Result: Pass-First Prospect")
        if assists < 7:
            print("Scouting Result: Needs More Development")
            
if position == "forward": #this is the code for forwards only
    
    ppg = float(input("How many points per game did you average?"))
    rebounds = float(input("How many rebounds per game did you average?"))
    fgp = float(input("What was your field-goal percentage?"))

    if ppg >= 15:
        if rebounds >= 7:
            if fgp >= 50:
                print("Scouting Result: Lottery Pick")
            if fgp < 50:
                print("Scouting Result: First Round Prospect")
        if rebounds < 7:
                print("Scouting Result: Offensive Specialist")
                
    if ppg < 15:
        if rebounds >= 9:
            print("Scouting Result: Defensive/Rebounding Prospect")
        if rebounds < 9:
            print("Scouting Result: Needs More Development")
            
if position == "center": #this is the code for centers only
    
    rebounds = float(input("How many rebounds per game did you average?"))
    blocks = float(input("How many blocks per game did you average?"))
    fgp = float(input("What was your field-goal percentage?"))
    
    if rebounds >= 10:
        if blocks >= 2:
            if fgp >= 55:
                print("Scouting Result: Lottery Pick")
            if fgp < 55:
                print("Scouting Result: First Round Prospect")
        if blocks < 2:
                print("Scouting Result: Strong Rebounding Prospect")
                
    if rebounds < 10:
        if blocks >= 2.5:
            print("Scouting Result: Defensive Specialist")
        if blocks < 2.5:
            print("Scouting Result: Needs More Development")
    
    
    
    
    
    
    
    