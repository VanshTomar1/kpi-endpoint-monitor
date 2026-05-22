import random

def ping_endpoint(endpoint_url):
    """
    Simulates sending a network request to an API or website.
    It returns two crucial KPIs: HTTP Status Code and Latency (ms).
    """
    # 1. Simulate an HTTP Status Code
    # 200 = OK, 404 = Not Found, 500 = Server Error, 503 = Service Unavailable
    status_codes = [200, 404, 500, 503]
    # Weights make it so 200 happens most of the time (80%), and errors are rare
    code = random.choices(status_codes, weights=[80, 10, 5, 5])[0]

    # 2. Simulate Response Time (Latency) in milliseconds
    if code == 200:
        latency = random.randint(50, 950) # Mostly fast, sometimes a little slow
    elif code == 404:
        latency = random.randint(50, 200) # 404s are usually fast
    else:
        latency = random.randint(2500, 5000) # Server crashes cause massive delays/timeouts

    return {
        "url": endpoint_url,
        "status_code": code,
        "latency_ms": latency
    }