import requests

from sites import SITES


def check_username(username):

    results = []

    headers = {

        "User-Agent":
        "Mozilla/5.0"
    }

    for site, url in SITES.items():

        profile = url.format(
            username
        )

        try:

            response = requests.get(
                profile,
                headers=headers,
                timeout=5
            )

            content = response.text.lower()

            if response.status_code == 200:

                if (

                    "page not found" in content
                    or "sorry, this page isn't available" in content
                    or "not available" in content
                ):

                    status = "NOT FOUND"

                else:

                    status = "FOUND"

            else:

                status = "NOT FOUND"

        except Exception:

            status = "ERROR"

        results.append({

            "site": site,
            "profile": profile,
            "status": status
        })

    return results