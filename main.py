from drafter import *
from dataclasses import dataclass
import random


# Makes the website look like a baseball card shop
set_website_title("Baseball Card Collector")

add_website_css("""
body {
    background-color: #eef2f7;
    font-family: Arial, sans-serif;
}

h1, h2, h3 {
    color: #142d50;
}

button {
    background-color: #142d50;
    color: white;
    border-radius: 8px;
    padding: 10px 16px;
    margin: 5px;
    font-weight: bold;
}

button:hover {
    background-color: #315b89;
}

input, select {
    padding: 8px;
    border-radius: 5px;
}

hr {
    border: 1px solid #cbd5e1;
}
""")


@dataclass
class BaseballCard:
    """A single baseball card. favorite is True if the user starred it."""
    player_name: str
    team: str
    year: int
    rarity: str
    position: str
    favorite: bool = False


@dataclass
class State:
    """Keeps track of the user's coins, packs, and cards."""
    coins: int
    packs_opened: int
    collection: list[BaseballCard]
    current_pack: list[BaseballCard]
    selected_pack: str


def generate_card(pack_name: str) -> BaseballCard:
    """Makes a random card. Legends Pack has better odds for rare cards.
    Can't be unit tested since it uses random (randint picks a number
    from 1-100, choice picks a random player from the list)."""
    number = random.randint(1, 100)

    if pack_name == "Legends Pack":
        if number <= 35:
            rarity = "Common"
        elif number <= 65:
            rarity = "Uncommon"
        elif number <= 90:
            rarity = "Rare"
        else:
            rarity = "Legendary"

    else:
        if number <= 60:
            rarity = "Common"
        elif number <= 85:
            rarity = "Uncommon"
        elif number <= 97:
            rarity = "Rare"
        else:
            rarity = "Legendary"

    # Each player is stored as (name, team, year, position)
    players = [
        ("Mike Trout", "Angels", 2024, "CF"),
        ("Aaron Judge", "Yankees", 2024, "RF"),
        ("Mookie Betts", "Dodgers", 2024, "RF"),
        ("Shohei Ohtani", "Dodgers", 2024, "DH"),
        ("Ronald Acuna Jr.", "Braves", 2024, "RF"),
        ("Bryce Harper", "Phillies", 2024, "1B"),
        ("Freddie Freeman", "Dodgers", 2024, "1B"),
        ("Juan Soto", "Mets", 2025, "RF"),
        ("Gunnar Henderson", "Orioles", 2024, "SS"),
        ("Bobby Witt Jr.", "Royals", 2024, "SS"),
        ("Cal Raleigh", "Mariners", 2025, "C"),
        ("Paul Skenes", "Pirates", 2025, "P")
    ]

    player = random.choice(players)

    return BaseballCard(
        player[0],
        player[1],
        player[2],
        rarity,
        player[3]
    )


def get_pack_price(pack_name: str) -> int:
    """Returns how many coins a pack costs."""
    if pack_name == "Rookie Pack":
        return 50

    elif pack_name == "All-Star Pack":
        return 100

    else:
        return 150


assert_equal(get_pack_price("Rookie Pack"), 50)
assert_equal(get_pack_price("All-Star Pack"), 100)
assert_equal(get_pack_price("Legends Pack"), 150)


def get_rarity_rank(rarity: str) -> int:
    """Turns a rarity into a number for sorting (lower = rarer)."""
    if rarity == "Legendary":
        return 0

    elif rarity == "Rare":
        return 1

    elif rarity == "Uncommon":
        return 2

    else:
        return 3


assert_equal(get_rarity_rank("Legendary"), 0)
assert_equal(get_rarity_rank("Rare"), 1)
assert_equal(get_rarity_rank("Uncommon"), 2)
assert_equal(get_rarity_rank("Common"), 3)


