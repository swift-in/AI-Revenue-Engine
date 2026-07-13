from googlesearch import search


def find_website(company_name):

    try:
        results = list(
            search(
                company_name,
                num_results=5
            )
        )

        for url in results:

            if (
                "facebook" not in url
                and "instagram" not in url
                and "youtube" not in url
            ):
                return url

        return "Not Found"

    except:
        return "Not Found"