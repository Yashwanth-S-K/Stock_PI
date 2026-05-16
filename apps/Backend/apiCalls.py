import requests
from functools import lru_cache
from dbpass import *
import simfin_bulk


REQUEST_TIMEOUT = 12
SESSION = requests.Session()
SESSION.trust_env = False


def _safe_get(url, **kwargs):
    try:
        response = SESSION.get(url, timeout=REQUEST_TIMEOUT, **kwargs)
        response.raise_for_status()
        return response
    except requests.RequestException:
        return None


def _safe_post(url, **kwargs):
    try:
        response = SESSION.post(url, timeout=REQUEST_TIMEOUT, **kwargs)
        response.raise_for_status()
        return response
    except requests.RequestException:
        return None


def _normalize_tickers(tickers):
    cleaned = [ticker for ticker in tickers if ticker]
    return tuple(dict.fromkeys(cleaned))

@lru_cache(maxsize=1)
def listallcompanies():
    try:
        return simfin_bulk.get_all_tickers()
    except Exception:
        return None

@lru_cache(maxsize=128)
def _get_share_market_earn_cached(tickers, date):
    try:
        return simfin_bulk.get_share_market_earn(tickers, date)
    except Exception:
        return {}


def getShareMarketEarn(t, date):
    return _get_share_market_earn_cached(_normalize_tickers(t), date)

@lru_cache(maxsize=256)
def companiesByIndustry(value):
    try:
        return simfin_bulk.get_companies_by_industry_prefix(value)
    except Exception:
        return []

def getCountry(tickers):
    finHubApi = getFinHubApi()
    request_url4 = "https://finnhub.io/api/v1/stock/profile2?"
    stocksWithCountry = {}
    for x in tickers:

        api_request4 = _safe_get(request_url4, params={'symbol': x, 'token': finHubApi})
        if api_request4 is None:
            stocksWithCountry[x] = None
            continue
        response4 = api_request4.json()
        if len(response4)!=0:
            country = response4['country']
            stocksWithCountry[x] = country
        else:
            stocksWithCountry[x] = None

    return stocksWithCountry

def getEndDay(date):
    strDate = date.split('-')
    year = strDate[0]
    month = strDate[1]
    day = strDate[2]

    intYear = int(year)
    intMonth = int(month)
    intDay = int(day)

    newYear = intYear
    newMonth = intMonth
    newDay = intDay+4

    arrayOf31Days = [1,3,5,7,8,10,12]
    if intMonth in arrayOf31Days:
        if newDay>31:
            newDay = newDay-31
            newMonth = newMonth+1
    else:
        if newMonth == 2:
            if newDay>28:
                newDay = newDay-28
                newMonth = newMonth+1
        else:
            if newDay > 30:
                newDay = newDay -30
                newMonth = newMonth+1

    if newMonth == 13:
        newMonth = 1
        newYear = newYear+1

    strNewMonth= str(newMonth)
    strNewDay = str(newDay)
    if len(strNewMonth) == 1:
        strNewMonth = "0"+strNewMonth
    if len(strNewDay) == 1:
        strNewDay = "0" + strNewDay

    strDate = str(newYear)+"-"+strNewMonth+"-"+strNewDay
    return strDate

@lru_cache(maxsize=128)
def companiesByExchange(country):
    #This function will get companies that are based in specific exchnages in respected countries
    request_url = "https://finnhub.io/api/v1/stock/symbol?exchange=" + country + "&token="

    api_request = _safe_get(request_url + getFinHubApi())
    if api_request is None:
        return None
    response = api_request.json()

    if "error" in response:
        return None

    listOFComanies = []
    # for x in response:
    #     temp = x["symbol"]
    #     str = temp.split(".")
    #     sym = str[0]
    #     listOFComanies.append(sym)

    for x in response:
        temp = x["symbol"]
        listOFComanies.append(temp)


    return listOFComanies

@lru_cache(maxsize=128)
def companiesRevenue(year):
    try:
        return simfin_bulk.get_companies_by_revenue(year)
    except Exception:
        return {}

@lru_cache(maxsize=256)
def _get_share_price_history_cached(tickers, date, endDate):
    try:
        return simfin_bulk.get_price_history(tickers, date, endDate)
    except Exception:
        return {}


def getSharePriceHistory(t, date, endDate):
    return _get_share_price_history_cached(_normalize_tickers(t), date, endDate)

def getLatestPriceDate():
    try:
        return simfin_bulk.get_latest_price_date()
    except Exception:
        return None

@lru_cache(maxsize=256)
def getCompanyInformation(t):
    try:
        company = simfin_bulk.get_company(t)
    except Exception:
        company = None

    if company is None:
        return None
    return {
        "Company Name": company["Company Name"],
        "IndustryID": int(company["IndustryId"]),
        "Summary": company["Business Summary"],
    }

@lru_cache(maxsize=256)
def finhubInformation(t):
    request_url = "https://finnhub.io/api/v1/stock/profile2?symbol=" + t + "&token="

    api_request = _safe_get(request_url + getFinHubApi())
    if api_request is None:
        return None
    response = api_request.json()

    if "error" in response:
        return None


    country = response["country"]
    exchange = response["exchange"]
    ipo = response["ipo"]
    logo = response["logo"]
    website = response["weburl"]
    js = {"Country" : country, "Exchange" : exchange, "IPO" : ipo, "Logo" : logo, "WebSite" : website}
    return js

@lru_cache(maxsize=64)
def getNews(category):
    request_url = "https://finnhub.io/api/v1/news?category=" + category +"&token="

    api_request = _safe_get(request_url + getFinHubApi())
    if api_request is None:
        return None
    response = api_request.json()

    if "error" in response:
        return None

    listOfNews = []
    for x in response:
        date = x['datetime']
        headline = x['headline']
        image = x['image']
        source = x['source']
        summary = x['summary']
        url = x['url']
        js ={'date' : date, 'headline' : headline, 'image' : image, 'source' : source, 'summary' : summary, 'url' : url}
        listOfNews.append(js)

    return listOfNews

