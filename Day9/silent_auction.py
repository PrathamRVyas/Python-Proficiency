print("Welcome to the secret auction program")

to_continue = True

auction_bids = {}

while to_continue:

    name = input("What is your name?: ")

    bid = int(input("What is your bid? : $"))

    auction_bids[name] = bid
    
    continue_auction = input("Are there any other bidders? Type 'yes' or 'no'.").lower()

    if continue_auction == "yes":
        print("\n" * 20)
    else:
        to_continue = False
         
        highest_bid = 0
        highest_bidder = ""
        for bidder in auction_bids:
            if auction_bids[bidder] > highest_bid:
                highest_bid = auction_bids[bidder]
                highest_bidder = bidder

        print(f"The winner is {highest_bidder} with a bid of ${highest_bid}")