def get_sorted_indexes(cards: list[BaseballCard], sort_by: str) -> list[int]:
    """Returns the card indexes in the order the user picked.
    I sort the indexes instead of the cards so the VIEW CARD DETAILS
    buttons still point to the right card.

    Stuff we didn't cover in class:
    - .sort(key=...) sorts the list based on whatever the key function
      returns for each item.
    - lambda is just a quick one-line function. lambda i: cards[i].player_name
      means "for index i, sort by that card's name".
    - reverse=True flips it so it goes Z-A.
    - Sorting by a tuple (rank, name) sorts by rarity first, and if two
      cards have the same rarity it goes by name.
    - The minus sign on the rank flips it so Common comes first."""
    indexes = list(range(len(cards)))

    if sort_by == "Alphabetical (A-Z)":
        indexes.sort(key=lambda i: cards[i].player_name.lower())

    elif sort_by == "Alphabetical (Z-A)":
        indexes.sort(key=lambda i: cards[i].player_name.lower(),
                     reverse=True)

    elif sort_by == "Rarity (Best First)":
        indexes.sort(key=lambda i: (get_rarity_rank(cards[i].rarity),
                                    cards[i].player_name.lower()))

    elif sort_by == "Rarity (Common First)":
        indexes.sort(key=lambda i: (-get_rarity_rank(cards[i].rarity),
                                    cards[i].player_name.lower()))

    # "Order Collected" keeps the original order

    return indexes


assert_equal(get_sorted_indexes([], "Alphabetical (A-Z)"), [])
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Legendary", "RF"),
     BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")],
    "Order Collected"), [0, 1, 2])
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Legendary", "RF"),
     BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")],
    "Alphabetical (A-Z)"), [1, 2, 0])
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Legendary", "RF"),
     BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")],
    "Alphabetical (Z-A)"), [0, 2, 1])
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Legendary", "RF"),
     BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")],
    "Rarity (Best First)"), [1, 2, 0])
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Legendary", "RF"),
     BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")],
    "Rarity (Common First)"), [0, 2, 1])
# Ties in rarity are broken alphabetically
assert_equal(get_sorted_indexes(
    [BaseballCard("Mike Trout", "Angels", 2024, "Rare", "CF"),
     BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF")],
    "Rarity (Best First)"), [1, 0])


def navigation() -> list:
    """Returns the nav buttons that go at the top of most pages."""
    return [
        Button("HOME", "index"),
        Button("PACK SHOP", "pack_shop"),
        Button("MY COLLECTION", "collection"),
        Button("SEARCH", "search_cards"),
        Button("ADD FUNDS", "add_funds_page"),
        "\n",
        HorizontalRule()
    ]


assert_equal(navigation(), [
    Button("HOME", "index"),
    Button("PACK SHOP", "pack_shop"),
    Button("MY COLLECTION", "collection"),
    Button("SEARCH", "search_cards"),
    Button("ADD FUNDS", "add_funds_page"),
    "\n",
    HorizontalRule()
])


@route
def index(state: State) -> Page:
    """Home page with the user's stats and links to everything."""
    return Page(state, [
        Header("⚾ BASEBALL CARD COLLECTOR"),
        "OPEN PACKS  |  COLLECT PLAYERS  |  FIND LEGENDS",
        HorizontalRule(),

        Header("Your Account"),
        "Coins: " + str(state.coins),
        "Packs Opened: " + str(state.packs_opened),
        "Cards Collected: " + str(len(state.collection)),

        HorizontalRule(),

        Header("Welcome, Collector!"),
        "Build your collection by opening virtual baseball card packs.",
        "Each pack contains five random players.",
        "Try to find Common, Uncommon, Rare, and Legendary cards!",

        Header("Explore the Website"),
        Button("VISIT PACK SHOP", "pack_shop"),
        Button("OPEN A PACK", "select_pack"),
        Button("VIEW MY COLLECTION", "collection"),
        Button("SEARCH PLAYERS", "search_cards"),
        Button("ADD FUNDS", "add_funds_page"),

        HorizontalRule(),
        "Good luck finding your favorite players!"
    ])


assert_equal(
    index(State(500, 2, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF")
    ], [], "Rookie Pack")),
    Page(State(500, 2, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF")
    ], [], "Rookie Pack"), [
        Header("⚾ BASEBALL CARD COLLECTOR"),
        "OPEN PACKS  |  COLLECT PLAYERS  |  FIND LEGENDS",
        HorizontalRule(),
        Header("Your Account"),
        "Coins: 500",
        "Packs Opened: 2",
        "Cards Collected: 1",
        HorizontalRule(),
        Header("Welcome, Collector!"),
        "Build your collection by opening virtual baseball card packs.",
        "Each pack contains five random players.",
        "Try to find Common, Uncommon, Rare, and Legendary cards!",
        Header("Explore the Website"),
        Button("VISIT PACK SHOP", "pack_shop"),
        Button("OPEN A PACK", "select_pack"),
        Button("VIEW MY COLLECTION", "collection"),
        Button("SEARCH PLAYERS", "search_cards"),
        Button("ADD FUNDS", "add_funds_page"),
        HorizontalRule(),
        "Good luck finding your favorite players!"
    ])
)


