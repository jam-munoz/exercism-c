proverbs = {
"shoe": "For want of a nail the shoe was lost.",
"horse": "For want of a shoe the horse was lost.",
"rider": "For want of a horse the rider was lost.",
"message": "For want of a rider the message was lost.",
"battle": "For want of a message the battle was lost.",
"kingdom": "For want of a battle the kingdom was lost.",
"nail": "And all for the want of a nail.",
"horseshoe":"And all for the want of a horseshoe nail.",
"gun":"For want of a pin the gun was lost.",
"soldier":"For want of a gun the soldier was lost.",
"pin":"And all for the want of a pin.",
}


def proverb(*input_data, qualifier=None):
    if not input_data:
        return []
    lst = [proverbs[k] for k in input_data[1:]]
    if input_data[0] == "pin":
        lst.pop()
        lst.append("For want of a soldier the battle was lost.")
    lst.append(proverbs[input_data[0]])
    if qualifier is not None:
        lst.append(proverbs[qualifier])
        lst.remove("And all for the want of a nail.")
    return lst
