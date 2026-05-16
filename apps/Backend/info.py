import apiCalls
from datetime import datetime,timedelta
import csv


def stockInformation(ticker,file):
    simFinInfo = apiCalls.getCompanyInformation(ticker)
    if simFinInfo == None:
        allStocks = apiCalls.listallcompanies()
        if len(ticker)<2:
            return {"Found" : "False"}
        beginOfTicker = ticker[:2]
        arrayOfPossible = []
        for stock in allStocks:
            temp = stock[:2]
            if beginOfTicker == temp:
                arrayOfPossible.append(stock)
        js = {"Found" : "False", "PossibleStock" : arrayOfPossible}
        return js
    sym = ticker
    if "." in ticker:
        stings = ticker.split(".")
        sym = stings[0]
    finhubInfo = apiCalls.finhubInformation(sym) or {
        "Country": "Unavailable",
        "Exchange": "Unavailable",
        "IPO": "Unavailable",
        "Logo": "",
        "WebSite": "",
    }
    #Now we need to connect to that excel document to get the industry
    temp = simFinInfo["IndustryID"]
    industryID = str(temp)
    with open(file, encoding="utf-8") as csv_file:
        csvreader = csv.reader(csv_file)
        rows = []
        for row in csvreader:
            rows.append(row)

    listOfRows = {}
    for row in rows:
        line = row[0]
        arr = line.split(";")
        listOfRows[arr[0]] = [arr[1],arr[2]]

    sect_indus = listOfRows[industryID]
    sector = sect_indus[0]
    industry = sect_indus[1]

    latest_price_date = apiCalls.getLatestPriceDate()
    if latest_price_date is None:
        latest_dt = datetime.now()
    else:
        latest_dt = datetime.strptime(latest_price_date, '%Y-%m-%d')
    startDate = datetime.strftime(latest_dt - timedelta(days=365 * 3), '%Y-%m-%d')
    endday = datetime.strftime(latest_dt, '%Y-%m-%d')
    tickers = []
    tickers.append(ticker)
    stockPrice = apiCalls.getSharePriceHistory(tickers,startDate,endday)
    if ticker not in stockPrice:
        return {"Found" : "False", "PossibleStock" : []}

    priceOverTime = stockPrice[ticker]

    finalJson = {"Found" : "True"}
    finalJson["Ticker"] = ticker
    finalJson["Company Name"] = simFinInfo["Company Name"]
    finalJson["Country"] = finhubInfo["Country"]
    finalJson["Exchange"] = finhubInfo["Exchange"]
    finalJson["IPO"] = finhubInfo["IPO"]
    finalJson["Logo"] = finhubInfo["Logo"]
    finalJson["Industry"] = industry
    finalJson["Sector"] = sector
    finalJson["Summary"] = simFinInfo["Summary"]
    finalJson["PriceHistory"] = priceOverTime

    return finalJson

def newsInformation(category):
    if category == "":
        category = "general"
    data = apiCalls.getNews(category)
    if data == None:
        return {"Error" : "No news found"}
    for x in data:
        date = x['date']
        try:
            stringDate = datetime.utcfromtimestamp(int(date)).strftime('%Y-%m-%d')
        except (TypeError, ValueError, OSError):
            try:
                stringDate = datetime.strptime(str(date), '%Y-%m-%d').strftime('%Y-%m-%d')
            except ValueError:
                stringDate = str(date)
        x['date'] = stringDate

    return data