@route
def pack_shop(state: State) -> Page:
    """Shows the three packs and what they cost."""
    return Page(state, navigation() + [
        Header("THE PACK SHOP"),
        "Choose a pack and see what players you can collect.",

        HorizontalRule(),

        Header("Rookie Pack"),
        "Price: 50 Coins",
        "A basic pack containing five random cards.",

        Header("All-Star Pack"),
        "Price: 100 Coins",
        "A pack with five random cards and a chance at rare players.",

        Header("Legends Pack"),
        "Price: 150 Coins",
        "A special pack with a better chance of finding rare cards.",

        HorizontalRule(),

        "Your Coins: " + str(state.coins),
        Button("CHOOSE A PACK", "select_pack"),
        Button("BACK HOME", "index")
    ])


assert_equal(
    pack_shop(State(300, 0, [], [], "Rookie Pack")),
    Page(State(300, 0, [], [], "Rookie Pack"), navigation() + [
        Header("THE PACK SHOP"),
        "Choose a pack and see what players you can collect.",
        HorizontalRule(),
        Header("Rookie Pack"),
        "Price: 50 Coins",
        "A basic pack containing five random cards.",
        Header("All-Star Pack"),
        "Price: 100 Coins",
        "A pack with five random cards and a chance at rare players.",
        Header("Legends Pack"),
        "Price: 150 Coins",
        "A special pack with a better chance of finding rare cards.",
        HorizontalRule(),
        "Your Coins: 300",
        Button("CHOOSE A PACK", "select_pack"),
        Button("BACK HOME", "index")
    ])
)


@route
def select_pack(state: State) -> Page:
    """Lets the user pick which pack to open."""
    return Page(state, navigation() + [
        Header("SELECT YOUR PACK"),
        "Choose which pack you want to open.",
        "You currently have " + str(state.coins) + " coins.",

        SelectBox(
            "pack_choice",
            ["Rookie Pack", "All-Star Pack", "Legends Pack"],
            state.selected_pack
        ),

        Button("OPEN SELECTED PACK", "open_pack"),
        Button("BACK TO SHOP", "pack_shop")
    ])


assert_equal(
    select_pack(State(500, 0, [], [], "Legends Pack")),
    Page(State(500, 0, [], [], "Legends Pack"), navigation() + [
        Header("SELECT YOUR PACK"),
        "Choose which pack you want to open.",
        "You currently have 500 coins.",
        SelectBox(
            "pack_choice",
            ["Rookie Pack", "All-Star Pack", "Legends Pack"],
            "Legends Pack"
        ),
        Button("OPEN SELECTED PACK", "open_pack"),
        Button("BACK TO SHOP", "pack_shop")
    ])
)


def not_enough_coins_page(state: State, price: int) -> Page:
    """Helper for open_pack. Shows up when the user can't afford a pack."""
    return Page(state, navigation() + [
        Header("NOT ENOUGH COINS"),
        "You need " + str(price) + " coins to open this pack.",
        "You currently have " + str(state.coins) + " coins.",
        Button("ADD FUNDS", "add_funds_page"),
        Button("BACK TO SHOP", "pack_shop")
    ])


