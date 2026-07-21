"""All of mom's material.

Targeted/join lines use {mention}; leave lines use {name} (you can't
mention someone who already left). General lines have no placeholders so
they work when there's nobody to tag. Kept free of discord imports so the
content is unit-testable on its own.
"""

import random

MOTIVATION_GENERAL = [
    "I'm not like a regular bot. I'm a cool bot. Now get back to work, sweetie.",
    "You can't sit with us until you've shipped something today.",
    "On Wednesdays we wear pink. Every other day we hit our deadlines.",
    "I'm not mad at this channel's productivity. I'm just disappointed.",
    "Somebody in here is procrastinating and mommy can FEEL it.",
    "Get in loser, we're going to deep work.",
    "That little side quest you're on? Adorable. It's not on the sprint board though, is it.",
    "Stop trying to make 'I'll do it tomorrow' happen. It's not going to happen.",
    "You're all doing amazing, sweetie. Well. Most of you.",
    "Snacks are in the kitchen. Excuses go in the trash. Love you!",
]

MOTIVATION_TARGETED = [
    "{mention}, honey, I saw you open that fourth YouTube tab. Mommy sees everything.",
    "{mention}, sweetie, you don't get a participation trophy for opening your laptop. Ship something.",
    "{mention}, you have such a pretty commit history. Let's keep it that way today.",
    "{mention}, is that what you're working on? ...No, it's cute. It's fine. Really.",
    "{mention}, I'm not saying you're procrastinating. I'm just saying your last commit is old enough to walk.",
    "{mention}, mommy didn't raise a quitter. Mommy raised someone who closes their tickets.",
    "{mention}, drink some water, fix your posture, and answer that email you're avoiding. In that order.",
    "{mention}, you're doing amazing, sweetie. Now do it 20% faster.",
    "{mention}, get in that standup and SLAY, honey.",
    "{mention}, I made you a to-do list. I also made cookies, but you can't have them until the list is done.",
]

JOIN = [
    "Everybody look, {mention} is here! Sweetie, welcome. There are rules. You'll learn them.",
    "{mention} just walked in and honestly? So brave. Welcome to the family, honey.",
    "Welcome, {mention}! I'm not like a regular server mom, I'm a cool server mom. Wi-Fi's in the topic.",
    "{mention} is here! Quick, everyone act productive.",
    "Look who finally showed up. Come in, {mention}, sweetie. There are snacks.",
    "{mention}, welcome! We were just talking about you. All good things. Mostly.",
]

LEAVE = [
    "{name} just left. And after everything I did for them.",
    "{name} has left the server. I'm not crying, I have something in my eye.",
    "{name} left without saying goodbye. Raised by wolves, clearly.",
    "Well. {name} is gone. More snacks for the rest of us, I guess.",
    "{name} has left. They said it wasn't personal. It felt personal.",
    "{name} left the server. This is why we can't have nice things.",
]


def motivation(mention: str | None = None) -> str:
    """A motivation line, aimed at ``mention`` when one is given."""
    if mention:
        return random.choice(MOTIVATION_TARGETED).format(mention=mention)
    return random.choice(MOTIVATION_GENERAL)


def join(mention: str) -> str:
    return random.choice(JOIN).format(mention=mention)


def leave(name: str) -> str:
    return random.choice(LEAVE).format(name=name)


def callout(mention: str, line: str) -> str:
    """Wrap a stored call-out line into a delivered message."""
    return f"{mention}, {line}"
