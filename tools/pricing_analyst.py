from models.schemas import ListingScraperOutPut,PricingAnalystOutput

def price_analyst(listingscraperoutput: list[ListingScraperOutPut])->list[PricingAnalystOutput]:
    print("[pricing_analyst]:")
    analysis_list=[]
    for i,product in enumerate(listingscraperoutput):
        print(f"analysing product {i+1}/{len(listingscraperoutput)}")
        name=product.product_name
        listing=product.listings
        prices=[]
        valid_listings=[]
        for j, p in enumerate(listing):
            price=p.price
            if price is None:
                print(f"there is no price for {name}-{j+1} ")
            else:
                valid_listings.append(p)
                prices.append(price)
        if len(prices)==0:
                print("prices list is empty we can't do any calculations")
        else:
                min_price=min(prices)
                max_price=max(prices)
                average_price=sum(prices)/len(prices)
                common_price_range=f"${min_price}-${max_price}"
                cheapest_platform=min(valid_listings, key=lambda x: x.price).platform
                most_expensive_platform=max(valid_listings, key=lambda x: x.price).platform
                analysis=PricingAnalystOutput(
                    product_name = name,
                    min_price = min_price,
                    max_price = max_price,
                    average_price = average_price,
                    common_price_range = common_price_range,
                    cheapest_platform = cheapest_platform,
                    most_expensive_platform = most_expensive_platform )
                analysis_list.append(analysis)
    return analysis_list