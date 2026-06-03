import requests
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_session(retries=3, backoff_factor=0.5):
    """Create a session with automatic retry logic."""
    session = requests.Session()
    retry = Retry(
        total=retries,
        backoff_factor=backoff_factor,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    return session

def fetch_all_carts(limit: int = 30, rate_limit_delay: float = 0.5) -> list[dict]:
    BASE_URL = "https://dummyjson.com/carts"
    all_carts = []
    skip = 0
    total_records = 1  # Temporary sentinel to enter the loop
    session = create_session()

    print("🚀 Starting Data Extraction: Carts...")

    while skip < total_records:
        url = f"{BASE_URL}?limit={limit}&skip={skip}"
        print(f"  Fetching: {url}")

        try:
            response = session.get(url, timeout=10)
            response.raise_for_status()  # Raises for 4xx/5xx automatically
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP error: {e}")
            break
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error: {e}")
            break

        data = response.json()
        batch = data.get("carts", [])

        if not batch:  # Guard against empty responses
            print("⚠️ Empty batch received, stopping.")
            break

        all_carts.extend(batch)
        total_records = data.get("total", 0)
        skip += limit

        # Avoid sleeping after the last page
        if skip < total_records:
            time.sleep(rate_limit_delay)

    print(f"✅ Done! Fetched {len(all_carts)} / {total_records} carts.")
    return all_carts


if __name__ == "__main__":
    carts = fetch_all_carts()
    if carts:
        print(carts[0])