assert_equal(
    not_enough_coins_page(State(20, 0, [], [], "Rookie Pack"), 50),
    Page(State(20, 0, [], [], "Rookie Pack"), navigation() + [
        Header("NOT ENOUGH COINS"),
        "You need 50 coins to open this pack.",
        "You currently have 20 coins.",
        Button("ADD FUNDS", "add_funds_page"),
        Button("BACK TO SHOP", "pack_shop")
    ])
)


def card_summary(card: BaseballCard) -> list:
    """Helper for open_pack. Returns the lines that show one new card."""
    content = [
        Header(card.player_name),
        "Team: " + card.team,
        "Year: " + str(card.year),
        "Position: " + card.position,
        "Rarity: " + card.rarity
    ]

    if card.rarity == "Legendary":
        content.append("⭐ LEGENDARY PULL!")

    elif card.rarity == "Rare":
        content.append("🔥 RARE CARD!")

    content.append(HorizontalRule())

    return content


assert_equal(
    card_summary(BaseballCard("Cal Raleigh", "Mariners", 2025, "Common",
                              "C")),
    [Header("Cal Raleigh"), "Team: Mariners", "Year: 2025",
     "Position: C", "Rarity: Common", HorizontalRule()]
)
assert_equal(
    card_summary(BaseballCard("Paul Skenes", "Pirates", 2025, "Rare",
                              "P")),
    [Header("Paul Skenes"), "Team: Pirates", "Year: 2025",
     "Position: P", "Rarity: Rare", "🔥 RARE CARD!", HorizontalRule()]
)
assert_equal(
    card_summary(BaseballCard("Aaron Judge", "Yankees", 2024,
                              "Legendary", "RF")),
    [Header("Aaron Judge"), "Team: Yankees", "Year: 2024",
     "Position: RF", "Rarity: Legendary", "⭐ LEGENDARY PULL!",
     HorizontalRule()]
)


@route
def open_pack(state: State, pack_choice: str) -> Page:
    """Takes the coins and adds five random cards to the collection.
    Only the not-enough-coins case is tested since the cards are random."""
    price = get_pack_price(pack_choice)

    state.selected_pack = pack_choice

    if state.coins < price:
        return not_enough_coins_page(state, price)

    state.coins = state.coins - price
    state.packs_opened = state.packs_opened + 1

    state.current_pack = []

    for i in range(5):
        card = generate_card(pack_choice)

        state.current_pack.append(card)
        state.collection.append(card)

    content = navigation() + [
        Header("YOU OPENED A " + pack_choice.upper() + "!"),
        "Here are your five new cards:",
        HorizontalRule()
    ]

    for card in state.current_pack:
        content = content + card_summary(card)

    content.append("Coins Remaining: " + str(state.coins))
    content.append(Button("VIEW COLLECTION", "collection"))
    content.append(Button("OPEN ANOTHER PACK", "select_pack"))

    return Page(state, content)


assert_equal(
    open_pack(State(100, 0, [], [], "Rookie Pack"), "Legends Pack"),
    Page(State(100, 0, [], [], "Legends Pack"), navigation() + [
        Header("NOT ENOUGH COINS"),
        "You need 150 coins to open this pack.",
        "You currently have 100 coins.",
        Button("ADD FUNDS", "add_funds_page"),
        Button("BACK TO SHOP", "pack_shop")
    ])
)


