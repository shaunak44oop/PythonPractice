print("Welcome to bidding application!")

def bidding_application():
    bidding_finished = False
    bids = {}
    while not bidding_finished:
        answer = input("Do you want to bid?: ").upper()
        if answer=="NO":
            bidding_finished=True
        else:
            name = input("Enter name: ")
            bid_price = float(input("Enter bid price: "))
            bids.update({name : bid_price})

    # for key in bids:
    #     print(key) #gives Key
    #     print(bids.get(key)) #gives value of Key
    if len(bids.keys())>0:
        highest_bid = 0
        winner = ''
        for bidder in bids:
            if bids.get(bidder)>highest_bid:
                highest_bid=bids.get(bidder)
                winner=bidder
        print(f"The winner is {winner}, with a bid of ${highest_bid}")
    else:
        print("No bid received")


bidding_application()

