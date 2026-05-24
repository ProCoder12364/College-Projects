#----------------------------------------------------------------------------------------------------------------------------------------------------------------
# IMPORTS AND LISTS
#----------------------------------------------------------------------------------------------------------------------------------------------------------------
import random
import time

individuals = []
teams = {}

#----------------------------------------------------------------------------------------------------------------------------------------------------------------
# SUB-ROUTINES AND DICTIONARY
#----------------------------------------------------------------------------------------------------------------------------------------------------------------
dictionary = {}

points_distribution = {
    "1st": 40, "2nd": 39, "3rd": 38, "4th": 37, "5th": 36,
    "6th": 35, "7th": 34, "8th": 33, "9th": 32, "10th": 31,
    "11th": 30, "12th": 29,  "13th": 28,  "14th": 27,  "15th": 26,
    "16th": 25,  "17th": 24,  "18th": 23,  "19th": 22,  "20th": 21,
    "21st": 20, "22nd": 19, "23rd": 18, "24th": 17, "25th": 16,
    "26th": 15, "27th": 14, "28th": 13, "29th": 12, "30th": 11,
    "31st": 10, "32nd": 9,  "33rd": 8,  "34th": 7,  "35th": 6,
    "36th": 5,  "37th": 4,  "38th": 3,  "39th": 2,  "40th": 1,
}

#### this is how you would call for the 15 points: print(points_distribution["15th"])

def enter_indivituals():
    single_memory = []
    print(f"Enter the 20 competitors that will compete against each other: ")
    for i in range(20):
        single_name = input(f"Enter player{i+1}'s name: ")
        single_memory.append(single_name)

    return(single_memory)

# this repeats one team at a time until all five teams have been inputted and saved to memory
def team(team_number):
    members = []
    print(f"Enter 5 players for Team {team_number}:")
    
    for i in range(5):
        name = input(f"Enter player {i+1} name: ")
        members.append(name)
    
    return members

#this will consist of 10 events half of these will be for the 4 teams competing and the other half is for the indivtuals 
def enter_events():
    events = []
    print("\nEnter the 10 tournament events:\n")
    for i in range(10):
        event = input(f"Event #{i+1}: ")
        events.append(event)
    return events

# SCORING ENGINE
def score_event(participants):
    """Randomises placements + applies scoring from points_distribution."""

    #Only use as many placements as participants
    placements = list(points_distribution.keys())[:len(participants)]

    shuffled = participants[:]
    random.shuffle(shuffled)

    event_scores = {}

    print("\nEvent Results:\n")

    for i, competitor in enumerate(shuffled):
        place = placements[i]
        pts = points_distribution[place]
        event_scores[competitor] = pts

        print(f"{place}: {competitor} — {pts} pts")

    return event_scores
 
#----------------------------------------------------------------------------------------------------------------------------------------------------------------
# MAIN PROGRAM
#----------------------------------------------------------------------------------------------------------------------------------------------------------------

#--------------------------------
# INTRO TO THE TOURNAMENT 
#--------------------------------
print("Hello and welcome to:")
time.sleep(2)
print("THE TOURNAMENT GAME")
time.sleep(2)
print("now then lets decide if you want indivituals, teams or both to compete against each other:")
time.sleep(3)


include_individuals = input("Add Individual competitors? (Y/N): ").upper()
include_teams = input("Add Teams? (Y/N): ").upper()

individuals = []
teams = {}





#---------INDIVITUAL INPUT------------
if include_individuals == "Y":
    individuals = enter_indivituals()

    while True:
        print("\nThe individual competitors are:\n", individuals)
        verify = input("Is this correct? (Y/N): ").upper()
        if verify == "Y":
            break
        individuals = enter_indivituals()

#---------TEAM INPUT------------

if include_teams == "Y":
    for t in range(1, 5):
        teams[f"Team {t}"] = team(t)

    while True:
        print("\nThe Teams are:")
        for team_name, roster in teams.items():
            print(team_name, ":", roster)

        verify = input("Is this correct? (Y/N): ").upper()
        if verify == "Y":
            break

        teams.clear()
        for t in range(1, 5):
            teams[f"Team {t}"] = team(t)


#---------EVENT INPUT------------

events = enter_events()

while True:
    print("\nThese are the events:\n", events)
    verify = input("Is this correct? (Y/N): ").upper()
    if verify == "Y":
        break
    events = enter_events()


all_participants = individuals[:]

# Build list of team players
for roster in teams.values():
    all_participants.extend(roster)

# Create score dictionary
scores = {player: 0 for player in all_participants}

# Create team score dictionary
team_scores = {team_name: 0 for team_name in teams.keys()}

# Create reverse lookup: player -> team
team_lookup = {}
for team_name, roster in teams.items():
    for player in roster:
        team_lookup[player] = team_name

# ---------------------------------------------------------------------
# RUN TOURNAMENT EVENTS
# ---------------------------------------------------------------------
print("\n==================================================")
print("                TOURNAMENT BEGINS!                   ")
print("==================================================\n")

for event in events:
    print(f"\n\n===== EVENT: {event} =====")
    print("Scoring event...\n")
    time.sleep(6)
    results = score_event(all_participants)

    # Add event points
    for player, pts in results.items():
        scores[player] += pts

        # Add to team if applicable
        if player in team_lookup:
            team_scores[team_lookup[player]] += pts


# ---------------------------------------------------------------------
# FINAL RESULTS
# ---------------------------------------------------------------------
print("\n==================================================")
print("                FINAL INDIVIDUAL RESULTS")
print("==================================================\n")

ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

for i, (player, pts) in enumerate(ranked, 1):
    print(f"{i}. {player}: {pts} pts")

if include_teams == "Y":
    print("\n==================================================")
    print("                 FINAL TEAM RESULTS")
    print("==================================================\n")

    ranked_teams = sorted(team_scores.items(), key=lambda x: x[1], reverse=True)

    for i, (team, pts) in enumerate(ranked_teams, 1):
        print(f"{i}. {team}: {pts} pts")

print("\nTournament Complete!")