@route
def collection(
    state: State,
    favorites_only: bool = False,
    sort_by: str = "Order Collected"
) -> Page:
    """Shows the user's cards, with a favorites filter and sorting."""
    content = navigation() + [
        Header("MY BASEBALL CARD COLLECTION"),
        "Total Cards: " + str(len(state.collection)),
        "Check the box to show only your favorite cards.",

        CheckBox("favorites_only", favorites_only),

        "Sort by:",
        SelectBox(
            "sort_by",
            [
                "Order Collected",
                "Alphabetical (A-Z)",
                "Alphabetical (Z-A)",
                "Rarity (Best First)",
                "Rarity (Common First)"
            ],
            sort_by
        ),

        Button("APPLY", "collection"),

        HorizontalRule()
    ]

    found = False

    # Goes through every card in the chosen sort order
    for i in get_sorted_indexes(state.collection, sort_by):

        card = state.collection[i]

        if not favorites_only or card.favorite:

            found = True

            content.append(Header(card.player_name))
            content.append(card.team + " | " + str(card.year))
            content.append("Rarity: " + card.rarity)

            if card.favorite:
                content.append("⭐ FAVORITE")

            content.append(
                Button(
                    "VIEW CARD DETAILS",
                    "card_details",
                    [Argument("card_index", i)]
                )
            )

            content.append(HorizontalRule())

    if not found:
        content.append("No cards found. Open a pack to get started!")

    content.append(Button("OPEN ANOTHER PACK", "select_pack"))

    return Page(state, content)


# Empty collection
assert_equal(
    collection(State(500, 0, [], [], "Rookie Pack")),
    Page(State(500, 0, [], [], "Rookie Pack"), navigation() + [
        Header("MY BASEBALL CARD COLLECTION"),
        "Total Cards: 0",
        "Check the box to show only your favorite cards.",
        CheckBox("favorites_only", False),
        "Sort by:",
        SelectBox("sort_by", ["Order Collected", "Alphabetical (A-Z)",
                              "Alphabetical (Z-A)", "Rarity (Best First)",
                              "Rarity (Common First)"],
                  "Order Collected"),
        Button("APPLY", "collection"),
        HorizontalRule(),
        "No cards found. Open a pack to get started!",
        Button("OPEN ANOTHER PACK", "select_pack")
    ])
)
# Sorted A-Z: Aaron Judge (index 1) shows before Mike Trout (index 0)
assert_equal(
    collection(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF", True)
    ], [], "Rookie Pack"), False, "Alphabetical (A-Z)"),
    Page(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF", True)
    ], [], "Rookie Pack"), navigation() + [
        Header("MY BASEBALL CARD COLLECTION"),
        "Total Cards: 2",
        "Check the box to show only your favorite cards.",
        CheckBox("favorites_only", False),
        "Sort by:",
        SelectBox("sort_by", ["Order Collected", "Alphabetical (A-Z)",
                              "Alphabetical (Z-A)", "Rarity (Best First)",
                              "Rarity (Common First)"],
                  "Alphabetical (A-Z)"),
        Button("APPLY", "collection"),
        HorizontalRule(),
        Header("Aaron Judge"),
        "Yankees | 2024",
        "Rarity: Rare",
        "⭐ FAVORITE",
        Button("VIEW CARD DETAILS", "card_details",
               [Argument("card_index", 1)]),
        HorizontalRule(),
        Header("Mike Trout"),
        "Angels | 2024",
        "Rarity: Common",
        Button("VIEW CARD DETAILS", "card_details",
               [Argument("card_index", 0)]),
        HorizontalRule(),
        Button("OPEN ANOTHER PACK", "select_pack")
    ])
)
# Favorites only: Mike Trout is not a favorite, so he is hidden
assert_equal(
    collection(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF", True)
    ], [], "Rookie Pack"), True, "Order Collected"),
    Page(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF", True)
    ], [], "Rookie Pack"), navigation() + [
        Header("MY BASEBALL CARD COLLECTION"),
        "Total Cards: 2",
        "Check the box to show only your favorite cards.",
        CheckBox("favorites_only", True),
        "Sort by:",
        SelectBox("sort_by", ["Order Collected", "Alphabetical (A-Z)",
                              "Alphabetical (Z-A)", "Rarity (Best First)",
                              "Rarity (Common First)"],
                  "Order Collected"),
        Button("APPLY", "collection"),
        HorizontalRule(),
        Header("Aaron Judge"),
        "Yankees | 2024",
        "Rarity: Rare",
        "⭐ FAVORITE",
        Button("VIEW CARD DETAILS", "card_details",
               [Argument("card_index", 1)]),
        HorizontalRule(),
        Button("OPEN ANOTHER PACK", "select_pack")
    ])
)


