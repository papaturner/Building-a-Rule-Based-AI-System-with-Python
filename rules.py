# ============================================================
#  RULE BASE  —  Date Night Idea Generator
# ============================================================
#  This file holds the AI's rules. The main program (date_night_generator.py)
#  imports from this file and uses the rules to suggest a date idea.
#
#  HOW THE RULES WORK
#  ------------------
#  Each rule has the form:
#       IF budget = X AND weather = Y AND stage = Z   THEN   suggest "..."
#
#  In code, each rule is one entry in the DATE_IDEAS dictionary:
#       (budget, weather, stage) : "the date idea"
#
#  The function lookup_idea() applies the rules by looking up the user's
#  three answers in the dictionary and returning the matching idea.
# ============================================================


# ----- VALID OPTIONS FOR EACH INPUT -----
BUDGETS  = ["Low", "Medium", "High"]
WEATHERS = ["Nice", "Rainy", "Cold"]
STAGES   = ["New", "Established", "Long-term"]


# ============================================================
# THE 27 RULES
# (3 budgets x 3 weathers x 3 stages = 27 combinations)
# ============================================================
DATE_IDEAS = {

    # ---------- LOW BUDGET ($0 - $20) ----------
    # IF budget = Low ...
    ("Low", "Nice",  "New"):          "Take a walk in the park and grab coffee or ice cream after.",
    ("Low", "Nice",  "Established"):  "Pack a picnic and find a spot in a park or by the water.",
    ("Low", "Nice",  "Long-term"):    "Go on a bike ride together and end at the farmers market.",

    ("Low", "Rainy", "New"):          "Hit a coffee shop or bookstore and just hang out.",
    ("Low", "Rainy", "Established"):  "Cook a meal together at home and watch a movie.",
    ("Low", "Rainy", "Long-term"):    "Order takeout, put on a movie, and have a chill night in.",

    ("Low", "Cold",  "New"):          "Grab hot chocolate at a cozy cafe and walk around downtown.",
    ("Low", "Cold",  "Established"):  "Find a library or bookstore and pick out books for each other.",
    ("Low", "Cold",  "Long-term"):    "Stay in, cook something warm like chili or soup, and watch a series together.",


    # ---------- MEDIUM BUDGET ($20 - $60) ----------
    # IF budget = Medium ...
    ("Medium", "Nice",  "New"):          "Mini golf followed by lunch at a casual spot.",
    ("Medium", "Nice",  "Established"):  "Dinner outside followed by ice cream and a walk.",
    ("Medium", "Nice",  "Long-term"):    "Take a day trip to a nearby town and explore.",

    ("Medium", "Rainy", "New"):          "Go bowling and grab food after.",
    ("Medium", "Rainy", "Established"):  "Try an escape room together.",
    ("Medium", "Rainy", "Long-term"):    "Try a new restaurant neither of you has been to, plus dessert somewhere else.",

    ("Medium", "Cold",  "New"):          "Arcade or bowling followed by dinner.",
    ("Medium", "Cold",  "Established"):  "Hot pot or ramen dinner at a cozy spot.",
    ("Medium", "Cold",  "Long-term"):    "Indoor mini golf or an escape room and warm food after.",


    # ---------- HIGH BUDGET ($60+) ----------
    # IF budget = High ...
    ("High", "Nice",  "New"):          "Nice dinner downtown with rooftop drinks if possible.",
    ("High", "Nice",  "Established"):  "Dinner and a concert or comedy show.",
    ("High", "Nice",  "Long-term"):    "Plan a weekend trip somewhere new.",

    ("High", "Rainy", "New"):          "Fancy movie theater (like Alamo or CMX) and a nice dinner.",
    ("High", "Rainy", "Established"):  "Book a cooking class or wine tasting together.",
    ("High", "Rainy", "Long-term"):    "Hotel staycation with room service and a movie in bed.",

    ("High", "Cold",  "New"):          "Nice dinner and craft cocktails somewhere downtown.",
    ("High", "Cold",  "Established"):  "Dinner and a comedy show or live music.",
    ("High", "Cold",  "Long-term"):    "Weekend cabin trip or a hotel getaway.",
}


# ============================================================
# RULE APPLICATION
# ============================================================
def lookup_idea(budget, weather, stage):
    """
    Apply the rule base.

    Takes the three inputs the user picked and returns the date idea
    that matches all three. If no rule matches (shouldn't happen with
    valid inputs), returns a fallback message.
    """
    return DATE_IDEAS.get(
        (budget, weather, stage),
        "Hmm, I couldn't find an idea for that combo.",
    )
