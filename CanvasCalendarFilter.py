'''
Author: Rocelyn Young
Date: 4/2/2026
Purpose: Filter Canvas calendar based on given keyword, allowing to get rid of redundant or unnecessary calendar event
for less clustered look and clearer viewing
'''
# import dependency
from icalendar import Calendar
from datetime import datetime
import pytz
import requests


# ========== PARSING ICS FILE ================

# Open text file setting
with open(r"G:\My Drive\Personal Project\CanvasCalenderFilter\settings.txt", "r") as f:
    # First read; Import Canvas ICS
    CANVAS_ICS_URL = f.readline().strip() 
    print("URL: ",CANVAS_ICS_URL)

    # Second read; Determines filtering mode: False -> exclude events with the given keyword; True -> only include events with the given keyword
    Filter_Include_Mode = "true" == f.readline().strip().lower()
    print("Filter-Include-Code: ",Filter_Include_Mode)

    # Third Read: Determines case-sensitivity mode: False -> Not case-sensitive; True -> Case-sensitive
    Case_Sensitive = "true" == f.readline().strip().lower()
    print("Case-sensitive: ", Case_Sensitive)

    # Forth plus read: Keywords to look for
    Keywords = []

    k_word = f.readline().strip() 
    while k_word: # Continue adding keywords; Stops when line is empty
        print(k_word, end="")
        Keywords.append(k_word)
        k_word = f.readline().strip() 
    print("The keywords are: \n",Keywords)



# Fetch calendar from the URL, access it as raw plain text, then turn it into ical
response = requests.get(CANVAS_ICS_URL)
cal = Calendar.from_ical(response.text)

# Create empty list for the filterest events
filtered_events = []

# init the calendar
filtered_cal = Calendar()

# Loop through the calendar events to filter them
for component in cal.walk():
    if component.name == "VEVENT":
        # Checking parsing 
        # print(component.get("summary"),component.get("uid"), component.decoded("dtstart"))

        # Look for the keyword in the summary
        summary = str(component.get("summary"))
        if Case_Sensitive == False: # If not case sensitive, turn summary and keyword all into lower case
            summary = summary.lower()
            for index, each_keyword in enumerate(Keywords): # account for non-string values
                if isinstance(each_keyword, str):
                    Keywords[index] = each_keyword.lower()
        
        if Filter_Include_Mode == True: # if any of the keyword is in summary, include it
            if any(word in summary for word in Keywords):
                    filtered_cal.add_component(component)
        else:
            if all(word not in summary for word in Keywords): # if none of the keyword is in summary, include it
                filtered_cal.add_component(component)
                    