@route
def card_details(state: State, card_index: int) -> Page:
    """Shows everything about one card and lets you favorite it."""
    if card_index < 0 or card_index >= len(state.collection):
        return Page(state, [
            Header("Card not found."),
            Button("BACK TO COLLECTION", "collection")
        ])

    card = state.collection[card_index]

    return Page(state, navigation() + [
        Header("BASEBALL CARD DETAILS"),

        Header(card.player_name),
        "Team: " + card.team,
        "Year: " + str(card.year),
        "Position: " + card.position,
        "Rarity: " + card.rarity,

        HorizontalRule(),

        "Favorite Card:",
        CheckBox("favorite_choice", card.favorite),

        Button(
            "SAVE FAVORITE SETTING",
            "save_favorite",
            [Argument("card_index", card_index)]
        ),

        Button("BACK TO COLLECTION", "collection")
    ])


assert_equal(
    card_details(State(500, 1, [
        BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")
    ], [], "Rookie Pack"), 0),
    Page(State(500, 1, [
        BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")
    ], [], "Rookie Pack"), navigation() + [
        Header("BASEBALL CARD DETAILS"),
        Header("Juan Soto"),
        "Team: Mets",
        "Year: 2025",
        "Position: RF",
        "Rarity: Rare",
        HorizontalRule(),
        "Favorite Card:",
        CheckBox("favorite_choice", False),
        Button("SAVE FAVORITE SETTING", "save_favorite",
               [Argument("card_index", 0)]),
        Button("BACK TO COLLECTION", "collection")
    ])
)
# An index that doesn't exist shows the error page
assert_equal(
    card_details(State(500, 0, [], [], "Rookie Pack"), 3),
    Page(State(500, 0, [], [], "Rookie Pack"), [
        Header("Card not found."),
        Button("BACK TO COLLECTION", "collection")
    ])
)


@route
def save_favorite(
    state: State,
    card_index: int,
    favorite_choice: bool
) -> Page:
    """Saves the favorite checkbox, then goes back to the card."""
    if 0 <= card_index < len(state.collection):
        state.collection[card_index].favorite = favorite_choice

    return card_details(state, card_index)


assert_equal(
    save_favorite(State(500, 1, [
        BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF")
    ], [], "Rookie Pack"), 0, True),
    Page(State(500, 1, [
        BaseballCard("Juan Soto", "Mets", 2025, "Rare", "RF", True)
    ], [], "Rookie Pack"), navigation() + [
        Header("BASEBALL CARD DETAILS"),
        Header("Juan Soto"),
        "Team: Mets",
        "Year: 2025",
        "Position: RF",
        "Rarity: Rare",
        HorizontalRule(),
        "Favorite Card:",
        CheckBox("favorite_choice", True),
        Button("SAVE FAVORITE SETTING", "save_favorite",
               [Argument("card_index", 0)]),
        Button("BACK TO COLLECTION", "collection")
    ])
)


@route
def search_cards(state: State, player_search: str = "") -> Page:
    """Searches the collection by player name (not case sensitive)."""
    content = navigation() + [
        Header("SEARCH PLAYERS"),
        "Enter a player's name to search your collection.",

        TextBox("player_search"),
        Button("SEARCH", "search_cards"),

        HorizontalRule()
    ]

    if player_search != "":

        found = False

        for i in range(len(state.collection)):

            card = state.collection[i]

            if player_search.lower() in card.player_name.lower():

                found = True

                content.append(Header(card.player_name))
                content.append("Team: " + card.team)
                content.append("Year: " + str(card.year))
                content.append("Rarity: " + card.rarity)

                content.append(
                    Button(
                        "VIEW CARD DETAILS",
                        "card_details",
                        [Argument("card_index", i)]
                    )
                )

                content.append(HorizontalRule())

        if not found:
            content.append(
                "No matching players were found in your collection.")

    content.append(Button("BACK TO COLLECTION", "collection"))

    return Page(state, content)


