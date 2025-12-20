import copy
import inspect

def snapshot_facts(facts):
    return copy.deepcopy(facts)

people = ["Mummy", "Daddy", "Peter", "Betty", "AuntPolly"]
desserts = ["Napoleon", "Marmalade", "Waffles", "Marshmallows", "IceCream"]
dreams = ["Paris", "SeaTrip", "SwanLake", "CoinAlbum"]
hobbies = ["Yoga", "Fishing", "CoinCollection", "Sewing"]
days = ["Monday", "Thursday"]

likes = {
    "Mummy": ["Marshmallows"],
    "Betty": ["Marmalade"],
    "Peter": [], 
    "Daddy": [],
    "AuntPolly": []
}


hobbies_dict = {
    "Mummy": ["Yoga"],
    "Peter": ["CoinCollection"],  
    "Daddy": ["Fishing"],
    "Betty": [],
    "AuntPolly": ["Sewing"]
}
dreams_dict = {
    "Peter": ["CoinAlbum"],
    "Mummy": [],  
    "Daddy": [],  
    "Betty": [],
    "AuntPolly": []
}
yoga_days = {
    "Mummy": ["Monday", "Thursday"]
}

def ice_cream_rule(likes, dreams):
    for person in likes:
        if "IceCream" in likes.get(person, []):
            dreams[person] = ["Paris"]

def betty_rule(likes):
    likes["Betty"] = ["Marmalade"]

def mummy_rule(likes):
    likes["Mummy"] = ["Marshmallows"]

def parents_same_wish(dreams):
    if dreams.get("Mummy") and not dreams.get("Daddy"):
        dreams["Daddy"] = dreams["Mummy"]
    elif dreams.get("Daddy") and not dreams.get("Mummy"):
        dreams["Mummy"] = dreams["Daddy"]


def peter_dislike_rule(likes):
    if "IceCream" in likes.get("Peter", []):
        likes["Peter"].remove("IceCream")

def napoleon_rule(likes):
    for person in likes:
        if person != "Peter":
            if "Napoleon" not in likes[person]:
                likes[person].append("Napoleon")


potters_Knowledgebase = {
    "facts": {
        "likes": likes,
        "hobbies": hobbies_dict,
        "dreams": dreams_dict,
        "yoga_days": yoga_days
    },
    "rules": [
        ice_cream_rule,
        betty_rule,
        mummy_rule,
        parents_same_wish,
        peter_dislike_rule,
        napoleon_rule 
    ]
}
def apply_rule(rule, facts):
    params =inspect.signature(rule).parameters
    param_count =len(params)
    if param_count == 2:
        rule(facts["likes"],facts["dreams"])
    elif param_count == 1:
        param_name =next(iter(params))
        if param_name =="likes":
            rule(facts["likes"])
        elif param_name =="dreams":
            rule(facts["dreams"])


def apply_all_rules(kb):
    for rule in kb["rules"]:
        apply_rule(rule,kb["facts"])


def forward_chaining(kb, max_iterations=20):
    for iteration in range(max_iterations):
        old_facts = snapshot_facts(kb["facts"])
        apply_all_rules(kb)

        if old_facts == kb["facts"]:
            print(f"Inference stabilized after {iteration + 1} iterations.")
            break
    else:
        print("Max iterations reached.")

forward_chaining(potters_Knowledgebase)

def who_likes(dessert, likes):
    return [p for p, items in likes.items() if dessert in items]


def who_dreams(dream, dreams):
    return [p for p, items in dreams.items() if dream in items]

def query_who_likes(dessert, kb):
    likes = kb["facts"]["likes"]
    return [person for person, desserts in likes.items() if dessert in desserts]


def query_who_dreams(dream, kb):
    dreams = kb["facts"]["dreams"]
    return [person for person, dream_list in dreams.items() if dream in dream_list]

print("\nQuery Resultss\n")

print("1. Who likes the Napoleon cake?")
print(query_who_likes("Napoleon", potters_Knowledgebase))

print("\n2. Who dreams of going to Paris?")
print(query_who_dreams("Paris", potters_Knowledgebase))


"""print("\nAnswers:")

print("1. Who likes the Napoleon cake?")
print(who_likes("Napoleon", potters_Knowledgebase["facts"]["likes"]))

print("\n2. Who dreams of going to Paris?")
print(who_dreams("Paris", potters_Knowledgebase["facts"]["dreams"]))"""