# Nothing searched yet
assert_equal(
    search_cards(State(500, 0, [], [], "Rookie Pack")),
    Page(State(500, 0, [], [], "Rookie Pack"), navigation() + [
        Header("SEARCH PLAYERS"),
        "Enter a player's name to search your collection.",
        TextBox("player_search"),
        Button("SEARCH", "search_cards"),
        HorizontalRule(),
        Button("BACK TO COLLECTION", "collection")
    ])
)
# Lowercase part of a name still finds the card
assert_equal(
    search_cards(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF")
    ], [], "Rookie Pack"), "judge"),
    Page(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF"),
        BaseballCard("Aaron Judge", "Yankees", 2024, "Rare", "RF")
    ], [], "Rookie Pack"), navigation() + [
        Header("SEARCH PLAYERS"),
        "Enter a player's name to search your collection.",
        TextBox("player_search"),
        Button("SEARCH", "search_cards"),
        HorizontalRule(),
        Header("Aaron Judge"),
        "Team: Yankees",
        "Year: 2024",
        "Rarity: Rare",
        Button("VIEW CARD DETAILS", "card_details",
               [Argument("card_index", 1)]),
        HorizontalRule(),
        Button("BACK TO COLLECTION", "collection")
    ])
)
# No matches
assert_equal(
    search_cards(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF")
    ], [], "Rookie Pack"), "Ohtani"),
    Page(State(500, 1, [
        BaseballCard("Mike Trout", "Angels", 2024, "Common", "CF")
    ], [], "Rookie Pack"), navigation() + [
        Header("SEARCH PLAYERS"),
        "Enter a player's name to search your collection.",
        TextBox("player_search"),
        Button("SEARCH", "search_cards"),
        HorizontalRule(),
        "No matching players were found in your collection.",
        Button("BACK TO COLLECTION", "collection")
    ])
)


@route
def add_funds_page(state: State) -> Page:
    """Page with buttons to add more coins."""
    return Page(state, navigation() + [
        Header("ADD FUNDS"),
        "Running low? Add more coins so you never run out!",
        "Your Coins: " + str(state.coins),

        HorizontalRule(),

        Button("+100 COINS", "add_funds", [Argument("amount", 100)]),
        Button("+250 COINS", "add_funds", [Argument("amount", 250)]),
        Button("+500 COINS", "add_funds", [Argument("amount", 500)]),
        Button("+1000 COINS", "add_funds", [Argument("amount", 1000)]),

        HorizontalRule(),

        Button("GO TO PACK SHOP", "select_pack"),
        Button("BACK HOME", "index")
    ])


assert_equal(
    add_funds_page(State(40, 3, [], [], "Rookie Pack")),
    Page(State(40, 3, [], [], "Rookie Pack"), navigation() + [
        Header("ADD FUNDS"),
        "Running low? Add more coins so you never run out!",
        "Your Coins: 40",
        HorizontalRule(),
        Button("+100 COINS", "add_funds", [Argument("amount", 100)]),
        Button("+250 COINS", "add_funds", [Argument("amount", 250)]),
        Button("+500 COINS", "add_funds", [Argument("amount", 500)]),
        Button("+1000 COINS", "add_funds", [Argument("amount", 1000)]),
        HorizontalRule(),
        Button("GO TO PACK SHOP", "select_pack"),
        Button("BACK HOME", "index")
    ])
)


@route
def add_funds(state: State, amount: int) -> Page:
    """Adds coins to the account (ignores negative amounts)."""
    if amount > 0:
        state.coins = state.coins + amount

    return add_funds_page(state)


assert_equal(
    add_funds(State(40, 3, [], [], "Rookie Pack"), 500),
    add_funds_page(State(540, 3, [], [], "Rookie Pack"))
)
# A negative amount doesn't change the coins
assert_equal(
    add_funds(State(40, 3, [], [], "Rookie Pack"), -100),
    add_funds_page(State(40, 3, [], [], "Rookie Pack"))
)


start_server(
    State(
        coins=500,
        packs_opened=0,
        collection=[],
        current_pack=[],
        selected_pack="Rookie Pack"
    )
)
